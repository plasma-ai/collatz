"""Exact t-lookahead native compiler minimax by the rotation-cycle sieve.

A state s (t input digits) lies on the de Bruijn cycle of its minimal-period
code (s[:p])^infinity.  A compiler y=u_s g+c_s with u_s=U_s/q^t forces, for
that cycle, U_s h_s = b (mod D_p), b a native (7p,5p) return offset, where
h_s=(D_p r_s+C_s)/q^t.  Large-period states are solved by congruence; their
prime-to-six cores are intersected; the other states are tested per core;
the complete de Bruijn edge set is then joined exactly and replayed at the
unchanged original source.  This is a compiler-class optimum, not a census
of least sources.
"""

import time
from fractions import Fraction as F
from itertools import product, combinations
from collections import defaultdict
from math import gcd
from util.native import source
from util.stateful import strip23, decode

P, Q, A = (243, 128, 106)


def min_period(s):
    t = len(s)
    for p in range(1, t + 1):
        if all((s[i] == s[i + p] for i in range(t - p))):
            return p
    return t


def periodic_data(bits):
    carry = 0
    for i, bit in enumerate(bits):
        carry = P * carry + (A + bit) * Q**i
    return (P ** len(bits) - Q ** len(bits), carry)


_OFF = {}


def offsets(n):
    """Residue classes of all native (7n,5n) return offsets modulo D_n."""
    if n not in _OFF:
        D = P**n - Q**n
        cls = defaultdict(list)
        L, K = (7 * n, 5 * n)
        for ones in combinations(range(L), K):
            carry, den = (0, 1)
            j = 0
            for i in range(L):
                if j < K and ones[j] == i:
                    carry = 3 * carry + den
                    j += 1
                den *= 2
            cls[carry % D].append(carry)
        _OFF[n] = (D, cls)
    return _OFF[n]


def state_data(t):
    rows = {}
    for s in product((0, 1), repeat=t):
        p = min_period(s)
        D, C = periodic_data(s[:p])
        r = source(s)
        num = D * r + C
        if num % Q**t:
            raise ArithmeticError('cycle residue not integral')
        rows[s] = dict(p=p, D=D, C=C, r=r, h=num // Q**t)
    return rows


def solve_state(row, umax):
    """All (U,b) with U<=umax solving U h = b mod D, by congruence."""
    D, cls = offsets(row['p'])
    h = row['h'] % D
    g = gcd(h, D)
    Dg = D // g
    inv = pow(h // g, -1, Dg) if Dg > 1 else 0
    out = []
    for res, bs in cls.items():
        if res % g:
            continue
        U0 = res // g * inv % Dg
        if U0 == 0:
            U0 = Dg
        for U in range(U0, umax + 1, Dg):
            for b in bs:
                out.append((U, b))
    return out


def per_core(row, core, umax):
    D, cls = offsets(row['p'])
    out = []
    m2 = core
    while m2 <= umax:
        U = m2
        while U <= umax:
            for b in cls.get(U * row['h'] % D, ()):
                out.append((U, b))
            U *= 3
        m2 *= 2
    return out


def make(row, U, b, t):
    u = F(U, Q**t)
    c = (u * row['C'] - b) / row['D']
    if (u * row['r'] + c).denominator != 1:
        raise ArithmeticError('integrality failed')
    core, e2, e3 = strip23(U)
    return (U, u, c, e2, e3, b)


def edge(s, t_, bit):
    U, u, c, e2, e3, _ = s
    V, v, d, f2, f3, _ = t_
    n = 7 + e2 - f2
    k = 5 + f3 - e3
    if n <= 0 or not 0 <= k <= n:
        return None
    b = 2**n * (v * F(A + bit, Q) + d) - 3**k * c
    return decode(n, k, b)


def replay(t, assign, words, extra=5):
    for bits in product((0, 1), repeat=t + extra):
        g = source(bits)
        st = bits[:t]
        y = assign[st][1] * g + assign[st][2]
        if y.denominator != 1:
            raise ArithmeticError('replay integrality')
        y = int(y)
        for j in range(extra):
            nxt = bits[j + 1 : j + 1 + t]
            for ch in words[st, nxt]:
                if y % 2 != int(ch):
                    raise ArithmeticError('replay parity')
                y = (3 * y + 1) // 2 if y % 2 else y // 2
            if (P * g + A + bits[j]) % Q:
                raise ArithmeticError('replay guard')
            g = (P * g + A + bits[j]) // Q
            if y != assign[nxt][1] * g + assign[nxt][2]:
                raise ArithmeticError('replay endpoint')
            st = nxt
    return 2 ** (t + extra)


def run(t, num=153, den=16):
    t0 = time.time()
    umax = num * Q**t // den
    rows = state_data(t)
    states = sorted(rows)
    pmax = max((r['p'] for r in rows.values()))
    gen = [s for s in states if rows[s]['p'] == pmax]
    pools = {}
    cores = None
    gen_sizes = {}
    for s in gen:
        cs = set()
        n = 0
        for U, b in solve_state(rows[s], umax):
            cs.add(strip23(U)[0])
            n += 1
        gen_sizes[''.join(map(str, s))] = n
        cores = cs if cores is None else cores & cs
        del cs
    cores = sorted(cores)
    for s in states:
        pool = defaultdict(list)
        for core in cores:
            for U, b in per_core(rows[s], core, umax):
                pool[core].append(make(rows[s], U, b, t))
        pools[s] = pool
    cores = [c for c in cores if all((c in pools[s] for s in states))]
    order = states
    succ = {s: [s[1:] + (z,) for z in (0, 1)] for s in states}
    found = []
    tests = 0
    for core in cores:
        lists = {s: pools[s][core] for s in states}
        assign = {}

        def ok_with(s):
            nonlocal tests
            for a in assign:
                for x, y in ((a, s), (s, a)):
                    if y in succ[x] and x in assign and (y in assign):
                        tests += 1
                        if edge(assign[x], assign[y], x[0]) is None:
                            return False
            if s in succ[s]:
                tests += 1
                if edge(assign[s], assign[s], s[0]) is None:
                    return False
            return True

        def bt(i):
            if i == len(order):
                found.append({s: assign[s] for s in order})
                return
            s = order[i]
            for cand in lists[s]:
                assign[s] = cand
                if ok_with(s):
                    bt(i + 1)
                del assign[s]

        bt(0)
    results = []
    for asg in found:
        words = {(s, n): edge(asg[s], asg[n], s[0]) for s in states for n in succ[s]}
        nrep = replay(t, asg, words)
        results.append(
            dict(
                core=strip23(asg[states[0]][0])[0],
                u={''.join(map(str, s)): str(asg[s][1]) for s in states},
                c={''.join(map(str, s)): str(asg[s][2]) for s in states},
                max_slope=str(max((asg[s][1] for s in states))),
                words={
                    ''.join(map(str, s)) + '>' + ''.join(map(str, n)): w
                    for (s, n), w in words.items()
                },
                native_replays=nrep,
            )
        )
    results.sort(key=lambda z: F(z['max_slope']))
    return dict(
        t=t,
        numerator_bound=umax,
        slope_bound=f'{num}/{den}',
        periods={''.join(map(str, s)): rows[s]['p'] for s in states},
        generator_pool_sizes=gen_sizes,
        surviving_cores=cores,
        edge_tests=tests,
        compilers=results,
        seconds=round(time.time() - t0, 1),
    )
