"""SKSE golden path — skipped unless DUNGEONFORM_RUN_SKSE=1."""

from __future__ import annotations

import os

import pytest

pytestmark = pytest.mark.skipif(
    os.environ.get("DUNGEONFORM_RUN_SKSE") != "1",
    reason="Set DUNGEONFORM_RUN_SKSE=1 and document paths to enable in-game golden path",
)


def test_skse_golden_path_placeholder():
    """
    Future: launch SE via SKSE, generate rift, assert UndauntedRift.pas exists.
    Requires vendored Mundusform (GP-1.1) + built DLL + game install.
    """
    skyrim = os.environ.get("DUNGEONFORM_SKYRIM_ROOT")
    assert skyrim, "DUNGEONFORM_SKYRIM_ROOT must point at Skyrim SE root"
    assert os.path.isdir(skyrim)
