"""Exact finite arithmetic; every obligation remains active under python -O."""
from checks import require
from pathlib import Path
from math import gcd, lcm, log
from fractions import Fraction as F
import json
from flint import fmpz_mat, fmpq_mat
from windows import window

def data(Trows):
    T = fmpz_mat(Trows)
    H, U = T.transpose().hnf(transform=True)
    inds = [i for i in range(H.nrows()) if all((H[i, j] == 0 for j in range(H.ncols())))]
    B = fmpz_mat([[U[i, j] for j in range(U.ncols())] for i in inds])
    Ui = fmpq_mat(U).inv()
    J = fmpq_mat([[Ui[i, j] for j in inds] for i in range(U.nrows())])
    return (T, B, J)

def functional(T, B, J, v, p, q, R):
    vals = [sum((int(B[i, j]) * v[j] for j in range(B.ncols()))) for i in range(B.nrows())]
    g = gcd(*vals)
    if not g:
        return ({'zero': True}, vals)
    wq = J * fmpq_mat([[x // g] for x in vals])
    w = [int(wq[i, 0]) for i in range(wq.nrows())]
    require(all((wq[i, 0] == w[i] for i in range(len(w)))), 'all((wq[i, 0] == w[i] for i in range(len(w))))')
    delta = fmpq_mat([[str(F(w[j]) - F(v[j], g))] for j in range(len(v))])
    coef = fmpq_mat(T * T.transpose()).inv() * fmpq_mat(T) * delta
    require(fmpq_mat(T).transpose() * coef == delta, 'fmpq_mat(T).transpose() * coef == delta')
    adj = [round(F(str(coef[i, 0]))) for i in range(T.nrows())]
    hs = [F(str(coef[i, 0])) - adj[i] for i in range(T.nrows())]
    w = [w[j] - sum((adj[i] * int(T[i, j]) for i in range(T.nrows()))) for j in range(len(w))]
    cs = [F(0)] * (len(hs) + 1)
    cs[0] = F(R, g)
    for i, h in enumerate(hs):
        cs[i] -= p * h
        cs[i + 1] += q * h
    value = sum((x * F(p, q) ** i for i, x in enumerate(cs)))
    require(value == F(R, g), 'value == F(R, g)')
    dc = lcm(*(x.denominator for x in cs))
    return ({'zero': False, 'g': str(g), 'image_values': list(map(str, vals)), 'lift': list(map(str, w)), 'H': list(map(str, hs)), 'C': list(map(str, cs)), 'filter_denominator': str(dc), 'filter_value': str(value), 'integer_B': [-p * dc, q * dc], 'lift_height': str(max(map(abs, w))), 'residue_denominator': str(value.denominator)}, vals)

def native(n0, N, m=3, c=1):
    L = 3 * N // 4
    count = N + L + 3
    n = n0
    E = S = bank = 0
    ns = []
    gs = []
    ys = []
    ds = []
    eps = []
    for j in range(count):
        g = m ** E
        require(2 ** j * n == m ** S * n0 + bank, '2 ** j * n == m ** S * n0 + bank')
        ns.append(n)
        gs.append(g)
        ys.append(g * n)
        eps.append(n % 2)
        ds.append(n % 2 * g)
        if n % 2:
            bank = m * bank + c * 2 ** j
            S += 1
            n = (m * n + c) // 2
        else:
            E += 1
            n //= 2
        require(n > 0, 'n > 0')
    for j in range(count - 1):
        require(2 * ys[j + 1] == m * ys[j] + c * ds[j], '2 * ys[j + 1] == m * ys[j] + c * ds[j]')
        require(gs[j + 1] == m * gs[j] - (m - 1) * ds[j], 'gs[j + 1] == m * gs[j] - (m - 1) * ds[j]')
        require((m - 1) * (2 * ys[j + 1] - m * ys[j]) + c * (gs[j + 1] - m * gs[j]) == 0, '(m - 1) * (2 * ys[j + 1] - m * ys[j]) + c * (gs[j + 1] - m * gs[j]) == 0')
    T, B, J = data(window(ds, N, L))
    ext = fmpz_mat([[ds[j + s] for j in range(1, N + 1)] for s in range(L + 1)])
    eranks = {str(r): fmpz_mat([[ds[j + s] for j in range(1, N - r + 1)] for s in range(L + r + 1)]).rank() for r in (1, 2, 3) if L + 2 * r + 1 <= N}
    result = {'n0': n0, 'N': N, 'L': L, 'm': m, 'c': c, 'rank': T.rank(), 'extended_rank': ext.rank(), 'operator_extension_ranks': eranks, 'parity': ''.join(map(str, eps))}
    if T.rank() < L:
        result['rational_window_dependence'] = True
        return result
    s, sv = functional(T, B, J, [ys[N + 1 - i] for i in range(N + 1)], m, 2, c)
    gamma, gv = functional(T, B, J, [gs[N + 1 - i] for i in range(N + 1)], m, 1, -(m - 1))
    if not s['zero']:
        require(int(s['g']) % 2 ** L == 0, "int(s['g']) % 2 ** L == 0")
    result.update(source=s, gamma=gamma, joint_rank=fmpz_mat([sv, gv]).rank())
    for kind, seq, p, q, R in ((s, ys, m, 2, c), (gamma, gs, m, 1, -(m - 1))):
        if kind['zero']:
            continue
        w = list(map(int, kind['lift']))[::-1]
        C = list(map(F, kind['C']))
        for j in range(1, N + 1):
            require(q * w[j] - p * w[j - 1] == sum((x * ds[j + i] for i, x in enumerate(C))), 'q * w[j] - p * w[j - 1] == sum((x * ds[j + i] for i, x in enumerate(C)))')
    return result

def binary(p, q, N=24):
    R = p - q
    L = 3 * N // 4
    M = N + L + 1
    y = 1
    bits = []
    for _ in range(M):
        bits.append(y % 2)
        y = (3 * y + y % 2) // 2
    bank = 0
    qp = 1
    for bit in bits:
        bank = p * bank + R * bit * qp
        qp *= q
    y0 = -bank * pow(p ** M, -1, qp) % qp
    modulus, residue = (115, 106) if p == 243 else (139, 0) if p == 2187 else (1, 0)
    if modulus > 1:
        y0 += qp * ((residue - y0) * pow(qp, -1, modulus) % modulus)
    if y0 == 0:
        y0 = qp * modulus
    ys = [y0]
    for bit in bits:
        v = p * ys[-1] + R * bit
        require(v % q == 0, 'v % q == 0')
        ys.append(v // q)
    if p == 9:
        x0 = 2 * y0 - 5
        words = ('110', '101')
        recover = lambda y: 2 * y - 5
    elif p == 243:
        require((36 * y0 - 251) % 115 == 0, '(36 * y0 - 251) % 115 == 0')
        x0 = (36 * y0 - 251) // 115
        words = ('1110110', '1101110')
        recover = lambda y: (36 * y - 251) // 115
    else:
        require(y0 % 139 == 0, 'y0 % 139 == 0')
        x0 = 128 * (y0 // 139) - 17
        words = ('11110111000', '11110110100')
        recover = lambda y: 128 * (y // 139) - 17
    x = x0
    original_bank = 0
    odd_count = 0
    clock = 0
    for j, bit in enumerate(bits):
        for parity in words[bit]:
            require(x % 2 == int(parity), 'x % 2 == int(parity)')
            if x % 2:
                original_bank = 3 * original_bank + 2 ** clock
                odd_count += 1
                x = (3 * x + 1) // 2
            else:
                x //= 2
            clock += 1
            require(2 ** clock * x == 3 ** odd_count * x0 + original_bank, '2 ** clock * x == 3 ** odd_count * x0 + original_bank')
        require(x == recover(ys[j + 1]) and x > 0, 'x == recover(ys[j + 1]) and x > 0')
    T, B, J = data(window(bits, N, L))
    rec, vals = functional(T, B, J, [ys[N + 1 - i] for i in range(N + 1)], p, q, R)
    require(not rec['zero'] and int(rec['g']) % q ** L == 0, "not rec['zero'] and int(rec['g']) % q ** L == 0")
    require(fmpz_mat([[bits[j + s] for j in range(1, N + 1)] for s in range(L + 1)]).rank() == L + 1, 'fmpz_mat([[bits[j + s] for j in range(1, N + 1)] for s in range(L + 1)]).rank() == L + 1')
    w = list(map(int, rec['lift']))[::-1]
    C = list(map(F, rec['C']))
    for j in range(1, N + 1):
        require(q * w[j] - p * w[j - 1] == sum((a * bits[j + i] for i, a in enumerate(C))), 'q * w[j] - p * w[j - 1] == sum((a * bits[j + i] for i, a in enumerate(C)))')
    return dict(p=p, q=q, N=N, L=L, normalized_source=str(y0), ordinary_source=str(x0), original_clock=clock, original_bank=str(original_bank), original_odd_count=odd_count, word=''.join(map(str, bits)), filter=rec)

def divide_linear(cs, p, q):
    cs = list(map(F, cs))
    hs = [F(0)] * (len(cs) - 1)
    for i in range(len(cs) - 1, 0, -1):
        hs[i - 1] = cs[i] / q
        cs[i - 1] += p * hs[i - 1]
        cs[i] = 0
    require(cs[0] == 0, 'cs[0] == 0')
    return hs
