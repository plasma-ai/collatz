"""Exact finite checks for L3890; scope is on the evidence page."""

from pathlib import Path
import runpy
import sys

ROOT = next(
    p
    for p in Path(__file__).resolve().parents
    if (p / "pyproject.toml").is_file() and (p / "wiki").is_dir()
)

if __name__ == "__main__":
    sys.argv[1:1] = ["--suite", "geometry"]
    runpy.run_path(
        str(
            ROOT
            / "wiki/research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/evidence/main.py"
        ),
        run_name="__main__",
    )
