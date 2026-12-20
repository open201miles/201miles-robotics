# Contributing

Contributions to `ellmos-robotics` (`open201miles/201miles-robotics`) are welcome.

## Development Setup

```bash
python -m pip install -e ".[dev]"
```

## Verification Checks

Run the full suite locally before opening a pull request:

```bash
ruff check --no-cache .
python -m compileall -q src tests
pytest -v
git diff --check
```

## Safety & Contract Rules

- **Fail-closed E-Stop:** Never weaken persistent E-Stop adoption, unreadable-state handling, or the permission-free `robot_stop_emergency()` path.
- **Permission gate:** `reset_emergency_stop()` and all motion/query tools must continue to enforce `robotics_permission`.
- **Simulation disclosure:** Keep `"demo": true` on stubbed results until a real hardware driver is qualified and explicitly approved.
- **No version bumps in hygiene/docs PRs:** Release versions are updated exclusively as part of dedicated releases.
- **Pull requests only:** Open changes on a feature or hygiene branch targeting `main` and do not include local state files (`estop.json`, logs, databases, or credentials).
