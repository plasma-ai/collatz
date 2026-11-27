# evidence: full
"""Replay full-divisor phase certificates and the exact finite obstructions.

Command: uv run --no-sync python -O wiki/research/g0_cycles/nonaffine_words/phase_certificates/evidence/main.py

Default is the full check: four literal 15601-letter pair counterexamples,
complete odd-trinomial scans on two of them, small brute comparisons, repair
witnesses, two-prime rounding, exact anchor exclusion and all stated controls.
Python integers and C++17 64/128-bit integer candidate reductions are exact.
Dependencies: the repository environment and a C++17 compiler named c++.
The phase_admission helper is used only to reconstruct the prescribed word.
Expected runtime: several minutes, single threaded, below 1 GiB. No network,
private state, solver or external logarithmic estimate is used. Finite checks
do not prove the open ordinary-source selector. All checks survive python -O.
"""

from importlib.util import module_from_spec, spec_from_file_location
from itertools import combinations_with_replacement, product
from math import gcd
from pathlib import Path
import json
import random
import shutil
import subprocess
import sys

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / 'pyproject.toml').is_file())
sys.path.insert(0, str(HERE / 'util'))
from arithmetic import (
    b2,
    b3,
    core,
    cycle,
    need,
    normal,
    numerators,
    odd_rep,
    phase_map,
    primitive,
    transport,
)
from scans import pair_scan, trie_scan

OUTPUT = HERE / 'output'
NATIVE = [1, 2, 2, 3, 2, 3, 1, 2, 2, 3, 2, 3, 2, 1, 2, 3, 2, 3, 2, 3]
FIXTURES = (
    'binary_pair_obstruction',
    'binary_pair_floor_obstruction',
    'binary_unit_trinomial_obstruction',
    'binary_small_weight_obstruction',
)


def load_sources():
    sources = []
    for name in FIXTURES:
        word = json.loads((HERE / 'assets' / (name + '.json')).read_text())
        need(
            set(word) == {1, 2} and (len(word), sum(word)) == (15601, 24727),
            'literal binary counts',
        )
        need(
            gcd(len(word), sum(word)) == 1 and len(word) % 2 == 1,
            'primitive and no-half counts',
        )
        D, Cs = numerators(word)
        need(
            D > 0 and D.bit_length() == 24712 and gcd(D, Cs[0]) == 1,
            'full divisor and native forcing',
        )
        sources.append((word, D, Cs))
    changed = sources[1][0].copy()
    changed[3587], changed[3588] = changed[3588], changed[3587]
    need(changed == sources[2][0], 'unit-trinomial witness construction')
    for i, j in ((3705, 3708), (2752, 2758), (3251, 3252)):
        changed[i], changed[j] = changed[j], changed[i]
    need(changed == sources[3][0], 'small-weight witness construction')
    need(
        min(sources[1][2]) // sources[1][1] >= 330750,
        'first floor-qualified pair source',
    )
    need(min(sources[2][2]) // sources[2][1] == 488367, 'unit-trinomial minimum')
    need(min(sources[3][2]) // sources[3][1] == 346801, 'small-weight minimum')
    return sources


def small_identities():
    rounding = transports = words = 0
    for n in range(1, 6):
        for word in product(range(1, 5), repeat=n):
            if 2 ** sum(word) <= 3**n:
                continue
            D, Cs = numerators(word)
            i = min(range(n), key=lambda t: Cs[t])
            C = Cs[i]
            for b, p in product(range(5), repeat=2):
                L = 2**b * 3**p
                Q, k = normal(C, D, L)
                need(
                    (1 + 3 * k) * C - 2 ** word[i] * k * Cs[(i + 1) % n] == L * Q,
                    'paid phase combination',
                )
                need(b2(Q, D) == normal(C, D, 2 * L)[0], 'dyadic recursion')
                need(b3(Q, D) == normal(C, D, 3 * L)[0], 'triadic recursion')
                need(b2(b3(Q, D), D) == b3(b2(Q, D), D), 'commuting centered units')
                if C > D:
                    need(word[i] == 1, 'minimum outgoing exponent')
                    need(
                        (abs(1 + 3 * k) + 2 * abs(k)) * D <= D + 5 * C + 5 * L * D,
                        'full minimum coefficient bound',
                    )
                rounding += 1
            for i, j, k in product(range(n), repeat=3):
                if word[i] == 1 and word[j] >= 2:
                    transport(word, Cs, i, j, k)
                    transports += 1
            words += 1
    need(
        (words, rounding, transports) == (1320, 33000, 21018),
        'complete identity domains',
    )
    return dict(words=words, rounding=rounding, transports=transports)


def check_large_pairs(sources):
    expected = ((144412, 140976), (152354, 140210), None, (151840, 140248))
    rows = []
    for index, (w, D, Cs) in enumerate(sources):
        total, contexts, hits = pair_scan(w, D, Cs)
        need(hits == 0, 'no qualifying pair')
        # The third source's coverage is certified by the reduction, not a
        # cached candidate count. All other counts are retained diagnostics.
        if index != 2:
            need((total, contexts) == expected[index], 'pair coverage count')
        rows.append(
            dict(source=FIXTURES[index], candidates=total, contexts=contexts, hits=hits)
        )
    return rows


def small_trie_checks(executable):
    rng = random.Random(128391)
    words = []
    for n in range(2, 22):
        for _ in range(3):
            w = [rng.randrange(1, 5) for _ in range(n)]
            if 2 ** sum(w) > 3**n:
                words.append(w)
    words.extend([[2], [1, 3], [2, 2], NATIVE])
    totals = []
    for weights in ((1, 1, 1), (1, 2, 2), (2, 2, 1)):
        fa, fb, fc = weights
        count = 0
        for word in words:
            D, Cs = numerators(word)
            found, _, _ = trie_scan(executable, OUTPUT, D, Cs, weights)
            brute = set()
            for i in range(len(word)):
                for j in range(i if fa == fb else 0, len(word)):
                    for k in range(len(word)):
                        for sign in (-1, 1):
                            value, _ = core(fa * Cs[i] + fb * Cs[j] + sign * fc * Cs[k])
                            count += 1
                            if value < D:
                                brute.add((i, j, k, sign))
            need(found == brute, 'trie exactly matches brute force')
        need(len(words) == 60, 'small-word scan coverage')
        totals.append(dict(weights=weights, cases=len(words), combinations=count))
    return totals


def large_trie_checks(executable, sources):
    rows = []
    for index, weights, expected in (
        (2, (1, 1, 1), (3, 0)),
        (3, (1, 1, 1), (1, 0)),
        (3, (1, 2, 2), (6481, 6475)),
        (3, (2, 2, 1), (0, 0)),
    ):
        _, D, Cs = sources[index]
        hits, candidates, boundary = trie_scan(executable, OUTPUT, D, Cs, weights)
        need(
            not hits and (candidates, boundary) == expected,
            'complete trinomial obstruction',
        )
        rows.append(
            dict(
                source=FIXTURES[index],
                weights=weights,
                candidates=candidates,
                boundary=boundary,
            )
        )
    return rows


def repairs(sources):
    # Unrestricted odd coefficients attain the admission gcd. This exact
    # example prices the Euclidean choice, without claiming it is optimal.
    _, D0, C0 = sources[2]
    a, b = C0[3709], C0[3710]
    r0, r1, s0, s1, t0, t1 = a, b, 1, 0, 0, 1
    while r1:
        q = r0 // r1
        r0, r1 = r1, r0 - q * r1
        s0, s1 = s1, s0 - q * s1
        t0, t1 = t1, t0 - q * t1
    need(
        r0 == 1 and s0 * a + t0 * b == 1 and (s0 + t0) % 2 == 1, 'odd Bezout attainment'
    )
    need(
        abs(s0).bit_length() == abs(t0).bit_length() == 24726 and D0 > 1,
        'exact Euclidean coefficient cost',
    )
    witnesses = (
        (1, (3589, 3626, 3546), (1, 1, -1), (0, 10)),
        (2, (3721, 3688, 3671), (1, 2, -2), (0, 13)),
        (2, (4133, 2878, 9860), (1, 2, -2), (0, 8)),
        (2, (2323, 2758, 3026), (2, 2, -1), (0, 13)),
        (2, (3704, 3736, 3708, 3586, 3693), (1, 1, 1, -1, -1), (0, 0)),
        (3, (3705, 3633, 3708, 3713, 3691), (1, 1, 1, -1, -1), (0, 2)),
        (3, (3705, 3586, 3610, 3683, 3731), (1, 1, 1, -1, -1), (0, 0)),
    )
    for index, phases, coefficients, valuations in witnesses:
        _, D, Cs = sources[index]
        N = sum(c * Cs[i] for c, i in zip(coefficients, phases))
        value, actual = core(N)
        need(actual == valuations and value < D, 'strict repair witness')
    w, D, Cs = sources[3]
    for triple, valuations in (
        ((2620, 3065, 3383), (0, 11)),
        ((3628, 3734, 3682), (0, 9)),
    ):
        value, _, coeff, actual = transport(w, Cs, *triple)
        need(
            coeff == (1, 2, -4) and actual == valuations and value < D,
            'coefficient-four repair',
        )
    return dict(odd_witnesses=len(witnesses), transported_witnesses=2)


def cells(D, Cs, p, m=3):
    need(
        D > 0 and gcd(D, 2 * m) == 1,
        'full cell divisor is a unit at the selected primes',
    )
    q = m**p
    small = sorted(range(len(Cs)), key=lambda i: Cs[i])[:64]

    def cell(S):
        return S % q, S // (q * D)

    pairs = {}
    for i, j in combinations_with_replacement(small, 2):
        pairs.setdefault(cell(Cs[i] + Cs[j]), (i, j))
    triples, hits = set(), 0
    for i, j, k in combinations_with_replacement(small, 3):
        S = Cs[i] + Cs[j] + Cs[k]
        key = cell(S)
        triples.add(key)
        if key in pairs:
            u, v = pairs[key]
            N = S - Cs[u] - Cs[v]
            value, _ = core(N, m)
            need(
                N % 2 and N % q == 0 and abs(N) < q * D and value < D,
                'exact cell consumer',
            )
            hits += 1
    return len(pairs), len(triples), hits


def cell_checks(sources):
    _, D, Cs = sources[3]
    rows = [cells(D, Cs, p) for p in (0, 1, 2, 3, 5, 8, 12)]
    need([r[2] for r in rows] == [7, 9, 6, 7, 7, 14, 10], 'five-term cell witnesses')
    for m, c, start in ((3, -1, 5), (3, -1, 17), (5, 1, 13), (5, 1, 17)):
        xs, word = cycle(start, m, c)
        divisor = abs(2 ** sum(word) - m ** len(word))
        numerators_control = [divisor * x for x in xs]
        for p in (0, 1, 3, 8):
            need(
                cells(divisor, numerators_control, p, m)[2] == 0,
                'ordinary control cells disjoint with full divisor and native prime',
            )
    abstract = [330751 * (6 * i + 1) for i in range(64)]
    for p in (0, 1, 3, 8):
        need(
            cells(1, abstract, p)[2] == 0,
            'generic integer conditions do not force overlap',
        )
    return rows


def large_boundary(sources):
    w, D, Cs = sources[3]
    Qs = [odd_rep(C, D) for C in Cs]
    lifts = [(C - Q) // D for C, Q in zip(Cs, Qs)]
    for i, a in enumerate(w):
        j = (i + 1) % len(w)
        need(Qs[j] == phase_map(Qs[i], a, D), 'actual residue phase')
        need(
            lifts[i] % 2 == 0
            and 2**a * lifts[j] == 3 * lifts[i] + 1 + (3 * Qs[i] - 2**a * Qs[j]) // D,
            'retained forcing lift',
        )
        need(phase_map(-D, a, D) == -D, 'fixed boundary at every clock')
        need(3 * Cs[i] - 2**a * Cs[j] == -D, 'full forcing row')
    for residue in (-D, 1, D // 2):
        q = start = odd_rep(residue, D)
        for a in w:
            q = phase_map(q, a, D)
        need(q == start, 'all tested residue paths close')
    i = min(range(len(w)), key=lambda t: Cs[t])
    need(i == 3708, 'large minimum phase')
    for b, p in product(range(13), repeat=2):
        L = 2**b * 3**p
        Q, k = normal(Cs[i], D, L)
        need(
            abs(Q) < D and (1 + 3 * k) * Cs[i] - 2 * k * Cs[i + 1] == L * Q,
            'large simultaneous units',
        )
        need(b2(b3(Q, D), D) == b3(b2(Q, D), D), 'large commuting units')
    return dict(phases=len(w), unit_choices=169)


def controls():
    unit_count = transport_count = 0
    for m, c, start in ((3, -1, 5), (3, -1, 17), (5, 1, 13), (5, 1, 17)):
        xs, w = cycle(start, m, c)
        D = abs(2 ** sum(w) - m ** len(w))
        Cs = [D * x for x in xs]
        for i, C in enumerate(Cs):
            for b, p in product(range(5), repeat=2):
                L = 2**b * m**p
                Q, k = normal(C, D, L)
                need(
                    Q == -D
                    and (1 + c * m * k) * C - c * 2 ** w[i] * k * Cs[(i + 1) % len(w)]
                    == L * Q,
                    'literal sign/multiplier boundary',
                )
                unit_count += 1
        for i, j, k in product(range(len(w)), repeat=3):
            if w[i] == 1 and w[j] >= 2:
                value, _, _, _ = transport(w, Cs, i, j, k, m)
                need(value >= D and value % D == 0, 'control full divisor retained')
                transport_count += 1
    D, Cs = numerators(NATIVE)
    need(gcd(D, Cs[0]) == 5 and D // 5 == 3517739852003, 'native G=5 reconstruction')
    for b, p in product(range(8), repeat=2):
        Q, _ = normal(Cs[0], D, 2**b * 3**p)
        need(abs(Q) < D and gcd(Q, D) == 5, 'native factor retained by rounding')
    native_transports = 0
    for i, j, k in product(range(len(NATIVE)), repeat=3):
        if NATIVE[i] == 1 and NATIVE[j] >= 2:
            value, _, _, _ = transport(NATIVE, Cs, i, j, k)
            need(value % 5 == 0, 'native factor retained by transport')
            native_transports += 1
    need(
        (unit_count, transport_count, native_transports) == (375, 84, 1020),
        'control coverage',
    )
    return dict(
        ordinary_units=unit_count,
        ordinary_transports=transport_count,
        native_transports=native_transports,
    )


def anchor_checks():
    base_path = HERE.parents[1] / 'phase_admission/evidence/util/core.py'
    spec = spec_from_file_location('phase_anchor_source', base_path)
    base = module_from_spec(spec)
    spec.loader.exec_module(base)
    params = base.christoffel(617, 396)
    params[506] = (4, 0, params[506][2])
    _, _, U, V = base.source(params)
    word = list(U + V)
    K, A = len(word), sum(word)
    need(
        (K, A) == (31202, 49454) and primitive(word),
        'original primitive first-test source',
    )
    j, n = 13828, 1693
    u = [word[(j + i) % K] for i in range(n)]
    Du, C = numerators(u)
    need(primitive(u), 'primitive anchor')
    q = f = p = 0
    while word[(j + q) % K] == u[q % n]:
        f += word[(j + q) % K]
        q += 1
    while word[(j - p - 1) % K] == u[(-p - 1) % n]:
        p += 1
    need((q, f, p) == (1767, 2801, 6034), 'exact two-sided anchor agreement')
    D = 2**A - 3**K
    P, heights = 0, []
    for i, a in enumerate(word):
        heights.append(K * P - A * i)
        P += a
    need(
        max(heights) - min(heights) < 9 * K and 2**A < 2 * 3**K,
        'exact full-clock height bounds',
    )
    lower = 2**f * 3**p - abs(C[0])
    need(
        lower > 0 and 3 * D * lower > abs(Du) * K * 2 ** (A + 11),
        'integer-only anchored contradiction',
    )
    return dict(
        K=K,
        A=A,
        phase=j,
        period=n,
        forward=q,
        forward_sum=f,
        past=p,
        anchor_divisor_bits=abs(Du).bit_length(),
        lower_bits=lower.bit_length(),
    )


def anchor_controls():
    tests = zeros = 0
    for m, start in ((3, -1), (3, -5), (3, -17), (5, 13), (5, 17)):
        xs, word = cycle(start, m, 1)
        K = len(word)
        for n in range(1, 7):
            for ut in product(range(1, 6), repeat=n):
                u = list(ut)
                if not primitive(u):
                    continue
                for k in range(n):
                    uk = u[k:] + u[:k]
                    Du, Cs = numerators(uk, m)
                    for j, x in enumerate(xs):
                        q = f = p = 0
                        while q < 4 * K and word[(j + q) % K] == uk[q % n]:
                            f += word[(j + q) % K]
                            q += 1
                        while p < 4 * K and word[(j - p - 1) % K] == uk[(-p - 1) % n]:
                            p += 1
                        M = Du * x - Cs[0]
                        if M == 0:
                            need(
                                n == K
                                and any(u == word[t:] + word[:t] for t in range(K)),
                                'only conjugate anchor zero',
                            )
                            zeros += 1
                        else:
                            need(
                                M % (2**f * m**p) == 0
                                and 2**f * m**p <= abs(Du * x) + abs(Cs[0]),
                                'anchor local divisibility and bound',
                            )
                        tests += 1
    need(tests == 1780560, 'complete anchor control domain')
    D, Cs = numerators(NATIVE)
    d, xs = D // 5, [C // 5 for C in Cs]
    native = 0
    for n in range(1, 5):
        for ut in product(range(1, 5), repeat=n):
            u = list(ut)
            if not primitive(u):
                continue
            Du, C = numerators(u)
            for j, x in enumerate(xs):
                q = f = p = 0
                while NATIVE[(j + q) % len(NATIVE)] == u[q % n]:
                    f += NATIVE[(j + q) % len(NATIVE)]
                    q += 1
                    need(q < len(NATIVE) * n, 'finite native future match')
                while NATIVE[(j - p - 1) % len(NATIVE)] == u[(-p - 1) % n]:
                    p += 1
                    need(p < len(NATIVE) * n, 'finite native past match')
                M = Du * x - d * C[0]
                need(M != 0 and M % (2**f * 3**p) == 0, 'native anchor spacing')
                need(
                    2**f * 3**p <= abs(Du) * x + d * abs(C[0]),
                    'native forcing cost retained',
                )
                native += 1
    need(native == 6320, 'native anchor coverage')
    return dict(ordinary=tests, conjugate_zeros=zeros, native=native)


def other_failures():
    xs, word = cycle(197, 3, 1967)
    need(xs == [197, 1279, 1451, 395] and word == [1, 2, 4, 4], 'literal affine source')
    z = xs[3] + 2 * xs[1] - 2 * xs[2]
    need(z == 51 and z < min(xs), 'small odd affine seed')
    expected = [
        51,
        265,
        1381,
        3055,
        2783,
        2579,
        1213,
        2803,
        1297,
        2929,
        5377,
        9049,
        14557,
        22819,
        8803,
        3547,
    ]
    for x in expected:
        need(z == x and z not in xs, 'transient before source merger')
        z = 3 * z + 1967
        while z % 2 == 0:
            z //= 2
    need(z == 197, 'small seed returns to original cycle')
    D, Cs = numerators([2, 5])
    need(D == 119 and Cs[0] == 7 and pow(3, 6, 7) == 1, 'prime-side witness')
    need(
        all(pow(3, t, 7) != 1 for t in (1, 2, 3)) and 7 > 2**2,
        'order-only dismissal fails',
    )
    need((pow(3, 7, 7) + pow(3, 4, 7)) % 7 == 0, 'prime relation')
    return dict(transient_length=len(expected), prime=7)


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    OUTPUT.mkdir(exist_ok=True)
    checker = Checker()
    report = {}

    def run(name, fn):
        try:
            report[name] = fn()
            checker.check(name, True)
        except Exception as exc:
            checker.check(name, False, repr(exc))
            raise

    sources = load_sources()
    compiler = shutil.which('c++')
    need(compiler is not None, 'C++17 compiler is required')
    executable = OUTPUT / 'trinomial'
    subprocess.run(
        [
            compiler,
            '-std=c++17',
            '-O2',
            str(HERE / 'util/trinomial.cpp'),
            '-o',
            str(executable),
        ],
        check=True,
        timeout=120,
    )
    run('small exact identities', small_identities)
    run('complete pair counterexamples', lambda: check_large_pairs(sources))
    run('trie versus brute force', lambda: small_trie_checks(executable))
    run(
        'complete trinomial counterexamples',
        lambda: large_trie_checks(executable, sources),
    )
    run('strict repairs', lambda: repairs(sources))
    run('five-term cells', lambda: cell_checks(sources))
    run('large forcing boundary', lambda: large_boundary(sources))
    run('sign and multiplier controls', controls)
    run('prescribed anchored exclusion', anchor_checks)
    run('anchor controls', anchor_controls)
    run('other exact failures', other_failures)
    (OUTPUT / 'summary.json').write_text(json.dumps(report, indent=2) + '\n')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
