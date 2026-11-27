"""Exact finite evidence for L3000-L3001 and the coefficient-lattice research note.

Full: seven families, 119 input polynomials and 119 reduced output polynomials;
all transformations, primitive content, seed/first-jet valuations, squarefree
witnesses, and four derivative-action/Taylor-index obstructions. Also run the
normalized first norm test, full n=49 coefficient interpolation at 29, residual
sign tests, bilateral identities, conditional rank-cost bound, and countermodels.
Quick: n=7,14 main families, both controls, structure at n=7, and residuals <=7;
the content29 check and elementary repair checks remain. No asymptotic claim is
proved by this computation. Dependencies: repository tools and python-flint.
"""

import json

from tools import evidence_parser
from util.core import CHECKER, family
from util.probes import (content29, countermodel, elementary_repair_checks,
                         first_norm_test, leading_signs)


def main():
    args = evidence_parser(__doc__).parse_args()
    cases = [(7, -1, 466, 404, (174, 396)),
             (14, -2, 2940, 2645, (1205, 6174)),
             (21, -3, 8948, 8198, (3826, 29617)),
             (28, -4, 20036, 18563, (8606, 90800))]
    for n, start, V, H, structure in cases[:2] if args.quick else cases:
        result = family(n, start, V, H, structure=structure if not args.quick or n == 7 else None)
        print(json.dumps(result), flush=True)
    if not args.quick:
        print(json.dumps(family(21, 0, 10034, 9258)), flush=True)
    print(json.dumps(family(14, -2, 2940, 3188, multiplier=5)), flush=True)
    print(json.dumps(family(7, -1, 466, 404, sign=-1)), flush=True)
    for n in (7, 14) if args.quick else (7, 14, 21):
        print(json.dumps(first_norm_test(n)), flush=True)
    for n in (2, 3, 7) if args.quick else (2, 3, 7, 14, 21):
        print(json.dumps(leading_signs(n)), flush=True)
    print(json.dumps(content29()), flush=True)
    print(json.dumps(elementary_repair_checks()), flush=True)
    for n in (7,) if args.quick else (7, 14, 21):
        print(json.dumps(countermodel(n)), flush=True)
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
