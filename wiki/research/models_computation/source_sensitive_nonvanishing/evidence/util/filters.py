"""Deterministic filters checks; see the evidence index for scope."""
from checks import require
from fractions import Fraction as F
import itertools
import json
import math
from pathlib import Path
from fixtures import least_t0, chain, native_ok, history, test4, OUT
from recurrences import bm
p, q = (243, 128)

def filter_replay():
    rows = 0
    zero = 0
    for eps in itertools.product((0, 1), repeat=9):
        ds = [9 - x for x in eps]
        t0 = least_t0(ds)
        ts, dd = chain(t0, 9)
        require(dd == ds and native_ok(t0, ds), 'filters: dd == ds and native_ok(t0, ds)')
        ys = [115 * t - 9 for t in ts]
        h, C = bm(eps)
        if not h:
            continue
        den = math.lcm(*(x.denominator for x in C))
        c = [int(x * den) for x in C[::-1]]
        J = 9 - h
        H = sum(map(abs, c))
        residual = [sum((c[i] * eps[j + i] for i in range(h + 1))) for j in range(J)]
        require(not any(residual), 'filters: not any(residual)')
        NN = [sum((c[i] * ys[j + i] for i in range(h + 1))) for j in range(J + 1)]
        require(all((q * NN[j + 1] == p * NN[j] for j in range(J))), 'filters: all((q * NN[j + 1] == p * NN[j] for j in range(J)))')
        require(NN[0] % q ** J == 0 and NN[-1] % p ** J == 0, 'filters: NN[0] % q ** J == 0 and NN[-1] % p ** J == 0')
        if q ** (J + h) > H * p ** h * (ys[0] + 1):
            require(NN[0] == 0, 'filters: NN[0] == 0')
        val = sum((c[i] * F(p, q) ** i for i in range(h + 1)))
        if val:
            require(abs(val) >= F(1, q ** h), 'filters: abs(val) >= F(1, q ** h)')
        beta = F(ys[-1]) * F(q, p) ** 9
        if NN[0] == 0:
            zero += 1
            require(beta * F(p, q) ** J * abs(val) <= H, 'filters: beta * F(p, q) ** J * abs(val) <= H')
        else:
            require(q ** J <= H * F(p, q) ** h * (ys[0] + 1), 'filters: q ** J <= H * F(p, q) ** h * (ys[0] + 1)')
        rows += 1
    return dict(chains=rows, zero_forms=zero)

def controls():

    def comp(w, m, c):
        P = 1
        Q = 1
        A = 0
        for ch in w:
            if ch == '1':
                P *= m
                A = m * A + c * Q
            Q *= 2
        return (P, Q, A)
    out = []
    for w in ('1101110', '1110110'):
        P, Q, A = comp(w, 5, 1)
        require(P == 3125 and Q == 128, 'filters: P == 3125 and Q == 128')
        dep = (P * 29 + A - Q * 29) // 100
        require(P * 29 + A - Q * 29 == 100 * dep and dep in (880, 881), 'filters: P * 29 + A - Q * 29 == 100 * dep and dep in (880, 881)')
        legal = []
        literal = []
        for u in range(128):
            x = 100 * u + 29
            ok = True
            for ch in w:
                if x % 2 != int(ch):
                    ok = False
                    break
                x = (5 * x + 1) // 2 if x % 2 else x // 2
            if ok:
                literal.append(u)
                if x % 100 != 29:
                    continue
                require((3125 * u + dep) % 128 == 0, 'filters: (3125 * u + dep) % 128 == 0')
                require(x == 100 * ((3125 * u + dep) // 128) + 29, 'filters: x == 100 * ((3125 * u + dep) // 128) + 29')
                legal.append(u)
        require(len(legal) == 1, 'filters: len(legal) == 1')
        out.append(dict(word=w, P=P, Q=Q, offset=A, normalized_deposit=dep, literal_u_guards_mod128=literal, continuing_u_guard_mod128=legal[0]))
    x = 1
    path = [x]
    for ch in '101':
        require(x % 2 == int(ch), 'filters: x % 2 == int(ch)')
        x = (3 * x + 1) // 2 if x % 2 else x // 2
        path.append(x)
    require(path == [1, 2, 1, 2], 'filters: path == [1, 2, 1, 2]')
    return dict(quinary=out, halted_101_path=path, halted_edge_allowed=False)

def full_reset():
    I = 40
    d = [6 + j + j.bit_count() % 2 for j in range(I + 1)]
    S = [0]
    for x in d:
        S.append(S[-1] + x)
    T = [S[i] + i + d[i] - 6 for i in range(I + 1)]
    E = [0]
    for i in range(I):
        E.append(3 ** d[i] * E[-1] + 2 ** T[i])
    mod = 2 ** T[I]
    M = -E[I] * pow(3 ** S[I], -1, mod) % mod or mod
    for i in range(1, I + 1):
        units = [2 ** T[j] * 3 ** (S[i] - S[j + 1]) for j in range(i)]
        require(len(units) == i and sum(units) == E[i], 'filters: len(units) == i and sum(units) == E[i]')
        numerator = 3 ** S[i] * M + E[i]
        require(numerator % 2 ** T[i] == 0, 'filters: numerator % 2 ** T[i] == 0')
        Mi = numerator // 2 ** T[i]
        require(Mi > 0 and Mi % 2 == 1 and (Mi % 3 != 0), 'filters: Mi > 0 and Mi % 2 == 1 and (Mi % 3 != 0)')
        require(math.gcd(3 ** S[i] * M, 2 ** T[i] * Mi, *units) == 1, 'filters: math.gcd(3 ** S[i] * M, 2 ** T[i] * Mi, *units) == 1')
    return dict(endpoints=I, all_odd_and_3free=True, all_expanded_primitive=True)

def delayed_indicator_overlap():
    seq = [int(i % 11 == 10) + int(i % 13 == 12) for i in range(143)]
    require(all((x in (0, 1) for x in seq[:142])) and seq[142] == 2, 'filters: all((x in (0, 1) for x in seq[:142])) and seq[142] == 2')
    h, C = bm(seq[:142])
    require(h == 23 and 142 > 4 * h, 'filters: h == 23 and 142 > 4 * h')
    return dict(periods=[11, 13], degree=h, binary_prefix=142, first_nonbinary_index=142, first_nonbinary_value=2, recurrence=[str(c) for c in C])
