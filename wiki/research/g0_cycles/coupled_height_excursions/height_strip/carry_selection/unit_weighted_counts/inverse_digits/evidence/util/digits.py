"""Inverse endpoint coding, positional witnesses and raw digit energies."""
from itertools import combinations
from .exact import (require, inverse_data, fixed_cell, analyze, signature,
                    digit_order, carry_profile)

def words(n, K):
    for cuts in combinations(range(1, K), n - 1):
        cs = (0,) + cuts + (K,)
        yield [b - a for a, b in zip(cs, cs[1:])]

def general_inverse(word, m, d):
    r, L, R = (1, 2, 1)
    rows = []
    for k, b in enumerate(reversed(word)):
        j = next((j for j in range(m) if ((1 << b) * (r + L * j) - d) % m == 0))
        raw = ((1 << b) * (r + L * j) - d) // m
        L <<= b
        rn = raw % L
        wrap = (rn - raw) // L
        R += 2 * m ** k * (j + m * wrap)
        rows.append(dict(b=b, j=j, raw=raw, wrap=wrap, r=rn, R=R))
        r = rn
    x = r
    for b in word:
        z = m * x + d
        require(z > 0 and z & -z == 1 << b, 'z > 0 and z & -z == 1 << b')
        x = z >> b
    require(x == R, 'x == R')
    return (r, R, rows)

def digit_check():
    checks = 0
    for n, K in [(3, 5), (4, 7), (6, 10), (8, 14)]:
        for word in words(n, K):
            for m, d in [(3, 1), (3, -1), (5, 1)]:
                r, R, rows = general_inverse(word, m, d)
                require(all((z['wrap'] == 0 for z in rows)), "all((z['wrap'] == 0 for z in rows))")
                require(0 < R < 2 * m ** n, '0 < R < 2 * m ** n')
                require(R == 1 + 2 * sum((m ** i * z['j'] for i, z in enumerate(rows))), "R == 1 + 2 * sum((m ** i * z['j'] for i, z in enumerate(rows)))")
                for k in (0, 1, 3):
                    x = r + (1 << K + 1) * k
                    for b in word:
                        z = m * x + d
                        require(z & -z == 1 << b, 'z & -z == 1 << b')
                        x = z >> b
                    require(x == R + 2 * m ** n * k, 'x == R + 2 * m ** n * k')
                    require(x // (2 * m ** n) == k, 'x // (2 * m ** n) == k')
                checks += 1
    return checks

def vector_energy(rows, t):
    require(len(rows) == 2 * t, 'len(rows) == 2 * t')
    return sum(((a - b) ** 2 for i in range(2 * t) for a, b in zip(rows[i], rows[(i + t) % (2 * t)])))

def weighted_cell(t, a, d):
    _, cycles = fixed_cell(2 * t, 2 * a, d)
    _, half = fixed_cell(t, a, d)
    rows = []
    for vals, w in cycles:
        p = len(w)
        wf = w * (2 * t // p)
        vf = vals * (2 * t // p)
        digits = []
        wraps = []
        for i in range(2 * t):
            wi = wf[i:] + wf[:i]
            r, R, data = inverse_data(wi, d)
            require(r == R == vf[i], 'r == R == vf[i]')
            digits.append([z[1] for z in data])
            wraps.append([z[3] for z in data])
        require(all((len(signature(x)) <= 2 * t for x in vf)), 'all((len(signature(x)) <= 2 * t for x in vf))')
        norm = [signature(x) + [0] * (2 * t - len(signature(x))) for x in vf]
        raw_energy = vector_energy(digits, t)
        norm_energy = vector_energy(norm, t)
        if d == 1:
            require(digits == norm, 'digits == norm')
            require((raw_energy > 0) == (wf[:t] != wf[t:]), '(raw_energy > 0) == (wf[:t] != wf[t:])')
        rows.append(dict(minimum=min(vals), period=p, word=w, values=vals, raw_energy=raw_energy, normalized_energy=norm_energy, additions=sum(map(sum, wraps)), fixed=wf[:t] == wf[t:]))
    return dict(t=t, a=a, d=d, full_count=sum((r['period'] for r in rows)), half_count=sum((len(w) for v, w in half)), fixed_count=sum((r['period'] for r in rows if r['fixed'])), raw_weighted_count=sum((r['period'] * r['raw_energy'] for r in rows)), normalized_weighted_count=sum((r['period'] * r['normalized_energy'] for r in rows)), rows=rows)

def witness(x, y, t, a):
    z = analyze(x, y, t, a, 0, 1)
    require(z is not None and x % 3 and y % 3, 'z is not None and x % 3 and y % 3')
    q = [signature(z[k]) + [0] * t for k in ('x', 'y', 'X', 'Y')]
    q = [s[:t] for s in q]
    z['all_positional_multisets_preserved'] = all((sorted((q[0][i], q[1][i])) == sorted((q[2][i], q[3][i])) for i in range(t)))
    z['digits_inputs'] = q[:2]
    z['digits_outputs'] = q[2:]
    z['trit_order_input'] = digit_order((x - 1) // 2, (y - 1) // 2, 3)
    z['trit_order_output'] = digit_order((z['X'] - 1) // 2, (z['Y'] - 1) // 2, 3)
    z['pair_carries_input'] = carry_profile((x - 1) // 2, (y - 1) // 2, 3)
    z['pair_carries_output'] = carry_profile((z['X'] - 1) // 2, (z['Y'] - 1) // 2, 3)
    potentials = {'squared_digit_sum': lambda s: sum(s) ** 2, 'cross_digit': lambda s: (sum(s) ** 2 - sum((v * v for v in s))) // 2, 'adjacent_digit': lambda s: sum((a * b for a, b in zip(s, s[1:]))), 'value_square': lambda s: sum((v * 3 ** i for i, v in enumerate(s))) ** 2}
    z['potential_changes'] = {key: sum((fun(s) for s in q[2:])) - sum((fun(s) for s in q[:2])) for key, fun in potentials.items()}
    return z
