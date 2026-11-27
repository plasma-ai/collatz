"""Finite evidence for quantitative actual-pd banks and their full source price.

From the repository root:
uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/quantitative_banks/evidence/main.py

Exact integer/Fraction arithmetic and python-flint HNF; floating logarithms
display norms only. Rational enclosures certify all phase-mass inequalities.
The default and --quick both run the full finite suite, normally a few minutes.
The written infinite/orbit-extraction proofs are not certified by this suite.
"""

from __future__ import annotations

import json
from pathlib import Path
import sys
import time
from fractions import Fraction

sys.path.insert(0, str(Path(__file__).resolve().parent / 'util'))
import formal_selection
import frequency_witnesses
import joint_images
import paid_corrections
import past_codes
import phase_holes
import refinement_law
import rotation_mesh
import short_phase
from tools import Checker, evidence_parser


def main():
    parser = evidence_parser(__doc__)
    parser.add_argument('--outdir', type=Path, default=Path(__file__).resolve().parent / 'output')
    args = parser.parse_args()
    args.outdir.mkdir(parents=True, exist_ok=True)
    checker = Checker()
    suite = (
        ('joint_images', joint_images.run),
        ('formal_selection', formal_selection.run),
        ('past_codes', past_codes.run),
        ('phase_holes', phase_holes.run),
        ('rotation_mesh', rotation_mesh.run),
        ('refinement_law', refinement_law.run),
        ('paid_corrections', paid_corrections.run),
        ('short_phase', short_phase.run),
        ('frequency_witnesses', lambda: [frequency_witnesses.run(m) for m in (8,12,16)]),
    )
    for label, fn in suite:
        started = time.monotonic()
        print('Checking ' + label, flush=True)
        data = fn()  # Every internal exact obligation raises on failure, including under -O.
        if label == 'short_phase':
            checker.check('every declared exhaustive phase character has a certified bound below 2/5',
                          all(Fraction(r['certified_all_character_upper']) < Fraction(2,5) for r in data['exhaustive']))
            checker.check('fixed-refinement near-returns exceed 2/5 and the grown-refinement pair tests fall below it',
                          all((Fraction(r['certified_lower_mass']) > Fraction(2,5))
                              if (r['M'],r['h']) in ((84,0),(485,0))
                              else (Fraction(r['certified_upper_mass']) < Fraction(2,5))
                              for r in data['sparse']))
        elif label == 'frequency_witnesses':
            checker.check('unit signed sums are smaller than every pairwise frequency gap',
                          all(r['signed_sum'] == 1 < r['minimum_pair_separation'] for r in data))
        else:
            checker.check(label + ': all declared finite exact obligations completed', bool(data))
        (args.outdir / (label + '.json')).write_text(json.dumps(data, indent=2, default=str))
        print(f'{label}: {time.monotonic() - started:.1f} s', flush=True)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
