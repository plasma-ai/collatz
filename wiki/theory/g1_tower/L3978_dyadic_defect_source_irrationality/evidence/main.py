"""Rebuild L3977--L3978 divisors, Taylor orders, complete sources and controls.

Default: dyadic orders 2,4,8,16 at offsets 2N and 2N+1; exact
modular polynomial divisibility, complete primitive original polynomials,
source valuations at two ordinary-word precisions, all Taylor coefficients,
and the rational cubic budget. Also tests the scope boundary on TM
and a saturated two-direction original-source image witness. Ten finite
contact tests in the Gaussian-base variable retain their full primitive price.
--quick uses orders 2,4, omits wider TM price probes and reduces contact tests.
Runtime: under a few minutes. No cached output or external input is used.
Finite checks support the proofs and do not establish L527. Guards survive -O.
"""

# ruff: noqa: E402
from __future__ import annotations

import json
import sys
from pathlib import Path

from tools import evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'util'))
import dyadic as cert
import gaussian_contact
import two_direction


def main() -> int:
    """Run exact finite certificates and disposable diagnostics."""
    args = evidence_parser(__doc__).parse_args()
    sizes = (2, 4) if args.quick else (2, 4, 8, 16)
    divisors = [cert.formal_divisors(n, c) for n in sizes for c in (2 * n, 2 * n + 1)]
    sources = [cert.source_price(n, c) for n in sizes for c in (2 * n, 2 * n + 1)]
    budget = cert.rational_budget()
    boundary = cert.tm_boundary(prices=not args.quick)
    boundary['formal_content'] = cert.tm_formal_content()
    boundary['composed_divisor'] = cert.tm_composed_divisor(quick=args.quick)
    image_witness = two_direction.certificate()
    base_contacts = gaussian_contact.certificate(quick=args.quick)
    cert.prior.controls()
    output = HERE / 'output'
    output.mkdir(exist_ok=True)
    (output / 'certificates.json').write_text(
        json.dumps(
            {
                'divisors': divisors,
                'sources': sources,
                'budget': budget,
                'tm': boundary,
                'two_direction_image': image_witness,
                'gaussian_base_contacts': base_contacts,
            },
            indent=2,
        )
        + '\n'
    )
    return cert.prior.checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
