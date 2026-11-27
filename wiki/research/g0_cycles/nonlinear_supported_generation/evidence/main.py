"""Exact witnesses and finite-pool certificates for nonlinear ratio generation.

Run from the repository root with uv run --no-sync python [-O] <this path>.
Default and --quick have identical coverage; expected runtime is under a minute.
Only integers and Fractions are used; single-threaded Z3 checks the bounded
integer balance problems. Assets specify finite pools, not complete S-unit
inventories. No private input, cached verdict or network is used. Universal
face, transfer, fold and donor arguments are proved on their claim pages.
"""

from __future__ import annotations

import json
from collections import Counter, defaultdict
from collections.abc import Iterable, Iterator, Sequence
from fractions import Fraction as Q
from itertools import combinations, product
from math import gcd, isqrt, prod
from pathlib import Path

from tools import Checker, evidence_parser

CHECK = Checker(quiet=True)
HERE = Path(__file__).resolve().parent


def need(ok: object, label: str) -> None:
    """Record a required obligation and stop immediately on failure."""
    if not CHECK.check(label, bool(ok)):
        raise RuntimeError(label)


def valuation(n: int, p: int) -> int:
    """Return the exact exponent of a prime in a positive integer."""
    need(n > 0, 'positive valuation input')
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    return e


def supported(n: int, support: Iterable[int]) -> bool:
    """Test smoothness by division over the specified prime support."""
    if n <= 0:
        return False
    for p in support:
        while n % p == 0:
            n //= p
    return n == 1


def primes(n: int) -> set[int]:
    """Factor the small ordinary state inputs by trial division."""
    result = set()
    p = 2
    while p * p <= n:
        if n % p == 0:
            result.add(p)
            while n % p == 0:
                n //= p
        p += 1
    if n > 1:
        result.add(n)
    return result


def vector(t: int, support: Sequence[int]) -> tuple[int, ...]:
    """Validate a literal neighbor and return its ratio valuation vector."""
    need(t >= 1 and supported(t, support) and supported(t + 1, support),
         'literal supported neighbor')
    return tuple(valuation(t + 1, p) - valuation(t, p) for p in support)


def rho(t: int) -> Q:
    """Return the exact positive integer-neighbor ratio."""
    return Q(t + 1, t)


def row(t: int, m: int) -> tuple[int, int, int, int] | None:
    """Decode a native eligible row as input, exponent, output and sign."""
    odd, even, c = (t, t + 1, 1) if t % 2 else (t + 1, t, -1)
    if odd % m or odd % (m * m) == 0:
        return None
    e = valuation(even, 2)
    u, v = odd // m, even // 2**e
    need(m * u + c == 2**e * v and u % 2 and v % 2 and v % m,
         'eligible native unit equation')
    return u, e, v, c


def rank(rows: Sequence[Sequence[int]], modulus: int | None = None) -> int:
    """Compute rank over the rationals or a supplied prime field."""
    if not rows:
        return 0
    mat = [[Q(v) if modulus is None else v % modulus for v in r] for r in rows]
    k = 0
    for j in range(len(mat[0])):
        pivot = next((i for i in range(k, len(mat)) if mat[i][j]), None)
        if pivot is None:
            continue
        mat[k], mat[pivot] = mat[pivot], mat[k]
        scale = 1 / mat[k][j] if modulus is None else pow(mat[k][j], -1, modulus)
        mat[k] = [v * scale if modulus is None else v * scale % modulus for v in mat[k]]
        for i in range(k + 1, len(mat)):
            c = mat[i][j]
            mat[i] = [x - c * y if modulus is None else (x - c * y) % modulus
                      for x, y in zip(mat[i], mat[k])]
        k += 1
        if k == len(mat):
            break
    return k


def carry(word: Iterable[int], m: int) -> int:
    """Compute the exact affine carry of a positive exponent word."""
    c, power = 0, 1
    for e in word:
        c, power = m * c + power, power * 2**e
    return c


def literal(start: int, word: Iterable[int], m: int = 3, c: int = 1) -> list[int]:
    """Check every native ordinary row and return all boundary states."""
    values = [start]
    for e in word:
        n = values[-1]
        need(isinstance(n, int) and n > 0 and n % 2, 'ordinary odd vertex')
        numerator = m * n + c
        need(numerator > 0 and valuation(numerator, 2) == e, 'exact native exponent')
        values.append(numerator // 2**e)
    return values


def compositions(total: int, length: int) -> Iterator[tuple[int, ...]]:
    """Enumerate all positive exponent words with the specified totals."""
    if length == 1:
        if total >= 1:
            yield (total,)
        return
    for first in range(1, total - length + 2):
        for rest in compositions(total - first, length - 1):
            yield (first, *rest)


def source_support(values: Iterable[int], m: int) -> list[int]:
    """Fix support from actual ordinary source states and its multiplier."""
    return sorted({2, m}.union(*(primes(n) for n in values)))


def exact_witnesses() -> None:
    """Check positive path identities, literal support and class escape."""
    positive = [595, 893, 335]
    target = [833, 625, 469]
    support = source_support(positive, 3)
    need(literal(595, (1, 3)) == positive and literal(833, (2, 2)) == target,
         'positive matched witness')
    need(prod(map(rho, (1785, 2679))) == prod(map(rho, (2499, 1875))) == Q(1072, 1071),
         'positive joint factor identity')
    base = [vector(t, support) for t in (1785, 2679)]
    new = [vector(t, support) for t in (2499, 1875)]
    need(rank(base) == 2 and rank(base + new) == 3, 'positive scalar rank escape')
    need(all(rank([*base, v], 2) > rank(base, 2) for v in new), 'positive class escape')
    need(max(target) < max(positive) and literal(469, (7,))[-1] == 11
         and 11 not in support, 'local decrease and unpaid continuation')
    path = literal(7, (1, 1, 2, 3, 4, 2))
    need(path == [7, 11, 17, 13, 5, 1, 1], 'positive longer source')
    support = source_support(path, 3)
    base = [vector(t, support) for t in (21, 33, 51, 39, 15, 3)]
    new = [vector(t, support) for t in (195, 2499)]
    need(rho(39)**2 * rho(51) / rho(15) == rho(195) * rho(2499) == Q(2000, 1989),
         'noninteger parent identity')
    parity = [int(p in (2, 7, 13, 17)) for p in support]
    need(all(sum(a * b for a, b in zip(parity, v)) % 2 == 0 for v in base)
         and all(sum(a * b for a, b in zip(parity, v)) % 2 == 1 for v in new),
         'positive explicit parity separator')
    need(rank(base) == 6 and rank(base + new) == 7
         and all(rank([*base, v], 2) > rank(base, 2) for v in new),
         'long path scalar and class escape')
    need((11 * 195 - 1989, 11 * 2499 - 1989) == (156, 25500)
         and 156 * 25500 == 2000 * 1989, 'joint hyperbola divisors')
    need(literal(65, (2,)) == [65, 49] and literal(833, (2,)) == [833, 625],
         'positive new eligible rows')
    for parent, a, b, support in [
        (21, 27, 98, [2, 3, 7, 11]),
        (141, 188, 567, [2, 3, 7, 23, 31, 47, 71, 107]),
        (213, 216, 15407, [2, 3, 7, 23, 31, 47, 71, 107]),
    ]:
        need(rho(a) * rho(b) == rho(parent), 'single-parent factorization')
        for t in (parent, a, b):
            vector(t, support)
    need(prod(rho(t) for t in (21, 33, 51, 39, 15))**8 ==
         rho(3)**2 * rho(15)**7 * rho(21)**6 * rho(51)**7 *
         rho(195)**7 * rho(1155)**6 * rho(2499)**5,
         'forty-factor positive path identity')


def native_chain() -> None:
    """Check recursive native generation, character changes and conductors."""
    original = [50, 74, 110, 164, 122, 182, 272]
    support = [2, 3, 5, 7, 11, 13, 17, 37, 41, 61]
    available = set(original)
    ranks = [rank([vector(t, support) for t in sorted(available)])]
    identities = [((164, 272), (104, 5576)),
                  ((110, 164, 182), (50, 1274, 47396)),
                  ((50, 50, 104), (20, 4550, 6068)),
                  ((20, 20, 1274), (14, 50, 104))]
    for old, new in identities:
        need(set(old) <= available, 'recursive factors already available')
        need(prod(map(rho, old)) == prod(map(rho, new)), 'native literal identity')
        for t in new:
            vector(t, support)
            need(row(t, 3)[3] == -1, 'native sign and eligibility')
        available.update(new)
        ranks.append(rank([vector(t, support) for t in sorted(available)]))
    need(ranks == [7, 8, 9, 10, 10], 'recursive scalar ranks')
    need(literal(5, (1, 2), c=-1) == [5, 7, 5], 'selected native M5 cycle')
    for t in [*original, 14, 20]:
        u, e, v, c = row(t, 3)
        need(c == -1 and 3 * (-u) + 1 == 2**e * (-v), 'negative 3x+1 control image')
    comparison = [50, 74, 104, 110, 122, 164, 182, 272, 374, 1220,
                  1352, 4550, 5576, 10064]
    theta = [0, 0, 2, 1, 2, 3, 4, 4, 4, 4]
    chi = [7, 11, 3, 13, 11, 6, 2, 10, 11, 15]
    def charges(t: int) -> tuple[int, ...]:
        v = vector(t, support)
        return tuple(sum(a * b for a, b in zip(w, v)) for w in (theta, chi))
    need(all(charges(t) == (0, 0) for t in comparison), 'comparison characters vanish')
    need([charges(t) for t in (1274, 20, 14)] == [(3, -20), (-1, 7), (1, -6)],
         'independent degree and clock charges')
    base = [vector(t, support) for t in original]
    need(all(rank([*base, vector(t, support)], 2) > rank(base, 2)
             for t in (104, 5576)), 'native trade class escape')
    parity = [int(p in (5, 11)) for p in support]
    need(all(sum(a * b for a, b in zip(parity, v)) % 2 == 0 for v in base)
         and all(sum(a * b for a, b in zip(parity, vector(t, support))) % 2 == 1
                 for t in (104, 5576)), 'native explicit parity separator')
    old_rows = [row(t, 3) for t in (164, 272)]
    new_rows = [row(t, 3) for t in (104, 5576)]
    need(prod(r[0] for r in new_rows) == 13 * prod(r[0] for r in old_rows)
         and prod(r[2] for r in new_rows) == 13 * prod(r[2] for r in old_rows),
         'actual prime balance of occupied trade')
    residues = []
    for locations in combinations(range(7), 2):
        word = tuple(3 if j in locations else 1 for j in range(7))
        numerator = carry(word, 3)
        residues.append((-numerator + 139 * 17) % 139)
        need(Q(numerator, 139).denominator == 139, 'all trade orders nonintegral')
    need(sorted(residues) == [11, 14, 21, 22, 29, 33, 61, 62, 67, 82, 86,
                             87, 93, 100, 101, 102, 112, 113, 133, 134, 135],
         'complete twenty-one-order conductor residues')
    controls = [(3, -1, 17, (1,), (2,), 12, -1, Q(5)),
                (5, 1, 13, (1,), (3, 3), 12, 3, Q(17)),
                (3, 47, 65, (1, 1, 1, 1), (4,), 9072, 13, Q(9917, 13)),
                (5, 1, 13, (1,), (4,), -84, 7, Q(1))]
    for m, c, n, v, z, expected_k, expected_d, expected_start in controls:
        xv, yv, xz, yz = 2**sum(v), m**len(v), 2**sum(z), m**len(z)
        rv, rz = c * carry(v, m) - (xv - yv) * n, c * carry(z, m) - (xz - yz) * n
        k, d = yz * rv + xv * rz, xv * xz - yv * yz
        need((k, d, n + Q(k, d)) == (expected_k, expected_d, expected_start),
             'joint changed-conductor control')
        if expected_start.denominator == 1:
            values = literal(int(expected_start), v + z, m, c)
            need(values[0] == values[-1], 'ordinary normalized control')
    need(carry((2, 1, 1, 2), 3) == 103 and Q(103, 17).denominator != 1,
         'internally matched M5 blocks fail global joining')


def matched_pairs() -> None:
    """Stress the matched and unmatched two-row formulas on actual paths."""
    for m, c in ((3, 1), (3, -1), (5, 1)):
        for x in range(1, 502, 2):
            if x % m == 0:
                continue
            a = valuation(m * x + c, 2)
            y = (m * x + c) // 2**a
            b = valuation(m * y + c, 2)
            z = (m * y + c) // 2**b
            g = gcd(x, z)
            u, v = x // g, z // g
            lam = c * (2**(a + b) * v - m * m * u)
            need(lam > 0 and lam * g == m + 2**a and gcd(lam, u) == 1,
                 'two-row source invariant')
            for e in range(1, a + b):
                h = Q(m + 2**e, m + 2**a)
                start, end = h * x, h * z
                integer = start.denominator == end.denominator == 1
                need(integer == ((m + 2**e) % lam == 0), 'matched denominator criterion')
                if integer:
                    need(literal(int(start), (e, a + b - e), m, c)[-1] == end,
                         'matched pair exact intermediate')
            for r in range(1, isqrt(u * v) + 1):
                if u * v % r:
                    continue
                for r0 in {r, u * v // r}:
                    s = u * v // r0
                    for e in range(1, a + b):
                        vals = [Q(2**e * r0 + m * u, lam),
                                Q(m * r0 + 2**(a + b - e) * v, lam),
                                Q(2**(a + b - e) * s + m * u, lam),
                                Q(m * s + 2**e * v, lam)]
                        need((vals[1] == vals[2]) == (r0 == u), 'internal coupling rigidity')
                        need(m * vals[0] + c == 2**e * vals[1]
                             and m * vals[2] + c == 2**(a + b - e) * vals[3],
                             'uncoupled divisor unit equations')


def finite_faces() -> None:
    """Check every finite-pool primal identity and exposing inequality."""
    cases = json.loads((HERE / 'assets/faces.json').read_text())
    sizes = {'T1': (1, 1, 4, 1), 'M5': (3, 2, 23, 23),
             'M17': (25, 25, 240, 240), 'F13': (7, 3, 36, 11),
             'F17': (6, 3, 20, 9), 'P7': (5, 4, 38, 38),
             'P31': (5, 4, 34, 28), 'P7five': (11, 11, 108, 108)}
    expected = {f'{mode}_{n}' for n in sizes for mode in ('native', 'all')}
    expected |= {f'dyadic_{n}' for n in sizes if n != 'P7five'}
    expected |= {'gcd_' + n for n in ('M5', 'M17', 'P7', 'P31')}
    expected.add('dyadic_partial')
    need(set(cases) == expected, 'certificate domain coverage')
    for name, d in cases.items():
        support, pool = d['S'], d['pool']
        need(support == sorted(set(support)) and all(p > 1 and primes(p) == {p} for p in support),
             'finite prime support domain')
        face = set(d['face'])
        need(pool == sorted(set(pool)) and face <= set(pool), 'finite pool domain')
        cols = {t: vector(t, support) for t in pool}
        need(set(d['source']) <= set(pool), 'source lies in actual pool')
        b = [sum(cols[t][i] for t in d['source']) for i in range(len(support))]
        reached = set()
        for cert in d['certificates']:
            copies = cert['copies']
            target = {int(t): n for t, n in cert['target'].items()}
            need(isinstance(copies, int) and copies > 0 and target
                 and set(target) <= set(pool)
                 and all(isinstance(n, int) and n > 0 for n in target.values()),
                 'positive integer factor multiplicities')
            need(all(copies * b[i] == sum(n * cols[t][i] for t, n in target.items())
                     for i in range(len(support))), 'literal product certificate')
            reached.update(target)
        need(reached == face, 'every reported face row has a constructive certificate')
        if face != set(pool):
            need(d['dual'] is not None and set(map(int, d['dual'])) == set(support),
                 'proper face has exposing character')
            weights = [d['dual'][str(p)] for p in support]
            need(all(isinstance(w, int) for w in weights), 'integer dual character')
            need(sum(w * v for w, v in zip(weights, b)) == 0, 'source dual zero')
            for t, col in cols.items():
                charge = sum(w * v for w, v in zip(weights, col))
                need(charge == 0 if t in face else charge > 0, 'exact exposed face inequality')
        if name.startswith('native_'):
            need(all(row(t, d['m']) is not None and row(t, d['m'])[3] == d['sign']
                     for t in pool), 'native pool eligibility')
        if 'gcd_entries' in d:
            entries = set(d['source'][:-1]) | {t + 1 for t in d['source'][:-1]}
            x, y = d['gcd_entries']
            need(x in entries and y in entries and (x // gcd(x, y), y // gcd(x, y)) == (2, 3),
                 'actual source entry gcd seed')
    for name, (np, nf, ap, af) in sizes.items():
        n, a = cases['native_' + name], cases['all_' + name]
        need((len(n['pool']), len(n['face']), len(a['pool']), len(a['face'])) == (np, nf, ap, af),
             'stated finite-pool face sizes')
        need(all(n[key] == a[key] for key in ('source', 'S', 'm', 'sign')),
             'native and unrestricted sources agree')
        need(n['pool'] == [t for t in a['pool'] if row(t, a['m']) is not None
                          and row(t, a['m'])[3] == a['sign']], 'same pool native restriction')
        rows = [row(t, a['m']) for t in a['source']]
        need(all(r is not None and r[3] == a['sign'] for r in rows)
             and all(rows[i][2] == rows[i + 1][0] for i in range(len(rows) - 1)),
             'source belongs to one actual ordinary path')
        states = [r[0] for r in rows] + [rows[-1][2]]
        starts = {'T1': 1, 'M5': 5, 'M17': 17, 'F13': 13, 'F17': 17,
                  'P7': 7, 'P31': 31, 'P7five': 7}
        need(states[0] == starts[name] and a['m'] == (5 if name.startswith('F') else 3)
             and a['sign'] == (-1 if name.startswith('M') else 1),
             'named source sign and multiplier')
        need(source_support(states, a['m']) == a['S'], 'support fixed by actual source')
        if name in ('T1', 'M5', 'M17', 'F13', 'F17'):
            need(states[0] == states[-1], 'native source periodicity')
        if name != 'P7five':
            dyad = cases['dyadic_' + name]
            need(dyad['pool'] == a['pool'] and dyad['S'] == a['S']
                 and dyad['source'] == [1]
                 and dyad['face'] == dyad['pool'], 'tested dyadic saturation')
        if 'gcd_' + name in cases:
            seeded = cases['gcd_' + name]
            need(seeded['source'] == [*a['source'], 2]
                 and seeded['pool'] == a['pool'] and seeded['S'] == a['S']
                 and seeded['face'] == seeded['pool'], 'actual source gcd face saturation')


def finite_block_domains() -> None:
    """Exhaust proper control blocks and the stated M17 conductor domains."""
    controls = json.loads((HERE / 'assets/controls.json').read_text())
    need(set(controls) == {'T1', 'M5', 'M17', 'F1', 'F13', 'F17', 'O47'},
         'native control coverage')
    for d in controls.values():
        states, word, m, c = d['states'], d['word'], d['m'], d['c']
        need(literal(states[0], word, m, c) == [*states, states[0]], 'control is actual cycle')
        need(source_support(states, m) == d['support'], 'control fixed support')
        tested = accepted = 0
        rejected = []
        for phase in range(len(word)):
            for length in range(1, len(word)):
                old = tuple(word[(phase + j) % len(word)] for j in range(length))
                x, z = states[phase], states[(phase + length) % len(word)]
                for new in compositions(sum(old), length):
                    tested += 1
                    h = Q(carry(new, m), carry(old, m))
                    if gcd(x, z) % h.denominator:
                        continue
                    values = literal(int(h * x), new, m, c)
                    need(values[-1] == h * z, 'block boundary scaling with unit integrality')
                    if all(supported(n, d['support']) for n in values):
                        accepted += 1
                        need(new == old, 'no proper supported control block')
                    elif new != old:
                        rejected.append((phase, length, new, tuple(values)))
        need((tested, accepted) == (d['candidate_block_words'], d['accepted_blocks']),
             'complete proper-block domain counts')
        expected = [(r['phase'], r['length'], tuple(r['new']), tuple(r['states']))
                    for r in d['rejected_support']]
        need(rejected == expected, 'all integral support-leaking alternatives retained')
    base = (1, 1, 1, 2, 1, 1, 4)
    blocks = list(compositions(11, 7))
    need(len(blocks) == 210, 'M17 one-block domain')
    values = [carry(w, 3) for w in blocks]
    for turns in (1, 2, 3):
        x, y = 2**11, 3**7
        d = x**turns - y**turns
        weights = [x**j * y**(turns - j - 1) for j in range(turns)]
        final = defaultdict(list)
        for i, value in enumerate(values):
            final[(weights[-1] * value) % abs(d)].append(i)
        accepted = set()
        for prefix in product(range(210), repeat=turns - 1):
            residue = -sum(weights[j] * values[i] for j, i in enumerate(prefix)) % abs(d)
            for last in final.get(residue, []):
                word = sum((blocks[i] for i in (*prefix, last)), ())
                need(carry(word, 3) % d == 0, 'exact modular join reconstruction')
                accepted.add(word)
        expected = {((base[i:] + base[:i]) * turns) for i in range(7)}
        need(accepted == expected, 'M17 one-to-three-block integral orders only source repetitions')
    accepted = set()
    count = 0
    for word in compositions(22, 14):
        count += 1
        if carry(word, 3) % (2**22 - 3**14) == 0:
            accepted.add(word)
    need(count == 203490 and accepted == {(base[i:] + base[:i]) * 2 for i in range(7)},
         'all doubled-count M17 words')


def native_path(start: int, length: int) -> tuple[list[int], tuple[int, ...]]:
    """Generate a fixed-length positive ordinary unit-3 path."""
    values, word = [start], []
    for _ in range(length):
        n = values[-1]
        need(n > 0 and n % 2 == 1, 'positive odd path input')
        a = valuation(3 * n + 1, 2)
        word.append(a)
        values.append((3 * n + 1) // 2**a)
    return values, tuple(word)


def affine_repairs() -> None:
    """Replay exact transfers and counterexamples to stronger conclusions."""
    cases = [
        ((1, 1, 1, 3, 1, 3), (1, 1, 1, 1, 1, 5), Q(4, 5), Q(-1, 5),
         Q(181, 59), Q(133, 59)),
        ((1, 1, 2, 1, 1, 1, 3, 4), (1, 1, 2, 1, 1, 1, 1, 6), Q(65, 67),
         Q(-38, 737), Q(8761, 9823), Q(7993, 9823)),
        ((1, 1, 1, 2, 2, 1, 1, 6), (1, 1, 1, 1, 1, 1, 1, 8),
         Q(2032, 2173), Q(-141, 2173), Q(8561, 26207), Q(6305, 26207)),
    ]
    for old, new, scale, shift, x, y in cases:
        d = 2**sum(old) - 3**len(old)
        need(len(old) == len(new) and sum(old) == sum(new), 'repair has equal clock')
        need(Q(carry(old, 3), d) == x and Q(carry(new, 3), d) == y,
             'repair exact rational source and target')
        need(scale * x + shift == y and 0 < y < x and y.denominator == x.denominator,
             'repair reduced denominators and selected phase descent')
        need(carry(new, 3) == scale * carry(old, 3) + shift * d,
             'repair affine identity')
    for old, new in (((1,), (1,)), ((1, 5), (3, 3))):
        d = 2**sum(old) - 5**len(old)
        need(carry(new, 5) == Q(13, 10) * carry(old, 5) + Q(1, 10) * d,
             'F13 to F17 common affine transfer')
    need(literal(13, (1, 1, 5), 5) == [13, 33, 83, 13], 'F13 actual source')
    need(literal(17, (1, 3, 3), 5) == [17, 43, 27, 17], 'F17 actual target')
    need({17, 43}.isdisjoint(source_support([13, 33, 83], 5)),
         'affine integrality does not pay support')
    old, new = (1, 1, 5), (1, 3, 3) * 2

    def h(n: Q) -> Q:
        return (n - 13)**2 + 17

    for x in map(Q, (0, 1, 2, 13)):
        left = h(Q(5**len(old) * x + carry(old, 5), 2**sum(old)))
        right = Q(5**len(new) * h(x) + carry(new, 5), 2**sum(new))
        need(left == right, 'nonvacuous quadratic transfer identity')
    count = 0
    for k in range(1, 9):
        for a in range(k, 2 * k + 1):
            codes = set()
            for word in compositions(a, k):
                e = 3 * carry(word, 3) + 2**a - 3**k
                need(e > 0 and e % 3 and valuation(e, 2) == word[0],
                     'fixed-root normalized carry domain')
                code = e // 2**word[0]
                need(code not in codes, 'fixed-root code injectivity on fixed clock')
                codes.add(code)
                count += 1
    need(count == 17576, 'complete fixed-root code test domain')
    for states in ([17, 25, 37, 55, 41, 61, 91], [13, 33, 83], [17, 43, 27]):
        lcm = 1
        for n in states:
            lcm = lcm * n // gcd(lcm, n)
        reciprocal = [lcm // n for n in states]
        need(all(gcd(x, y) > 1 for x, y in combinations(reciprocal, 2)),
             'native reciprocal control has no coprime pair')
    need([35 // n for n in (5, 7)] == [7, 5], 'reciprocal M5 only rotates')


def mixed_fold_arithmetic() -> None:
    """Check the complete residue graph and exact block/offset controls."""
    potential = {1: 0, 2: -5, 4: 5}
    expected = {
        ('A', 1, 2, 1, -5), ('A', 1, 1, 2, 4), ('A', 1, 4, 4, 22),
        ('A', 4, 1, 1, -5), ('A', 4, 4, 3, 13), ('A', 4, 2, 4, 22),
        ('B', 2, 4, 3, 10), ('B', 2, 2, 4, 19), ('B', 2, 1, 5, 28),
        ('B', 4, 1, 2, 1), ('B', 4, 4, 4, 19), ('B', 4, 2, 5, 28),
    }
    actual = set()
    for kind, base, low in (('A', (2,), 1), ('B', (3, 1, 1, 2), 2)):
        for start in range(1, 5):
            for b in range(low, low + 4):
                word = (*base, b)
                state, values = start, [start]
                for e in word:
                    state = (3 * state + 1) * pow(2, -e, 5) % 5
                    values.append(state)
                # Boundary residue 3 forces the next native state to be 0.
                if 0 in values or state == 3:
                    continue
                cost = 9 * sum(word) - 16 * len(word)
                need(start in potential and state in potential,
                     'complete surviving boundary residues')
                need(cost >= potential[state] - potential[start], 'cyclic mod-five potential')
                actual.add((kind, start, state, b, cost))
    need(actual == expected, 'all twelve minimal residue edges')
    need(10**9 < 3**9 * 2**16, 'strict unit-source mean comparison')
    for b in range(1, 14):
        old, new = (2, b), (1, b + 1)
        need((carry(old, 3), carry(new, 3)) == (7, 5), 'pair carries')
        if b >= 2:
            old, new = (3, 1, 1, 2, b), (1, 1, 2, 4, b - 1)
            need((carry(old, 3), carry(new, 3)) == (665, 475), 'five-row carries')
        need(len(old) == len(new) and sum(old) == sum(new), 'tile clock conserved')
    for k in range(1, 20):
        for a in range(k, 2 * k + 1):
            d = 2**a - 3**k
            need((d % 7 == 0) == (k % 2 == 0 and (a - k // 2) % 3 == 0),
                 'exact shared-seven clock condition')
    for z in range(1, 1001):
        need(Q(21 * z + 1, 4) - 5 * z == Q(z + 1, 4) > 0,
             'pair minimum comparison')
        need(Q(21 * z + 1, 8) - Q(405 * z + 73, 256) == Q(267 * z - 41, 256) > 0,
             'five-row minimum comparison')
    offset_word = (2, 1, 3, 1, 1, 2, 3, 2, 1)
    offset_states = [120533, 101863, 175721, 71627, 130367, 218477,
                     175321, 71477, 65071]
    need(literal(offset_states[0], offset_word, 3, 45853) == [*offset_states, offset_states[0]],
         'avoiding-five offset control is an actual integer cycle')
    need(all(n % 5 for n in offset_states) and Q(sum(offset_word), len(offset_word)) == Q(16, 9),
         'mean below two alone does not force five')
    need(literal(19, (1, 1, 3), 3, 5) == [19, 31, 49, 19],
         'rational-word coverage counterexample after primitive clearing')
    old = literal(49, (1, 3, 3, 1, 1, 2, 2, 1), 3, 11)
    new = literal(35, (2, 1, 1, 3, 3, 1, 1, 2), 3, 11)
    need(set(old) == set(new) and min(old) == min(new) == 13,
         'smaller selected boundary can be the same offset cycle')
    need(literal(7, (2, 1), 3, -1) == [7, 5, 7]
         and literal(5, (1, 2), 3, -1) == [5, 7, 5], 'signed fold does not strictly descend')
    need((carry((2, 1), 5), carry((1, 2), 5)) == (9, 7)
         and (carry((3, 1, 1, 2, 2), 5), carry((1, 1, 2, 4, 1), 5)) == (2313, 1311),
         'multiplier-five has no common five-sevenths fold')


def nonlocal_fold_witnesses() -> None:
    """Freeze source support, then verify literal targets and donor certificates."""
    data = json.loads((HERE / 'assets/simultaneous_fold.json').read_text())
    need((data['source_start'], data['source_steps']) == (156793, 42), 'fixed source inputs')
    source, word = native_path(data['source_start'], data['source_steps'])
    need(source == data['source_states'] and list(word) == data['source_word'],
         'actual forty-two-row source')
    support = source_support(source, 3)
    need(support == data['support'] and source[-1] == 233
         and all(n % 3 for n in source), 'source support fixed before generation')
    need(word[:4] == (2, 1, 2, 1) and source[0] % 7 == 0, 'two exact paired folds')
    target, target_word = native_path(5 * source[0] // 7, 4)
    need(target == data['target_states'] and list(target_word) == data['target_word'],
         'actual four-row target')
    need(all(supported(n, support) and n % 3 for n in target), 'every target state is paid')
    old = [vector(3 * n, support) for n in source[:-1]]
    new = [vector(3 * n, support) for n in target[:-1]]
    need(tuple(map(sum, zip(*old[:4]))) == tuple(map(sum, zip(*new))),
         'nonnegative literal trade has full prime balance')
    need(prod(rho(3 * n) for n in source[:4]) == prod(rho(3 * n) for n in target[:4])
         == Q(data['literal_product']) == Q(1814336, 1814319), 'exact literal product')
    for rows in (old[:4], new):
        need([sum(v[support.index(p)] for v in rows) for p in (2, 3)] == [6, -4],
             'both explicit characters conserved')
    need((rank(old), rank(old + new)) == (data['old_rank'], data['augmented_rank']) == (42, 44),
         'rational dictionary ranks')
    for character, indices in zip(data['separating_characters'], ((0, 1), (2, 3))):
        columns = [support.index(p) for p in character]
        need(all(sum(v[i] for i in columns) % 2 == 0 for v in old),
             'parity certificate annihilates every source class')
        need(all(sum(new[j][i] for i in columns) % 2 == 1 for j in indices),
             'each target class lies outside the whole source span')
    need(target[1] == 7 * 103 * 233 and target[3] == 7**3 * 19 * 29,
         'nonlocal intermediate factors')
    for j in (1, 3):
        y = target[j]
        need(gcd(y, 15) == 1, 'donor coefficient is a unit modulo the target')
        for h, n in enumerate(source):
            r = 5 * 3**j * carry(word[:h], 3) - 7 * 3**h * carry(target_word[:j], 3)
            need(5 * 3**j * 2**sum(word[:h]) * n
                 - 7 * 3**h * 2**sum(target_word[:j]) * y == r, 'exact donor resultant')
            need(gcd(y, n) == gcd(y, r), 'exact donor gcd criterion')
    need((min(source), min(source[:5]), min(target)) == (91, 117595, 111995),
         'local minimum decrease is not full-context minimum decrease')
    need(target[-1] != source[4], 'old tail endpoint is not matched')
    successor, successor_word = native_path(target[-1], 1)
    need(successor[-1] == 106309 == 7 * 15187 and successor_word == (2,)
         and primes(15187) == {15187} and 15187 not in support,
         'deterministic next state needs an unpaid prime')
    full_source, _ = native_path(source[0], 71)
    need(full_source[-1] == 1 and 1 not in full_source[:-1]
         and 15187 not in source_support(full_source, 3), 'unpaid even on full source path to one')
    source, word = native_path(1673, 5)
    target, target_word = native_path(1195, 2)
    support = source_support(source, 3)
    need(source == [1673, 1255, 1883, 2825, 2119, 3179]
         and target == [1195, 1793, 1345], 'single-pair nonlocal path witness')
    old = [vector(3 * n, support) for n in source[:-1]]
    new = [vector(3 * n, support) for n in target[:-1]]
    need(all(rank(old + [v], 2) > rank(old, 2) for v in new)
         and (rank(old), rank(old + new)) == (5, 6), 'single-pair span escape')
    need(prod(rho(3 * n) for n in source[:2]) == prod(rho(3 * n) for n in target[:2]),
         'single-pair literal product')
    need(native_path(1345, 1) == ([1345, 1009], (2,)) and 1009 not in support,
         'single-pair unpaid successor')
    for z in range(7, 8000, 8):
        source, _ = native_path(7 * z, 2)
        y = (15 * z + 1) // 2
        need(gcd(y, source[0]) == gcd(y, source[2]) == gcd(y, 7)
             and gcd(y, source[1]) == 1 and y % 15 == 8,
             'positive pair needs a nonlocal donor')


def carry_fold_domain() -> None:
    """Replay the finite carry-language discovery domain, including offset failures."""
    def decode(c: int, k: int, a: int) -> tuple[int, ...] | None:
        original, word = c, []
        for remaining in range(k, 1, -1):
            residual = c - 3**(remaining - 1)
            if residual <= 0 or residual % 2:
                return None
            e = valuation(residual, 2)
            word.append(e)
            c = residual // 2**e
        if c != 1 or sum(word) >= a:
            return None
        word.append(a - sum(word))
        need(carry(word, 3) == original, 'decoded carry is an actual word')
        return tuple(word)

    def rational_states(word: tuple[int, ...]) -> list[Q]:
        first = Q(carry(word, 3), 2**sum(word) - 3**len(word))
        values = [first]
        for a in word:
            values.append((3 * values[-1] + 1) / 2**a)
        need(values[-1] == first and first > 0, 'positive rational word fixed point')
        return values[:-1]

    counts = Counter()
    for k in range(2, 11):
        for a in range(k, 2 * k):
            if 2**a <= 3**k:
                continue
            for word in compositions(a, k):
                counts['words'] += 1
                c = carry(word, 3)
                if c % 7:
                    continue
                counts['seven_carry'] += 1
                target = decode(5 * c // 7, k, a)
                if target is None:
                    continue
                counts['decoded'] += 1
                source_states, target_states = rational_states(word), rational_states(target)
                need(target_states[0] == Q(5, 7) * source_states[0], 'decoded boundary fold')
                paired = k % 2 == 0 and all(word[j] == 2 for j in range(0, k, 2))
                counts['paired' if paired else 'nonpaired'] += 1
                if not paired and not any(sum(word[:j]) == sum(target[:j])
                                          and 7 * carry(target[:j], 3) == 5 * carry(word[:j], 3)
                                          for j in range(1, k)):
                    counts['atomic_nonpaired'] += 1
                if min(target_states) >= min(source_states):
                    counts['no_minimum_descent'] += 1
                d = source_states[0].denominator
                if d % target_states[0].denominator:
                    counts['seven_failure'] += 1
                    continue
                counts['offset_integral'] += 1
                need(all((d * x).denominator == 1 for x in source_states + target_states),
                     'common-offset integrality at every phase')
                old = [int(d * x) for x in source_states]
                new = [int(d * x) for x in target_states]
                need(literal(old[0], word, 3, d) == [*old, old[0]]
                     and literal(new[0], target, 3, d) == [*new, new[0]],
                     'decoded cycles have the claimed ordinary offset')
                if set(source_support(new, 3)) <= set(source_support(old, 3)):
                    counts['offset_supported'] += 1
                    need(d == 11 and set(old) == set(new) == {49, 79, 31, 13, 25, 43, 35, 29},
                         'every supported census fold is the retained offset-eleven rotation')
    need(counts == dict(words=119518, seven_carry=17136, decoded=1516,
                        paired=170, nonpaired=1346, atomic_nonpaired=543,
                        no_minimum_descent=601, seven_failure=99,
                        offset_integral=1417, offset_supported=2),
         'complete phased-word fold census through ten rows')


def finite_balance_minima() -> None:
    """Check fixed-pool integer optima with explicit primal witnesses and Z3."""
    import z3

    z3.set_param('parallel.enable', False)
    data = json.loads((HERE / 'assets/balanced_families.json').read_text())
    fixture = json.loads((HERE / 'assets/faces.json').read_text())['native_M17']
    support, pool = fixture['S'], fixture['pool']
    away = [p for p in support if p not in (2, 3)]
    need(data['native_sign'] == -1 and data['away_primes'] == away
         and data['full_pool'] == len(pool) == 25, 'exact native finite balance pool')
    expected = {1: 1, 2: 2, 5: 2, 6: 7, 9: 7, 17: 7, 18: 19, 33: 19}
    need({r['threshold']: r['minimum'] for r in data['results']} == expected,
         'balance threshold domain and claimed optima')
    for entry in data['results']:
        threshold, minimum = entry['threshold'], entry['minimum']
        rows = {t: row(t, 3) for t in pool}
        need(all(r is not None and r[3] == -1 for r in rows.values()), 'native row sign')
        rows = {t: r for t, r in rows.items() if r[0] >= threshold}
        need(len(rows) == entry['pool'], 'threshold restricted pool size')
        cols = {t: [valuation(r[2], p) - valuation(r[0], p) for p in away]
                for t, r in rows.items()}
        multiplicities = {}
        for item in entry['witness']:
            r, n = item['row'], item['count']
            t = r['t']
            need(t in rows and rows[t] == (r['u'], r['E'], r['v'], r['sign'])
                 and isinstance(n, int) and n > 0 and t not in multiplicities,
                 'actual native rows and positive integer occupation')
            multiplicities[t] = n
        need(sum(multiplicities.values()) == minimum
             and all(sum(n * cols[t][j] for t, n in multiplicities.items()) == 0
                     for j in range(len(away))), 'exact primal balanced-family certificate')
        ns = {t: z3.Int(f'count_{threshold}_{t}') for t in rows}
        solver = z3.Solver()
        solver.set(timeout=10000)
        solver.add(*(n >= 0 for n in ns.values()))
        total = z3.Sum(list(ns.values()))
        solver.add(total >= 1, total < minimum)
        for j in range(len(away)):
            solver.add(z3.Sum([ns[t] * cols[t][j] for t in rows]) == 0)
        need(solver.check() == z3.unsat, 'no smaller integer family in this finite pool')


def main() -> int:
    """Run the complete retained evidence and return its actual verdict."""
    evidence_parser(__doc__).parse_args()
    exact_witnesses()
    native_chain()
    matched_pairs()
    finite_faces()
    finite_block_domains()
    affine_repairs()
    mixed_fold_arithmetic()
    nonlocal_fold_witnesses()
    carry_fold_domain()
    finite_balance_minima()
    return CHECK.finish()


if __name__ == '__main__':
    raise SystemExit(main())
