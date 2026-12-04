"""Disposable evidence products, resolved from this file."""

from pathlib import Path


def output_path(script):
    folder = Path(__file__).resolve().parent.parent / 'output'
    folder.mkdir(exist_ok=True)
    return folder / (Path(script).stem + '.json')
