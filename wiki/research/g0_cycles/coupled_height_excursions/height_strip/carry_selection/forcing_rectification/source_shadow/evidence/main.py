"""Exact source-shadow repairs and denominator controls; unit selection stays open."""
from pathlib import Path
import sys
from tools import Checker, evidence_parser

OWNER = Path(__file__).resolve().parents[2] / 'evidence'
sys.path.insert(0, str(OWNER))
from util.denominator_controls import check_denominator_controls
from util.denominator_cell import check_denominator_cell
from util.dyadic_selection import check_dyadic_selection
from util.dyadic_radius import check_dyadic_radius
from util.seam_residue import check_seam_residue
from util.gap_shadow import check_gap_shadow
from util.shadow_completion import check_shadow_completion
from util.near_cycle import check_near_cycles


def main():
    evidence_parser(__doc__).parse_args()
    checker=Checker()
    jobs=[
        ('full signed/positive half cells, prime conductors and the large sum witness', check_denominator_controls),
        ('complete (11,19) one-factor cell', check_denominator_cell),
        ('source-built quotient selection and complete fixed-cell comparison', check_dyadic_selection),
        ('exact minimum quotient radii', check_dyadic_radius),
        ('ordinary unit seam witnesses and every large-source positive-height cut', check_seam_residue),
        ('literal gap shadows, finite unit lattice and signed controls', check_gap_shadow),
        ('all cyclic shadow equations and complete one-sided exponent repairs', check_shadow_completion),
        ('bounded nonzero-kick construction with arbitrary-precision hit replay', check_near_cycles),
    ]
    for label,job in jobs:
        try:
            job()
        except Exception as exc:
            checker.check(label,False,f'{type(exc).__name__}: {exc}')
        else:
            checker.check(label,True)
    return checker.finish()


if __name__=='__main__':
    raise SystemExit(main())
