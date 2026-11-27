"""Optimization-safe obligations and disposable output paths."""
from pathlib import Path

def need(condition, detail):
    if not condition:
        raise ValueError(detail)

def output_path(module_file):
    folder=Path(module_file).resolve().parents[1]/"output"
    folder.mkdir(exist_ok=True)
    return folder/(Path(module_file).stem+".json")
