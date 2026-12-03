"""End-to-end check of the construction of claim L13549 at small (b, N, q).

The stated parameters are replaced by small ones: L = 2*3^(b+1), A = L + 1,
d = 2N, K = N*A, H = q + d. Two routes are compared.

Route A (forward, modular): every word (a_1..a_N) is pushed through
F_(a_N) o ... o F_(a_1) modulo 3^H from a unit lift of y.
Route B (inverse, integer): from the integer x, inverse steps I_e are applied
one at a time in exact integer arithmetic, keeping only integral values.
The routes share no arithmetic beyond the definitions of the claim.

Exact integer arithmetic throughout, except two floating-point checks that
compare complex sums to 1e-9: the factor values of part 3, whose exact
counterpart is the uniformity count beside them, and the factorization of
part 4.
"""
import cmath
import random
from fractions import Fraction as Fr

random.seed(13549)


def check(condition, label):
    if not condition:
        raise SystemExit(f'FAIL: {label}')


def unit_list(h):
    return [r for r in range(3 ** h) if r % 3]


def inverse_step(x, e):
    """I_e(x) = (2^e x - 1)/3 if it is an integer, else None."""
    numerator = (x << e) - 1
    return numerator // 3 if numerator % 3 == 0 else None


def v2(n):
    return (n & -n).bit_length() - 1


def conductor(u, big_h):
    """Conductor of the character r -> e(u r / 3^H), 0 for u = 0."""
    u %= 3 ** big_h
    if u == 0:
        return 0
    s = 0
    while u % 3 == 0:
        u //= 3
        s += 1
    return big_h - s


# 1. 2 generates the units modulo 3^h, with order 2*3^(h-1).
for h in range(1, 13):
    m, order = 3 ** h, 2 * 3 ** (h - 1)
    check(pow(2, order, m) == 1 and pow(2, order // 2, m) != 1 and (h == 1 or pow(2, order // 3, m) != 1),
          f'order of 2 mod 3^{h}')
print('ok  ord(2 mod 3^h) = 2*3^(h-1) for h = 1..12')

# 2. Block algebra over the rationals, labels in [1, L], small L.
for b in range(0, 3):
    L = 2 * 3 ** (b + 1)
    A = L + 1
    for a in range(1, L + 1):
        for _ in range(3):
            x = Fr(random.randint(-10 ** 6, 10 ** 6), random.choice([1, 3, 7, 2 ** 5]))
            first = (2 ** (A - a) * x - 1) / 3
            second = (2 ** a * first - 1) / 3
            check(second == (2 ** A * x - 2 ** a - 3) / 9, 'block formula')
            check((9 * second + 2 ** a + 3) / 2 ** A == x, 'F_a inverts the block')
        check(1 <= A - a <= L, 'both valuations in [1, L]')
print('ok  I_a(I_(A-a)(x)) = (2^A x - 2^a - 3)/9 and F_a inverts it, b = 0..2')

# 3. Factor values: the labels' powers of 2 are uniform on units mod 3^h exactly for 2 <= h <= b+2.
for b in range(0, 4):
    L = 2 * 3 ** (b + 1)
    for h in range(1, b + 5):
        m = 3 ** h
        counts = {}
        for a in range(1, L + 1):
            counts[pow(2, a, m)] = counts.get(pow(2, a, m), 0) + 1
        uniform = set(counts) == set(unit_list(h)) and len(set(counts.values())) == 1
        if h == 1:
            check(counts == {1: L // 2, 2: L // 2}, 'phi_1 = -1/2')
        else:
            check(uniform == (h <= b + 2), f'uniformity at b={b}, h={h}')
        # The factor including the added 3, numerically, at the first 60 units u.
        if h <= b + 2:
            worst = max(abs(sum(cmath.exp(2j * cmath.pi * u * (pow(2, a, m) + 3) / m) for a in range(1, L + 1)) / L
                            - (-0.5 if h == 1 else 0.0)) for u in unit_list(h)[:60])
            check(worst < 1e-9, f'factor value at b={b}, h={h}')
print('ok  phi_1(u) = -1/2 and phi_h(u) = 0 for 2 <= h <= b+2, not uniform at h = b+3; b = 0..3')


def forward_table(b, n_blocks, big_h, start):
    """Route A: map residue mod 3^H -> list of words (a_1..a_N) with F_w(start) = residue."""
    L = 2 * 3 ** (b + 1)
    A = L + 1
    m = 3 ** big_h
    inv = pow(2 ** A, -1, m)
    layer = {(): start % m}
    for _ in range(n_blocks):
        layer = {w + (a,): inv * (9 * z + pow(2, a, m) + 3) % m for w, z in layer.items() for a in range(1, L + 1)}
    table = {}
    for w, z in layer.items():
        table.setdefault(z, []).append(w)
    return table


def inverse_words(b, n_blocks, x):
    """Route B: all words legal from x, as (a_1..a_N) -> list of states x_0..x_d."""
    L = 2 * 3 ** (b + 1)
    A = L + 1
    found = {}

    def walk(state_path, labels):
        if len(labels) == n_blocks:
            found[tuple(reversed(labels))] = state_path
            return
        here = state_path[-1]
        for a in range(1, L + 1):
            middle = inverse_step(here, A - a)
            if middle is None:
                continue
            after = inverse_step(middle, a)
            if after is None:
                continue
            walk(state_path + [middle, after], labels + [a])

    walk([x], [])
    return found


def collatz(n):
    return n // 2 if n % 2 == 0 else 3 * n + 1


def syracuse(n):
    n = 3 * n + 1
    return n >> v2(n)


def audit_word(b, n_blocks, q, x, y, word, states):
    """Check every assertion of clause (b) on one word and its states."""
    L = 2 * 3 ** (b + 1)
    A = L + 1
    d, K = 2 * n_blocks, n_blocks * A
    valuations = []
    for a in reversed(word):
        valuations += [A - a, a]
    check(len(valuations) == d and sum(valuations) == K and all(1 <= e <= L for e in valuations), 'valuations')
    check(states[0] == x and len(states) == d + 1, 'path length')
    for i in range(1, d + 1):
        check(3 * states[i] + 1 == (states[i - 1] << valuations[i - 1]), 'x_i = I_(e_i)(x_(i-1))')
        check(states[i] > 0 and states[i] % 2 == 1 and states[i] % 3 != 0, 'positive odd unit')
    check(states[d] % 3 ** q == y, 'x_d = y mod 3^q')
    n, first = states[d], None
    for t in range(1, K + d + 1):
        n = collatz(n)
        if n == x and first is None:
            first = t
    check(n == x, 'C^(K+d)(x_d) = x')
    s, total = states[d], 0
    for _ in range(d):
        t3 = 3 * s + 1
        total += v2(t3)
        s = syracuse(s)
    check(s == x >> v2(x) and total == K + v2(x), 'S^d(x_d) = odd part of x, total valuation K + v_2(x)')
    return first


CASES = [(0, 1, 1), (0, 2, 1), (1, 1, 1), (1, 2, 1), (1, 2, 2), (1, 3, 1), (1, 3, 2), (2, 2, 1), (2, 2, 2), (2, 3, 1)]
ROOTS = [1, 2, 4, 5, 7, 8, 10, 11, 13, 16, 20, 25, 32, 64, 97, 128, 1000, 27 * 37 + 1, 2 ** 20 + 1, 3 ** 15 + 1]
ROOTS = [x for x in ROOTS if x % 3]

print(f'{"b":>2} {"N":>2} {"q":>2} {"H":>2} {"2N+b":>4} {"words":>7} {"min count":>9} {"L^N/3^H":>9} '
      f'{"(a) holds":>9} {"unif. to":>8} {"pairs":>6} {"pairs w/o word":>14} {"early hits":>10}')
for b, n_blocks, q in CASES:
    L = 2 * 3 ** (b + 1)
    A = L + 1
    d, big_h = 2 * n_blocks, q + 2 * n_blocks
    m = 3 ** big_h
    # Route A from several unit starts z, including lifts of every unit y mod 3^q.
    starts = unit_list(big_h) if big_h <= 4 else sorted(set([1, m - 1] + random.sample(unit_list(big_h), 6)))
    least = None
    uniform_to = None
    for z in starts:
        table = forward_table(b, n_blocks, big_h, z)
        least_here = min(len(table.get(r, [])) for r in unit_list(big_h))
        least = least_here if least is None else min(least, least_here)
        # Largest c such that the law projected mod 3^c is uniform on units.
        reach = 0
        for c in range(1, big_h + 1):
            projected = {}
            for r, words in table.items():
                projected[r % 3 ** c] = projected.get(r % 3 ** c, 0) + len(words)
            if set(projected) == set(unit_list(c)) and len(set(projected.values())) == 1:
                reach = c
            else:
                break
        uniform_to = reach if uniform_to is None else min(uniform_to, reach)
    if b >= 1:
        check(uniform_to >= min(big_h, 2 * n_blocks + b), f'Fourier equality through conductor 2N+b at {(b, n_blocks, q)}')
    else:
        # b = 0: odd conductors meet no factor in [2, b+2] = {2}, so equality must stop below 3.
        check(uniform_to < 3 or min(big_h, 2 * n_blocks + b) < 3, f'b = 0 control at {(b, n_blocks, q)}')
    holds = least * 3 ** big_h > L ** n_blocks
    if q <= b:
        check(holds, f'(a) must hold when H <= 2N + b, case {(b, n_blocks, q)}')
    # Route B against Route A, word sets, for every root and every unit y mod 3^q, two lifts each.
    pairs = missing = early = order_sensitive = 0
    lifts = {y: [y, y + 3 ** q * random.randrange(3 ** (big_h - q))] for y in unit_list(q)}
    tables = {z: forward_table(b, n_blocks, big_h, z) for zs in lifts.values() for z in zs}
    for x in ROOTS:
        legal = inverse_words(b, n_blocks, x)
        for y in unit_list(q):
            by_b = {w for w, states in legal.items() if states[-1] % 3 ** q == y}
            for z in lifts[y]:
                by_a = set(tables[z].get(x % m, []))
                check(by_a == by_b, f'route A = route B at {(b, n_blocks, q)}, x={x}, y={y}, z={z}')
                # Negative control: the opposite composition order gives another word set.
                order_sensitive += {tuple(reversed(w)) for w in by_a} != by_b
            pairs += 1
            if not by_b:
                missing += 1
                continue
            for w in sorted(by_b)[:3]:
                first = audit_word(b, n_blocks, q, x, y, w, legal[w])
                if first != n_blocks * A + d:
                    early += 1
    print(f'{b:>2} {n_blocks:>2} {q:>2} {big_h:>2} {2 * n_blocks + b:>4} {L ** n_blocks:>7} {least:>9} '
          f'{L ** n_blocks / 3 ** big_h:>9.3f} {str(holds):>9} {uniform_to:>8} {pairs:>6} {missing:>14} {early:>10}')
    if q <= b:
        check(missing == 0, 'every (x, y) has a word when H <= 2N + b')
    if n_blocks >= 2:
        check(order_sensitive > 0, 'the route comparison detects a reversed composition order')

# 4. The Fourier transform of the N-block law is a phase times N factors with conductors h, h-2, ...
for b, n_blocks, q in [(0, 2, 2), (1, 2, 2), (1, 3, 1)]:
    L = 2 * 3 ** (b + 1)
    A = L + 1
    big_h = q + 2 * n_blocks
    m = 3 ** big_h
    z = 1 + 3 * random.randrange(3 ** (big_h - 1))
    table = forward_table(b, n_blocks, big_h, z)
    inv = pow(2 ** A, -1, m)
    lam = 9 * inv % m

    def factor(v):
        return sum(cmath.exp(2j * cmath.pi * v * (pow(2, a, m) + 3) / m) for a in range(1, L + 1)) / L

    unprotected = 0
    for u in range(m):
        direct = sum(len(ws) * cmath.exp(2j * cmath.pi * u * r / m) for r, ws in table.items()) / L ** n_blocks
        phase = cmath.exp(2j * cmath.pi * u * pow(lam, n_blocks, m) * z / m)
        product = phase
        h = conductor(u, big_h)
        zero_factor = False
        for j in range(1, n_blocks + 1):
            v = u * pow(lam, n_blocks - j, m) * inv % m
            hj = conductor(v, big_h)
            check(hj == max(h - 2 * (n_blocks - j), 0), 'conductor list')
            f = factor(v)
            if hj <= 0:
                check(abs(f - 1) < 1e-9, 'factor 1 at conductor <= 0')
            elif hj == 1:
                check(abs(f + 0.5) < 1e-9, 'factor -1/2 at conductor 1')
            elif hj <= b + 2:
                check(abs(f) < 1e-9, 'factor 0 at conductors 2..b+2')
                zero_factor = True
            product *= f
        check(abs(direct - product) < 1e-9, f'factorization at u={u}')
        if 2 <= h <= 2 * n_blocks + b:
            if b >= 1:
                check(zero_factor and abs(direct) < 1e-9, 'every conductor 2..2N+b meets a zero factor')
            elif not zero_factor and abs(direct) > 1e-9:
                unprotected += 1
        if h == 1:
            check(abs(direct + 0.5) < 1e-9, 'transform -1/2 at conductor 1')
    print(f'ok  (b, N, q) = {(b, n_blocks, q)}: transform = phase x N factors; '
          f'characters of conductor 2..2N+b with no zero factor and nonzero transform: {unprotected}')
print('ok  conductors h, h-2, ...; zero on 2..2N+b when b >= 1; -1/2 at conductor 1')
print('ALL OWN CHECKS PASS')
