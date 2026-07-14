"""Tests for the structural registrar loader (registrar.py)."""

import csv

import pytest

import registrar


def _write_csv(path, rows, header):
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)


HEADER = [
    "Last Name", "First Name", "Campus Id", "EMAIL", "Acad Career Descr",
    "Acad Plan Primary Descr", "Admit Term Descrshort", "Sex",
    "Ethnic Group Descrshort", "Citizenship Status Descrshort",
    "First Gen Undergraduate Stdnt Ind",
]


def test_load_keys_lowercased_and_preserves_raw_values(tmp_path):
    p = tmp_path / "reg.csv"
    _write_csv(p, [
        ["Doe", "Jane", "JDOE", "JDoe@umich.edu", "UG", "Math",
         "FA 2026", "F", "Black", "Non Res.", "Y"],
    ], HEADER)

    reg = registrar.load_registrar(p)
    # Keyed by lowercased Campus Id AND lowercased email.
    assert "jdoe" in reg
    assert "jdoe@umich.edu" in reg
    # Raw values preserved verbatim (no coding here).
    rec = reg["jdoe"]
    assert rec["Sex"] == "F"
    assert rec["Ethnic Group Descrshort"] == "Black"
    assert rec["Citizenship Status Descrshort"] == "Non Res."
    assert rec["First Gen Undergraduate Stdnt Ind"] == "Y"


def test_load_strips_whitespace(tmp_path):
    p = tmp_path / "reg.csv"
    _write_csv(p, [
        ["Doe", "Jane", " jdoe ", " jdoe@umich.edu ", "UG", "Math",
         "FA 2026", " F ", " Black ", " Non Res. ", " Y "],
    ], HEADER)
    reg = registrar.load_registrar(p)
    assert "jdoe" in reg
    assert reg["jdoe"]["Sex"] == "F"


def test_missing_file_returns_none(tmp_path):
    assert registrar.load_registrar(tmp_path / "does-not-exist.csv") is None


def test_duplicate_key_with_differing_records_warns(tmp_path):
    # Same Campus Id listed twice with *different* demographics: the coding would be
    # decided by row order (unregistered), so the loader must surface it.
    p = tmp_path / "reg.csv"
    _write_csv(p, [
        ["Doe", "Jane", "JDOE", "jdoe@umich.edu", "UG", "Math",
         "FA 2026", "F", "Black", "Non Res.", "Y"],
        ["Doe", "Jane", "JDOE", "jdoe@umich.edu", "UG", "Math",
         "FA 2026", "F", "White", "Citizen", "N"],   # differing race/citizenship/first-gen
    ], HEADER)
    with pytest.warns(UserWarning, match="duplicate key"):
        registrar.load_registrar(p)


def test_duplicate_identical_records_do_not_warn(tmp_path, recwarn):
    # A student listed twice with identical demographics is harmless → no warning.
    p = tmp_path / "reg.csv"
    _write_csv(p, [
        ["Doe", "Jane", "JDOE", "jdoe@umich.edu", "UG", "Math",
         "FA 2026", "F", "Black", "Non Res.", "Y"],
        ["Doe", "Jane", "JDOE", "jdoe@umich.edu", "UG", "Math",
         "FA 2026", "F", "Black", "Non Res.", "Y"],
    ], HEADER)
    registrar.load_registrar(p)
    assert not recwarn.list
