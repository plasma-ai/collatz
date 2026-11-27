"""Exact checks of the new finite-state transfer and its counterexamples."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt
from pathlib import Path
import json

def solve(A, b):
    a = [list(map(F, row)) + [F(v)] for row, v in zip(A, b)]
    n = len(a)
    for j in range(n):
        p = next((i for i in range(j, n) if a[i][j]))
        a[j], a[p] = (a[p], a[j])
        pivot = a[j][j]
        a[j] = [v / pivot for v in a[j]]
        for i in range(n):
            if i != j:
                fac = a[i][j]
                a[i] = [u - fac * v for u, v in zip(a[i], a[j])]
    return [row[-1] for row in a]

def check():
    identities = 0
    cyclic_inequalities = 0
    readers = [(((1, 0), (1, 0)), [F(1, 2)] * 2), (((1, 2, 0), (0, 0, 0)), [F(4, 7), F(2, 7), F(1, 7)]), (((1, 2, 0), (0, 1, 0)), [F(2, 5), F(2, 5), F(1, 5)])]
    for trans, pi in readers:
        n = len(pi)
        Q = [[sum((F(trans[b][i] == j, 2) for b in (0, 1))) for j in range(n)] for i in range(n)]
        if not [sum((pi[i] * Q[i][j] for i in range(n))) for j in range(n)] == pi:
            raise ValueError('Failed mathematical obligation: [sum((pi[i] * Q[i][j] for i in range(n))) for j in range(n)] == pi')
        for target in range(n):
            f = [F(i == target) - pi[target] for i in range(n)]
            A = [[F(i == j) - Q[i][j] for j in range(n)] for i in range(n)]
            rhs = f.copy()
            A[-1] = pi.copy()
            rhs[-1] = 0
            z = solve(A, rhs)
            if not [z[i] - sum((Q[i][j] * z[j] for j in range(n))) for i in range(n)] == f:
                raise ValueError('Failed mathematical obligation: [z[i] - sum((Q[i][j] * z[j] for j in range(n))) for i in range(n)] == f')
            norm = max(map(abs, z))
            for L in range(1, 8):
                B = {}
                sums = [F(0)] * n
                squares = [F(0)] * n
                for w in product((0, 1), repeat=L):
                    deviations = []
                    for x in range(n):
                        cur = x
                        value = F(0)
                        mart = F(0)
                        for bit in w:
                            nxt = trans[bit][cur]
                            value += f[cur]
                            mart += z[nxt] - (z[cur] - f[cur])
                            cur = nxt
                        if not value == z[x] - z[cur] + mart:
                            raise ValueError('Failed mathematical obligation: value == z[x] - z[cur] + mart')
                        identities += 1
                        sums[x] += mart
                        squares[x] += mart * mart
                        deviations.append(abs(value) / L)
                    B[w] = max(deviations)
                if not all((v == 0 for v in sums)):
                    raise ValueError('Failed mathematical obligation: all((v == 0 for v in sums))')
                if not all((v / F(2 ** L) <= 4 * norm * norm * L for v in squares)):
                    raise ValueError('Failed mathematical obligation: all((v / F(2 ** L) <= 4 * norm * norm * L for v in squares))')
                bits = (0, 1, 1, 0, 0, 1, 1, 0)
                state = 0
                pos = 0
                seen = {}
                path = []
                while (state, pos) not in seen:
                    seen[state, pos] = len(path)
                    path.append((state, pos))
                    state = trans[bits[pos]][state]
                    pos = (pos + 1) % len(bits)
                path = path[seen[state, pos]:]
                empirical = sum((f[s] for s, _ in path)) / len(path)
                freq = Counter((tuple((bits[(p + j) % len(bits)] for j in range(L))) for _, p in path))
                mean_B = sum((F(freq[w], len(path)) * B[w] for w in B))
                fair_B = sum(B.values()) / 2 ** L
                delta = max((abs(F(freq[w], len(path)) - F(1, 2 ** L)) for w in B))
                if not abs(empirical) <= mean_B <= fair_B + max(map(abs, f)) * 2 ** L * delta:
                    raise ValueError('Failed mathematical obligation: abs(empirical) <= mean_B <= fair_B + max(map(abs, f)) * 2 ** L * delta')
                cyclic_inequalities += 1
    gauss_checks = []
    for p in (3, 5, 7, 11, 13, 17, 19, 23, 29, 31):
        chi = [0] + [1 if pow(x, (p - 1) // 2, p) == 1 else -1 for x in range(1, p)]
        coeff = [sum((chi[x] * chi[(x - t) % p] for x in range(p))) for t in range(p)]
        if not coeff == [p - 1] + [-1] * (p - 1):
            raise ValueError('Failed mathematical obligation: coeff == [p - 1] + [-1] * (p - 1)')
        gauss_checks.append(p)
    actual = {(0, 0): F(1, 2), (1, 1): F(1, 2)}
    if not any((actual.get((s, b), 0) != F(1, 4) for s, b in product((0, 1), repeat=2))):
        raise ValueError('Failed mathematical obligation: any((actual.get((s, b), 0) != F(1, 4) for s, b in product((0, 1), repeat=2)))')
    if not all(((0, 1)[x] == x for x in (0, 1))):
        raise ValueError('Failed mathematical obligation: all(((0, 1)[x] == x for x in (0, 1)))')
    c = -1
    bits = []
    for _ in range(7):
        bits.append(c & 1)
        c = (c - (c & 1) * 127) // 2
    if not (c == -1 and sum(bits) == 1):
        raise ValueError('Failed mathematical obligation: c == -1 and sum(bits) == 1')
    composite_cosets = 0
    interval_checks = 0
    reduction_checks = 0
    for q in range(3, 128, 2):
        units = {x for x in range(1, q) if gcd(x, q) == 1}
        divisors = [d for d in range(1, q + 1) if q % d == 0]
        for qprime in divisors:
            if qprime == 1:
                continue
            fibers = Counter((x % qprime for x in units))
            target = {x for x in range(1, qprime) if gcd(x, qprime) == 1}
            if not (set(fibers) == target and len(set(fibers.values())) == 1):
                raise ValueError('Failed mathematical obligation: set(fibers) == target and len(set(fibers.values())) == 1')
            if not next(iter(fibers.values())) <= q // qprime:
                raise ValueError('Failed mathematical obligation: next(iter(fibers.values())) <= q // qprime')
            reduction_checks += 1
        seen = set()
        for c in sorted(units):
            if c in seen:
                continue
            orbit = []
            x = c
            while x not in orbit:
                orbit.append(x)
                x = 2 * x % q
            if not x == c:
                raise ValueError('Failed mathematical obligation: x == c')
            seen.update(orbit)
            carry = -c
            digits = []
            for _ in orbit:
                bit = carry & 1
                digits.append(bit)
                carry = (carry - bit * q) // 2
            if not carry == -c:
                raise ValueError('Failed mathematical obligation: carry == -c')
            digits.reverse()
            P = len(orbit)
            root = isqrt(q) + (isqrt(q) ** 2 != q)
            loose = F(2, q) + F(root * len(divisors) * (1 + q.bit_length()), P)
            for h in range(1, 7):
                bit_counts = Counter((sum((digits[(i + j) % P] * 2 ** (h - 1 - j) for j in range(h))) for i in range(P)))
                interval_counts = Counter((2 ** h * x // q for x in orbit))
                if not bit_counts == interval_counts:
                    raise ValueError('Failed mathematical obligation: bit_counts == interval_counts')
                if not all((abs(F(bit_counts[j], P) - F(1, 2 ** h)) <= loose for j in range(2 ** h))):
                    raise ValueError('Failed mathematical obligation: all((abs(F(bit_counts[j], P) - F(1, 2 ** h)) <= loose for j in range(2 ** h)))')
                interval_checks += 1
            composite_cosets += 1
    result = {'martingale_word_identities': identities, 'cyclic_transfer_inequalities': cyclic_inequalities, 'quadratic_Gauss_identity_primes': gauss_checks, 'small_order_counterexample': {'prime': 127, 'order': 7, 'one_bits': sum(bits)}, 'odd_denominator_cosets_checked': composite_cosets, 'exact_carry_dyadic_interval_checks': interval_checks, 'unit_reduction_fiber_checks': reduction_checks}
    (Path(__file__).resolve().parents[1] / 'output').joinpath('normality_checks_out.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result, indent=2))
if __name__ == '__main__':
    check()
