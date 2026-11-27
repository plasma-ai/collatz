"""Fully priced companions at a branching carry component; complete finite sources.
Each constructed source is fixed throughout its tested trajectory. CRT realizes
only the declared finite original prefix, never an infinite ordinary source.
"""
from util.checks import require
from fractions import Fraction as F
from itertools import product
from util.graph import v2, graph
U = (1, 1, 2, 1, 2)
V = (1, 2, 1)

def seed(word):
    a = [x for w in word for x in (U if w == 'U' else V)]
    A, B, L = (1, 0, 0)
    for e in a:
        A, B, L = (3 * A, 3 * B + 2 ** L, L + e)
    mod = 2 ** (L + 1)
    residue = (2 ** L - B) * pow(A, -1, mod) % mod
    n = residue + mod * ((727 - residue) * pow(mod, -1, 729) % 729)
    require(n > 1 and n % 2 and ((n + 2) % 729 == 0), 'n > 1 and n % 2 and ((n + 2) % 729 == 0)')
    return (n, a)

def replay(word):
    n, a = seed(word)
    y0 = 8 * n + 15
    m = (512 * n + 295) // 729
    require(729 * m == 512 * n + 295 and 0 < m < n and m % 2, '729 * m == 512 * n + 295 and 0 < m < n and m % 2')
    z = m
    for _ in range(6):
        require(v2(3 * z + 1) == 1, 'v2(3 * z + 1) == 1')
        z = (3 * z + 1) // 2
    require(z == y0, 'z == y0')
    require(F(3 ** 6, 2 ** 6) > 8, 'F(3 ** 6, 2 ** 6) > 8')
    x, y, s, K = (n, y0, 3, 15)
    rows = []
    first_cap_exit = None
    maxs = 3
    maxq = F(15, 8)
    for j in range(2000):
        if s == 0 and K == 0:
            end = 'merged'
            break
        ax = v2(3 * x + 1)
        ey = v2(3 * y + 1)
        if j < len(a):
            require(ax == a[j], 'ax == a[j]')
        xn = (3 * x + 1) // 2 ** ax
        yn = (3 * y + 1) // 2 ** ey
        sp = s + ax - ey
        if sp < 0:
            end = 'negative_excess'
            break
        Kp = yn - 2 ** sp * xn
        if Kp < 0:
            end = 'negative_carry'
            break
        qp = F(Kp, 2 ** sp)
        if j < len(a):
            require(0 <= sp <= 4 and 0 <= qp < 5, '0 <= sp <= 4 and 0 <= qp < 5')
        if first_cap_exit is None and (sp > 4 or qp >= 5):
            first_cap_exit = j + 1
        maxs = max(maxs, sp)
        maxq = max(maxq, qp)
        rows.append((s, K, ax, ey, sp, Kp))
        x, y, s, K = (xn, yn, sp, Kp)
    else:
        end = 'unresolved_cap'
    require(end != 'unresolved_cap', "end != 'unresolved_cap'")
    require(len(rows) >= len(a), 'len(rows) >= len(a)')
    return {'word': ''.join(word), 'source': n, 'companion': y0, 'smaller_source': m, 'tail_price': '729/64', 'normalized_gain': '729/512', 'prescribed_odd_steps': len(a), 'valid_coupled_odd_steps': len(rows), 'end': end, 'first_cap4_bound5_exit': first_cap_exit, 'max_s_before_guard_failure': maxs, 'max_q_before_guard_failure': str(maxq), 'last_state': [s, K], 'last_original': x, 'last_companion': y}

def run():
    out = [replay(word) for length in range(1, 6) for word in product('UV', repeat=length)]
    for n in range(1, 4096, 2):
        for word in ('U', 'V'):
            x = n
            ok = True
            for a in U if word == 'U' else V:
                e = v2(3 * x + 1)
                if e != a:
                    ok = False
                    break
                x = (3 * x + 1) // 2 ** e
            if ok:
                v = 0
                t = x + 2
                while t % 3 == 0:
                    t //= 3
                    v += 1
                require(v == (1 if word == 'U' else 0), "v == (1 if word == 'U' else 0)")
    exponent_checks = 0
    for C in (2, 3, 5, 8):
        for S in range(1, 7):
            _, edges = graph(S, C)
            for (s, K), row in edges.items():
                for (sp, Kp), a, e in row:
                    if K >= 2 ** s and Kp >= 2 ** sp:
                        require(2 ** a < 3 * C, '2 ** a < 3 * C')
                        exponent_checks += 1
    result = {'nonmerging_exponent_checks': exponent_checks, 'cases': out, 'scope': 'fixed positive finite source histories; no infinite source asserted'}
    return result
