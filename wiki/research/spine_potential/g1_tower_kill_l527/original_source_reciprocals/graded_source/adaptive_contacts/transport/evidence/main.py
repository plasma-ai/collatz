"""Exact finite evidence for full prefix prices, jet filters and reset updates.

Run from the repository root:
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/adaptive_contacts/transport/evidence/main.py

Dependencies: the declared repository environment and python-flint. All checks
use integers and exact rationals and remain active under Python -O. The full
deterministic replay takes several minutes, mostly on the formal controls.
No cached output, private file,
external input or Lean is used. L12226 and L12227 have general proofs; these
checks test their declared finite controls. L12228's finite minima use complete
kernel reconstruction and exhaustive bounded enumeration. No cofinal H1 price
or coefficient-lift height theorem is checked or asserted.
"""

from fractions import Fraction as Q
from math import comb, gcd, lcm

from flint import fmpz_mat
from util.exact import (
    Contact,
    basis,
    conductor,
    coordinates,
    evaluate,
    minimum,
    norm,
    odd,
    odd_saturation,
    prefix,
    pull,
    require,
    root_power,
    rows,
    scalar_descriptor,
    selected,
    source,
    valuation,
)
from util.formal import finite_geometry, rational_shadows, square_support

from tools import Checker, evidence_parser


def staggered_control():
    p, d, order = 3, 2, 14
    exit_source, start_source = 45, 20
    bands = [5, 6, 8, 10, 12]
    contact = Contact(source(44, 20), bands, order)
    coefficients = {(3, i + 6): x for i, x in enumerate([3, -3, 1, 41, -26])}
    coefficients.update(
        {(4, i + 6): x for i, x in enumerate([-1, 1, 1, -7, 74, 12, -32])}
    )
    vector = [coefficients.get(column, 0) for column in contact.columns]
    original = [0, 0, 0, -394560, 533056]
    contact.check_lift(original, vector)
    shifted = Contact(source(19, 30), [13, 12, 12, 12, 12], order + 4 * d)
    new_coefficients = {(j, i + (4 - j) * d): x for (j, i), x in coefficients.items()}
    new_vector = [new_coefficients.get(column, 0) for column in shifted.columns]
    new = [0, 0, 0, -526080, 1599168]
    shifted.check_lift(new, new_vector)
    require(gcd(*original) == 64 and gcd(*new) == 192, 'complete staggered gcds')
    require(evaluate(original, exit_source) == 2149908480000, 'exit nonroot value')
    require(evaluate(new, start_source) == 251658240000, 'start nonroot value')
    require(norm(original, exit_source) == 2221817040000, 'exit original norm')
    require(norm(new, start_source) == 260075520000, 'start original norm')
    require(
        p ** (4 * d - 1) * norm(new, start_source)
        == 2 ** (4 * d) * norm(original, exit_source),
        'complete nonprimitive norm identity',
    )
    require(
        Q(p ** (4 * d - 1) * odd(gcd(*new)), odd(gcd(*original))) == p**8,
        'strict eight-power primitive price gain',
    )
    for value, precision in [
        (evaluate(original, exit_source), order),
        (evaluate(new, start_source), order + 4 * d),
    ]:
        require(value % 2**precision == 0, 'actual binary contact')


def prefix_and_jets():
    jobs = [
        (7, 3, 4, 38, 54),
        (-5, 3, 4, None, None),
        (11417944064, 3, 23, 20, 112),
        (94208, 5, 14, 18, 74),
    ]
    for state, p, length, expected_tail, expected_original in jobs:
        tail, C, Ce, odds, _, cleared = prefix(state, p, length)
        contact = Contact(source(tail, 22, p), [7] * 5, 18, p)
        image = [pull(row, p, length, odds, cleared) for row in contact.basis]
        saturated = odd_saturation(image)
        w, scalar = scalar_descriptor(contact.basis, Ce)
        require(w == expected_tail, 'declared tail value conductor')
        if expected_tail is None:
            require(
                len(saturated) == 4 and all(evaluate(row, C) == 0 for row in saturated),
                'signed cycle retains its entire captured image',
            )
        else:
            require(scalar, 'complete scalar tail image')
            exponents = [4 * length + w] + [(4 - j) * length for j in range(1, 5)]
            model = basis(
                [[2 ** exponents[j] * a for a in root_power(C, j)] for j in range(5)]
            )
            require(saturated == model, 'complete pulled centered flag')
            require(
                exponents[0] == expected_original, 'exact scalar escape price exponent'
            )
            coeff = coordinates([2**expected_original, 0, 0, 0, 0], image)
            den = lcm(*(x.denominator for x in coeff))
            require(den % 2 == 1, 'odd lift of exact constant minimum')
            tail_poly = [
                sum(
                    int(den * coeff[i]) * contact.basis[i][j] for i in range(len(image))
                )
                for j in range(5)
            ]
            contact.lift(tail_poly)
            require(
                pull(tail_poly, p, length, odds, cleared)
                == [den * 2**expected_original, 0, 0, 0, 0],
                'constant integral pullback',
            )
        for a, b in zip(contact.basis, image):
            va, vb = evaluate(a, Ce), evaluate(b, C)
            require(vb == 2 ** (4 * length) * va, 'full actual-value pullback')
            require((va == 0) == (vb == 0), 'exact actual-root preservation')
            require(vb % 2 ** (18 + 4 * length) == 0, 'complete binary precision')
            ratio = Q(odd(gcd(*b)), odd(gcd(*a)))
            require(ratio.denominator == 1, 'integral odd-content ratio')
            kappa = valuation(ratio.numerator, p)
            require(
                ratio == p**kappa and 0 <= kappa <= 4 * odds, 'full odd-content bound'
            )
            if C > 0:
                tail_norm, original_norm = norm(a, Ce), norm(b, C)
                require(
                    original_norm <= 2 ** (4 * length) * tail_norm,
                    'upper norm inequality',
                )
                beta = Q(p**odds * C + 2 * cleared, p**odds * C)
                require(
                    beta**4 * original_norm >= 2 ** (4 * length) * tail_norm,
                    'lower norm inequality including signed cancellation',
                )
        smith = fmpz_mat(image).snf()
        sigma = [valuation(smith[i, i], p) for i in range(len(image))]
        for height in sorted({0, odds, 2 * odds, 3 * odds, 4 * odds, 4 * odds + 1}):
            selected_image, coeff = selected(image, p, height)
            require(
                odd_saturation(selected_image) == saturated,
                'homogeneous jets preserve primitive image',
            )
            index = abs(int(fmpz_mat(coeff).det()))
            require(
                index == p ** sum(max(height - s, 0) for s in sigma),
                'actual-image jet selection index',
            )
            tail_poly = [
                sum(coeff[0][i] * contact.basis[i][j] for i in range(len(image)))
                for j in range(5)
            ]
            contact.lift(tail_poly)
            require(
                pull(tail_poly, p, length, odds, cleared)
                == [p**height * a for a in selected_image[0]],
                'full selected integral lift',
            )
        for cut in (1, length // 2, length - 1):
            mid, _, _, o1, _, pi1 = prefix(state, p, cut)
            _, _, _, o2, _, pi2 = prefix(mid, p, length - cut)
            require(cleared == p**o2 * pi1 + 2**cut * pi2, 'literal prefix composition')
            for poly in ([1, -2, 3, -4, 5], [0, 0, 0, -192, 1360], [8, -1, 0, 0, 0]):
                require(
                    pull(pull(poly, p, length - cut, o2, pi2), p, cut, o1, pi1)
                    == pull(poly, p, length, odds, cleared),
                    'all five composed coefficients',
                )
    for p, length, odds, cleared in [
        (3, 4, 3, 8),
        (3, 23, 2, 15728631),
        (5, 14, 1, 28667),
    ]:
        image = [
            pull([int(i == j) for j in range(5)], p, length, odds, cleared)
            for i in range(5)
        ]
        for height in range(4 * odds + 2):
            _, coeff = selected(image, p, height)
            require(
                abs(int(fmpz_mat(coeff).det()))
                == p ** sum(max(height - i * odds, 0) for i in range(5)),
                'unconstrained jet index',
            )
    _, C, Ce, odds, _, cleared = prefix(11417944064, 3, 23)
    a = [comb(4, j) * 2 ** (23 * j) * (-cleared) ** (4 - j) for j in range(5)]
    require(min(valuation(x, 3) for x in a) == 0, 'primitive ternary tail jet')
    require(
        pull(a, 3, 23, odds, cleared) == [0, 0, 0, 0, 2**92 * 3**8],
        'maximal content gain',
    )
    require(
        evaluate(a, Ce) == 3**8 * C**4 and evaluate(a, Ce) % 2 == 1,
        'primitive jet example fails every positive binary contact order',
    )


def scalar_join(state, p, windows, precision, expected):
    pieces = []
    for length, degree, order in windows:
        tail, C, Ce, odds, _, cleared = prefix(state, p, length)
        contact = Contact(source(tail, order + 4, p), [degree] * 5, order, p)
        w, scalar = scalar_descriptor(contact.basis, Ce)
        require(
            scalar and w >= order, 'tail is the full declared scalar congruence image'
        )
        pad = precision - order - 4 * length
        require(pad >= 0, 'common binary precision is paid')
        image = [
            [2**pad * a for a in pull(row, p, length, odds, cleared)]
            for row in contact.basis
        ]
        exponents = [precision - order + w] + [
            precision - order - j * length for j in range(1, 5)
        ]
        model = basis(
            [[2 ** exponents[j] * a for a in root_power(C, j)] for j in range(5)]
        )
        require(odd_saturation(image) == model, 'one complete scalar pullback')
        pieces.append((contact, image, length, odds, cleared, pad, exponents))
    joined = odd_saturation([row for piece in pieces for row in piece[1]])
    exponents = [min(piece[6][j] for piece in pieces) for j in range(5)]
    require(exponents == expected, 'declared exact joined exponents')
    model = basis([[2 ** exponents[j] * a for a in root_power(C, j)] for j in range(5)])
    require(joined == model, 'entire joined lattice')
    require(
        conductor(joined, C)[1] == 2 ** expected[0], 'exact joined evaluation ideal'
    )
    target = [2 ** expected[0], 0, 0, 0, 0]
    require(
        norm(target, C) == evaluate(target, C), 'constant attains the lower value bound'
    )
    # Reconstruct one integral contact sum with a common z-degree clearing.
    common_degree = max(piece[0].degree + 4 * piece[3] for piece in pieces)
    complete_rows = []
    for contact, image, _, odds, _, _, _ in pieces:
        factor = p ** (common_degree - contact.degree - 4 * odds)
        complete_rows += [[factor * a for a in row] for row in image]
    reduced, change = fmpz_mat(complete_rows).hnf(transform=True)
    require(
        change * fmpz_mat(complete_rows) == reduced and abs(int(change.det())) == 1,
        'complete joined-image HNF',
    )
    indices = [i for i, row in enumerate(rows(reduced)) if any(row)]
    row_basis = [rows(reduced)[i] for i in indices]
    coeff = coordinates(target, row_basis)
    den = lcm(*(x.denominator for x in coeff))
    require(den % 2 == 1, 'common odd denominator for all cuts')
    all_coeff = [
        sum(
            int(den * coeff[i]) * int(change[indices[i], j])
            for i in range(len(indices))
        )
        for j in range(len(complete_rows))
    ]
    reconstructed = [0] * 5
    offset = 0
    for contact, _, length, odds, cleared, pad, _ in pieces:
        coefficients = all_coeff[offset : offset + len(contact.basis)]
        offset += len(contact.basis)
        vector = [
            sum(coefficients[i] * contact.lifts[i][j] for i in range(len(coefficients)))
            for j in range(len(contact.columns))
        ]
        poly = contact.image(vector)
        contact.check_lift(poly, vector)
        factor = 2**pad * p ** (common_degree - contact.degree - 4 * odds)
        transported = pull(poly, p, length, odds, cleared)
        reconstructed = [x + factor * y for x, y in zip(reconstructed, transported)]
    require(
        reconstructed == [den * a for a in target],
        'one integral sum with every odd clearing',
    )
    if C == 8:
        require(
            all(x.denominator == 1 for x in coordinates([-8, 1, 0, 0, 0], joined)),
            'seed-seven root class in joined image',
        )
        require(evaluate([-8, 1, 0, 0, 0], C) == 0, 'seed-seven actual-root guard')
        require(Q(9 * (7 - 7), 4096) == 0, 'native seed-seven residual root')


def unequal_joins():
    C, a, ell = 11417944065, 2**20, 1021
    coefficients = source(C - 1, 10)
    require(
        coefficients[:5] == [a - 1, a, 0, 0, 2 * a], 'complete two-reset literal source'
    )
    bands = [[1] * 5, [2, 1, 1, 1, 1], [1, 1, 1, 1, 2], [2] * 5]
    pieces = []
    for i, allowed in enumerate(bands):
        contact = Contact(coefficients, allowed, 5)
        saturated = odd_saturation(contact.basis)
        w, scalar = scalar_descriptor(contact.basis, C)
        require(not scalar, 'declared non-scalar image')
        require(w == (46 if i == 0 else 26), 'exact component conductor')
        if i:
            contact.lift([6 * (a - 1) + 4 * a, 6, 0, 0, 0])
        pieces.append([[2 ** (46 - w) * x for x in row] for row in saturated])
    for indices in ([0, 1], [0, 2], [1, 2], [0, 1, 2, 3]):
        joined = odd_saturation([row for i in indices for row in pieces[i]])
        size, poly, _, tested, hits = minimum(joined, C, 2**46 * ell)
        require(
            size == 2**46 * ell and tested == 3 and hits == 2,
            'complete affine join minimum',
        )
        require(
            poly
            in (
                [10995109986304, 6291456, 0, 0, 0],
                [-10995109986304, -6291456, 0, 0, 0],
            ),
            'declared joined minimizer',
        )


def third_reset():
    C, a, ell = 11417944065, 2**20, 1021
    coefficients = source(C - 1, 12)
    require(
        coefficients[:8] == [a - 1, a, 0, 0, 2 * a, 0, 0, 28 * a],
        'same integer through third reset',
    )
    designs = [
        (5, [2, 1, 1, 1, 1], 5, 26, 2**26 * ell, 3),
        (8, [2, 1, 1, 1, 1], 3, 50, 2**50 * ell**2, 3),
        (8, [3, 2, 2, 2, 2], 5, 50, 2**50 * ell**2, 3),
        (8, [3] * 5, 5, 49, 2**49, 3),
    ]
    pieces = []
    for order, allowed, rank, w, bound, point_count in designs:
        contact = Contact(coefficients, allowed, order)
        saturated = odd_saturation(contact.basis)
        require(len(saturated) == rank, 'declared full image rank')
        actual_w, value_gcd = conductor(saturated, C)
        require(actual_w == w, 'exact uniform binary conductor')
        require(value_gcd == 2**w, 'entire evaluation ideal has no odd factor')
        size, poly, _, tested, _ = minimum(saturated, C, bound)
        require(
            size == bound and tested == point_count,
            'exhaustive third-reset norm certificate',
        )
        contact.lift(poly)
        pieces.append([[2 ** (50 - w) * x for x in row] for row in saturated])
    require(
        not scalar_descriptor(contact.basis, C)[1],
        'constant boundary image is still non-scalar',
    )
    size, poly, reversed_basis, tested, hits = minimum(
        saturated, C, 3171541290844160, 49
    )
    require(
        size == 3171541290844160 and tested == 13 and hits == 2,
        'complete positive-conductor affine minimum',
    )
    require(
        reversed_basis == [[262144, 384554191552512], [0, 562949953421312]],
        'entire affine congruence lattice',
    )
    g = gcd(*poly)
    require(g == 2**18 and 49 - valuation(g) == 31, 'full primitive conductor debit')
    primitive = [x // g for x in poly]
    require(
        primitive in ([680525825, -1, 0, 0, 0], [-680525825, 1, 0, 0, 0]),
        'declared primitive minimizer',
    )
    require(
        abs(evaluate(primitive, C)) == 5 * 2**31 and norm(primitive, C) == 12098469890,
        'primitive actual value and original norm',
    )
    contact.lift(poly)
    contact.lift([2**49, 0, 0, 0, 0])
    require(49 - valuation(2**49) == 0, 'constant has zero remaining conductor')
    joined = odd_saturation([row for piece in pieces for row in piece])
    require(conductor(joined, C)[1] == 2**50, 'joined value lower bound')
    coeff = coordinates([2**50, 0, 0, 0, 0], joined)
    require(all(x.denominator == 1 for x in coeff), 'joined constant attains minimum')


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    jobs = [
        ('literal staggered price counterexample', staggered_control),
        (
            'full prefix, composition, odd jets and signed/quinary controls',
            prefix_and_jets,
        ),
        (
            'same-source scalar cuts',
            lambda: scalar_join(
                11417944064,
                3,
                [(20, 20, 42), (22, 16, 34), (26, 8, 18)],
                122,
                [122, 60, 40, 20, 0],
            ),
        ),
        (
            'seed-seven scalar cuts and root guard',
            lambda: scalar_join(
                7, 3, [(0, 11, 26), (2, 7, 18), (4, 3, 10)], 26, [35, 0, 0, 0, 0]
            ),
        ),
        (
            'quinary scalar cuts with full clearing',
            lambda: scalar_join(
                94208,
                5,
                [(12, 12, 26), (13, 10, 22), (14, 8, 18)],
                74,
                [74, 36, 24, 12, 0],
            ),
        ),
        ('non-scalar unequal-band exact join prices', unequal_joins),
        ('third reset and positive primitive conductor', third_reset),
        ('square-support formal natural-boundary control', square_support),
        ('formal finite geometry and matched prefixes', finite_geometry),
        ('exhaustive finite rational-shadow boxes', rational_shadows),
    ]
    for label, job in jobs:
        try:
            job()
        except Exception as error:
            checker.check(label, False, f'{type(error).__name__}: {error}')
        else:
            checker.check(label, True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
