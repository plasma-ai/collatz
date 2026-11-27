"""Check complete native contact modules, useful quotients and Hankel prices.

Run from the repository root with:
uv run --no-sync python wiki/research/models_computation/native_source_modules/evidence/main.py

The original seven groups have 324 instances; the complete extended domains
also check Schur updates, retained rectangular witnesses, endpoint saturation,
108 exact odd-coset minima and 21 paid degree projections. The boundary
continuation adds 144 native/control determinants, 32 fixed ceiling-source
controls and 22 continuous/odd useful-direction comparisons. The further source-control groups reconstruct 42 dyadic lifts, 553 support
windows, 120 sparse-head spaces, 54 exact inverse spaces, 991 offset
comparisons and 96 guarded native continuations. All inputs are in
assets/specifications.json, assets/rectangular_witnesses.json,
assets/terminal_certificates.json, assets/surplus_contacts.json,
assets/first_odd_contacts/ and the
declared finite source/order domains in util/.
Shifted contacts add 801 transfers, 152 floor-priced lifts and full endpoint
repairs, 20 balanced projections and 448 native superdiagonal counts.
Source envelopes and endpoint refresh add exact fixed-image selection,
139 retained rational rectangular certificates, 281 primitive endpoint rows,
56 complete integer head progressions and 1072 finite rank cases.
Complete degree coordinates add 25 one-extra-degree rows, 19 joint-bank
repairs, 17 cycle controls, 70 unit-order transfers and 17 full surplus
primal/dual certificates, including seven exact real minima.
The first-odd domain checks 395 ternary window systems, all four signed
and quinary cycle controls, five geometric controls, nine nonrepeating
full-space minima and six complete head-only minima.
Window-cone tests add 247 exact separating cuts and four wide ordered
contacts with every low coefficient and primitive odd endpoint paid.
Binary block lifts check all 8190 GE words through length 12 and 126 words
for each other ratio, plus 96 smoothing cases, all original primitive
prices, positive zero fixtures, complete polynomial division and root deletion.
The two-contact repair checks all 2814 odd-normal cases in those domains
and four lengths at one fixed positive original, retaining every pole
value, derivative, complete quotient norm and primitive odd endpoint.
Joint-lift tests add the invariant divided-difference identities on the same
2814 normal words, scoped root witnesses, four fixed-original basis and
pole-order controls, a guarded root-free example and three exact head minima.
Their complete original prices and fixed-divisor multipliers are reconstructed.
Quotient-metric tests add exact slow-sign norms, three source-weighted overlaps,
two full state conversions, nine normal native controls, all stated fixed
alphabet words, 1554 mixed-block words, the complete forty-term reset and
four cycle controls. No large implicit polynomial coefficient array is needed.
Face transport reconstructs five exact head optima, four complete updates,
two Farkas obstructions to preserving an old dual face, one wider face
minimum and three exact departure minima, with every original price paid.
Three adaptive dual tests retain their complete finite head-pair scope.
The source-kernel price part reconstructs the entire rank-two 119-sign
integer kernel at its original 193-sign source, full affine refunds, the
least-image coset minimum, a complete real dual and seven dyadic repairs.
Its determinant floor pays every primitive row, including all image content.
Python integers, Fraction and python-flint give exact predicates. Floating
logarithms only display prices and select candidate rows; membership, values,
divisibility, denominators, contents and all retained inequalities are exact.
Rectangular searches construct representatives and certify no minimum.
The two-dimensional odd-coset optimizer separately proves its finite minima
by exact Gram bounds and convex breakpoints; it proves no asymptotic height.
No independent verification or infinite-source existence is claimed.
Allow ten minutes. There is no quick mode, external input or network access.
--part selects one explicitly reduced source-control group; the default
runs all original and added groups.
Every failed obligation exits nonzero, also under python -O.
"""

from __future__ import annotations

import json
from pathlib import Path

from util import (
    block_lift,
    boundary,
    completion,
    coupled,
    degree_completion,
    dyadic_contact,
    exact_offset,
    extensions,
    face_transport,
    first_odd,
    hankel,
    inverse_geometry,
    joint_lift,
    lattices,
    modules,
    quotient_metric,
    quotients,
    shifted,
    source_kernel_price,
    window_cones,
)
from util.checks import CHECK, require

from tools import evidence_parser

BASE = Path(__file__).resolve().parent
PARTS = {"dyadic_contact": dyadic_contact.run,
         "exact_offset": exact_offset.run, "completion": completion.run,
         "inverse_geometry": inverse_geometry.run,
         "degree_completion": degree_completion.run,
         "first_odd": first_odd.run,
         "window_cones": window_cones.run,
         "block_lift": block_lift.run,
         "joint_lift": joint_lift.run,
         "quotient_metric": quotient_metric.run,
         "face_transport": face_transport.run,
         "source_kernel_price": source_kernel_price.run}


def main() -> int:
    """Run the selected exact domain, or the complete declared evidence."""
    parser = evidence_parser(__doc__, quick=False)
    parser.add_argument("--part", choices=PARTS)
    args = parser.parse_args()
    if args.part:
        print(f"Reduced coverage: {args.part} only.", flush=True)
        result = PARTS[args.part]()
        output = BASE / "output"
        output.mkdir(exist_ok=True)
        (output / f"{args.part}.json").write_text(json.dumps(result, indent=2) + "\n")
        return CHECK.finish()
    spec = json.loads((BASE / 'assets/specifications.json').read_text())
    sources = [tuple(row) for row in spec['native_sources']]
    require('seven unchanged originals and control maps', sources == [
        (27, 3, 1), (871, 3, 1), (1, 3, 1), (5, 3, -1),
        (17, 3, -1), (13, 5, 1), (17, 5, 1)])
    result = {}

    result['modules'] = [modules.one(*source, n) for source in sources
                         for n in spec['module_orders']]
    require('56 module instances, 31 normal', len(result['modules']) == 56
            and sum(r['normal'] for r in result['modules']) == 31)
    print('Module endpoint, differential, contact and primitive-price checks pass.',
          flush=True)

    result['normalized'] = [lattices.normalized_differential(*source, n)
                            for source in sources
                            for n in spec['normalized_orders']]
    require('35 normalized instances', len(result['normalized']) == 35)
    result['contact'] = [lattices.contact_lattice(source, 3, 1, n, d, normalized)
                         for source in (27, 871)
                         for n in spec['contact_orders']
                         for d in sorted({n-1, 3*n//2-1, 2*n-3})
                         for normalized in (False, True)]
    require('56 saturated contact instances', len(result['contact']) == 56)
    print('Odd clearing and saturated contact-lattice checks pass.', flush=True)

    result['boundary'] = [coupled.boundary(*source, spec['boundary_precision'], norm)
                          for source in sources for norm in (False, True)]
    require('14 full-width boundary instances', len(result['boundary']) == 14)
    active = [source for source in sources if source != (1, 3, 1)]
    result['coupled'] = [coupled.joint(*source, n) for source in active
                         for n in (spec['contact_orders'] if source[1:] == (3, 1)
                                   else spec['control_orders'])]
    require('22 coupled instances', len(result['coupled']) == 22)
    print('Full-width saturation and coupled representation checks pass.', flush=True)

    result['quotients'] = []
    for source in active:
        orders = (spec['quotient_orders'] if source[1:] == (3, 1)
                  else spec['control_orders'])
        for n in orders:
            for kind in ('joint', 'normalized', 'ordinary'):
                result['quotients'].append(quotients.analyze(*source, n, kind))
        print(f'Exact useful-image and coset prices checked at {source}.', flush=True)
    require('78 quotient instances', len(result['quotients']) == 78)
    require('65 rank-two prescribed-boundary lifts',
            sum(r.get('prescribed_boundary') is not None
                for r in result['quotients']) == 65)

    result['hankel'] = [hankel.one(*source, n) for source in sources
                        for n in spec['hankel_orders']]
    require('63 Hankel instances, 30 normal, 17 units',
            len(result['hankel']) == 63
            and sum(r['normal'] for r in result['hankel']) == 30
            and sum(r['parity_determinant_mod2'] for r in result['hankel']) == 17)
    require('324 instances in seven groups', sum(map(len, result.values())) == 324)
    result.update(extensions.run(BASE, spec))
    result.update(boundary.run())
    result.update(shifted.run())
    for name, run in PARTS.items():
        result[name] = run()
    output = BASE / 'output'
    output.mkdir(exist_ok=True)
    for group, rows in result.items():
        (output / f'{group}.json').write_text(json.dumps(rows, indent=2) + '\n')
    return CHECK.finish()


if __name__ == '__main__':
    raise SystemExit(main())
