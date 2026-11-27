"""Exact evidence for all-cut filters, paired edits and joint source projection.

Run from the repository root with uv run --no-sync python <this path>.
The default checks all compact witnesses, full native control cells, all
nonwrapping one/two-block edits of lengths at most six on three sources,
four exact rounding rays, finite-lap repairs, window algebra, source-first
coefficient boxes, bounded-carry control cells, nearest-CRT seed orbits,
complete bounded literal hulls, and simultaneous cubic corrections.
Integers, Fraction and SymPy QQ are used;
there is no floating search or dependence on saved success output.
--quick omits the complete block searches, four rounding rays, coefficient
boxes, all but one target rooting, and the new full word/carry cells.
No test proves a uniform ordinary-source selector. Runtime is a few minutes.
"""

from __future__ import annotations

import json
from collections import defaultdict
from fractions import Fraction as Q
from math import gcd
from pathlib import Path

from sympy import QQ, Poly, invert, symbols
from util import blocks, common as C, convolution as V, seed_checks, window_checks

from tools import evidence_parser

ASSETS = Path(__file__).parent / 'assets'
CONTROLS = (
    ((1, 2), 3, -1),
    ((1, 1, 1, 2, 1, 1, 4), 3, -1),
    ((1,), 3, 1),
    ((1, 2), 3, 1),
    ((1, 1, 1, 2, 1, 1, 4), 3, 1),
    ((1, 1, 5), 5, 1),
    ((1, 3, 3), 5, 1),
    ((1, 4), 5, 1),
    ((1, 2, 1, 2, 1, 3), 3, 59),
)


def data(name):
    return json.loads((ASSETS / name).read_text())


def filters():
    successes = []
    for row in data('divisor_returns.json'):
        w = tuple(row['source'])
        K, A = len(w), sum(w)
        X = C.cycle(w)
        expected = {(r['n'], r['cut']): r for r in row['returns']}
        count = 0
        for n in range(2, gcd(K, A) + 1):
            if K % n or A % n:
                continue
            k, a = K // n, A // n
            sums, masses = [], []
            for cut in range(K):
                e, exponents, constants = 0, [], []
                for t in range(n):
                    exponents.append(e - t * a)
                    block = tuple(w[(cut + t * k + j) % K] for j in range(k))
                    constants.append(C.carry(block))
                    e += sum(block)
                weights = [Q(2) ** e for e in exponents]
                total = sum(u * X[(cut + t * k) % K] for t, u in enumerate(weights))
                C.need(
                    (2**a - 3**k) * total
                    == sum(u * c for u, c in zip(weights, constants)),
                    'every cut satisfies the telescoping filter identity',
                )
                sums.append(total)
                masses.append(sum(weights))
                scale = 2 ** (-min(exponents))
                S = total * scale
                C.need((2**a - 3**k) % S.denominator == 0, 'integer filter denominator')
                if (n, cut) in expected:
                    rec = expected[n, cut]
                    y = (S - rec['correction']) / 2 ** rec['shift']
                    target = tuple(rec['target'])
                    Y = C.cycle(target)
                    C.need(
                        len(target) == k and sum(target) == a,
                        'proper divisor target counts',
                    )
                    C.need(
                        y == Y[0] == Q(rec['root']),
                        'actual filter selects the literal root',
                    )
                    C.need(
                        C.period(target) > 1
                        and (C.period(target), max(Y)) < (C.period(w), max(X)),
                        'nontrivial original-rank divisor return',
                    )
                    C.need(
                        max(Y) < max(X),
                        'retained filter returns also lower the maximum',
                    )
                    count += 1
            for cut in range(K):
                C.need(
                    2 ** w[cut] * sums[(cut + 1) % K] == 3 * sums[cut] + masses[cut],
                    'moving-cut incident row',
                )
                C.need(
                    sums[cut] / masses[cut]
                    == sums[(cut + k) % K] / masses[(cut + k) % K],
                    'normalized filter has divisor period',
                )
        successes.append(count)
    C.need(successes == [15, 12, 12, 4, 0], 'all retained successful cuts')
    X = C.cycle((1, 2, 1, 2, 1, 3))
    C.need(
        tuple(Q(z, 59) for z in (217, 355, 281, 451, 353, 559)) == X,
        'closure guard source',
    )
    C.need(2 * X[0] + X[3] == 15, 'complete conductor cancellation in guard')
    roots = [C.cycle(w)[0] for w in C.compositions(3, 5)]
    C.need(
        len(roots) == 6
        and {z.numerator for z in roots} == {19, 23, 29, 31, 37, 49}
        and all(z.denominator == 5 for z in roots),
        'complete divisor cell excludes all dyadic seeds',
    )
    C.need(
        all(C.cycle(w, 3, 59)[0].denominator == 5 for w in C.compositions(3, 5)),
        'native offset-59 divisor obstruction',
    )


def scope_and_blocks(full):
    word17 = (1, 1, 1, 1, 1, 2, 1, 1, 2, 1, 2, 3, 2, 1, 1, 1, 5)
    X = C.cycle(word17)
    C.need(
        abs(X[1] - X[13]) / 16 == C.cycle((1, 1, 3))[0] == Q(19, 5),
        'coprime cross-cell closed source relation',
    )
    w = (4, 1, 1, 1)
    S = V.prefixes(w)
    C.need(
        [7 * (3 - j) + 4 * S(j) for j in range(4)] == [21, 30, 27, 24],
        'unbalanced prefix exponents exceed AK',
    )
    total = 0
    for h in range(1, 7):
        for B in range(h, 13):
            values = [C.carry(w) for w in C.compositions(h, B)]
            low = 3**h - 2**h
            high = 3 ** (h - 1) + 2 ** (B - h + 1) * (3 ** (h - 1) - 2 ** (h - 1))
            C.need(
                min(values) == low
                and max(values) == high
                and len(set(values)) == len(values),
                'complete small-block range and injectivity',
            )
            total += len(values)
    C.need(total == 2509, 'declared block range coverage')
    gcds = []
    for rec in data('paired_edits.json'):
        w = tuple(rec['source'])
        target = list(w)
        deltas = []
        for key in ('first', 'second'):
            i, j, replacement = rec[key]
            replacement = tuple(replacement)
            C.need(
                len(replacement) == j - i and sum(replacement) == sum(w[i:j]),
                'same-total block replacement',
            )
            deltas.append(
                2 ** sum(w[:i])
                * 3 ** (len(w) - j)
                * (C.carry(replacement) - C.carry(w[i:j]))
            )
            target[i:j] = replacement
        target = tuple(target)
        X, Y = C.cycle(w), C.cycle(target)
        delta = C.carry(target) - C.carry(w)
        C.need(
            list(target) == rec['target'] and delta == sum(deltas) == rec['delta_N'],
            'paired actual edit reconstruction',
        )
        C.need(
            gcd(C.det(w), C.carry(w)) == rec['G'] and delta % rec['G'] == 0,
            'joint whole-G congruence',
        )
        C.need(
            X[0].denominator == Y[0].denominator
            and C.period(w) == C.period(target) == len(w)
            and max(Y) < max(X),
            'same-period full-conductor height descent',
        )
        C.need(
            str(max(X)) == rec['source_max'] and str(max(Y)) == rec['target_max'],
            'exact original maxima',
        )
        gcds.append(gcd(delta, C.det(w)))
        if full:
            result = blocks.search(w, C.det(w))
            C.need(
                result['joint_pairs_tested'] == 0 and result['witness'] is None,
                'complete cap-six nonwrapping one/two-block full-D search',
            )
    C.need(gcds == [91, 2485, 2**46 + 3**29], 'proper rational congruence moduli')


def controls():
    for w, m, b in CONTROLS:
        X = C.cycle(w, m, b)
        if min(X) <= 0:
            C.need(b == 1 and m == 3, 'negative controls fail positivity')
            continue
        C.need(all(x.denominator == 1 for x in X), 'native ordinary control source')
        lower = set()
        for target in C.compositions(len(w), sum(w)):
            Y = C.cycle(target, m, b)
            if (
                min(Y) <= 0
                or C.period(target) == 1
                or any(y.denominator != 1 for y in Y)
            ):
                continue
            if (C.period(target), max(Y)) < (C.period(w), max(X)):
                lower.add(min(target[i:] + target[:i] for i in range(len(target))))
        expected = {(1, 3, 3)} if (w, m, b) == ((1, 1, 5), 5, 1) else set()
        C.need(lower == expected, 'complete native control cell with original rank')


def convolutions():
    rows = data('convolutions.json')
    for row in rows:
        result = V.replay(row)
        print(result, flush=True)
    bad, repaired = rows[4], rows[1]
    w, target = tuple(bad['source']), tuple(bad['target'])
    K, A, p = len(w), sum(w), 79
    S, H = V.prefixes(w), V.prefixes(target)

    def evaluate(carries, root):
        return (
            sum(
                pow(3, c, p) * pow(2, H(j - c), p) * pow(root, j, p)
                for j, c in enumerate(carries)
            )
            % p
        )

    for root in (8, 26):
        C.need(
            pow(root, K, p) == pow(2, -A, p),
            'extra modular root of convolution quotient',
        )
        C.need(
            sum(pow(2, S(j), p) * pow(root, j, p) for j in range(K)) % p == 0,
            'source vanishes at the extra modular root',
        )
    C.need(
        [evaluate(bad['carries'], z) for z in (8, 26)] == [1, 0],
        'fixed-permutation obstruction',
    )
    C.need(
        [evaluate(repaired['carries'], z) for z in (8, 26)] == [0, 0],
        'label swap removes both modal obstructions',
    )
    C.need(
        (pow(3, K, p) * pow(2, -A, p)) % p == 1,
        'whole laps cannot change the modular defect',
    )
    old = [(j - c) % K for j, c in enumerate(bad['carries'])]
    new = [(j - c) % K for j, c in enumerate(repaired['carries'])]
    old[11], old[13] = old[13], old[11]
    C.need(old == new, 'retained permutation repair swaps exactly rows 11 and 13')


def rounding():
    sweep_counts = []
    for rec in data('rounding_rays.json'):
        w, v = tuple(rec['source']), tuple(rec['target'])
        K, A, m, b = len(w), sum(w), rec['m'], rec['offset']
        S, H = V.prefixes(w), V.prefixes(v)
        X, Y = C.cycle(w, m, b), C.cycle(v, m, b)
        ranks = {x: i for i, x in enumerate(sorted(X, reverse=True))}
        d = [j * A // K for j in range(K)]
        theta = list(map(Q, rec['theta']))
        M = [[Q(2) ** (S(j - t) + d[t] - d[j]) for t in range(K)] for j in range(K)]
        L = [
            [
                M[j][t]
                * (
                    X[(j - t) % K]
                    + 2 * ranks[X[(j - t) % K]]
                    - Y[rec['permutation'][j]]
                    + 2
                )
                for t in range(K)
            ]
            for j in range(K)
        ]

        def dot(row, vec):
            return sum(a * z for a, z in zip(row, vec))

        ray = [dot(row, theta) for row in M]
        margins = [dot(row, theta) for row in L]
        C.need(
            min(theta) > 0 and min(margins) > 0, 'exact positive continuous height ray'
        )
        t = symbols('t')
        f = Poly.from_list([2 ** S(j) for j in reversed(range(K))], t, domain=QQ)
        modulus = Poly(t**K - Q(1, 2**A), t, domain=QQ)
        g = invert(f, modulus)
        C.need(
            (f * g).rem(modulus) == Poly(1, t, domain=QQ), 'rounding inverse polynomial'
        )
        inv = [
            [
                Q(g.nth((j - i) % K)) * Q(2) ** (d[i] - d[j] - (A if j < i else 0))
                for i in range(K)
            ]
            for j in range(K)
        ]
        C.need(
            [dot(row, ray) for row in inv] == theta,
            'exact inverse acts on retained ray',
        )
        errors = [dot([abs(a) for a in row], ray) for row in inv]
        guard_errors = [dot([abs(a) for a in row], errors) for row in L]
        threshold = min(
            [a / e for a, e in zip(theta, errors) if e]
            + [a / e for a, e in zip(margins, guard_errors) if e]
        )
        C.need(threshold == Q(rec['threshold']), 'exact robust rounding threshold')
        z = [
            Q(m) ** c * Q(2) ** (H(j - c) - d[j])
            for j, c in enumerate(rec['raw_carries'])
        ]
        rho = Q(2**A, m**K)
        kappa = max(rho, 1 / rho)
        C.need(
            all(a <= z0 < kappa * a for a, z0 in zip(ray, z)),
            'exact literal one-lap rounding interval',
        )
        rounded = [dot(row, z) for row in inv]
        rounded_guards = [dot(row, rounded) for row in L]
        C.need(
            sum(a < 0 for a in rounded) == rec['rounded_negative_coefficients']
            and sum(a <= 0 for a in rounded_guards)
            == rec['rounded_nonpositive_guards'],
            'literal rounding failure or native success at its exact scope',
        )
        C.need(
            kappa - 1 > threshold, 'one-lap width exceeds the sufficient robust bound'
        )
        groups = defaultdict(list)
        for j, (a, z0) in enumerate(zip(ray, z)):
            groups[z0 / a].append(j)
        carries = list(rec['raw_carries'])
        seen = set()
        counts = [0, 0, 0, 0]
        for _, indices in [(Q(1), ())] + sorted(groups.items()):
            for j in indices:
                carries[j] += -K if rho > 1 else K
                delta = z[j] * (kappa - 1)
                z[j] += delta
                rounded = [a + inv[i][j] * delta for i, a in enumerate(rounded)]
            shift = -(min(carries) // K) * K
            key = tuple(c + shift for c in carries)
            if key in seen:
                continue
            seen.add(key)
            counts[0] += 1
            if min(rounded) < 0:
                continue
            counts[1] += 1
            if any(
                gcd((a * Q(2) ** dd).denominator, abs(C.det(w, m))) != 1
                for a, dd in zip(rounded, d)
            ):
                continue
            counts[2] += 1
            if min(dot(row, rounded) for row in L) > 0:
                counts[3] += 1
        sweep_counts.append(counts)
        print(
            'rounding ray',
            K,
            'negative coefficients',
            sum(a < 0 for a in rounded),
            flush=True,
        )
    C.need(
        sweep_counts == [[154, 0, 0, 0], [86, 0, 0, 0], [58, 0, 0, 0], [3, 3, 3, 2]],
        'complete common-scale rounding families of the four retained rays',
    )


def main():
    parser = evidence_parser(__doc__)
    parser.add_argument(
        '--only',
        choices=(
            'filters',
            'blocks',
            'controls',
            'convolutions',
            'rounding',
            'lap-repair',
            'window-algebra',
            'window-search',
            'decoder',
            'carry-height',
            'source-algebra',
            'source-windows',
            'arithmetic-seeds',
            'seed-orbits',
            'cubic-seeds',
        ),
    )
    args = parser.parse_args()
    groups = {
        'filters': filters,
        'blocks': lambda: scope_and_blocks(not args.quick),
        'controls': controls,
        'convolutions': convolutions,
        'rounding': rounding,
        'lap-repair': window_checks.laps,
        'window-algebra': window_checks.algebra,
        'window-search': window_checks.search,
        'decoder': lambda: window_checks.decoder(not args.quick),
        'carry-height': lambda: window_checks.height(not args.quick),
        'source-algebra': seed_checks.algebra,
        'source-windows': seed_checks.windows,
        'arithmetic-seeds': seed_checks.seeds,
        'seed-orbits': seed_checks.orbits,
        'cubic-seeds': seed_checks.cubics,
    }
    selected = (
        [args.only]
        if args.only
        else [k for k in groups if not (args.quick and k == 'rounding')]
    )
    for name in selected:
        print('checking', name, flush=True)
        groups[name]()
    return C.CHECK.finish()


if __name__ == '__main__':
    raise SystemExit(main())
