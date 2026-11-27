"""Fresh disposable output directory set by the evidence entry point."""

from pathlib import Path

OUTPUT_DIR = Path(__file__).resolve().parents[1] / 'output'
