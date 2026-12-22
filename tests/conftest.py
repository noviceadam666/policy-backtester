from types import SimpleNamespace

import pytest

from backtester import cli
from fakehermes import T0, Fleet


@pytest.fixture
def fleet(tmp_path) -> Fleet:
    return Fleet(tmp_path / "hermes")


@pytest.fixture
def relative_cli_clock(monkeypatch):
    """Keep default CLI windows reproducible without freezing the live promotion clock."""
    now = T0 + 86400
    # Replace only the CLI module's reference; changing time.time globally would
    # also move the live hooks, scheduled-run timestamps, and the test runner.
    monkeypatch.setattr(cli, "time", SimpleNamespace(time=lambda: now))
    return now
