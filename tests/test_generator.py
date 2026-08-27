"""Offline generator determinism and reachability."""

from __future__ import annotations

import copy

import pytest

from dungeonform_gen.generator import GenerationError, generate_layout
from dungeonform_gen.hashutil import layout_hash
from dungeonform_gen.pack import load_pack


def test_same_seed_same_hash(sample_request, examples_tiles):
    tiles = load_pack(examples_tiles)
    a = generate_layout(sample_request, tiles)
    b = generate_layout(sample_request, tiles)
    assert a["hash"] == b["hash"]
    assert layout_hash(a) == a["hash"]
    assert a["stats"]["reachability"] is True
    assert a["stats"]["hasExit"] is True


def test_different_seeds_differ(sample_request, examples_tiles):
    tiles = load_pack(examples_tiles)
    req_a = copy.deepcopy(sample_request)
    req_b = copy.deepcopy(sample_request)
    req_a["seed"] = 1
    req_b["seed"] = 99991
    a = generate_layout(req_a, tiles)
    b = generate_layout(req_b, tiles)
    assert a["hash"] != b["hash"]


def test_empty_pack_fails(sample_request):
    with pytest.raises(GenerationError):
        generate_layout(sample_request, [])


def test_banned_theme_empties_pool(sample_request, examples_tiles):
    tiles = load_pack(examples_tiles)
    req = copy.deepcopy(sample_request)
    req["theme"] = "definitely-missing-theme-xyz"
    with pytest.raises(GenerationError):
        generate_layout(req, tiles)
