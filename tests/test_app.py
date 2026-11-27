"""Tests for Gene & Protein Lookup. Run with: pytest"""
from pathlib import Path


def test_entry_point_exists():
    assert (Path(__file__).parent.parent / "app.py").exists()


# TODO: add a test for each function
