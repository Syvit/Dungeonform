"""Assert CK/Data payload after install — skipped unless DUNGEONFORM_SKYRIM_DATA set."""

from __future__ import annotations

import os
from pathlib import Path

import pytest

DATA = os.environ.get("DUNGEONFORM_SKYRIM_DATA")

pytestmark = pytest.mark.skipif(
    not DATA,
    reason="Set DUNGEONFORM_SKYRIM_DATA to a Data folder previously installed via ck-install.ps1",
)


def test_ck_data_stamp_and_core_files():
    root = Path(DATA)
    stamp = root / ".dungeonform-install.json"
    assert stamp.is_file(), f"missing install stamp under {root}"
    assert (root / "Dungeonform" / "README.md").is_file()
    assert (root / "Mundusform" / "Settings.json").is_file()
