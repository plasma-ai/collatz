"""Exact first test of completion payment in the closed pole excursions.

Exploratory finite diagnostics, never an infinite ordinary realization.
"""

import importlib.util
import json
from fractions import Fraction
from pathlib import Path


ROOT = next(p for p in Path(__file__).resolve().parents if (p / "pyproject.toml").is_file())
BASE = ROOT / (
    "wiki/research/spine_potential/g2_prime_top_density_kill_l528/"
    "bounded_depth_returns/integer_orbit_operations/pole_excursions/evidence"
)
SPEC = importlib.util.spec_from_file_location("pole_exact", BASE / "main.py")
POLE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(POLE)


def minimum_prefix(word):
    p = Fraction(1)
    low = p
    invsum = Fraction(0)
    for bit in word:
        invsum += 1 / p
        p *= Fraction(3 if bit == "1" else 1, 2)
        low = min(low, p)
    return p, low, invsum


def main():
    cover = json.loads((BASE / "assets/carry_cover.json").read_text())
    if isinstance(cover, dict):
        print("cover keys", sorted(cover))
        cover = cover["rows"]
    rows = []
    for r in [2, 6, 10, 20, 40, 80, 160, 320, 640]:
        row = POLE.closed_loop(r, cover)
        u, v = row["input"], row["output"]
        end, low, invsum = minimum_prefix(u)
        _, low_y, invsum_y = minimum_prefix(v)
        obj = {
            "r": r, "length": len(u), "odd": u.count("1"),
            "ramp": row["ramp"],
            "end_bits": end.numerator.bit_length()-end.denominator.bit_length(),
            "low_bits": low.numerator.bit_length()-low.denominator.bit_length(),
            "low_output_bits": low_y.numerator.bit_length()-low_y.denominator.bit_length(),
            "reciprocal_bits": invsum.numerator.bit_length()-invsum.denominator.bit_length(),
            "output_reciprocal_bits": invsum_y.numerator.bit_length()-invsum_y.denominator.bit_length(),
            "min_at_endpoint": low == min(1, end),
        }
        rows.append(obj)
        print(json.dumps(obj), flush=True)
    path = Path(__file__).resolve().parents[1] / "output/paired_completion_probe.json"
    path.write_text(json.dumps(rows, indent=2) + "\n")


if __name__ == "__main__":
    main()
