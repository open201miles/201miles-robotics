# Changelog

All notable changes to `ellmos-robotics` are documented in this file.
The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added
- Root `conftest.py` anchoring pytest `basetemp` to `<repo-root>/.pytest_temp` when unset (CWD-independent test runs without relative `--basetemp`).
- GitHub Actions CI matrix (`.github/workflows/ci.yml`) covering Ubuntu (Python 3.10–3.13), Windows (Python 3.12–3.13), Ruff lint, compile checks, external-CWD zero-leak test, packaging (`build`, `pip check`, `pip install --dry-run`), and `git diff --check`.
- `.github/dependabot.yml` (monthly updates for `github-actions` and `pip`) and `.github/ISSUE_TEMPLATE/{bug_report,feature_request}.md`.
- Governance documents: `SECURITY.md` (with GitHub Private Vulnerability Reporting), `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, and `CHANGELOG.md`.
- Contract test suite (`tests/test_metadata.py`) covering PEP 621/639 metadata parity, pytest CWD isolation, `.gitignore` data-gate patterns, version-safe GitHub Actions assertions, governance files, and `RoboticsHub` README/signature parity.

### Changed
- Hardened `pyproject.toml` to PEP 639 (`setuptools>=77.0.3`, `license-files = ["LICENSE"]`, `keywords`, `classifiers`, `[project.urls]`, `[project.optional-dependencies].dev` with `ruff`, `--strict-markers`, `xfail_strict`, extended `norecursedirs`, and `[tool.ruff]`). Updated `authors` to match `LICENSE`.
- Hardened `.gitignore` with temp, cache, runtime E-Stop state, and local data-gate exclusions.
- Aligned `README.md` and `README_de.md` method signatures (`robot_actuate`, `robot_navigate` keyword-only arguments), linked `LICENSE`, noted canonical repository `open201miles/201miles-robotics`, and listed governance/CI/test files.

## [0.1.0] - 2026-12-12

### Added
- Initial `ellmos.robotics.mcp.v1` MCP tool surface (`RoboticsHub`), `RoboticsSafetyEnvelope`, persistent fail-closed E-Stop (`~/.bach/robotics_estop.json` / `BACH_ROBOTICS_ESTOP_PATH`), permission gating, `"demo": true` simulation markers, driver stubs (`ros2_bridge`, `serial_esp32`, `lerobot_embodied`, `mavlink_rover`), and CLI (`ellmos-robotics`).
- Bilingual documentation (`README.md`, `README_de.md`), banner assets, MIT `LICENSE`, and `ellmos-module.v2.json`.
- Unit tests in `tests/test_robotics.py`.

### Changed
- Updated repository and sibling cross-links to `open201miles` and refreshed banner assets without the legacy brand name.
