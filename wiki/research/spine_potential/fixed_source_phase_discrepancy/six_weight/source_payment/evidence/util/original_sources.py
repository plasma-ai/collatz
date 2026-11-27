"""Replay the original fixed I_16 windows with disposable evidence output."""

import importlib.util
from fractions import Fraction as F
from pathlib import Path

def run():
    ROOT = next(p for p in Path(__file__).resolve().parents if (p / 'pyproject.toml').is_file())
    SOURCE = ROOT / "wiki/research/spine_potential/adjacent_pair_trace/arithmetic_correction/source_discrepancy/evidence/util/model.py"
    OUT = Path(__file__).resolve().parents[1] / "output/source_windows"
    OUT.mkdir(parents=True, exist_ok=True)
    spec = importlib.util.spec_from_file_location("source_discrepancy_model", SOURCE)
    model = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(model)
    model.OUTPUT = OUT
    rows = [model.window(16, 6, H) for H in (22, 55)]
    w22, w55 = rows
    if (w22["S"], w22["C"], w22["terms"]) != (2, 2, 26):
        raise AssertionError("original interval at 22")
    if F(w22["mu0"]) != F(5199,8192):
        raise AssertionError("original homogeneous mass at 22")
    if tuple(F(v) for v in w22["defect"]["exact"]) != (F(11185,8192),)*2:
        raise AssertionError("original selected defect at 22")
    if (w55["S"], w55["C"], w55["terms"]) != (2, 2, 91):
        raise AssertionError("original interval at 55")
    if F(w55["mu0"]) != F(3035157975289,2**46):
        raise AssertionError("original homogeneous mass at 55")
    if tuple(F(v) for v in w55["carry"]["exact"]) != (
        -F(320289200421,2**46), -F(626386592073,2**47)
    ):
        raise AssertionError("terminal conductor correction at 55")
    return rows
