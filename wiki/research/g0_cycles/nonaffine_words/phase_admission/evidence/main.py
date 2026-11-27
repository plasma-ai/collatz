"""Replay defect identities, phase quotients and their exact finite limits.

Run from the repository root:
uv run --no-sync python -O wiki/research/g0_cycles/nonaffine_words/phase_admission/evidence/main.py

Default coverage: 729 loop identities, four defect examples, the period-31202
whole-divisor certificate, 36840 quotient cases, 1298 small geometry cases,
complete binomial-bound enumeration on two 15601-letter words, 86103 short
native words, 169 retained native sources, 21 literal short-repeat witnesses,
nearby-lag repairs, sign/multiplier controls and a certified norm comparison.
Integer and rational arithmetic decides every finite certificate; the norm leg
uses 160-bit Arb balls. Dependencies are the repository environment, NumPy and
python-flint. No optimization solver, network, private state or logarithmic
lower-bound theorem is needed. Expected runtime is a few minutes. The infinite
proofs remain written arguments; finite passes do not prove the open selector.
All output is disposable and all checks remain active under python -O.
"""

from itertools import product
from fractions import Fraction
from math import gcd
from pathlib import Path
import json
import sys
import time

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / 'pyproject.toml').is_file())
sys.path.insert(0, str(HERE / 'util'))

import core as c
from norms import norms


def loop_checks():
    count = 0
    for u, v, w in product(range(9), repeat=3):
        k, a = u + v + w + 8, 2 * u + v + w + 17
        carry = c.carry(c.pword(u, v, w)) + 4 * c.carry(c.qword(u, v, w))
        expanded = (
            -5 * 3**k
            + 5 * 2 ** (a - 1)
            + 7 * 2 ** (2 * u + v + 9) * 3 ** (w + 5)
            + 2 ** (2 * u + 5) * 3 ** (v + w + 8)
        )
        c.need(carry == expanded, 'four-monomial carry identity')
        c.need(c.val(carry + 5 * 3**k, 2) == 2 * u + 5, 'endpoint valuation')
        if u or v:
            base = c.carry(c.pword(0, 0, w)) + 4 * c.carry(c.qword(0, 0, w))
            c.need(
                c.val(3 ** (u + v) * base - carry, 2) == (5 if u else 9),
                'defect valuation',
            )
        count += 1
    c.need(count == 729, 'complete loop grid')
    cases = [
        (617, 396, 506, 4, 0, 15085, 15060, 15076),
        (35, 22, 28, 100, 71, 1345, 1322, 1355),
        (35, 22, 28, 1000, 710, 4840, 2835, 3289),
        (35, 22, 28, 10000, 7095, 32960, 12955, 17144),
    ]
    rows = []
    for s, p, pos, u, v, old_bits, new_bits, bound in cases:
        params = c.christoffel(s, p)
        params[pos] = (u, v, params[pos][2])
        r, F, U, V = c.source(params)
        rr, four, UU, VV = c.four_terms(params)
        c.need((U, V, r.D) == (UU, VV, rr.D), 'same literal source')
        expected = c.carry(U[3:] + U[:3]) + 4 * c.carry(V[3:] + V[:3])
        c.need(r.residue(F) == r.residue(four) == expected % r.D, 'full H transfer')
        c.need(
            sum(abs(x) for x in four.values()) <= 18 * len(params) + 14867,
            'coefficient norm including wrapper',
        )
        X = c.theta(s, p)
        old, new = r.cleared(r.diff(F, X)), r.cleared(r.diff(four, X))
        c.need(
            (old['bits'], new['bits'], new['bound_exp']) == (old_bits, new_bits, bound),
            'complete defect sizes',
        )
        c.need(
            new['v2'] == 0 and new['below'] and new['congruence'],
            'odd small full-H integer',
        )
        c.need(abs(new['value']) < 2**bound <= r.D, 'integer size bound')
        if u >= 1000:
            c.need(abs(old['value']) > r.D, 'old representation actually fails')
        if s == 617:
            E = 2**r.A + 3**r.K
            c.need((r.K, r.A) == (15601, 24727), 'literal half counts')
            c.need(c.carry(V) - c.carry(U) == 2 * E, 'full complementary factor')
            c.need(gcd(r.D, c.carry(U) + c.carry(V)) == 1, 'native H obstruction')
            c.need(
                (c.carry(U) + c.carry(V) - 32 * pow(27, -1, r.D) * expected) % r.D == 0,
                'weighted reanchoring',
            )
            whole = c.quotient(U + V, X)
            c.need(
                whole['word_primitive'] and whole['below'],
                'original primitive certificate',
            )
            c.need(
                (whole['bits'], whole['D_bits'], whole['bound_exp'])
                == (39788, 49440, 39793),
                'whole-D integer size',
            )
            c.need(
                (whole['b'], whole['clearing_2'], whole['clearing_m']) == (1, 0, 6109),
                'actual phase quotient units',
            )
            c.need(
                abs(whole['value']) < 2**39793 < 2**49439 <= (2**49454 - 3**31202),
                'whole divisor retained',
            )
            rows.append({'whole': c.summary(whole)})
        rows.append(
            {
                'u': u,
                'v': v,
                't': r.K,
                'R': r.A,
                'old': c.summary(old),
                'four': c.summary(new),
            }
        )
    return {'loop_cases': count, 'defects': rows}


def quotient_checks():
    count = 0
    for m in (3, 5):
        for K in range(2, 6):
            for w in product((1, 2, 3), repeat=K):
                if not c.primitive(w):
                    continue
                data = c.native(w, m)
                A = sum(w)
                for ell in range(1, K):
                    for s in sorted({-2, 0, A // 2, A, A + 2}):
                        for start in sorted({0, 1, K - 1}):
                            row = c.quotient(w, (ell, s), m, start, data)
                            c.need(
                                not row['formal_zero'] and not row['zero'],
                                'primitive nonzero numerator',
                            )
                            count += 1
    c.need(count == 36840, 'complete quotient domain')
    for s in (-3, 3):
        c.need(not c.quotient((1, 3), (0, s))['zero'], 'pure exponent translation')
    c.need(c.quotient((2, 2), (1, 2))['formal_zero'], 'imprimitive exception')
    r, F = c.raw((1, 3))
    N = r.diff(F, (0, 1))
    for (k, a), value in F.items():
        r.add(N, k, a, -value)
    c.need(bool(N) and r.cleared(N)['zero'], 'general Q does not inherit nonvanishing')
    return {'primitive_cases': count, 'imprimitive_zero': True, 'general_Q_zero': True}


def geometry_checks():
    words = translations = contexts = 0
    for K in range(2, 9):
        for w in product((1, 2), repeat=K):
            if not c.primitive(w):
                continue
            D, d, xs = c.native(w)
            for i in range(K):
                for j in range(i):
                    c.phase_context(w, xs, i, j)
                    contexts += 1
            A = sum(w)
            if D <= 0 or A >= 2 * K:
                continue
            stats = c.all_bounds(w)
            r, F, P = c.raw_prefix(w)
            PP = P + [A + x for x in P[1:]]
            gains = []
            for ell in range(1, K // 2 + 1):
                for s in sorted({PP[i + ell] - P[i] for i in range(K)}):
                    row = r.cleared(r.diff(F, (ell, s)))
                    inv = r.cleared(r.diff(F, (-ell, -s)))
                    c.need(
                        all(row[k] == inv[k] for k in ('gap', 'L', 'tau', 'terms')),
                        'inverse geometry',
                    )
                    B = row['terms']
                    gains.append(
                        A * row['gap']
                        - K * Fraction(row['tau'])
                        - K * (B.bit_length() - 1)
                    )
            c.need(max(gains) == stats['max_gain_numerator'], 'optimized exact gain')
            c.need(
                len(gains) == stats['distinct_translations'],
                'optimized complete domain',
            )
            words += 1
            translations += len(gains)
    c.need(
        (words, translations, contexts) == (156, 1298, 10568),
        'complete geometry/context grid',
    )
    rows = []
    for block, floor, number in ((64, 8432247, 142426), (256, 1062152, 264253)):
        w = json.loads((HERE / f'assets/binary_15601_block{block}.json').read_text())
        c.need(
            w == c.shuffled_word(15601, 24727, block, 20261030),
            'exact count-preserving construction',
        )
        c.need(c.primitive(w) and len(w) % 2 == 1, 'primitive word with no equal half')
        data = c.native(w)
        D, d, xs = data
        c.need(min(xs) // d == floor and floor >= 330750, 'normalized source floor')
        stats = c.all_bounds(w)
        c.need(stats['distinct_translations'] == number, 'complete large enumeration')
        c.need(stats['all_bounds_fail'] == (block == 256), 'triangle failure scope')
        b = stats['best']
        r, F, P = c.raw_prefix(w)
        row = r.cleared(r.diff(F, (b['ell'], b['s'])))
        c.need(
            row['gap'] == b['gap']
            and Fraction(row['tau']) == Fraction(b['tau_numerator'], len(w)),
            'large direct/optimized comparison',
        )
        quotient = c.quotient(
            w, (b['ell'], b['s']), start=row['start'], source_data=data
        )
        c.need(
            quotient['value'] == row['value'] and row['below'],
            'exact arithmetic repair',
        )
        if block == 256:
            c.need(
                (stats['max_gain_numerator'], stats['threshold'], row['bits'])
                == (25630, 15, 24706),
                'named geometric obstruction and repair',
            )
        rows.append(
            {
                'block': block,
                'minimum_floor': floor,
                'geometry': stats,
                'exact': c.summary(row),
            }
        )
    return {
        'small_words': words,
        'small_translations': translations,
        'context_pairs': contexts,
        'large': rows,
    }


def native_pair_tests():
    count = 0
    for K in range(2, 9):
        for w in product((1, 2, 3, 4), repeat=K):
            if 2 ** sum(w) <= 3**K or not c.primitive(w):
                continue
            D, d, xs, best = c.core_pairs(w, True)
            c.need(best[0] < d, 'finite native pair test')
            count += 1
    c.need(count == 86103, 'complete short native domain')
    paths = [
        'native_traces/evidence/assets/plus_sources.json',
        'source_constraints/evidence/assets/native_words.json',
        'antiperiod_admission/evidence/assets/native29_sources.json',
    ]
    retained = 0
    base = HERE.parent.parent
    for path in paths:
        for row in json.loads((base / path).read_text()):
            w = row['word']
            if isinstance(w, str):
                w = [int(x) for x in w]
            D, d, xs, best = c.core_pairs(w)
            c.need(
                D > 0 and c.primitive(w) and best[0] < d, 'retained native source pair'
            )
            retained += 1
    c.need(retained == 169, 'complete retained source domain')
    return {'short_words': count, 'retained_sources': retained}


def lag_tests():
    short = json.loads((HERE / 'assets/short_repeat_words.json').read_text())
    c.need(len(short) == 21, 'short-repeat witness count')
    sources = []
    for index, w in enumerate(short):
        c.need((len(w), sum(w), set(w)) == (306, 485, {1, 2}), 'short-repeat counts')
        c.need(
            len({tuple((w + w)[i : i + 9]) for i in range(306)}) == 306,
            'unique cyclic length-9 factors',
        )
        D, d, xs, best = c.core_pairs(w)
        c.need(c.primitive(w) and best[0] < d, 'all-pair short-repeat test')
        sources.append((f'short_repeat_{index}', w))
    sources += [
        (
            f'binary_block{b}',
            json.loads((HERE / f'assets/binary_15601_block{b}.json').read_text()),
        )
        for b in (64, 256)
    ]
    rows = []
    for name, w in sources:
        K, A = len(w), sum(w)
        D, d, xs = c.native(w)
        c.need(gcd(K, A) == 1, 'Farey lag domain')
        inv = pow(A, -1, K)
        P = [0]
        for a in w + w:
            P.append(P[-1] + a)
        s0 = (A * inv - 1) // K
        restricted = [
            c.core6(xs[(i + inv) % K] - xs[i])
            for i in range(K)
            if P[i + inv] - P[i] == s0
        ]
        single = min(c.core6(xs[(i + inv) % K] - xs[i]) for i in range(K))
        failures = {
            'short_repeat_2',
            'short_repeat_13',
            'short_repeat_20',
            'binary_block256',
        }
        c.need((single >= d) == (name in failures), 'single-lag failure scope')
        best = None
        for eps in range(1, 33):
            ell = (eps * inv) % K
            if not ell:
                continue
            for i in range(K):
                value = c.core6(xs[(i + ell) % K] - xs[i])
                candidate = (value, i, ell, P[i + ell] - P[i], eps)
                best = candidate if best is None else min(best, candidate)
            if best[0] < d:
                break
        core, i, ell, s, eps = best
        c.need(core > 0 and core < d and eps <= 5, 'nearby-lag repair')
        q = c.quotient(w, (ell, s), start=(i + ell) % K, source_data=(D, d, xs))
        c.need(
            q['b'] == 0 and c.core6(q['value']) == (D // d) * core,
            'full-divisor core identity',
        )
        context = c.phase_context(w, xs, i, (i + ell) % K)
        rows.append(
            {
                'source': name,
                'K': K,
                'A': A,
                'single_pass': single < d,
                'single_core_bits': single.bit_length(),
                'forcing_bits': d.bit_length(),
                'qualified_phases': len(restricted),
                'restricted_pass': bool(restricted) and min(restricted) < d,
                'pair': [i, (i + ell) % K],
                'ell': ell,
                's': s,
                'epsilon': eps,
                'determinant': A * ell - K * s,
                'core_bits': core.bit_length(),
                'context': context,
            }
        )
    w = [1, 1, 1, 4]
    c.need({sum((w + w)[i : i + 3]) for i in range(4)} == {3, 6}, 'missing Farey sum 5')
    return {'witnesses': rows, 'missing_count_word': w}


def literal_controls():
    rows = []
    for m, d, seed in ((3, -1, 5), (3, -1, 17), (5, 1, 13), (5, 1, 17)):
        w, xs = c.cycle(seed, m, d)
        D, nd, nxs = c.native(w, m)
        c.need((nd, nxs) == (d, xs), 'same literal cycle and forcing')
        for ell in range(1, len(w)):
            for s in (0, sum(w) * ell // len(w), sum(w)):
                q = c.quotient(w, (ell, s), m)
                c.need(
                    not q['zero'] and abs(q['value']) >= abs(D),
                    'retain unit-forcing control',
                )
        rows.append({'m': m, 'd': d, 'seed': seed, 'word': w, 'D': D})
    w = [1, 2, 2, 3, 2, 3, 1, 2, 2, 3, 2, 3, 2, 1, 2, 3, 2, 3, 2, 3]
    D, d, xs = c.native(w)
    c.need(gcd(D, c.cm(w)) == 5 and d == 3517739852003, 'native G=5 control')
    for ell in range(1, len(w)):
        c.quotient(w, (ell, sum(w) * ell // len(w)))
    rows.append({'m': 3, 'd': d, 'seed': xs[0], 'word': w, 'D': D, 'G': 5})
    return rows


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    sys.set_int_max_str_digits(0)
    checker = Checker()
    out = HERE / 'output'
    out.mkdir(exist_ok=True)
    jobs = [
        ('loop identities and full-divisor defect certificates', loop_checks),
        ('exact phase quotient and nonvanishing', quotient_checks),
        ('complete binomial geometry and context valuations', geometry_checks),
        ('finite native pair search', native_pair_tests),
        ('single-lag counterexamples and nearby-lag repairs', lag_tests),
        ('literal sign and multiplier controls', literal_controls),
        ('norm identity and certified large comparison', norms),
    ]
    for name, job in jobs:
        started = time.monotonic()
        try:
            result = job()
        except Exception as error:
            checker.check(name, False, str(error))
            return checker.finish()
        checker.check(name, True)
        (out / (job.__name__ + '.json')).write_text(json.dumps(result, indent=2) + '\n')
        print(f'{name}: {time.monotonic() - started:.1f}s', flush=True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
