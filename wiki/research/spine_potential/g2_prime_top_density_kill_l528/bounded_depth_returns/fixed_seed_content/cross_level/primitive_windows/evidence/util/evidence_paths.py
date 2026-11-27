"""Paths for disposable evidence output, independent of the current directory."""
from pathlib import Path


def output_path(name):
    output = Path(__file__).resolve().parents[1] / 'output'
    output.mkdir(exist_ok=True)
    return output / name
