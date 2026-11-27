"""Disposable evidence products are confined to ignored output/."""

from pathlib import Path


def output_path(name):
    folder = Path(__file__).resolve().parent.parent / 'output'
    folder.mkdir(exist_ok=True)
    return folder / name
