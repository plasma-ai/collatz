"""Exact author evidence for L8400--L8404 and their carry lemmas.

From the repository root, run uv run --no-sync python <this file>.
The only input is assets/words.json, resolved relative to this file.
Integer/Fraction arithmetic; tools.Checker; no external dependencies.
Full default: the 26-row all-time denominator reduction and sharp witness,
two complete 22-odd inverse certificates, six fixed bridge originals,
twelve shortening originals, finite root fixtures, and decoder cross-checks.
Expected runtime: under a minute; memory below 1 GiB. No quick mode.
Universal scopes rely on the written reductions, not finite sampling.
No output files, independent verification, or whole-target verdict.
"""

from __future__ import annotations

import json
from fractions import Fraction as F
from itertools import product
from pathlib import Path

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
CHECKER = Checker(quiet=True)


def need(ok: bool, label: str) -> None:
    """Record a required obligation and stop on failure."""
    if not CHECKER.check(label, bool(ok)):
        raise RuntimeError(label)


def data(word: str) -> tuple[int, int, int]:
    """Return the exact length, odd count and affine carry."""
    a = c = 0
    for i, bit in enumerate(word):
        need(bit in '01', 'binary word domain')
        if bit == '1':
            a += 1
            c = 3 * c + 2**i
    return len(word), a, c


def affine(word: str, x: int | F, q: int = 3, sign: int = 1) -> F:
    """Apply formal branches with exact rational arithmetic."""
    x = F(x)
    for bit in word:
        x = (q * x + sign) / 2 if bit == '1' else x / 2
    return x


def step(x: int) -> int:
    """Apply one signed-integer shortcut step."""
    return (3 * x + 1) // 2 if x % 2 else x // 2


def literal(n: int, word: str) -> int:
    """Require every actual positive parity and return its endpoint."""
    x = n
    for bit in word:
        need(x > 0 and x % 2 == int(bit), 'literal positive history')
        x = step(x)
    return x


def to_one(n: int) -> str:
    """Return a complete finite trajectory, rejecting an exhausted guard."""
    x = n
    word = ''
    seen = set()
    while x != 1:
        need(
            x > 0 and x not in seen and len(word) < 10000,
            'complete finite future, with exhaustion rejected',
        )
        seen.add(x)
        word += str(x % 2)
        x = step(x)
    return word


def valuation(x: int | F, p: int) -> int:
    """Compute the prime valuation of a nonzero rational."""
    need(x != 0, 'nonzero valuation input')
    if isinstance(x, F):
        return valuation(x.numerator, p) - valuation(x.denominator, p)
    x = abs(x)
    k = 0
    while x % p == 0:
        x //= p
        k += 1
    return k


def floor_ok(word: str) -> bool:
    """Decide every prefix multiplier floor exactly."""
    a = 0
    for t, bit in enumerate(word, 1):
        a += bit == '1'
        if 3**a < 2**t:
            return False
    return True


def residue(word: str) -> int:
    """Return the unique literal binary cylinder."""
    t, a, c = data(word)
    return -c * pow(3**a, -1, 2**t) % 2**t


def original(word: str, guard: int) -> int:
    """Construct one fixed CRT source for a declared ternary guard."""
    r = residue(word)
    modulus = 2 ** len(word)
    lift = (1 - r) * pow(modulus, -1, 3**guard) % 3**guard
    return r + modulus * lift


def decode(t: int, a: int, c: int) -> str | None:
    """Decode a fixed-weight carry or reject it."""
    if not 0 <= a <= t or c < 0:
        return None
    word = ''
    for _ in range(t):
        bit = c % 2
        if bit:
            if a == 0:
                return None
            c -= 3 ** (a - 1)
            a -= 1
        if c < 0:
            return None
        c //= 2
        word += str(bit)
    return word if a == c == 0 else None


def shadow_competitor(word: str) -> tuple[bool, int]:
    """All strict inverse competitors within the original odd quota.

    A competitor has e < E and length < t. Its ternary guards depend
    only on the shadow because every tested division is among the A
    odd factors already paid by the original. No sign pruning is used.
    """
    t, cap, carry = data(word)
    evens = t - cap
    target = F(3**cap, 2**t)
    nodes = 0

    def visit(z: int, d: int, a: int, e: int) -> bool:
        nonlocal nodes
        nodes += 1
        if F(3**a, 2 ** (a + e)) > target:
            return True
        if a == cap or e >= evens or d == 0:
            return False
        if F(3**cap, 2 ** (cap + e)) <= target:
            return False
        z_odd = z - 2 ** (d - 1)
        if z_odd % 3 == 0 and visit(z_odd // 3, d - 1, a + 1, e):
            return True
        return e + 1 < evens and visit(z, d - 1, a, e + 1)

    result = visit(carry, t, 0, 0)
    return result, nodes


def block_competitor(endpoint: int, target: F, cap: int) -> tuple[bool, int]:
    """Independent positive integer recursion, grouping even inverses."""
    nodes = 0

    def visit(y: int, a: int, e: int) -> bool:
        nonlocal nodes
        nodes += 1
        need(nodes <= 1000000, 'inverse recursion exhausted neither cap nor memory')
        if F(3**a, 2 ** (a + e)) > target:
            return True
        if a == cap or y % 3 == 0:
            return False
        h = 0 if y % 3 == 2 else 1
        while F(3**cap, 2 ** (cap + e + h)) > target:
            yy, rem = divmod(2 ** (h + 1) * y - 1, 3)
            need(rem == 0 and yy > 0, 'actual odd inverse guard')
            if visit(yy, a + 1, e + h):
                return True
            h += 2
        return False

    found = visit(endpoint, 0, 0)
    return found, nodes


def check_decoders_and_quotas() -> None:
    """Compare the optimized procedures with small exhaustive oracles."""
    for t in range(11):
        oracle = {}
        for bits in product('01', repeat=t):
            word = ''.join(bits)
            _, a, c = data(word)
            need((a, c) not in oracle, 'fixed-weight carry uniqueness')
            oracle[a, c] = word
            need(decode(t, a, c) == word, 'carry decoder against word oracle')
        for a, c in oracle:
            need(
                decode(t, a, c + 1) == oracle.get((a, c + 1)),
                'decoder shifted-carry negative control',
            )
    for n in range(1, 51):
        for cap in (2, 4, 6):
            target = F(9, 8)
            emax = 0
            while F(3**cap, 2 ** (cap + emax)) > target:
                emax += 1

            def brute(
                x: int,
                a: int,
                e: int,
                cap: int = cap,
                target: F = target,
                emax: int = emax,
            ) -> bool:
                if F(3**a, 2 ** (a + e)) > target:
                    return True
                odd = a < cap and x % 3 == 2 and brute((2 * x - 1) // 3, a + 1, e)
                return odd or (e < emax and brute(2 * x, a, e + 1))

            need(
                block_competitor(n, target, cap)[0] == brute(n, 0, 0),
                'compressed inverse recursion against uncompressed tree',
            )
    print('Decoder oracle through length 10 and 150 inverse comparisons checked.')


def check_ties_and_bridges(fixtures: dict) -> None:
    """Check the two neutral pairs and every declared paid bridge."""
    bridge_count = 0
    for row in fixtures['ties']:
        w, v, head = row['W'], row['V'], row['B']
        t, a, c = data(w)
        need((t, a) == (34, 22) and data(v)[:2] == (t, a), 'neutral word dimensions')
        need(data(v)[2] - c == 4 * 3**a, 'neutral carry identity')
        need(floor_ok(w) and floor_ok(v), 'both complete prefix floors')
        need(residue(w) == row['residue'], 'exact original binary cylinder')
        need(
            shadow_competitor(w) == (False, row['binary_nodes']),
            'exhaustive original-quota certificate',
        )
        n = original(w, 1)
        x = literal(n, w)
        need(literal(n - 4, v) == x, 'actual equal-price companion')
        need(
            block_competitor(x, F(3**a, 2**t), a) == (False, row['block_nodes']),
            'independent original-quota replay',
        )
        p, cycle, first = row['phase'], row['cycle'], row['laps']
        need(affine(head, p) == affine(w, 1), 'nonzero-reference head identity')
        need(affine(cycle, p) == p, 'native cycle identity')
        h, ell = cycle.count('1'), len(cycle)
        q = F(3**h, 2**ell)
        min_alpha = F(
            3**a * 2 ** (len(head) + first * ell),
            2**t * 3 ** (head.count('1') + first * h),
        )
        need(min_alpha < 1 <= min_alpha * q, 'first profitable native-cycle count')
        need(head.count('1') + first * h - a == row['guard'], 'exact ternary price')
        for guard in (row['guard'], row['guard'] + 1, row['guard'] + 3):
            n = original(w, guard)
            x = literal(n, w)
            need(n % 3**guard == 1, 'fixed original ternary guard')
            for laps in range(first, (a + guard - head.count('1')) // h + 1):
                vv = cycle * laps + head
                alpha = F(3**a * 2 ** len(vv), 2**t * 3 ** vv.count('1'))
                m = p + alpha * (n - 1)
                need(
                    m.denominator == 1 and 0 < m < n and alpha < 1,
                    'positive paid original contraction',
                )
                m = int(m)
                need(literal(m, vv) == x, 'literal full bridge')
                need(literal(n - 4, v) == x, 'same-original neutral companion')
                for coefficient, sign in ((3, -1), (5, 1)):
                    need(
                        affine(vv, m, coefficient, sign)
                        != affine(w, n, coefficient, sign),
                        'unchanged cousin contraction fails',
                    )
                bridge_count += 1
            to_one(x)
    need(bridge_count == 11, 'all declared bridge companion cases')
    print(
        'Two original-quota certificates, six originals and eleven paid bridges checked.'
    )


def check_denominator(fixtures: dict) -> None:
    """Regenerate the complete small-source reduction and sharp witness."""
    phases = fixtures['phases']
    need(len(phases) == len(set(phases)) == 15, 'specified phase set')
    for p in phases:
        x, seen = p, set()
        while x not in seen:
            need(x in phases, 'native negative phase closure')
            seen.add(x)
            x = step(x)
        need(x == p, 'each phase lies on its own cycle')
    table = []
    for m in range(1, 27):
        word = to_one(m)
        t, a = len(word), word.count('1')
        s = max(valuation(m - p, 3) for p in phases)
        table.append([m, t, a, 2 * a - t, s])
    need(
        table == fixtures['small_table'],
        'complete finite table for all smaller sources',
    )
    need(
        min(F(2) ** (-h) * F(3, 4) ** s for _, _, _, h, s in table) == F(9, 16),
        'exact extremum in multiplier coordinates',
    )
    need(
        2304 * F(3, 4) ** 26 == F(22876792454961, 17592186044416) > 1,
        'denominator exponent 26 is impossible',
    )
    need(
        2304 * F(3, 4) ** 27 == F(68630377364883, 70368744177664) < 1,
        'denominator exponent 27 crosses strict boundary',
    )
    row = fixtures['sharp']
    w, v, n, m, p = (row[k] for k in ('W', 'V', 'n', 'm', 'phase'))
    need(
        to_one(n) == w and (len(w), w.count('1')) == (70, 41),
        'original 27 complete future',
    )
    need(literal(n, w) == literal(m, v) == 1, 'sharp ordinary merge')
    alpha = F(3**29, 2**46)
    c = F(row['reference_numerator'], 3 ** row['reference_denominator_exponent'])
    need(
        c == n - F(m - p) / alpha and c.denominator == 3**27,
        'sharp reduced reference denominator',
    )
    need(affine(w, c) == affine(v, p), 'sharp formal reference identity')
    need(
        valuation(n - c, 2) == 47 and valuation(n - c, 3) == -27,
        'binary contact and complete ternary cost',
    )
    need(
        w.count('1') - 27 >= v.count('1'), 'sharp original odd quota pays all divisions'
    )
    residuals = (
        F(-947374066409089299057, 590295810358705651712),
        F(-622752717476661786013675503149, 590295810358705651712),
    )
    for (q, sign), residual in zip(((3, -1), (5, 1)), residuals, strict=True):
        need(
            affine(v, m, q, sign) - affine(w, n, q, sign) == residual != 0,
            'sharp contraction cousin residual',
        )
    for n, _, a, h, _ in table[1:]:
        r, alpha, p, offset = {
            -1: (a, F(1, 2), -10, 22),
            -2: (a + 1, F(1, 3), -1, 6),
            -3: (a + 1, F(1, 6), -10, 66),
            -4: (a + 2, F(1, 9), -1, 18),
        }[h]
        w, v, c = to_one(n), '10' * r, n - offset
        need(literal(n, w) == literal(1, v) == 1, 'smaller original common endpoint')
        need(
            F(3**a * 2 ** len(v), 2 ** len(w) * 3**r) == alpha < 1,
            'smaller original strict complete ratio',
        )
        need(affine(w, c) == affine(v, p), 'integer reference before source 27')
    print(
        'All-time denominator reduction, sharp rational witness, and minimal source checked.'
    )


def check_shortening_and_roots(fixtures: dict) -> None:
    """Replay the strict shortening and finite terminal-root fixtures."""
    row = fixtures['shortening']
    w, v, u = (row[k] for k in ('W', 'V', 'U'))
    need(data(w) == (34, 22, 36621226265), 'shortening original carry')
    need(data(v) == (34, 22, 162145464701), 'shortening neutral carry')
    need(data(u) == (27, 18, 1203200269), 'shortening strict carry')
    need(data(v)[2] - data(w)[2] == 4 * 3**22, 'shortening neutral equation')
    need(data(w)[2] == 128 * data(u)[2] - 303 * 3**18, 'shortening strict equation')
    r = residue(w)
    need(r == 15231450879, 'shortening binary residue')
    for lift in range(12):
        n = r + lift * 2**34
        m, rem = divmod(81 * n - 303, 128)
        need(rem == 0 and 0 < m < n - 4 < n, 'shortening original integrality')
        x = literal(n, w)
        need(literal(n - 4, v) == literal(m, u) == x, 'three literal histories')
        for q, sign in ((3, -1), (5, 1)):
            need(
                affine(w, n, q, sign) != affine(u, m, q, sign), 'strict cousin failure'
            )
            need(
                affine(w, n, q, sign) != affine(v, n - 4, q, sign),
                'neutral cousin failure',
            )
        to_one(x)
    for r in range(2, 9):
        height = 3 ** (r - 1)
        x = 2**height
        need(valuation(x + 1, 3) == r, 'terminal family exact odd-prime guard')
        b = 2**r * (x + 1) // 3**r - 1
        need(b > 0 and literal(b, '1' * r) == x, 'terminal family ordinary original')
        need(valuation(b + 1, 2) == r, 'terminal family exact initial odd run')
    for r, expected in ((2, 3), (3, 151)):
        x = 2 ** (3 ** (r - 1))
        b = 2**r * (x + 1) // 3**r - 1
        candidates = []
        for n in range(1, b + 1):
            y, a, word = n, 0, ''
            for t in range(len(to_one(n)) + 1):
                if y == x:
                    candidates.append((F(3**a, 2**t), n, word))
                bit = y % 2
                a += bit
                word += str(bit)
                y = step(y)
        best = max(gain for gain, _, _ in candidates)
        root = min(n for gain, n, _ in candidates if gain == best)
        need(
            root == expected and best >= F(3, 2) ** r,
            'complete small terminal maximizer',
        )
        need(
            all(
                floor_ok(word)
                for gain, n, word in candidates
                if gain == best and n == root
            ),
            'terminal maximizer complete prefix floors',
        )
    print('Twelve complete shortenings and terminal-root arithmetic checked.')


def main() -> int:
    """Run every declared obligation and return the checker verdict."""
    evidence_parser(__doc__, quick=False).parse_args()
    fixtures = json.loads((HERE / 'assets/words.json').read_text())
    check_decoders_and_quotas()
    check_ties_and_bridges(fixtures)
    check_denominator(fixtures)
    check_shortening_and_roots(fixtures)
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
