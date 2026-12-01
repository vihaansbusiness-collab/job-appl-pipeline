"""Every resume batch renders, and every resume is exactly one page."""
import importlib
import json
import pathlib

import pytest
from pypdf import PdfReader

ROOT = pathlib.Path(__file__).resolve().parent.parent
EXAMPLE = json.loads((ROOT / "profile.example.json").read_text())

BATCHES = [
    "pipeline.resume.retail",
    "pipeline.resume.technical",
    "pipeline.resume.professional",
    "pipeline.variants.front_desk_oct",
    "pipeline.variants.front_desk_oct28",
    "pipeline.variants.remote_tech",
    "pipeline.variants.remote_ops",
    "pipeline.variants.ai_training",
    "pipeline.variants.handshake_nov",
]


@pytest.fixture
def out(tmp_path, monkeypatch):
    monkeypatch.setenv("JOB_PIPELINE_OUTPUT", str(tmp_path))
    return tmp_path


@pytest.mark.parametrize("module", BATCHES)
def test_batch_renders_one_page_resumes(module, out):
    paths = importlib.import_module(module).build_all()
    assert paths, f"{module} rendered nothing"
    for p in paths:
        reader = PdfReader(p)
        assert len(reader.pages) == 1, f"{p} is {len(reader.pages)} pages"
        assert pathlib.Path(p).is_relative_to(out), f"{p} was written outside the output folder"


@pytest.mark.parametrize("module", ["pipeline.variants.handshake_nov", "pipeline.resume.retail"])
def test_header_comes_from_profile(module, out):
    path = importlib.import_module(module).build_all()[0]
    text = PdfReader(path).pages[0].extract_text()
    assert text.startswith(EXAMPLE["name"])
    assert EXAMPLE["phone"] in text


def test_only_builds_requested_jobs(out):
    from pipeline.variants import handshake_nov
    paths = handshake_nov.build_all({2, 3})
    assert sorted(pathlib.Path(p).name for p in paths) == ["2.pdf", "3.pdf"]


def test_batches_share_a_template_without_mixing_folders(out):
    # handshake_nov imports remote_tech, and both render through pipeline.resume.technical.
    # Each batch must still write into its own folder regardless of import order.
    from pipeline.variants import handshake_nov, remote_tech
    a = handshake_nov.build_all({1})[0]
    b = remote_tech.build_all({1})[0]
    assert pathlib.Path(a).parent.name == "handshake_nov"
    assert pathlib.Path(b).parent.name == "remote_tech"


def test_importing_a_template_writes_nothing(out):
    importlib.reload(importlib.import_module("pipeline.resume.professional"))
    assert not any(out.iterdir()), "importing a module should not render resumes"
