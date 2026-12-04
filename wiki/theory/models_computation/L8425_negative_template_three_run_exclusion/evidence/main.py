"""Exact author evidence for L8425.

Checks all phase prefixes of the negative unit cycles through -1, -5 and
-17; the analytic tail's integer inequalities; exact power-gap reductions;
and every remaining cyclic word with one, two or three template runs and
zero connectors. The proof supplies the infinite reduction and consumes
L328's published-source-qualified logarithm measure. This driver does not
verify that external theorem or assert independent standing.

Arithmetic: integers and Fraction; dependencies: standard library, tools.
Default coverage is full, with no quick mode. Expected runtime: under a minute.
From the repository root:
uv run --no-sync python wiki/theory/models_computation/L8425_negative_template_three_run_exclusion/evidence/main.py
No external data or cached output is read. Every failed check exits nonzero,
including with python -O. Controls retain native cousin maps, rational unit
cycles, terminal repeats, and scaled offsets.
"""

import json
from dataclasses import dataclass
from fractions import Fraction

from tools import Checker, evidence_parser

checker = Checker(quiet=True)


def require(condition, label):
    if not checker.check(label, bool(condition)):
        raise ValueError(label)


def step(x, multiplier=3, offset=1):
    return (multiplier * x + offset) / 2 if x.numerator % 2 else x / 2


def word_data(word):
    a, c, b = (1, 0, 1)
    for bit in word:
        if bit == '1':
            a, c = (3 * a, 3 * c + b)
        b *= 2
    return (a, b, c)


def physical_cycle(x, word, multiplier=3, offset=1):
    x = Fraction(x)
    start = x
    rows = []
    for bit in word:
        require(x > 0, 'x > 0')
        require(x.denominator % 2 == 1, 'x.denominator % 2 == 1')
        require(x.numerator % 2 == int(bit), 'x.numerator % 2 == int(bit)')
        rows.append(x)
        x = step(x, multiplier, offset)
    require(x == start, 'x == start')
    return rows


def negative_phases():
    phases = []
    for start in (-1, -5, -17):
        x = start
        while True:
            phases.append(x)
            x = x // 2 if x % 2 == 0 else (3 * x + 1) // 2
            if x == start:
                break
    require(
        len(phases) == 15 and min(phases) == -136,
        'len(phases) == 15 and min(phases) == -136',
    )
    return phases


@dataclass(frozen=True)
class Prefix:
    word: str
    length: int
    odds: int
    a: int
    e: int
    A: int
    B: int
    c: int


def prefixes(cut):
    by_word = {}
    for v0 in negative_phases():
        if v0 % 2 == 0:
            continue
        x, word, k = (v0, '', 0)
        for length in range(1, cut + 1):
            bit = x % 2
            word += str(bit)
            k += bit
            x = x // 2 if bit == 0 else (3 * x + 1) // 2
            if bit == 0:
                continue
            a, e, A, B = (-v0, -x, 3**k, 2**length)
            c = a * A - e * B
            require(word_data(word) == (A, B, c), 'word_data(word) == (A, B, c)')
            p = Prefix(word, length, k, a, e, A, B, c)
            if word not in by_word or a < by_word[word].a:
                by_word[word] = p
    return sorted(by_word.values(), key=lambda p: (p.length, p.word))


def enumerate_one(ps):
    checked, hits = (0, [])
    for p in ps:
        for zeros in range(p.odds + 1):
            D = (p.B << zeros) - p.A
            if D <= 0:
                continue
            checked += 1
            if p.c % D == 0:
                x = p.c // D
                word = p.word + '0' * zeros
                rows = physical_cycle(x, word)
                require(
                    x == 1 and set(rows) <= {1, 2}, 'x == 1 and set(rows) <= {1, 2}'
                )
                hits.append([p.word, zeros, x])
    return (checked, hits)


def enumerate_two(ps):
    pair_count = 0
    pruned = 0
    totals = 0
    checked = 0
    hits = []
    survivor_lengths = set()
    for i, p in enumerate(ps):
        for q in ps[i:]:
            pair_count += 1
            K = p.odds + q.odds
            A = p.A * q.A
            B = p.B * q.B
            H = max(B - p.a * q.B - q.c, B - q.a * p.B - p.c)
            low = max(0, A.bit_length() - (p.length + q.length))
            require(B << low > A, 'B << low > A')
            if H > 0:
                if H << low >= A:
                    pruned += 1
                    continue
                high = min(2 * K, ((A - 1) // H).bit_length() - 1)
            else:
                high = 2 * K
            for b in range(low, high + 1):
                totals += 1
                D = (B << b) - A
                require(D > 0, 'D > 0')
                constant = (p.a * q.B << b) - q.A * p.e
                for b1 in range(max(0, b - K), min(K, b) + 1):
                    b2 = b - b1
                    checked += 1
                    remainder = constant + (q.c << b1)
                    if remainder % D:
                        continue
                    C = q.A * p.c + (q.c * p.B << b1)
                    require(C % D == 0, 'C % D == 0')
                    x = C // D
                    t1 = (x + p.a) / Fraction(p.B)
                    require(
                        t1.denominator == 1 and t1 * D == remainder,
                        't1.denominator == 1 and t1 * D == remainder',
                    )
                    word = p.word + '0' * b1 + q.word + '0' * b2
                    rows = physical_cycle(x, word)
                    x2 = rows[p.length + b1]
                    t2 = (x2 + q.a) / q.B
                    require(t2.denominator == 1, 't2.denominator == 1')
                    require(
                        (q.B << b1) * t2 == p.A * t1 + (q.a << b1) - p.e,
                        '(q.B << b1) * t2 == p.A * t1 + (q.a << b1) - p.e',
                    )
                    require(
                        (p.B << b2) * t1 == q.A * t2 + (p.a << b2) - q.e,
                        '(p.B << b2) * t1 == q.A * t2 + (p.a << b2) - q.e',
                    )
                    require(
                        x == 1 and set(rows) <= {1, 2}, 'x == 1 and set(rows) <= {1, 2}'
                    )
                    hits.append([p.word, b1, q.word, b2, x])
                survivor_lengths.add((p.length, q.length))
    return dict(
        prefix_pairs=pair_count,
        pairs_pruned_by_positive_pivot=pruned,
        connector_totals=totals,
        exact_divisibility_tests=checked,
        largest_surviving_prefix=max((max(v) for v in survivor_lengths)),
        hits=hits,
    )


def control_checks():
    controls = [
        (Fraction(19, 5), '11100', 3, 1),
        (Fraction(5, 7), '1100', 3, 1),
        (Fraction(5), '110', 3, -1),
        (Fraction(17), '11110111000', 3, -1),
        (Fraction(13), '1110000', 5, 1),
        (Fraction(17), '1100100', 5, 1),
        (Fraction(1), '10' * 4, 3, 1),
        (Fraction(19), '11100', 3, 5),
        (Fraction(5), '1100', 3, 7),
    ]
    out = []
    for x, word, multiplier, offset in controls:
        rows = physical_cycle(x, word, multiplier, offset)
        out.append([str(x), word, multiplier, offset, str(max(rows))])
    require(
        (Fraction(19, 5) + 1) / 8 == Fraction(3, 5),
        '(Fraction(19, 5) + 1) / 8 == Fraction(3, 5)',
    )
    require(
        (Fraction(5, 7) + 1) / 4 == Fraction(3, 7),
        '(Fraction(5, 7) + 1) / 4 == Fraction(3, 7)',
    )
    return out


def three_run(cut=16, short_cap=None):
    ps = prefixes(cut)
    triples = candidates = tested = 0
    hits = set()
    for i, p in enumerate(ps):
        if short_cap is not None and p.length > short_cap:
            break
        for q in ps[i:]:
            for r in ps[i:]:
                triples += 1
                K = p.odds + q.odds + r.odds
                L = p.length + q.length + r.length
                A = p.A * q.A * r.A
                B = 1 << L
                high = 2 * K - L
                low = max(0, A.bit_length() - L)
                if high < low:
                    continue
                H = max(
                    B - p.a * q.B * r.B - r.A * q.c - q.B * r.c,
                    B - q.a * r.B * p.B - p.A * r.c - r.B * p.c,
                    B - r.a * p.B * q.B - q.A * p.c - p.B * q.c,
                )
                if H > 0:
                    if H << low >= A:
                        continue
                    high = min(high, ((A - 1) // H).bit_length() - 1)
                for total in range(low, high + 1):
                    candidates += 1
                    D = (B << total) - A
                    require(D > 0, 'D > 0')
                    for b1 in range(total + 1):
                        for b2 in range(total - b1 + 1):
                            tested += 1
                            b3 = total - b1 - b2
                            C = (
                                r.A * q.A * p.c
                                + (r.A * q.c * p.B << b1)
                                + (r.c * p.B * q.B << b1 + b2)
                            )
                            if C % D:
                                continue
                            x = C // D
                            word = (
                                p.word
                                + '0' * b1
                                + q.word
                                + '0' * b2
                                + r.word
                                + '0' * b3
                            )
                            rows = physical_cycle(x, word)
                            require(
                                x == 1 and set(rows) <= {1, 2},
                                'x == 1 and set(rows) <= {1, 2}',
                            )
                            hits.add((p.word, b1, q.word, b2, r.word, b3))
    return dict(
        cut=cut,
        short_cap=short_cap,
        prefixes=len(ps),
        triples=triples,
        connector_totals=candidates,
        divisibility_tests=tested,
        hits=sorted(hits),
    )


def tail_three():
    require((2 * 408) ** 2 * 27**80 < 32**80, '(2 * 408) ** 2 * 27 ** 80 < 32 ** 80')
    cutoff = next(
        (
            L
            for L in range(80, 5000)
            if 32 ** (5 * L) >= 27 ** (5 * L) * 440640**10 * (3 * L) ** 133
        )
    )
    require(
        32**5 * cutoff**133 > 27**5 * (cutoff + 1) ** 133,
        '32 ** 5 * cutoff ** 133 > 27 ** 5 * (cutoff + 1) ** 133',
    )
    return cutoff


def finite_gap_reduction():
    cut = tail_three()
    reductions = []
    while True:
        z, K, N = min(
            (
                (
                    Fraction(2 ** (a := (3**K)).bit_length() - a, 2 ** a.bit_length()),
                    K,
                    a.bit_length(),
                )
                for K in range(1, 3 * (cut - 1) + 1)
            )
        )
        short_cap = next((L for L in range(8, cut) if z * 2**L >= 408)) - 1

        def longest_bound(L):
            return Fraction(136, 2**L) + 136 * Fraction(3, 4) ** L * (
                1 + Fraction(3, 2) ** short_cap
            )

        new_cut = next(
            (L for L in range(max(8, short_cap), cut + 1) if longest_bound(L) <= z)
        )
        reductions.append([cut, new_cut, short_cap, K, N])
        if new_cut >= cut:
            return (cut - 1, short_cap, reductions)
        cut = new_cut


def general_connector():
    tested = 0
    for n in range(1, 300):
        for v0 in negative_phases():
            x, v = (n, v0)
            for L in range(1, 13):
                if x % 2 != v % 2:
                    break
                bit = x % 2
                x = x // 2 if bit == 0 else (3 * x + 1) // 2
                v = v // 2 if bit == 0 else (3 * v + 1) // 2
                t = Fraction(n - v0, 1 << L)
                require(t.denominator == 1, 't.denominator == 1')
                template = v0
                K = 0
                for _ in range(L):
                    K += template % 2
                    template = (
                        template // 2 if template % 2 == 0 else (3 * template + 1) // 2
                    )
                y, word = (x, '')
                for b in range(7):
                    A, B, C = word_data(word)
                    require(
                        B * y == A * 3**K * t + A * v + C,
                        'B * y == A * 3 ** K * t + A * v + C',
                    )
                    for next_v in negative_phases():
                        if y % 2 != next_v % 2:
                            continue
                        t_next = Fraction(y - next_v, 2)
                        require(t_next.denominator == 1, 't_next.denominator == 1')
                        require(
                            2 * B * t_next == A * 3**K * t - B * next_v + A * v + C,
                            '2 * B * t_next == A * 3 ** K * t - B * next_v + A * v + C',
                        )
                        tested += 1
                    bit = y % 2
                    word += str(bit)
                    y = y // 2 if bit == 0 else (3 * y + 1) // 2
    return tested


def compression_obstruction():
    motif = '11100'
    longest = 0
    for shift in range(5):
        for v0 in negative_phases():
            v = v0
            length = 0
            while length < 56 and v % 2 == int(motif[(shift + length) % 5]):
                bit = v % 2
                length += 1
                v = v // 2 if bit == 0 else (3 * v + 1) // 2
            require(length < 56, 'length < 56')
            longest = max(longest, length)
    n, word = (7, '1110')
    for bit in word:
        require(n % 2 == int(bit), 'n % 2 == int(bit)')
        n = n // 2 if bit == '0' else (3 * n + 1) // 2
    require(
        n == 13 and (7 + 1) // 8 == 1 and ((13 + 1) // 2 == 7),
        'n == 13 and (7 + 1) // 8 == 1 and ((13 + 1) // 2 == 7)',
    )
    require(word_data('1110') == (27, 16, 19), "word_data('1110') == (27, 16, 19)")
    return dict(
        max_negative_match_in_11100=longest,
        false_pivot_forward_edge=[1, 7],
        source_prefix=[7, 11, 17, 26, 13],
    )


def main():
    evidence_parser(__doc__.splitlines()[0], quick=False).parse_args()
    cut, short_cap, reductions = finite_gap_reduction()
    require((cut, short_cap) == (55, 15), 'complete finite bounds')
    require(
        reductions
        == [
            [1467, 69, 19, 4296, 6809],
            [69, 58, 16, 200, 317],
            [58, 56, 15, 147, 233],
            [56, 56, 15, 147, 233],
        ],
        'exact gap reductions',
    )
    ps = prefixes(cut)
    require(len(ps) == 351, 'complete normalized prefix set')
    one_count, one_hits = enumerate_one(ps)
    require(one_hits == [['1', 1, 1], ['101', 1, 1]], 'one-run terminal presentations')
    two = enumerate_two(ps)
    require(
        two['prefix_pairs'] == len(ps) * (len(ps) + 1) // 2,
        'all unordered two-run pairs',
    )
    require(
        two['hits']
        == [['1', 1, '1', 1, 1], ['1', 1, '101', 1, 1], ['101', 1, '101', 1, 1]],
        'two-run terminal presentations',
    )
    three = three_run(cut, short_cap)
    require(
        three['hits']
        == [
            ('1', 1, '1', 1, '1', 1),
            ('1', 1, '1', 1, '101', 1),
            ('1', 1, '101', 1, '1', 1),
            ('1', 1, '101', 1, '101', 1),
            ('101', 1, '101', 1, '101', 1),
        ],
        'three-run terminal presentations',
    )
    print(
        json.dumps(
            dict(
                reductions=reductions,
                one_tests=one_count,
                one_hits=one_hits,
                two=two,
                three=three,
                controls=control_checks(),
                connector_checks=general_connector(),
                compression_control=compression_obstruction(),
            ),
            sort_keys=True,
        )
    )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
