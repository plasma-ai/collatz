"""Reproduce exploratory outer-price integrals; no interval certification.

From the repository root, with single-threaded numerical libraries, run:
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/delayed_circuits/evidence/produce.py

Default: native source1934 cuts63/70, seeds23/31 with 1.5 million samples
each; cube seed41 with 200000 samples. Uses NumPy binary64 and batches of
at most25000, allowing a few minutes and 4 GiB. --quick is a smoke run
with2000 samples per seed, and does not reproduce the reported estimates.
All JSON goes to stdout; redirect only to disposable working storage.
The exact entry point main.py is separate and imports no sampled estimates.
"""
import argparse
import json

from util.outer_sampling import cube_model, native


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--quick', action='store_true')
    args = parser.parse_args()
    samples = 2000 if args.quick else 1_500_000
    out = {'certified': False, 'reduced_coverage': args.quick,
           'native': [native(seed, samples=samples) for seed in (23, 31)],
           'cube': cube_model(samples=2000 if args.quick else 200_000)}
    print(json.dumps(out, indent=2))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
