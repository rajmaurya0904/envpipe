"""Smoke test: package imports cleanly. Replace/extend as modules land."""

import envpipe


def test_version_is_set() -> None:
    assert envpipe.__version__
