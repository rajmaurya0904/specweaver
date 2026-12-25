"""Smoke test: package imports cleanly. Replace/extend as modules land."""

import specweaver


def test_version_is_set() -> None:
    assert specweaver.__version__
