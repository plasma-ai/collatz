"""Rebuild the finite evidence for moving-height blocks using exact integers.

From the repository root:
uv run --no-sync python wiki/theory/models_computation/moving_height_blocks/evidence/main.py

The full run checks native carry guards below 2^16, all retained descent and
jump witnesses, 1628 valuation-insertion cases, the synthetic prefix play,
native endpoint families, complete finite inverse fibres, minimum-source
Bellman profiles and forty large fixed-endpoint source-window queries.
It also checks L9749-L9756: internal-floor windows, exact logarithm
separation, synthetic and native support families, and twelve floor-restricted
head queries. --construction-only runs only these added obligations.
L9757-L9762 add complete inverse envelopes, native first-run source folds,
an exact paired-word counterexample, modular expander lemmas, the
twenty-one-block crossing guard and complete binomial merger panels.
--envelopes-only runs those obligations using Python integers/Fractions.
L9763-L9768 add native unit-fold families, a full inverse-minimality guard,
fixed-reserve families, complete early-endpoint exclusions, integer remainder
interfaces and exact relative-carry reconstruction. --native-selection-only
runs these obligations with Python integers/Fractions in under a minute.
L9770 adds source-dependent carry lifts and an all-depth closed-set exclusion.
--adaptive-reserve-only runs these obligations with exact integers in seconds.
--exact-inverse-only checks integer pruning against native counterexamples
and 500 deterministic comparisons with the independent all-one bound.
--credit-only checks L9771-L9776: the proper ternary-credit transfer,
residue cover, symbolic-family instances, all-depth closed-set exclusions,
later guarded payments, native controls and the independent-graft constants.
--language-tests-only rebuilds the specified 9/8 and 2187/2048 finite
language tests. Its capped cases are explicitly undecided, not exclusions.
--weighted-only checks L9777-L9781: first-block populations, exact drift
counterexamples, carry constants, native tail strips and periodic credit.
--weighted-sample-only reproduces a finite importance diagnostic. It gives
no confidence or unseen-tail bound and proves no native continuation.
It uses the repository Checker, Python integers/Fractions and compiled C11
replay with checked 128-bit arithmetic and GMP fallback. A compatible C
compiler, GMP and pkg-config are required. Assets are read relative to this
file; generated products stay in ignored output/ subdirectories.
--quick reduces small domains, uses cutoff 2^40-1 instead of 2^44-1 for the
older inverse fibres, and omits the forty large queries. It does not prove
the full finite exclusions or common-head certificate. No mode proves D16
or a uniform native-word exit. Expected full runtime: tens of minutes.
"""

import json
from fractions import Fraction
from pathlib import Path

from tools import Checker, evidence_parser
from util.windows_checks import checks as source_window_checks
from util.construction_checks import phases as construction_phases
from util.envelope_checks import phases as envelope_phases
from util.native_selection import phases as native_selection_phases
from util.adaptive_reserve import phases as adaptive_reserve_phases
from util.exact_inverse_checks import checks as exact_inverse_checks
from util.credit_checks import phases as credit_phases
from util.language_checks import checks as language_checks
from util.weighted_checks import phases as weighted_phases, importance_diagnostic
from util.blocks import (
    B, block, boundaries, carry_cap, compatible, decode, image_family,
    inserted_source, inverse_fibre, prefix_data, require, reserve,
    synthetic_prefix_step, v2,
)

HERE = Path(__file__).resolve().parent
ORIGINALS = [1723519, 1224961663, 2081751768559, 6852539645233079741799,
             7219136416377236271195, 2**3000 - 1, 4934522710657]
FIRST = [7, 8, 12, 3, 3, 4, 14]
CONTROLS = [(3, -1, 5), (3, -1, 17), (5, 1, 13), (5, 1, 17), (5, 1, 27)]
GLIDES = [1008932249296231, 180352746940718527,
          1236472189813512351, 2602714556700227743]


def read_witnesses():
    return json.loads((HERE / 'assets' / 'witnesses.json').read_text())


def check_chain(x, expected, d=3, c=1):
    n, T, A, C = x, 0, 0, 0
    P, Q, upper = Fraction(1), Fraction(0), Fraction(1)
    L, beta = reserve(x, d, c)
    first = certificate = None
    for j in range(1, 17):
        w = block(n, d, c)
        lam = Fraction(d**w.t, 1 << w.A)
        P, Q = lam * P, lam * Q + Fraction(w.C, (1 << w.A) * x)
        C = d**w.t * C + (1 << A) * w.C
        T, A, n = T + w.t, A + w.A, w.end
        require((1 << A) * n == d**T * x + C, 'cumulative carry')
        require(P + Q == Fraction(n, x), 'joint source/carry transfer')
        require(n <= d**w.t - 2, 'integer endpoint cap')
        if d == 3 and c == 1:
            upper = lam * upper + Fraction(carry_cap(w.h, w.t), (1 << w.A) * x)
            require(upper >= Fraction(n, x), 'rational envelope')
        if first is None:
            if w.t >= L:
                require(Fraction(w.C, d**w.t * w.source) <= beta - 1, 'source carry reserve')
                require(Fraction(n, x) <= beta**j * P, 'cumulative source reserve')
            if w.t < L or beta**j * P < 1:
                require(n < x, 'certificate soundness')
                certificate = j
            if n < x:
                first = j
        if n == 1:
            break
    require(first == expected, 'first boundary descent')
    if (d, c) == (3, 1) and x in ORIGINALS:
        require(certificate == expected, 'retained original certified at first descent')
    if expected is None:
        require(certificate is None, 'native cycle is not falsely certified')
    if x == 2081751768559 and (d, c) == (3, 1):
        require(A == 788, 'actual sixteen-block valuation budget')


def trajectories(data):
    for x, first in zip(ORIGINALS, FIRST, strict=True):
        check_chain(x, first)
    for d, c, x in CONTROLS:
        check_chain(x, None, d, c)
    for x in map(int, data['D15_refuted_first_descent_16']):
        check_chain(x, 16)
    require(boundaries(493122600554790303)[16] == 21139580240621, 'D15 terminal witness')
    require(B(137) == 395 and 256 - 137 == 119 and 512 - 395 == 117, 'complement obstruction')
    x = 4934522710657
    require((3 * x + 1) >> v2(3 * x + 1) < x, '14-boundary source has internal descent')


def carry_checks(limit):
    for x in range(3, limit, 2):
        w = block(x)
        require(3**w.t - 2**w.t <= w.C <= carry_cap(w.h, w.t), 'carry extrema')
        require(Fraction(w.C, 3**w.t * x) <= Fraction(5, 27), 'sharp carry allowance')
        require(decode(w.t, w.C) == (w.vals[:-1], 1), 'full carry parser')
        if w.end > 1:
            require(compatible(x, w.t, w.A, w.C), 'full native guard')
        if x < 2**14:
            for k in range(w.t):
                s, D = prefix_data(w.vals, k)
                r = w.t - k
                tail = (w.C - 3**r * D) >> s
                require(w.C == 3**r * D + (1 << s) * tail, 'prefix carry identity')
                require(3**r - 2**r <= tail <= carry_cap(w.h - s, r), 'prefix envelope')
                require(decode(w.t, w.C, k) == (w.vals[:k], tail), 'partial decoder')
    w = block(3)
    require(Fraction(w.C, 3**w.t * 3) == Fraction(5, 27), 'sharpness at 3')
    for h in range(1, 513):
        w = block(2 ** (h + 1) - 1)
        require(w.vals == (1,) * h + (1 + v2(3 ** (h + 1) - 1),), 'correct all-ones terminal valuation')
    require(not compatible(16385, 10, 15, 88407), 'interval witness rejected')
    require(B(16385) == 547, 'interval source native comparison')


def lift_checks(data):
    count = 0

    def check(x, i, m=1, d=3, c=1):
        w = block(x, d, c)
        v, Q = inserted_source(x, i, m, d, c)
        wv = block(v, d, c)
        vals = list(w.vals)
        vals[i - 1] += Q
        require(v > x and v % 2 == 1, 'larger positive odd lift')
        require(wv.end == w.end and wv.vals == tuple(vals), 'full native insertion')
        require(wv.A == w.A + Q, 'inserted valuation sum')
        require(abs(wv.h - w.h - Q) <= 1, 'inserted height')
        if i < w.t:
            require(wv.h == w.h + Q, 'preterminal exact height')

    for d, c in [(3, 1), (3, -1), (5, 1)]:
        for x in range(3, 256, 2):
            w = block(x, d, c)
            for i in range(1, w.t + 1):
                if (d - 1) * d ** (i - 1) > 20000:
                    break
                check(x, i, d=d, c=c)
                count += 1
    sources = ORIGINALS + list(map(int, data['D15_refuted_first_descent_16']))
    for x in sources:
        for i in range(1, min(4, block(x).t) + 1):
            for m in (1, 2):
                check(x, i, m)
                count += 1
    require(count == 1628, 'exact insertion coverage')
    for d, c, x in [(3, 1, n) for n in sources] + CONTROLS:
        for m in (1, 2, 10, 100):
            v, Q = inserted_source(x, 1, m, d, c)
            require(boundaries(v, 16, d, c)[1:] == boundaries(x, 16, d, c)[1:], 'whole boundary coalescence')
            w, wv = block(x, d, c), block(v, d, c)
            require(wv.C == (1 << Q) * w.C - c * ((1 << Q) - 1) * d ** (w.t - 1), 'lifted full carry')


def synthetic_checks():
    x = 2**720 + 2**145 - 1
    n, T, A, C = x, 0, 0, 0
    L, beta = reserve(x)
    upper = Fraction(1)
    heights = [720]
    for j in range(1, 17):
        w, t, M = synthetic_prefix_step(n)
        C = 3**t * C + (1 << A) * w.C
        T, A, n = T + t, A + w.A, w.end
        require((1 << A) * n == 3**T * x + C, 'synthetic full affine identity')
        require(t >= L and Fraction(n, x) <= beta**j * Fraction(3**T, 1 << A), 'synthetic source reserve')
        upper = min(Fraction(3**t, 1 << w.A) * upper + Fraction(M, (1 << w.A) * x), Fraction(3**t - 2, x))
        require(upper >= Fraction(n, x) > 1, 'synthetic rational envelope stays unpaid')
        heights.append(n.bit_length() - 1)
    require(heights == [720, 761, 804, 850, 899, 950, 1004, 1061, 1121, 1185, 1253, 1324, 1400, 1479, 1563, 1653, 1747], 'synthetic height sequence')
    w = block(x)
    require(w.t == 442 and w.A == 723 and w.end.bit_length() - 1 == 697, 'actual source already descends')


def image_checks():
    count = 0
    for d, c in [(3, 1), (3, -1), (5, 1)]:
        for z in range(3, 128, 2):
            if z % d == 0:
                continue
            t, C, A, period = image_family(z, d, c)
            for k in range(3):
                a = A + k * period
                x = ((1 << a) * z - C) // d**t
                w = block(x, d, c)
                require(x > z and w.end == z and w.vals == (1,) * (t - 1) + (a - t + 1,), 'native image family')
                require(t - 1 <= w.h < a, 'image family clock')
                count += 1
    require(count == 402, 'exact image family coverage')
    for x in ORIGINALS:
        z = B(x)
        t, C, A, _ = image_family(z)
        require(pow(2, A, 3**t) * z % (3**t) == C % (3**t), 'large symbolic endpoint family')


def jump(n):
    for _ in range(n.bit_length()):
        n = (3 * n + 1) // 2 if n % 2 else n // 2
    return n


def syr_jump(n):
    for _ in range(n.bit_length()):
        m = 3 * n + 1
        n = m >> v2(m)
    return n


def first_descent(x, f, bound):
    n = x
    for j in range(1, bound + 1):
        n = f(n)
        if n < x:
            return j
    return None


def jump_checks(data):
    for s in data['EFS_5_1_ft_5']:
        x = int(s)
        require(x >= 2**500 and first_descent(x, jump, 5) == 5, 'four-jump counterexample')
    for s in data['EFS_5_2_sft_3']:
        terms = s.split('-')
        require(all(t == '1' or t.startswith('2^') for t in terms), 'power-expression input')
        numbers = [1 if t == '1' else 1 << int(t[2:]) for t in terms]
        x = numbers[0] - sum(numbers[1:])
        require(x >= 2**5000 and x % 2 and first_descent(x, syr_jump, 3) == 3, 'two-Syracuse-jump counterexample')
    for s in data['blocks_ge2^500_first_descent_5']:
        x = int(s)
        require(x >= 2**500 and first_descent(x, B, 5) == 5, 'large five-block witness')
    for x in range(3, 1024, 2):
        n, b = x, x
        for _ in range(8):
            n, b = jump(n), B(b)
            require(n >> v2(n) == b, 'jump/block relation')


def inverse_checks(data, quick):
    for d, c in [(3, 1), (3, -1), (5, 1)]:
        native = {}
        for x in range(3, 256, 2):
            z = B(x, d, c)
            if z > 1:
                native.setdefault(z, []).append(x)
        for z, expected in native.items():
            found, _ = inverse_fibre(z, 255, d, c)
            require([x for x, _ in found] == expected, 'forward/inverse exhaustive comparison')
    sources = list(map(int, data['D15_refuted_first_descent_16']))
    for z in sources:
        found, _ = inverse_fibre(z, z)
        require(not found, 'no one-block prepend')
    states = set()
    for x in GLIDES + sources:
        while x != 1:
            states.add(x)
            m = 3 * x + 1
            x = m >> v2(m)
    require(len(states) == 2902, 'finite nonabsorbing orbit union size')
    count = 0
    for z in sorted(states):
        U = min(boundaries(z, 15))
        if U <= 1 or 3 ** U.bit_length() < z + 2:
            continue
        found, _ = inverse_fibre(z, U)
        require(not found, 'orbit-union first-boundary exclusion')
        count += 1
    require(count == 73, 'nontrivial orbit-union fibre coverage')
    U = (1 << (40 if quick else 44)) - 1
    for z, expected, base_count in zip(sources[1:], (39, 58, 11, 15), (31, 49, 8, 12), strict=True):
        V = 3 ** U.bit_length() - 2
        outer, nodes = inverse_fibre(z, V)
        require(len(outer) == (0 if quick else expected), 'complete outer fibre size')
        for v, _ in outer:
            inner, _ = inverse_fibre(v, min(U, v))
            require(not inner, 'two-block exclusion')
        if not quick:
            groups = {}
            for v, vals in outer:
                residues, coords = [], []
                for i, a in enumerate(vals):
                    k, r = divmod(a - 1, 2 * 3**i)
                    residues.append(r + 1)
                    coords.append(k)
                groups.setdefault(tuple(residues), []).append((tuple(coords), v))
            total_minimal = 0
            for rows in groups.values():
                def below(p, q):
                    return all(a <= b for a, b in zip(p, q, strict=True))
                minimal = [(p, v) for p, v in rows if not any(q != p and below(q, p) for q, _ in rows)]
                total_minimal += len(minimal)
                for q, v in rows:
                    p, w = next((p, w) for p, w in minimal if below(p, q))
                    for i, (a, b) in enumerate(zip(p, q, strict=True), 1):
                        if a < b:
                            w, _ = inserted_source(w, i, b - a)
                    require(w == v, 'finite native-word basis regeneration')
            require(total_minimal == base_count, 'minimal native-word count')
        print(f'  two-block endpoint {z}: {nodes} nodes, {len(outer)} intermediates', flush=True)


def main():
    parser = evidence_parser(__doc__)
    selection = parser.add_mutually_exclusive_group()
    selection.add_argument('--construction-only',action='store_true',
                        help='Run L9749-L9756 evidence only; omits earlier finite claims.')
    selection.add_argument('--envelopes-only', action='store_true',
                          help='Run L9757-L9762 exact inverse-envelope obligations only.')
    selection.add_argument('--native-selection-only', action='store_true',
                          help='Run L9763-L9768 native selection obligations only.')
    selection.add_argument('--adaptive-reserve-only', action='store_true',
                          help='Run L9770 carry lifts and the closed-set exclusion only.')
    selection.add_argument('--exact-inverse-only', action='store_true',
                          help='Check the exact integer inverse-query implementation.')
    selection.add_argument('--credit-only', action='store_true',
                          help='Run L9771-L9776 exact credit and model obligations only.')
    selection.add_argument('--language-tests-only', action='store_true',
                          help='Rebuild the finite extra-language first tests; not an escape proof.')
    selection.add_argument('--weighted-only', action='store_true',
                          help='Run L9777-L9781 native weighted-block obligations only.')
    selection.add_argument('--weighted-sample-only', action='store_true',
                          help='Reproduce finite importance estimates; no unseen-tail bound.')
    args = parser.parse_args()
    checker = Checker()
    data = read_witnesses()
    phases = [
        ('original thresholds, witnesses, and controls', lambda: trajectories(data)),
        ('exact carry guards and integer cap', lambda: carry_checks(2**10 if args.quick else 2**16)),
        ('native valuation-insertion families', lambda: lift_checks(data)),
        ('prefix relaxation counterplay', synthetic_checks),
        ('native endpoint-image families', image_checks),
        ('jump witnesses and convention bridge', lambda: jump_checks(data)),
        ('complete inverse fibres', lambda: inverse_checks(data, args.quick)),
        ('source windows and native minimum-source cells', lambda: source_window_checks(args.quick)),
    ]
    if args.weighted_sample_only:
        phases = [('finite native importance diagnostic', importance_diagnostic)]
    elif args.weighted_only:
        phases = weighted_phases(args.quick)
    elif args.language_tests_only:
        phases = [('finite expanding-language queries with explicit caps', language_checks)]
    elif args.credit_only:
        phases = credit_phases()
    elif args.exact_inverse_only:
        phases = [('exact integer inverse-query regressions', exact_inverse_checks)]
    elif args.adaptive_reserve_only:
        phases = adaptive_reserve_phases()
    elif args.native_selection_only:
        phases = native_selection_phases(args.quick)
    elif args.envelopes_only:
        phases = envelope_phases(args.quick)
    else:
        phases = ([] if args.construction_only else phases) + construction_phases(args.quick)
        if not args.construction_only:
            phases += envelope_phases(args.quick)
            phases += native_selection_phases(args.quick)
            phases += adaptive_reserve_phases()
            phases += [('exact integer inverse-query regressions', exact_inverse_checks)]
            phases += credit_phases()
            phases += [('finite expanding-language queries with explicit caps', language_checks)]
            phases += weighted_phases(args.quick)
    scope = ('Finite importance diagnostic; no population bound' if args.weighted_sample_only
             else 'Reduced coverage' if args.quick else 'Full finite coverage')
    print(scope, flush=True)
    for name, run in phases:
        try:
            run()
        except Exception as exc:
            checker.check(name, False, str(exc))
        else:
            checker.check(name, True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
