"""Exact full-conductor reset counts, cyclic peak bounds and failed subfamilies."""

from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, prod
from pathlib import Path
import json

from tools import Checker

CHECK = Checker(quiet=True)


def need(condition, label):
    if not CHECK.check(label, bool(condition)):
        raise ArithmeticError(label)


def carry(w, m=3):
    rho, power = 0, 1
    for a in w:
        rho = m * rho + power
        power <<= a
    return rho


def determinant(w, m=3):
    return (1 << sum(w)) - m ** len(w)


def period(w):
    return next(p for p in range(1, len(w) + 1)
                if len(w) % p == 0 and w == w[:p] * (len(w) // p))


def cycle(w, m=3, b=1):
    x = start = F(b * carry(w, m), determinant(w, m))
    phases = []
    for a in w:
        phases.append(x)
        z = m * x + b
        need(z.numerator != 0 and z.denominator % 2, 'nonzero odd-denominator edge')
        numerator = abs(z.numerator)
        need((numerator & -numerator) == 1 << a, 'literal valuation')
        x = z / (1 << a)
    need(x == start, 'complete last-to-first return')
    return phases


def source(rs):
    return sum(((1, 1) + (2, 1) * (r - 1) + (3,) for r in rs), ())


def binary(rs):
    return sum(((1, 2) * r + (2,) for r in rs), ())


def weights(rs):
    total, count = sum(rs), len(rs)
    prefix = 0
    out = []
    for j, r in enumerate(rs):
        prefix += r
        out.append((1 << (3 * prefix + 2 * j))
                   * 3 ** (2 * (total - prefix) + count - 1 - j))
    return out


def peaks(rs):
    phases = cycle(binary(rs))
    out, cursor = [], 0
    for r in rs:
        cursor += 2 * r
        out.append(phases[cursor] + 5)
        cursor += 1
    return out


def moved(rs, ds):
    return tuple(r + ds[i] - ds[(i - 1) % len(rs)] for i, r in enumerate(rs))


def check_move(rs, ds):
    ts = moved(rs, ds)
    need(min(ts) >= 0, 'nonnegative target runs')
    u, w, v = source(rs), binary(rs), binary(ts)
    d = determinant(u)
    g = gcd(d, carry(u))
    bs = weights(rs)
    need(9 * carry(u) == 7 * carry(w) + 2 * d, 'aligned source identity')
    need(carry(w) + 5 * d == 6 * sum(bs), 'centered source identity')
    need(7 * sum(bs) % g == 0, 'source seven-torsion constraint')
    centered = 6 * F(9, 8) ** ds[-1] * sum(
        b * F(8, 9) ** shift for b, shift in zip(bs, ds)
    )
    need(carry(v) + 5 * d == centered, 'full displaced carry identity')
    residue = sum(b * pow(8 * pow(9, -1, g), shift, g)
                  for b, shift in zip(bs, ds)) % g
    need((carry(v) % g == 0) == (residue == 0), 'one joint full-G condition')
    xs, ys = cycle(u), cycle(v)
    old, new = peaks(rs), peaks(ts)
    need(all(y <= F(9, 8) ** shift * x for y, shift, x in zip(new, ds, old)),
         'cyclic positive-forcing comparison')
    need(min(ys) > 1, 'positive nontrivial complete target')
    guard = all(F(9, 8) ** shift * x < F(7, 6) * max(old)
                for shift, x in zip(ds, old))
    if guard:
        need(max(ys) < max(xs), 'height-guarded strict maximum descent')
        if period(u) == len(u):
            need((period(v), max(ys)) < (len(u), max(xs)), 'original primitive rank')
    if max(ds) <= 1:
        need(guard, 'binary choices satisfy every height guard')
        need(max(ys) + 7 <= F(27, 28) * (max(xs) + 7), 'binary 27/28 bound')
        selected = sum(b for b, shift in zip(bs, ds) if shift)
        need((residue == 0) == ((selected - 2 * sum(bs)) % g == 0),
             'binary source-conditioned subset equation')
    if residue == 0:
        need((d // g) % ys[0].denominator == 0, 'full conductor divisibility')
    return residue, guard


def joint_count(rs, cap):
    """Count every height-allowed vector up to cap, with its cyclic seam."""
    n = len(rs)
    old = peaks(rs)
    cut = (max(range(n), key=lambda i: old[i]) + 1) % n
    rs = rs[cut:] + rs[:cut]
    old = peaks(rs)
    u = source(rs)
    g = gcd(carry(u), determinant(u))
    allowed = [tuple(d for d in range(cap + 1)
                     if F(9, 8) ** d * y < F(7, 6) * max(old)) for y in old]
    bs = weights(rs)
    factor = 8 * pow(9, -1, g) % g
    total, witness = 0, None
    for boundary in allowed[-1]:
        states = {(boundary, 0): (1, 0)}
        for j, (r, choices, b) in enumerate(zip(rs, allowed, bs)):
            new = {}
            for d in choices:
                if j == n - 1 and d != boundary:
                    continue
                shift = b * pow(factor, d, g) % g
                for (prev, residue), (count, code) in states.items():
                    if r + d - prev < 0:
                        continue
                    key = d, (residue + shift) % g
                    old_state = new.get(key)
                    new[key] = ((count, code * (cap + 1) + d) if old_state is None
                                else (old_state[0] + count, old_state[1]))
            states = new
        result = states.get((boundary, 0))
        if result is None:
            continue
        total += result[0]
        if witness is None:
            code, ds = result[1], []
            for _ in rs:
                code, d = divmod(code, cap + 1)
                ds.append(d)
            witness = tuple(reversed(ds))
    if witness is not None:
        residue, guard = check_move(rs, witness)
        need(residue == 0 and guard, 'count witness satisfies every certificate')
    return total, rs, witness


def identities():
    inputs = 0
    for n in range(1, 4):
        for rs in product(range(1, 4), repeat=n):
            if determinant(source(rs)) <= 0:
                continue
            for ds in product(range(4), repeat=n):
                if min(moved(rs, ds)) < 0:
                    continue
                check_move(rs, ds)
                inputs += 1
            # Compare the transfer recurrence with independently enumerated vectors.
            for cap in (1, 2):
                direct = sum(
                    check_move(rs, ds) == (0, True)
                    for ds in product(range(cap + 1), repeat=n)
                    if min(moved(rs, ds)) >= 0
                )
                counted, _, _ = joint_count(rs, cap)
                need(counted == direct, 'complete transfer count versus enumeration')
    return inputs


def retained_sources():
    payload = json.loads((Path(__file__).parent / 'assets/sources.json').read_text())
    failures = 0
    high = None
    for rr in payload['sources']:
        rs = tuple(rr)
        u = source(rs)
        d, rho = determinant(u), carry(u)
        g = gcd(d, rho)
        need(period(u) == len(u), 'retained primitive source')
        need(0 < g < d and carry(binary(rs)) % g != 0, 'singular rational source')
        count, _, _ = joint_count(rs, 1)
        if count:
            continue
        failures += 1
        repaired, rotated, ds = joint_count(rs, 2)
        need(repaired > 0, 'complete guarded three-choice repair count is positive')
        if g == 215663:
            need((len(u), sum(u)) == (94, 149) and gcd(len(u), sum(u)) == 1,
                 'coprime primitive totals')
            need(min(cycle(u)) > 1000, 'high-floor binary failure')
            need(repaired == 54, 'exact high-floor repaired count')
            high = dict(G=g, binary_count=count, guarded_count=repaired,
                        runs=rotated, displacements=ds)
    need(len(payload['sources']) == 109 and failures == payload['binary_failures'] == 21,
         'retained source coverage and complete binary failures')
    need(high is not None, 'high-floor full-modulus witness retained')
    return high


def b_word(ss, choices=None):
    if choices is None:
        return sum(((1,) * s + (2, 2) for s in ss), ())
    return sum(((1,) * s + ((3, 1) if choices >> i & 1 else (1, 3))
                for i, s in enumerate(ss)), ())


def smaller_dictionary_guards():
    """Independent-prime success and local-rotation closure do not ensure rank."""
    ss = (0, 0, 1, 2, 1, 2)
    u = b_word(ss)
    g = gcd(carry(u), determinant(u))
    need(g == 35 and period(u) == len(u), 'small coupled-prime source')
    counts = [sum(carry(b_word(ss, mask)) % modulus == 0 for mask in range(64))
              for modulus in (5, 7, 35)]
    need(counts == [20, 7, 0], 'separate primes close but the joint modulus does not')
    cases = ((ss, 576, 21, 1), ((0, 0, 0, 0, 1, 1, 2, 2), 2304, 5, 0))
    for ss, expected_total, expected_closed, expected_lower in cases:
        u = b_word(ss)
        g = gcd(carry(u), determinant(u))
        rank = period(u), max(cycle(u))
        choices = [tuple((1,) * j + (3,) + (1,) * (s + 1 - j)
                         for j in range(s + 2)) for s in ss]
        need(prod(map(len, choices)) == expected_total, 'complete local rotation family')
        closed = lower = 0
        for units in product(*choices):
            v = sum(units, ())
            if carry(v) % g:
                continue
            closed += 1
            lower += (period(v), max(cycle(v))) < rank
        need((closed, lower) == (expected_closed, expected_lower),
             'local rotation closure and original-rank counts')
    # Every placement of eight threes among 22 positions repairs the latter scope.
    closed = lower = 0
    for at in combinations(range(22), 8):
        v = [1] * 22
        for j in at:
            v[j] = 3
        v = tuple(v)
        if carry(v) % 343:
            continue
        closed += 1
        lower += (period(v), max(cycle(v))) < rank
    need((closed, lower) == (1188, 330), 'complete cross-boundary placement repair')


def controls():
    cases = ((3, -1, 5, (1, 2)), (3, -1, 17, (1, 1, 1, 2, 1, 1, 4)),
             (5, 1, 13, (1, 1, 5)), (5, 1, 17, (1, 3, 3)),
             (3, 1, -1, (1,)), (3, 1, -5, (1, 2)),
             (3, 1, -17, (1, 1, 1, 2, 1, 1, 4)),
             (3, 59, 217, (1, 2, 1, 2, 1, 3)))
    for m, b, start, w in cases:
        xs = cycle(w, m, b)
        need(xs[0] == start and all(x.denominator == 1 for x in xs),
             'native ordinary signed or multiplier control')
        if (m == 3 and b < 0) or start < 0:
            need(determinant(w, m) < 0, 'signed controls fail positive-D hypothesis')
        if b == 59:
            need(sum(a == 3 for a in w) == 1 and len(w) % 2 == 0,
                 'offset-59 word is not a cyclic V word')
    v1, w1 = source((1,)), binary((1,))
    need(9 * carry(v1, 5) != 7 * carry(w1, 5) + 2 * determinant(v1, 5),
         'native five multiplier does not have the claimed dictionary')


def main():
    tested = identities()
    high = retained_sources()
    smaller_dictionary_guards()
    controls()
    print(json.dumps(dict(identity_vectors=tested, retained_primitive_sources=109,
                          binary_failures_repaired=21, high_floor_witness=high), indent=2))
    return CHECK.finish()


if __name__ == '__main__':
    raise SystemExit(main())
