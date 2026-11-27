"""Disposable evidence products, resolved from the owner."""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def output_path(name):
    root = ROOT / 'output'
    root.mkdir(parents=True, exist_ok=True)
    return root / name
