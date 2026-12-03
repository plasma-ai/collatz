"""Grader's small-parameter check of the construction of claim L13549.

The stated (b, N, q) are replaced by small ones, with L = 2*3^(b+1),
A = L + 1, d = 2N, K = N*A and H = q + d. The route differs from the
reviewer's word enumeration and backward search:
- the law of F_(a_N) o ... o F_(a_1)(z) mod 3^H is a vector of counts per
  residue, built block by block (no word lists);
- every unit start z is compared with z = 1 through the exact translate
  F_w(z) = F_w(1) + (9/2^A)^N (z - 1), which preserves units;
- a witness word is recovered by one predecessor pointer per residue;
- the integer path comes from the closed form G_w(x) = (2^K x - c_w)/9^N,
  c_w = sum_j 9^(N-j) 2^(A(j-1)) (2^(a_j) + 3), and is only then split into
  its 2N inverse steps, each checked in exact arithmetic.
Cases with q <= b have H <= 2N + b, so the law must be exactly uniform on
units and clause (a) and every pair (x, y) of clause (b) must succeed.
"""
from fractions import Fraction as F


def check(condition, label):
    if not condition:
        raise SystemExit(f'FAIL: {label}')


def units(h):
    return [r for r in range(3 ** h) if r % 3]


def forward_law(b, n_blocks, big_h, start, keep_pointers=False):
    """Counts per residue after N blocks, and one predecessor (residue, label) per residue and layer if asked."""
    L = 2 * 3 ** (b + 1)
    m = 3 ** big_h
    inv = pow(2, -(L + 1), m)
    nine = 9 * inv % m
    shift = [None] + [(pow(2, a, m) + 3) * inv % m for a in range(1, L + 1)]
    counts = [0] * m
    counts[start % m] = 1
    pointers = []
    for _ in range(n_blocks):
        nxt, pointer = [0] * m, {}
        for r in range(m):
            c = counts[r]
            if c:
                base = nine * r % m
                for a in range(1, L + 1):
                    key = (base + shift[a]) % m
                    nxt[key] += c
                    if keep_pointers:
                        pointer.setdefault(key, (r, a))
        counts = nxt
        pointers.append(pointer)
    return counts, pointers


def word_to(pointers, target):
    """A word (a_1..a_N) ending at target, from the predecessor pointers."""
    word = []
    for pointer in reversed(pointers):
        target, a = pointer[target]
        word.append(a)
    return tuple(reversed(word))


def collatz(n):
    return n // 2 if n % 2 == 0 else 3 * n + 1


def v2(n):
    return (n & -n).bit_length() - 1


CASES = [(1, 1, 1), (1, 2, 1), (1, 3, 1), (2, 1, 1), (2, 1, 2), (2, 2, 1), (2, 2, 2), (2, 3, 2), (3, 2, 3)]
ROOTS = [1, 2, 4, 5, 7, 8, 16, 20, 44, 64, 256, 1000, 3 ** 15 + 1, 2 ** 31 * 5]

print(f'{"b":>2} {"N":>2} {"q":>2} {"H":>2} {"uniform to":>10} {"min count":>9} {"L^N/3^H":>9} '
      f'{"starts":>6} {"pairs":>5} {"paths":>5} {"early":>5}')
for b, n_blocks, q in CASES:
    L = 2 * 3 ** (b + 1)
    A = L + 1
    d, K, big_h = 2 * n_blocks, n_blocks * A, q + 2 * n_blocks
    m = 3 ** big_h
    check(big_h <= 2 * n_blocks + b, 'case has H <= 2N + b')
    counts, pointers = forward_law(b, n_blocks, big_h, 1, keep_pointers=True)
    check(sum(counts) == L ** n_blocks and all(counts[r] == 0 for r in range(0, m, 3)), 'law has mass L^N on units')
    # Every unit start: its law is the translate of the law from 1 by lam^N (z - 1).
    lam_n = pow(9 * pow(2, -A, m), n_blocks, m)
    starts = units(big_h) if big_h <= 5 else units(big_h)[::97] + [m - 1]
    for z in starts:
        other, _ = forward_law(b, n_blocks, big_h, z)
        check(all(other[(r + lam_n * (z - 1)) % m] == counts[r] for r in range(m)), f'translate at z={z}')
    # Uniform on units modulo 3^c for every c <= H (here H <= 2N + b).
    reach = 0
    for c in range(1, big_h + 1):
        projected = [0] * 3 ** c
        for r in range(m):
            projected[r % 3 ** c] += counts[r]
        if len({projected[r] for r in units(c)}) == 1:
            reach = c
    check(reach == big_h, 'law uniform on units mod 3^H')
    least = min(counts[r] for r in units(big_h))
    check(least * 3 ** big_h > L ** n_blocks, 'clause (a) count exceeds L^N 3^-H')
    # Clause (b) for every root x and every unit y mod 3^q.
    pairs = paths = early = 0
    for x in ROOTS:
        for y in units(q):
            lift = y + 3 ** q * ((x * 7 + y) % 3 ** (big_h - q))  # a unit lift of y mod 3^H
            target = (x - lam_n * (lift - 1)) % m  # F_w(lift) = x  iff  F_w(1) = target
            pairs += 1
            word = word_to(pointers, target)
            c_w = sum(9 ** (n_blocks - j) * 2 ** (A * (j - 1)) * (2 ** word[j - 1] + 3) for j in range(1, n_blocks + 1))
            end = F(2 ** K * x - c_w, 9 ** n_blocks)
            check(end.denominator == 1 and end.numerator % 3 ** q == y, f'closed-form end point at x={x}, y={y}')
            valuations = [e for a in reversed(word) for e in (A - a, a)]
            check(len(valuations) == d and sum(valuations) == K and min(valuations) >= 1 and max(valuations) <= L,
                  'valuations in [1, L] with sum K')
            state = F(x)
            for e in valuations:
                state = (2 ** e * state - 1) / 3
                check(state.denominator == 1 and state > 0 and state.numerator % 2 == 1 and state.numerator % 3 != 0,
                      f'inverse state is a positive odd integer prime to 3, x={x}, y={y}')
            check(state == end, 'the inverse steps reproduce the closed form')
            paths += 1
            # Forward: C reaches x after exactly K + d steps; record any earlier visit to x.
            n, first = end.numerator, None
            for t in range(1, K + d + 1):
                n = collatz(n)
                if n == x and first is None:
                    first = t
            check(n == x, 'C^(K+d)(x_d) = x')
            early += first != K + d
            s = end.numerator
            for _ in range(d):
                s = 3 * s + 1
                s >>= v2(s)
            check(s == x >> v2(x), 'S^d(x_d) is the odd part of x')
    check(paths == pairs, 'every pair (x, y) has a legal path')
    print(f'{b:>2} {n_blocks:>2} {q:>2} {big_h:>2} {reach:>10} {least:>9} {L ** n_blocks / 3 ** big_h:>9.3f} '
          f'{len(starts):>6} {pairs:>5} {paths:>5} {early:>5}')

# Control for the unstated hypothesis b >= 1 (finding F1): at b = 0 odd conductors meet no zero factor.
counts, _ = forward_law(0, 2, 5, 1)
reach = 0
for c in range(1, 6):
    projected = [0] * 3 ** c
    for r in range(3 ** 5):
        projected[r % 3 ** c] += counts[r]
    if len({projected[r] for r in units(c)}) == 1:
        reach = c
    else:
        break
check(reach == 2, 'b = 0, N = 2: uniform only through 3^2 although 2N + b = 4')
print('ok  control b = 0, N = 2, H = 5: the law is uniform on units mod 3^2 but not mod 3^3, though 2N + b = 4')
print('ALL GRADER CHECKS PASS')
