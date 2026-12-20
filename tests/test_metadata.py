"""Contract tests for package metadata, CI hygiene, governance docs, and README parity."""

from __future__ import annotations

import inspect
import json
import re
from pathlib import Path

try:
    import tomllib
except ModuleNotFoundError:  # Python 3.10 fallback
    import tomli as tomllib  # type: ignore[no-redef]

import ellmos_robotics
from ellmos_robotics import RoboticsHub

ROOT = Path(__file__).resolve().parent.parent


def _load_pyproject() -> dict:
    return tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))


def test_version_parity_across_manifests():
    pyproject = _load_pyproject()
    module_meta = json.loads((ROOT / "ellmos-module.v2.json").read_text(encoding="utf-8"))

    pkg_version = pyproject["project"]["version"]
    assert pkg_version == ellmos_robotics.__version__
    assert pkg_version == module_meta["version"]


def test_pep639_and_pep621_metadata():
    pyproject = _load_pyproject()
    build_requires = " ".join(pyproject["build-system"]["requires"])
    assert "setuptools>=77" in build_requires

    project = pyproject["project"]
    assert project["license"] == "MIT"
    assert project["license-files"] == ["LICENSE"]
    assert (ROOT / "LICENSE").is_file()
    assert not any(c.startswith("License ::") for c in project.get("classifiers", []))
    assert project.get("keywords")
    for key in ("Homepage", "Repository", "Issues", "Changelog", "Security"):
        assert project["urls"][key].startswith("https://github.com/open201miles/201miles-robotics")

    module_meta = json.loads((ROOT / "ellmos-module.v2.json").read_text(encoding="utf-8"))
    assert module_meta["repository"] == project["urls"]["Repository"]
    assert module_meta["entrypoints"]["cli"] == project["scripts"]["ellmos-robotics"]


def test_pytest_cwd_isolation_and_no_relative_basetemp():
    pyproject = _load_pyproject()
    ini = pyproject["tool"]["pytest"]["ini_options"]
    addopts = ini.get("addopts", [])
    if isinstance(addopts, str):
        addopts = addopts.split()
    assert not any("basetemp" in opt for opt in addopts), "Never set relative --basetemp in pyproject.toml"
    assert "--strict-markers" in addopts
    assert ini.get("xfail_strict") is True

    norecurse = set(ini.get("norecursedirs", []))
    assert ".pytest_temp" in norecurse
    assert ".pytest_tmp" in norecurse

    conftest_text = (ROOT / "conftest.py").read_text(encoding="utf-8")
    assert "config.rootpath" in conftest_text
    assert ".pytest_temp" in conftest_text


def test_gitignore_contains_temp_and_data_gate_entries():
    lines = {line.strip() for line in (ROOT / ".gitignore").read_text(encoding="utf-8").splitlines()}
    for required in (".pytest_temp/", ".pytest_tmp/", ".ruff_cache/", "MARKETING-LOG.txt", "*.db", "*.sqlite*", "LOCK*.txt", "estop.json"):
        assert required in lines, f"Missing .gitignore entry: {required}"


def test_ci_workflow_uses_version_safe_action_pins():
    ci_path = ROOT / ".github" / "workflows" / "ci.yml"
    assert ci_path.is_file()
    text = ci_path.read_text(encoding="utf-8")
    assert re.search(r"actions/checkout@(?:v\d+|[0-9a-f]{40}\s+#\s*v\d+)", text)
    assert re.search(r"actions/setup-python@(?:v\d+|[0-9a-f]{40}\s+#\s*v\d+)", text)
    assert "workflow_dispatch:" in text
    assert "timeout-minutes:" in text
    assert "ubuntu-latest" in text
    assert "windows-latest" in text
    assert "git diff --check" in text
    assert "dry-run" in text


def test_governance_and_github_templates_exist():
    for rel in (
        ".github/dependabot.yml",
        ".github/ISSUE_TEMPLATE/bug_report.md",
        ".github/ISSUE_TEMPLATE/feature_request.md",
        "SECURITY.md",
        "CONTRIBUTING.md",
        "CODE_OF_CONDUCT.md",
        "CHANGELOG.md",
        "README.md",
        "README_de.md",
    ):
        assert (ROOT / rel).is_file(), f"Missing file: {rel}"

    changelog = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
    assert "## [Unreleased]" in changelog
    security = (ROOT / "SECURITY.md").read_text(encoding="utf-8")
    assert "security/advisories/new" in security


def test_readme_matches_robotics_hub_signatures():
    act_sig = inspect.signature(RoboticsHub.robot_actuate)
    assert list(act_sig.parameters.keys()) == ["self", "joint_or_axis", "target_value", "speed_mps", "force_n"]
    assert act_sig.parameters["speed_mps"].kind is inspect.Parameter.KEYWORD_ONLY
    assert act_sig.parameters["force_n"].kind is inspect.Parameter.KEYWORD_ONLY

    nav_sig = inspect.signature(RoboticsHub.robot_navigate)
    assert list(nav_sig.parameters.keys()) == ["self", "x", "y", "z", "speed_mps", "frame_id"]
    assert nav_sig.parameters["speed_mps"].kind is inspect.Parameter.KEYWORD_ONLY
    assert nav_sig.parameters["frame_id"].kind is inspect.Parameter.KEYWORD_ONLY

    for readme_name in ("README.md", "README_de.md"):
        text = (ROOT / readme_name).read_text(encoding="utf-8")
        assert "robot_actuate(joint_or_axis, target_value, *, speed_mps=0.2, force_n=5.0)" in text
        assert 'robot_navigate(x, y, z=0.25, *, speed_mps=0.25, frame_id="base_link")' in text
        assert "[MIT License](LICENSE)" in text
        assert "201miles-robotics" in text
