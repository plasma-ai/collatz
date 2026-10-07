#!/usr/bin/env python3
"""Failing-input witnesses for the legs of check.py.

Each line runs one leg of check.py against a deliberately broken map
or transcription and must print False: a leg that cannot fail would
check nothing. Rerun from the repository root:
    python3 wiki/theory/g2_divergence/b1/L9_bad_set_structure/evidence/verify/refutation_review_2/mutants.py
Exit 0 iff every mutant is caught.
"""

import importlib.util
import pathlib
import sys

path = pathlib.Path(__file__).with_name('check.py')
spec = importlib.util.spec_from_file_location('check', path)
check = importlib.util.module_from_spec(spec)
spec.loader.exec_module(check)
seeds = list(range(1, 300))
caught = []

# mutant 1: the shortcut skips its halving on some odd inputs
orig_t = check.t_map
check.t_map = lambda n, b=1: ((3 * n + b) if (n % 2 and n % 7 == 3)
                              else orig_t(n, b))
caught.append(('bridge, broken T', not check.leg_bridge(seeds, 60, 1)[0]))
check.t_map = orig_t

# mutant 2: Syracuse keeps one factor of 2
orig_syr = check.syr_map
check.syr_map = lambda n: (3 * n + 1) >> max(
    0, ((3 * n + 1) & -(3 * n + 1)).bit_length() - 2)
caught.append(('Syracuse, broken Syr',
               not check.leg_syracuse([n for n in seeds if n % 2], 30)))
check.syr_map = orig_syr

# mutant 3: Barina transcription with its step count off by one
orig_alg = check.barina_algorithm_1


def shifted(n0, max_loops):
    checkpoints, steps, done = orig_alg(n0, max_loops)
    return checkpoints, [s + 1 for s in steps], done


check.barina_algorithm_1 = shifted
caught.append(('Barina, shifted step count',
               not check.leg_barina(list(range(2, 200)))))
check.barina_algorithm_1 = orig_alg

# mutant 4: 4 falsely declared sigma-infinite on 3n+5 (a good root)
orig_sigma = check.sigma_infinite
check.sigma_infinite = lambda m, step, h: (True if m == 4
                                           else orig_sigma(m, step, h))
caught.append(('skeleton, false root 4 on 3n+5',
               not check.leg_skeleton(5, 300, 10 ** 5)[0]))
check.sigma_infinite = orig_sigma

for label, ok in caught:
    print(f'  [{"caught" if ok else "MISSED"}] {label}')
sys.exit(0 if all(ok for _, ok in caught) else 1)
