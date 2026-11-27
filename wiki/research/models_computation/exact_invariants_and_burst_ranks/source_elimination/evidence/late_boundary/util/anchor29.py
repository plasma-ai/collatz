"""Exact finite checks supporting the stated mathematical proofs."""
from fractions import Fraction
from .boundary import physical,need,D,C0,N0,P

def minus(x):return (3*x-1)//2 if x%2 else x//2

def run_checks():
    paths = []
    for start in range(1, 29):
        x = start
        seen = set()
        path = []
        while x not in seen:
            need(x != 29, 'no smaller positive ancestor of29')
            seen.add(x)
            path.append(x)
            x = minus(x)
            need(len(path) < 1000, 'finite base closes')
        paths.append(dict(start=start, path=path, repeat=x))
    need(3 ** 16 * 28 ** 9 > 2 ** 16 * 57 ** 9, 'strict odd/even efficiency separation')
    need(3 ** 16 > 2 ** 25, 'leading height decreases toward the boundary')
    need(Fraction(28, 81) + Fraction(1, 16) < Fraction(1, 2), 'uniform carry half-margin')
    need(3 ** 10 < 2 ** 16, 'odd excess cost <3/5 binary bit per letter')
    tests = []
    for N in [6, 12, 18, 24, 30, 60, 120]:
        A = 2 * N // 3 + 2
        y = 3 ** A - 10
        H = physical(y, 'OOOO') + 1
        z = H
        for letter in 'OOOE':
            if letter == 'O':
                need(z % 3 == 0, 'native entry')
                z = 2 * z // 3
            else:
                z = 2 * z - 1
        need(z == 3 ** (A + 1) - 28, 'exact off-cycle entry')
        F = A + 1
        need(2 ** (25 * F) > 2 ** (16 * (N + 1)), 'pre-boundary price lower bound')
        need(2 ** (25 * F - 16) * 2 ** (16 * (F // 10)) > 2 ** (16 * N) * 3 ** (16 * (F // 10)), 'post-boundary price through floor(F/10) extra odds')
        tests.append(dict(N=N, A=A, F=F, entry=z))
    stack = [(29, 0, 0, 0)]
    count = 0
    while stack:
        a, p, e, depth = stack.pop()
        count += 1
        need(a >= 29, 'ancestor minimum')
        need(3 ** p * 28 ** e <= 2 ** p * 57 ** e, 'potential telescope')
        if p:
            need(16 * e > 9 * p, 'strict length cost')
        if depth == 24:
            continue
        stack.append((2 * a, p, e + 1, depth + 1))
        if a % 3 == 1:
            stack.append(((2 * a + 1) // 3, p + 1, e, depth + 1))
    K = 64
    cutoff = next((e for e in range(200) if D * 2 ** (e + K + 2) > 3 ** K * 2 ** 36))
    coef = D * 2 ** (cutoff + K + 2) - 3 ** K * 2 ** 36
    const = -D * 2 ** (cutoff + K) * (4 + 3 ** K) - 3 ** K * (D - C0)
    need(N0 > abs(const).bit_length(), 'unbounded-even price exclusion')
    out = dict(ancestry_paths=paths, entry_tests=tests, finite_shadow_prefixes=count, inverse_odd_cap=K, even_cutoff=cutoff, price_coefficient=coef, price_constant=const, scope='Off-cycle entry OOOE from source clock4 has no payment through E+floor((A+1)/10) total inverse odds; all-positive original price R<2^N. Separately, at early H0 every word with<=64 odds and>=35 evens is too costly, without an even cap.')
    return out
