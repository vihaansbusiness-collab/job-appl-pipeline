"""Thin client for the Kimi WebBridge daemon plus form-filling helpers.

The daemon (http://127.0.0.1:10086) drives a real, logged-in Chrome. Every call
carries a session name so each task's tabs stay in their own tab group.

Sections:
  - transport:      cmd / ev / txt
  - trusted input:  real mouse clicks and keystrokes via CDP (for React widgets
                    that ignore synthetic events)
  - forms:          setting values, uploads, react-select, comboboxes
  - Handshake:      Quick-apply modal and external-link capture
  - ATS adapters:   Lever, Ashby, Rippling, ClearCompany chat
"""
import base64
import json
import time
import urllib.request

from pipeline.config import PROFILE as _P

DAEMON = "http://127.0.0.1:10086/command"
SESSION = "job-apps"

# Values typed into application forms, taken from profile.json.
ME = dict(first=_P["first"], last=_P["last"], name=_P["name"], email=_P["application_email"],
          phone=_P["phone"], city=_P["city"], state=_P["state"],
          loc=f'{_P["city"]}, {_P["state_abbr"]}', zip=_P["zip"], addr=_P["address"],
          linkedin=_P["linkedin"], org=_P["current_company"])


# ---------------------------------------------------------------- transport

def cmd(action, args, timeout=90, session=None):
    """Send one command to the daemon; never raises, returns {'ok': False, ...} on failure."""
    body = json.dumps({"action": action, "args": args, "session": session or SESSION}).encode()
    req = urllib.request.Request(DAEMON, data=body, headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return json.loads(r.read())
    except urllib.error.HTTPError as e:
        return json.loads(e.read() or b'{"ok":false}')
    except Exception as e:  # daemon down, timeout, bad JSON
        return {"ok": False, "error": str(e)}


def ev(code):
    """Evaluate JS in the current tab and return its value (or an 'ERR ...' string)."""
    r = cmd("evaluate", {"code": code})
    return r["data"].get("value") if r.get("ok") else "ERR " + str(r.get("error"))[:200]


def ev_json(code, default=None):
    """Evaluate JS that returns JSON.stringify(...) and decode it."""
    raw = ev(code)
    try:
        return json.loads(raw)
    except (TypeError, ValueError):
        return default


def txt(n=3000):
    return str(ev("document.body.innerText"))[:n]


def open_url(url, new_tab=False, wait=8):
    cmd("navigate", {"url": url, "newTab": new_tab})
    front()
    time.sleep(wait)


def front():
    """Bring the tab forward so CDP input events and rendering work while it's hidden."""
    cmd("cdp", {"method": "Page.bringToFront"})


# ------------------------------------------------------------ trusted input

def tclick_el(js_el):
    """Real mouse click on the element returned by a JS expression. Returns (x, y) or None."""
    pos = ev_json("(()=>{const e=%s;if(!e)return null;e.scrollIntoView({block:'center'});"
                  "const b=e.getBoundingClientRect();return JSON.stringify([b.x+b.width/2,b.y+b.height/2])})()"
                  % js_el)
    if not pos:
        return None
    x, y = pos
    for t in ("mouseMoved", "mousePressed", "mouseReleased"):
        cmd("cdp", {"method": "Input.dispatchMouseEvent",
                    "params": {"type": t, "x": x, "y": y, "button": "left", "clickCount": 1}})
    return x, y


def insert_text(text):
    """Type into the focused element as one input event."""
    return cmd("cdp", {"method": "Input.insertText", "params": {"text": text}})


def type_chars(text):
    """Type character by character; needed for masked inputs such as date pickers."""
    for ch in text:
        cmd("cdp", {"method": "Input.dispatchKeyEvent", "params": {"type": "keyDown", "text": ch, "key": ch}})
        cmd("cdp", {"method": "Input.dispatchKeyEvent", "params": {"type": "keyUp", "key": ch}})


def key(name, vk=0):
    for t in ("rawKeyDown", "keyUp"):
        cmd("cdp", {"method": "Input.dispatchKeyEvent",
                    "params": {"type": t, "key": name, "code": name, "windowsVirtualKeyCode": vk}})


# -------------------------------------------------------------------- forms

def setv(sel, val):
    """Set an input/textarea/select value the way React expects (native setter + events)."""
    return ev("""(()=>{const e=document.querySelector(%s);if(!e)return 'missing';
const p=e.tagName=='TEXTAREA'?HTMLTextAreaElement.prototype:(e.tagName=='SELECT'?HTMLSelectElement.prototype:HTMLInputElement.prototype);
Object.getOwnPropertyDescriptor(p,'value').set.call(e,%s);['input','change','blur'].forEach(t=>e.dispatchEvent(new Event(t,{bubbles:true})));return 'ok'})()"""
              % (json.dumps(sel), json.dumps(val)))


def upload_file(path, name, sel="input[type=file]", nth=0):
    """Attach a local PDF to a file input by building the File in the page (no file:// access needed)."""
    b64 = base64.b64encode(open(path, "rb").read()).decode()
    return ev("""(()=>{const b=atob('%s');const u=new Uint8Array(b.length);for(let i=0;i<b.length;i++)u[i]=b.charCodeAt(i);
const f=new File([u],%s,{type:'application/pdf'});const dt=new DataTransfer();dt.items.add(f);
const inp=document.querySelectorAll(%s)[%d];if(!inp)return 'no input';inp.files=dt.files;
inp.dispatchEvent(new Event('input',{bubbles:true}));inp.dispatchEvent(new Event('change',{bubbles:true}));return 'attached'})()"""
              % (b64, json.dumps(name), json.dumps(sel), nth))


def form_fields():
    """List visible form controls with their labels - the first thing to look at on a new ATS."""
    return ev_json("""JSON.stringify([...document.querySelectorAll('input,select,textarea')]
.filter(e=>e.type!='hidden'&&(e.offsetParent!==null||['file','radio','checkbox'].includes(e.type)))
.map(e=>{let l='';if(e.id){const L=document.querySelector('label[for="'+e.id+'"]');if(L)l=L.innerText}
if(!l){const c=e.closest('label,li,.field,div');l=c?c.innerText:''}
return [e.tagName,e.type,e.name||e.id,(e.value||'').slice(0,30),l.trim().replace(/\\s+/g,' ').slice(0,140),e.required]}))""", [])


def label_click(text_start):
    return ev("""(()=>{const l=[...document.querySelectorAll('label')].find(l=>l.innerText.trim().startsWith(%s));
if(!l)return 'nolabel';l.click();const i=document.getElementById(l.htmlFor)||l.querySelector('input');return i?i.checked:'clicked'})()"""
              % json.dumps(text_start))


def click_text(rx):
    """Click the last visible leaf-ish element whose text matches rx."""
    return ev("""(()=>{const re=new RegExp(%s);const e=[...document.querySelectorAll('body *')]
.filter(e=>e.offsetParent!==null&&e.childElementCount<=1&&re.test(e.textContent.trim())).pop();
if(!e)return 'none';e.click();return 'clicked:'+e.tagName})()""" % json.dumps(rx))


def set_input_near(label_rx, val):
    """Fill the first text field that follows a label matching label_rx (for random-id forms)."""
    return ev("""(()=>{const re=new RegExp(%s);const L=[...document.querySelectorAll('body *')].find(e=>e.childElementCount==0&&re.test(e.textContent.trim()));
if(!L)return 'nolabel';const e=[...document.querySelectorAll('input[type=text],input:not([type]),input[type=email],input[type=tel],textarea')]
.find(i=>L.compareDocumentPosition(i)&Node.DOCUMENT_POSITION_FOLLOWING);if(!e)return 'noinput';
const p=e.tagName=='TEXTAREA'?HTMLTextAreaElement.prototype:HTMLInputElement.prototype;Object.getOwnPropertyDescriptor(p,'value').set.call(e,%s);
['input','change','blur'].forEach(t=>e.dispatchEvent(new Event(t,{bubbles:true})));return 'ok'})()"""
              % (json.dumps(label_rx), json.dumps(val)))


def rs_fiber(input_id, rx):
    """Pick a react-select option by calling the component's selectOption through the React fiber.

    Works with the tab in the background, unlike clicking the menu.
    """
    return ev("""(()=>{const inp=document.getElementById(%s);if(!inp)return 'noinput';const k=Object.keys(inp).find(k=>k.startsWith('__reactFiber'));let f=inp[k];
while(f){const s=f.stateNode;if(s&&s.selectOption&&s.props&&s.props.options){const flat=[];(s.props.options||[]).forEach(o=>o.options?flat.push(...o.options):flat.push(o));
const re=new RegExp(%s,'i');const o=flat.find(o=>re.test(String(o.label!=null?o.label:o.value)));if(!o)return 'noopt';s.selectOption(o);return 'ok:'+o.label}f=f.return}return 'nofiber'})()"""
              % (json.dumps(input_id), json.dumps(rx)))


def snap_refs():
    """Flatten the daemon's accessibility snapshot into (role, name, value, ref)."""
    out = []

    def walk(n):
        if isinstance(n, dict):
            if n.get("ref"):
                out.append((n.get("role"), n.get("name"), n.get("value"), n["ref"]))
            for ch in n.get("children") or []:
                walk(ch)
        elif isinstance(n, list):
            for ch in n:
                walk(ch)
    r = cmd("snapshot", {})
    walk((r.get("data") or {}).get("tree"))
    return out


def pick_combo(ref, rx):
    """Open a custom dropdown by accessibility ref and click the option matching rx."""
    cmd("click", {"selector": ref})
    time.sleep(1.2)
    opt = "[...document.querySelectorAll('[role=option]')].filter(e=>e.offsetParent!==null)" \
          ".find(e=>new RegExp(%s,'i').test(e.innerText.trim()))" % json.dumps(rx)
    if ev("!!(%s)" % opt) is not True:
        return "noopt"
    tclick_el(opt)
    time.sleep(0.8)
    return "ok"


# ---------------------------------------------------------------- Handshake

MODAL = "[...document.querySelectorAll('[role=dialog]')].find(d=>d.querySelector('[data-hook=apply-modal-content]'))"

# Handshake opens external applications with window.open('about:blank') and then sets
# the new window's location. Replacing window.open with a fake window records the URL.
_TRAP = """window.__opened=[];window.open=function(u){window.__opened.push('open:'+u);
const loc={replace(v){window.__opened.push(v)},assign(v){window.__opened.push(v)}};
Object.defineProperty(loc,'href',{set(v){window.__opened.push(v)},get(){return 'about:blank'}});
const fake={closed:false,focus(){},blur(){},close(){},postMessage(){},opener:null,document:{write(){},close(){},open(){}}};
Object.defineProperty(fake,'location',{get(){return loc},set(v){window.__opened.push(String(v))}});return fake};"""


def hs_job_url(jid):
    return "https://app.joinhandshake.com/jobs/%s" % jid


def hs_modal_resume(path, filename):
    """Swap the modal's default resume for `path`."""
    ev("(()=>{const d=%s;const b=d&&d.querySelector('fieldset button[aria-label=Close]');if(b)b.click()})()" % MODAL)
    time.sleep(2)
    return upload_file(path, filename, "[data-hook=apply-modal-content] input[type=file]")


def hs_modal_radios(answers):
    """answers: [(legend substring, 'yes'/'no' or option label)]."""
    out = []
    for sub, val in answers:
        out.append(ev("""(()=>{const d=%s;const fs=[...d.querySelectorAll('fieldset')].find(f=>(f.querySelector('legend')||{}).innerText?.includes(%s));
if(!fs)return 'nofs';const i=[...fs.querySelectorAll('input[type=radio],input[type=checkbox]')]
.find(i=>i.value.toLowerCase()==%s.toLowerCase()||i.getAttribute('aria-label')==%s);if(!i)return 'noopt';i.click();return i.checked})()"""
                      % (MODAL, json.dumps(sub), json.dumps(val), json.dumps(val))))
    return out


def hs_quick_apply(jid, resume, filename, radios=None):
    """Open a job, start Quick apply, attach the tailored resume. Returns the modal text.

    Does not submit: the caller reads the modal for screening questions first.
    """
    open_url(hs_job_url(jid), wait=10)
    ev("(()=>{const b=[...document.querySelectorAll('button,a')].filter(e=>e.offsetParent!==null)"
       ".find(e=>/^(Quick apply|Apply)$/.test((e.innerText||'').trim()));b&&b.click()})()")
    time.sleep(5)
    hs_modal_resume(resume, filename)
    time.sleep(8)
    if radios:
        hs_modal_radios(radios)
    return str(ev("(()=>{const d=%s;return d?d.innerText:''})()" % MODAL))


def hs_submit():
    """Click Submit in the apply modal; True if the page then offers 'Withdraw application'."""
    ev("(()=>{const d=%s;const b=d&&[...d.querySelectorAll('button')].find(b=>/Submit Application/.test(b.innerText));b&&b.click()})()" % MODAL)
    time.sleep(6)
    return "Withdraw application" in txt(60000)


def hs_external_link(jid):
    """Return the employer's own application URL for an 'Apply externally' job ('' if none)."""
    open_url(hs_job_url(jid), wait=10)
    ev(_TRAP)
    ev("(()=>{const b=[...document.querySelectorAll('button,a')].find(e=>/^Apply externally$/.test((e.innerText||'').trim()));b&&b.click()})()")
    time.sleep(4)
    opened = ev_json("JSON.stringify(window.__opened||[])", [])
    if not any(x.startswith("http") for x in opened):
        # Two-step jobs show a modal first; its 'Step 2' button opens the external site.
        ev("(()=>{const d=[...document.querySelectorAll('[role=dialog]')].find(d=>d.offsetParent!==null&&/Step 2/.test(d.innerText));"
           "const b=d&&[...d.querySelectorAll('button')].find(b=>/Step 2/.test(b.innerText));b&&b.click()})()")
        time.sleep(5)
        opened = ev_json("JSON.stringify(window.__opened||[])", [])
    links = [x for x in opened if x.startswith("http")]
    return links[0] if links else ""


# ------------------------------------------------------------- ATS adapters

def lever_fill(resume):
    """Standard Lever fields. Custom questions are left to the caller."""
    upload_file(resume, "Resume.pdf", "input[name=resume]")
    time.sleep(6)
    for sel, val in (("input[name=name]", ME["name"]), ("input[name=email]", ME["email"]),
                     ("input[name=phone]", ME["phone"]), ("input[name=location]", ME["loc"]),
                     ("input[name=org]", ME["org"]), ("input[name='urls[LinkedIn]']", ME["linkedin"])):
        setv(sel, val)


def lever_submit():
    cmd("click", {"selector": "#btn-submit"})
    time.sleep(10)
    return "/thanks" in str(ev("location.href"))


def ashby_fill(resume):
    upload_file(resume, "Resume.pdf", "#_systemfield_resume")
    time.sleep(5)
    setv("#_systemfield_name", ME["name"])
    setv("#_systemfield_email", ME["email"])
    for label, val in (("Phone", ME["phone"]), ("LinkedIn", ME["linkedin"])):
        ev("""(()=>{const e=[...document.querySelectorAll('input[type=text],input[type=tel],input[type=url]')]
.find(i=>{const l=document.querySelector('label[for="'+i.id+'"]');return l&&l.innerText.includes(%s)});if(!e)return;
Object.getOwnPropertyDescriptor(HTMLInputElement.prototype,'value').set.call(e,%s);['input','change','blur'].forEach(t=>e.dispatchEvent(new Event(t,{bubbles:true})))})()"""
           % (json.dumps(label), json.dumps(val)))


def ashby_submit():
    """Returns (submitted, validation_errors_text)."""
    ev("(()=>{const b=[...document.querySelectorAll('button')].find(b=>/Submit Application/.test(b.innerText));b&&b.click()})()")
    time.sleep(9)
    t = txt(30000)
    i = t.find("Your form needs corrections")
    return "successfully submitted" in t, (t[i:i + 400] if i >= 0 else "")


def rippling_open(url, resume):
    """Open a Rippling job, start the application and upload the resume (Rippling parses it)."""
    open_url(url, new_tab=True)
    ev("(()=>{const b=[...document.querySelectorAll('a,button')].find(e=>/^Apply/i.test(e.innerText.trim()));b&&b.click()})()")
    time.sleep(7)
    upload_file(resume, "Resume.pdf")
    time.sleep(9)
    set_input_near("^Email$", ME["email"])  # the parser fills the resume's email; use the applications inbox


def chat_log():
    """ClearCompany 'virtual recruiter' transcript."""
    t = str(ev("document.body.innerText"))
    return t[t.rfind("Virtual Recruiter"):]


def chat_send(text=None):
    if text is not None:
        tclick_el("document.querySelector('#chat-textbox,textarea')")
        insert_text(text)
    tclick_el("[...document.querySelectorAll('button')].find(b=>(b.getAttribute('aria-label')||b.innerText||'').trim()=='Send')")
    time.sleep(7)
    return chat_log()


def chat_click(label):
    tclick_el("[...document.querySelectorAll('button')].filter(b=>b.offsetParent!==null&&b.innerText.trim()==%s).pop()"
              % json.dumps(label))
    time.sleep(7)
    return chat_log()
