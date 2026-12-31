"""Repository-standard sanity tests for rsv-forecast-hub."""

import json
import subprocess
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1]


def test_required_docs_exist() -> None:
    for rel in (
        "docs/README.md",
        "docs/repository-standard.md",
        "docs/documentation-index.md",
        "docs/verification.md",
        "docs/manuscript/config.yaml",
        "docs/manuscript/references.bib",
        "docs/api/README.md",
    ):
        assert (ROOT / rel).is_file(), rel


def test_manuscript_sections_exist() -> None:
    text = (ROOT / "docs" / "manuscript" / "config.yaml").read_text(encoding="utf-8")
    assert "files:" in text


def test_hub_and_fork_attribution() -> None:
    """Credit the CDC hub and identify the fork's maintainer separately."""
    citation = yaml.safe_load((ROOT / "CITATION.cff").read_text(encoding="utf-8"))
    metadata = json.loads((ROOT / "codemeta.json").read_text(encoding="utf-8"))
    upstream = "https://github.com/CDCgov/rsv-forecast-hub"
    fork = "https://github.com/docxology/rsv-forecast-hub"
    agency = "CDC Center for Forecasting and Outbreak Analytics"
    assert citation["authors"][0]["name"] == metadata["author"][0]["name"] == agency
    assert metadata["author"][0]["@type"] == "Organization"
    assert citation["repository-code"] == metadata["codeRepository"] == fork
    assert metadata["isBasedOn"] == upstream
    assert any(ref.get("repository-code") == upstream for ref in citation["references"])
    assert citation["contact"][0]["orcid"] == metadata["maintainer"][0]["@id"]


def test_git_excludes_python_bytecode() -> None:
    """Check the Git index separately from caches produced during this run."""
    if not (ROOT / ".git").exists():
        pytest.skip("Git index and ignore checks require a checkout")
    tracked = subprocess.check_output(
        ["git", "ls-files", "-z", "--", "*.pyc", "*/__pycache__/*", "__pycache__/*"],
        cwd=ROOT,
    )
    assert not tracked
    for path in ("tests/__pycache__/example", "tests/example.pyc"):
        subprocess.run(
            ["git", "check-ignore", "--no-index", "-q", "--", path],
            cwd=ROOT,
            check=True,
        )
