"""Pytest root configuration ensuring CWD-independent temp storage (T-20261114-932985855)."""

from __future__ import annotations


def pytest_configure(config) -> None:
    """Anchor pytest basetemp under the repository root when no explicit override is given."""
    if not getattr(config.option, "basetemp", None):
        config.option.basetemp = str(config.rootpath / ".pytest_temp")
