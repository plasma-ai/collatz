"""Resolve disposable products inside the owning evidence directory."""

from pathlib import Path


def output_path(name: str) -> Path:
    directory = Path(__file__).resolve().parents[1] / "output"
    directory.mkdir(exist_ok=True)
    return directory / name
