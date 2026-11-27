"""Reproduce optional floating diagnostics; this is not a mathematical certificate."""

import argparse
from pathlib import Path
from util import frequency_moment_attack, frequency_quadratic_attack
from util import press_height_gap, press_power_window


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out-dir", type=Path, default=Path(__file__).resolve().parent / "output")
    args = parser.parse_args()
    args.out_dir.mkdir(parents=True, exist_ok=True)
    frequency_moment_attack.run(args.out_dir, base=3, max_n=14)
    frequency_moment_attack.run(args.out_dir, base=5, max_n=8)
    frequency_quadratic_attack.run(args.out_dir)
    press_height_gap.run(args.out_dir)
    press_power_window.run(args.out_dir)


if __name__ == "__main__":
    main()
