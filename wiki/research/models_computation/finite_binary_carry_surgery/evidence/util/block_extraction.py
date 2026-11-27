"""Exact rotation, cancelling-defect and terminal-bridge transfers."""

from __future__ import annotations

from fractions import Fraction
from itertools import product
from math import gcd
from random import Random

from tools import Checker


def require(condition: bool, label: str) -> None:
    """Keep mathematical obligations active under optimization."""
    if not condition:
        raise RuntimeError(label)


def data(word: tuple[int, ...]) -> tuple[int, int, int]:
    """Return the unit-offset affine numerator data."""
    a, b, q = (1, 0, 1)
    for bit in word:
        a, b, q = ((1 + 2 * bit) * a, (1 + 2 * bit) * b + bit * q, 2 * q)
    return (a, b, q)


def phases(word: tuple[int, ...], offset: int = 1) -> list[Fraction]:
    """Decode every rational phase and require exact cyclic closure."""
    a, b, q = data(word)
    x = Fraction(offset * b, q - a)
    result = []
    for bit in word:
        result.append(x)
        x = ((1 + 2 * bit) * x + offset * bit) / 2
    require(x == result[0], 'affine closure')
    return result


def rotate(word: tuple[int, ...], cut: int) -> tuple[int, ...]:
    """Rotate a displayed binary word."""
    return word[cut:] + word[:cut]


def orbit(offset: int, start: int, multiplier: int = 3) -> list[int]:
    """Reconstruct a literal integer cycle from its supplied first label."""
    values, seen = ([], set())
    x = start
    while x not in seen:
        values.append(x)
        seen.add(x)
        x = x // 2 if x % 2 == 0 else (multiplier * x + offset) // 2
        require(len(values) < 10000, 'fixture closed within 10000')
    require(x == start, 'fixture starts on cycle')
    return values


def cycles_below(offset: int, bound: int) -> list[list[int]]:
    """Exhaust every positive shortcut state below the exclusive bound."""
    done = bytearray(bound)
    cycles = []
    for initial in range(1, bound):
        if done[initial]:
            continue
        path, index = ([], {})
        x = initial
        while x < bound and (not done[x]):
            index[x] = len(path)
            path.append(x)
            done[x] = 1
            x = x // 2 if x % 2 == 0 else (3 * x + offset) // 2
        if x in index:
            cycle = path[index[x] :]
            j = cycle.index(min(cycle))
            cycles.append(cycle[j:] + cycle[:j])
    return sorted(cycles, key=max)


def block_splits(
    word: tuple[int, ...],
) -> list[tuple[int, int, tuple[int, ...], int, int]]:
    """Exhaust cyclic partitions into rotations of a shorter common block."""
    p, k = (len(word), sum(word))
    answer = []
    for copies in range(2, gcd(p, k) + 1):
        if p % copies or k % copies:
            continue
        length = p // copies
        for cut in range(p):
            w = rotate(word, cut)
            base = w[:length]
            rotations = {rotate(base, j): j for j in range(length)}
            blocks = [w[j : j + length] for j in range(0, p, length)]
            if all(block in rotations for block in blocks):
                a, _, q = data(base)
                d = q - a
                if d == 1:
                    lam, lgcd = (0, 1)
                else:
                    ts = [rotations[block] for block in blocks]
                    lam = (
                        sum(
                            pow(3, sum(base[:t]), d) * pow(pow(2, -1, d), t, d)
                            for t in ts
                        )
                        % d
                    )
                    lgcd = gcd(lam, d)
                answer.append((copies, cut, base, lam, lgcd))
    return answer


def rotation_checks() -> None:
    """Check the divisor controls and complete declared rotation classes."""
    dp, d = (2**5 - 3**3, 2**13 - 3**7)
    delta = 13 * 3 - 5 * 7
    require((dp, d, delta, d % dp) == (5, 6005, 4, 0), 'nonparallel full divisor')
    fixtures = [(71, 3985, 52174), (149, 667, 11596), (991, 6481, 53756)]
    for offset, start, maximum in fixtures:
        cycle = orbit(offset, start)
        require(max(cycle) == maximum, 'control maximum')
        require(min(cycle) >= 3 * offset, 'control normalized minimum')
        below = cycles_below(offset, maximum)
        require(
            all(2 * sum(x & 1 for x in c) == len(c) for c in below),
            'all smaller cycles have zero weight',
        )
        if offset in (149, 991):
            require(below == [[offset, 2 * offset]], 'only scaled terminal below')
        word = tuple(x & 1 for x in cycle)
        require(phases(word, offset) == cycle, 'word retains actual source')
        require(not block_splits(word), 'complete rotation-block decomposition failure')
    tested = strict = integral_transfers = 0
    examples = []
    for length in range(2, 9):
        for u in product((0, 1), repeat=length):
            a, b, q = data(u)
            if not (b > 0 and q > a):
                continue
            du = q - a
            pu = phases(u)
            for cut in range(1, length):
                v = rotate(u, cut)
                w = u + v
                pw = phases(w)
                same = pu[0] == pu[cut]
                require(
                    max(pw) == max(pu) if same else max(pw) > max(pu),
                    'rotation-block maximum descent',
                )
                aw, bw, qw = data(w)
                dw = qw - aw
                offset = dw // gcd(bw, dw)
                lam = (
                    (1 + pow(3, sum(u[:cut]), du) * pow(pow(2, -1, du), cut, du)) % du
                    if du > 1
                    else 0
                )
                if gcd(lam, du) == 1:
                    require(
                        offset * b % du == 0, 'base integral at unchanged source offset'
                    )
                    integral_transfers += 1
                    if not same and 2 * sum(u) > length and (len(examples) < 8):
                        examples.append(
                            (u, cut, offset, max(pu) * offset, max(pw) * offset, du, dw)
                        )
                tested += 1
                strict += not same
    require((tested, strict) == (2457, 2434), 'complete rotation-pair coverage')
    rng = Random(5216)
    count = 0
    for _ in range(1500):
        u = tuple(rng.randrange(2) for _ in range(rng.randrange(2, 15)))
        a, b, q = data(u)
        if not (b > 0 and q > a):
            continue
        cuts = [rng.randrange(len(u)) for _ in range(rng.randrange(2, 8))]
        w = sum((rotate(u, cut) for cut in cuts), ())
        pu, pw = (phases(u), phases(w))
        same = len({pu[cut] for cut in cuts}) == 1
        require(
            max(pw) == max(pu) if same else max(pw) > max(pu), 'many rotation height'
        )
        count += 1
    require(count == 1079, 'deterministic multiblock comparison coverage')


def denominator(word: tuple[int, ...]) -> int:
    """Return the reduced positive unit denominator of a fixed word."""
    a, b, q = data(word)
    return (q - a) // gcd(q - a, b)


def check_literal(word: tuple[int, ...], offset: int) -> tuple[int, ...]:
    """Require every decoded phase to be positive, integral and correctly paritied."""
    values = phases(word, offset)
    require(all(x.denominator == 1 and x > 0 for x in values), 'positive integers')
    require(tuple(int(x) & 1 for x in values) == word, 'literal parity')
    return tuple(map(int, values))


def cancelling_defects() -> None:
    """Exhaust the prescribed opposite-swap pairs through base length nine."""
    seen, examples = (set(), [])
    candidates = transferred = 0
    for length in range(3, 10):
        for word in product((0, 1), repeat=length):
            a, _, q = data(word)
            if 2 * sum(word) <= length or a >= q:
                continue
            u = min(rotate(word, j) for j in range(length))
            if u in seen:
                continue
            seen.add(u)
            pu = phases(u)
            u = rotate(u, pu.index(min(pu)))
            pu = phases(u)
            a, b, q = data(u)
            d = q - a
            inv2 = pow(2, -1, d)
            modifications = {}
            rotations = {rotate(u, j) for j in range(length)}
            for cut in range(length):
                v = rotate(u, cut)
                _, base_b, _ = data(v)
                lam = pow(3, sum(u[:cut]), d) * pow(inv2, cut, d) % d
                for pos in range(length - 1):
                    if v[pos] == v[pos + 1]:
                        continue
                    vnew = (*v[:pos], v[pos + 1], v[pos], *v[pos + 2 :])
                    if vnew in rotations:
                        continue
                    _, bnew, _ = data(vnew)
                    delta = bnew - base_b
                    modifications.setdefault(delta, []).append(
                        (cut, pos, vnew, bnew, lam)
                    )
            for delta, left in modifications.items():
                if delta <= 0:
                    continue
                for rec1 in left:
                    for rec2 in modifications.get(-delta, []):
                        t1, pos1, v1, b1, l1 = rec1
                        t2, pos2, v2, b2, l2 = rec2
                        candidates += 1
                        if min(b1, b2) < b:
                            continue
                        lam = (1 + l1 + l2) % d
                        if gcd(lam, d) != 1:
                            continue
                        w = u + v1 + v2
                        _, bw, _ = data(w)
                        require(
                            (bw - a**2 * lam * b) % d == 0, 'defect transfer residue'
                        )
                        offset = denominator(w)
                        require(offset * b % d == 0, 'defect transfer integrality')
                        cu, cw = (check_literal(u, offset), check_literal(w, offset))
                        require(
                            max(cu) < max(cw),
                            'exact minimum block forces strict height',
                        )
                        require(
                            any(v not in rotations for v in (v1, v2)),
                            'genuine defect enlargement',
                        )
                        transferred += 1
                        examples.append(
                            (
                                offset,
                                u,
                                (t1, pos1, t2, pos2),
                                delta,
                                lam,
                                d,
                                max(cu),
                                max(cw),
                                v1,
                                v2,
                                cw,
                            )
                        )
    require(
        (candidates, transferred) == (574, 545), 'complete cancelling-defect coverage'
    )
    examples.sort()
    require(examples, 'a genuine non-rotation-block repair exists')


def terminal_bridge() -> None:
    """Check the nonproportional bridge with its complete source and output."""
    u = (0, 0, 1, 1, 1)
    a, b, q = data(u)
    d = q - a
    repetitions, terminal_pairs = (7, 4)
    w = u * repetitions + (1, 0) * terminal_pairs
    aw, bw, qw = data(w)
    dw = qw - aw
    require(
        (4**terminal_pairs - 3**terminal_pairs) % d == 0,
        'bridge annihilates offset term',
    )
    require(dw % d == 0, 'nonparallel divisor transfer')
    c = pow(3, terminal_pairs, d) * repetitions * pow(a, repetitions - 1, d) % d
    require(gcd(c, d) == 1, 'unit bridge coefficient')
    require((bw - c * b) % d == 0, 'bridge source residue')
    offset = denominator(w)
    cu, cw = (check_literal(u, offset), check_literal(w, offset))
    require(max(cu) < max(cw), 'high terminal bridge strict maximum descent')
    pu = phases(u)
    lam = Fraction(a, q) ** repetitions
    mu = Fraction(3, 4) ** terminal_pairs
    y = 1 + (1 - lam) * (pu[0] - 1) / (1 - mu * lam)
    peak = (3 * y + 1) / 2
    require(cw[len(u) * repetitions] == offset * y, 'bridge entry')
    require(cw[len(u) * repetitions + 1] == offset * peak, 'bridge first peak')
    require(peak > max(pu), 'bridge height witness')


def common_modulus_test() -> None:
    """Distinguish the vacuous common modulus from the full control divisors."""
    d = 2**42 - 3**26
    common = 25 * 502829
    numerators = []
    for offset, initial in [(149, 667), (991, 6481)]:
        w = tuple(x & 1 for x in orbit(offset, initial))
        _, b, _ = data(w)
        require(gcd(b, d) == d // offset, 'primitive perfect control denominator')
        require(b % common == 0, 'common-modulus proposed test is zero equals zero')
        numerators.append(b)
    require(
        gcd(numerators[0], d) != gcd(numerators[1], d),
        'full-modulus unit relation impossible',
    )


def carry_check(values: list[int], multiplier: int, offset: int) -> int:
    """Check each literal binary tile and the zero high boundary."""
    width = max(values).bit_length() + abs(offset).bit_length() + 2
    count = 0
    for index, value in enumerate(values):
        nxt = values[(index + 1) % len(values)]
        e = value & 1
        a = multiplier if e else 1
        carry = offset * e
        for j in range(width):
            bit = value >> j & 1
            nextbit = nxt >> j - 1 & 1 if j else 0
            rhs = a * bit + carry - nextbit
            require(rhs % 2 == 0, 'literal carry tile')
            carry = rhs // 2
            count += 1
        require(carry == 0 and value >> width == 0, 'actual zero high boundary')
    return count


def boundary_checks() -> None:
    """Replay native, nonunit-transfer, defect and rational-tail controls."""
    checks = 0
    for multiplier, offset, start in [
        (3, 1, 1),
        (3, -1, 5),
        (3, -1, 17),
        (5, 1, 13),
        (5, 1, 17),
        (3, 5, 19),
        (3, 7, 5),
    ]:
        values = orbit(offset, start, multiplier)
        checks += carry_check(values, multiplier, offset)
    u = (0, 0, 1, 1, 1)
    w = u + rotate(u, 2)
    a, b, q = data(w)
    offset = (q - a) // gcd(q - a, b)
    require(offset == 59, 'nonunit fixture offset')
    source = phases(w, offset)
    base = phases(u, offset)
    require(all(x.denominator == 1 for x in source), 'nonunit source integral')
    require(any(x.denominator != 1 for x in base), 'nonunit base nonintegral')
    checks += carry_check(list(map(int, source)), 3, offset)
    u = (1, 1, 0, 1, 0)
    w = (*u, 1, 1, 0, 0, 1, 0, 1, 1, 1, 0)
    offset = 13085
    source, output = (phases(w, offset), phases(u, offset))
    require(max(source) == 201898 and max(output) == 151786, 'defect heights')
    for values in [source, output]:
        require(all(x.denominator == 1 for x in values), 'fixture integrality')
        checks += carry_check(list(map(int, values)), 3, offset)
    for offset, start in [(5, 19), (7, 5)]:
        values = [Fraction(x, offset) for x in orbit(offset, start)]
        for width in (8, 16, 32):
            modulus = 2**width
            truncated = [
                x.numerator * pow(x.denominator, -1, modulus) % modulus for x in values
            ]
            residuals = [
                (3 if n & 1 else 1) * n + (n & 1) - 2 * truncated[(i + 1) % len(values)]
                for i, n in enumerate(truncated)
            ]
            require(all(r % modulus == 0 for r in residuals), 'low-column agreement')
            require(any(r != 0 for r in residuals), 'finite zero boundary fails')


def run_checks(checker: Checker) -> None:
    """Run the complete declared block-extraction evidence."""
    rotation_checks()
    cancelling_defects()
    terminal_bridge()
    common_modulus_test()
    boundary_checks()
    checker.check(
        'rotation and defect extraction, terminal bridge, literal boundaries', True
    )
