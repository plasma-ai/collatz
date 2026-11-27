"""Disposable outputs of the exploratory producers, separate from inputs."""

from __future__ import annotations

from pathlib import Path


def artifact_path(name):
    directory = Path(__file__).resolve().parent.parent / 'output'
    directory.mkdir(parents=True, exist_ok=True)
    return directory / name
