"""Exact finite checks for arithmetic; no infinite exclusion is asserted."""
from common import ROOT, BASE, TMP, need
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import json
import sys
import time
from first_return import pairs, block, form, short_row, long_row
from formal_controls import stage
from terminal_phase import clear, comparison, serial

def val(n, p=2):
    need(n, 'n')
    n = abs(n)
    v = 0
    while n % p == 0:
        v += 1
        n //= p
    return v

def record(z, a, b):
    g = gcd(a, b)
    need(g, 'g')
    a, b = (a // g, b // g)
    if a < 0:
        a, b = (-a, -b)
    u = a * z + b
    return dict(raw_gcd=g, primitive=[a, b], value=u, precision=val(u) if u else None, Q=F(2 ** val(u), abs(a) + abs(b)) if u else None)

def lift(z, T, A, B):
    """L4915 literal paid lift of one specified original primitive form."""
    need(gcd(A, B) == 1 and A % 2 and A * z + B, 'gcd(A, B) == 1 and A % 2 and A * z + B')
    aT, ET, y = pairs(z, T)[T]
    if y % 2:
        return None
    e, b, q, K, k, w = block(y)
    floor = T + (e if K == 1 else k)
    if val(A * z + B) < floor:
        return None
    m = (3 if K == 1 else b) * aT
    D = 2 ** floor
    q0 = (A * z + B) // D
    lam0 = m // gcd(m, A)
    U0 = lam0 * A // m
    M = 4 * w - 3
    if K == 1:
        lam = lam0 * M // gcd(M, lam0 * q0)
        U = lam * A // m
        r = -lam * q0 // M
        s = U + 2 * 3 ** (e - 1) * r
        c = short_row(e, q, s, r)
    else:
        R0 = (2 * w - 1) * U0 - 2 * lam0 * q0
        dd = gcd(M, R0)
        ll = M // dd
        lam, u, rho = (lam0 * ll, ll * U0, R0 // dd)
        c = long_row(e, K, w, rho, (u - rho) // 2)
    P = pairs(z, T + k + 1)[T:]
    root, out = (form(c, P, 0), form(c, P, 1))
    need(root[0] % 2 and root[0] * z + root[1] == 0, 'root[0] % 2 and root[0] * z + root[1] == 0')
    need(out == (lam * A, lam * B), 'out == (lam * A, lam * B)')
    need(gcd(*out) == lam and out[0] * z + out[1], 'gcd(*out) == lam and out[0] * z + out[1]')
    return dict(T=T, y=y, e=e, K=K, k=k, w=w, floor=floor, scalar=lam, content=gcd(*out), c=c, price=sum(map(abs, c)), root=root, raw=out)

def paid_sections():
    out = []
    for z, T in ((61356, 8), (69026, 5)):
        P = pairs(z, T + 12)
        a, E, y = P[T]
        ell = (y - 2) // 128
        need(y == 58242 and ell == 455, 'y == 58242 and ell == 455')
        dirs = [(63, 1), (9, 1), (4321, 25)]
        for v in (T + 7, T + 19, T + 43):
            k = 2 ** v // z
            Av = min((j for j in range(max(1, k - 2), k + 4) if j % 2), key=lambda j: (abs(F(2 ** v, z) - j), j))
            Bv = 2 ** v - z * Av
            g = gcd(a, Av)
            A = Av // g
            B = (a * Bv - Av * E) // (2 ** T * g)
            d = (B + 2 * A) // 128
            need(B == -2 * A + 128 * d, 'B == -2 * A + 128 * d')
            dirs.append((A, d))
        for A, d in dirs:
            need(gcd(A, d) == 1 and A % 2 and A * ell + d, 'gcd(A, d) == 1 and A % 2 and A * ell + d')
            c = [0] * 9
            c[0] = 20 * A - 540 * d + (504 * A - 7776 * d) * ell
            c[2] = -5 * A + 99 * d + (-234 * A + 2592 * d) * ell
            c[4] = 9 * d + (67 * A - 1458 * d) * ell
            c[7] = (-5 * A + 162 * d) * ell
            Fs = [form(c, P[T:], i) for i in range(5)]
            need(all((u * z + v == 0 and u % 2 for u, v in Fs[:4])), 'all((u * z + v == 0 and u % 2 for u, v in Fs[:4]))')
            lam = 9 * (5 + 396 * ell)
            B = -2 * A + 128 * d
            pulled = (A * a, A * E + 2 ** T * B)
            gamma = gcd(*pulled)
            need(gamma == 3 ** min(val(a, 3), val(A * y + B, 3)), 'gamma == 3 ** min(val(a, 3), val(A * y + B, 3))')
            need(Fs[4] == tuple((lam * x for x in pulled)), 'Fs[4] == tuple((lam * x for x in pulled))')
            rec = record(z, *Fs[4])
            need(rec['raw_gcd'] == lam * gamma and rec['value'], "rec['raw_gcd'] == lam * gamma and rec['value']")
            rho = F(-rec['primitive'][1], rec['primitive'][0])
            sigma = F(2 ** rec['precision'], abs(rec['value']))
            need(rec['Q'] == sigma * abs(z - rho) / (1 + abs(rho)), "rec['Q'] == sigma * abs(z - rho) / (1 + abs(rho))")
            rec.update(z=z, T=T, A=A, d=d, m=A * ell + d, c=c, root=Fs[0], Lambda=lam, gamma=gamma, price=sum(map(abs, c)), row_content=gcd(*c), Q_fraction=rec['Q'] / z, rho=rho, sigma=sigma)
            row_gcd = rec['row_content']
            need(row_gcd % 2, 'row_gcd % 2')
            reduced = [x // row_gcd for x in c]
            reduced_forms = [form(reduced, P[T:], i) for i in range(5)]
            need(all((u * z + v == 0 and u % 2 for u, v in reduced_forms[:4])), 'all((u * z + v == 0 and u % 2 for u, v in reduced_forms[:4]))')
            need(record(z, *reduced_forms[4])['primitive'] == rec['primitive'], "record(z, *reduced_forms[4])['primitive'] == rec['primitive']")
            rec.update(reduced_c=reduced, reduced_price=sum(map(abs, reduced)), reduced_content=gcd(*reduced_forms[4]))
            out.append(rec)
    return out

def residue_path(word):
    a, E, R = (1, 0, 0)
    out = []
    for t, ch in enumerate(word):
        bit = ((ch == 'C') - (a * R + E) // 2 ** t) % 2
        R += bit * 2 ** t
        if ch == 'E':
            a, E = (3 * a, 3 * E)
        else:
            E += 2 ** t
        M = t + 1
        need((a * R + E) % 2 ** M == 0, '(a * R + E) % 2 ** M == 0')
        zM = (a * R + E) // 2 ** M
        lhs = F(zM, a)
        rhs = (F(R) + F(E, a)) / 2 ** M
        need(lhs == rhs, 'lhs == rhs')
        need((zM < a) == (F(R) + F(E, a) < 2 ** M), '(zM < a) == (F(R) + F(E, a) < 2 ** M)')
        out.append(dict(M=M, R=R, a=a, E=E, zM=zM, terminal_small=zM < a, ratio=lhs))
    return out

def formal_tests():
    w = ''
    j = 0
    while len(w) < 400:
        h = 12 + j // 16
        n, k, _, _ = stage(h, 10)
        w += 'E' * h + 'C' + 'EEC' * n + 'C' * k
        j += 1
    R = F(1)
    zword = ''
    j = 1
    while len(zword) < 400:
        W = 'EC' if R >= F((32 + j) ** 2, 32 ** 2) else 'EEC'
        R *= F(3, 4) if W == 'EC' else F(9, 8)
        zword += W
        j += 1
    return {name: dict(word=word[:400], rows=residue_path(word[:400])) for name, word in [('L4918_FM1', w), ('zero_drift', zword)]}

def macro_floors(K):
    level = [(40, 77), (92, 176)]
    level = [(R, (243 * R + (136 if R == 40 else 172)) // 128) for R, _ in level]
    M, P = (128, 243)
    mins = [dict(k=1, z=min((R for R, _ in level)))]
    for j in range(1, K):
        inv = pow(P, -1, 128)
        nxt = []
        for R, y in level:
            for target, c in ((40, 136), (92, 172)):
                b = (target - y) * inv % 128
                R1 = R + b * M
                y1 = y + P * b
                need(y1 % 128 == target, 'y1 % 128 == target')
                nxt.append((R1, (243 * y1 + c) // 128))
        level = nxt
        M *= 128
        P *= 243
        mins.append(dict(k=j + 1, z=min((R for R, _ in level))))
    return mins

def macro_probe(rec):
    z, K = (rec['z'], rec['k'])
    P = pairs(z, 7 * K)
    macro = []
    source_bits = []
    for j in range(1, K + 1):
        a, E, y = P[7 * j]
        M = 7 * j
        R = -E * pow(a, -1, 2 ** M) % 2 ** M
        need(z % 2 ** M == R, 'z % 2 ** M == R')
        source_bits.append(dict(j=j, R=R, new_high_bit=j == 1 or R > source_bits[-1]['R']))
        a0, E0, y0 = P[7 * (j - 1)]
        c = (E - 243 * E0) // 128 ** (j - 1)
        need(c in (136, 172) and 128 * y == 243 * y0 + c, 'c in (136, 172) and 128 * y == 243 * y0 + c')
        f = record(z, a - 2 ** M, E)
        need(f['value'] > 0 and f['Q'] <= z, "f['value'] > 0 and f['Q'] <= z")
        need(f['primitive'][0] % 2, "f['primitive'][0] % 2")
        f.update(j=j, T=M, c=c, source_residue=R, certificate=F(2 ** M, sum(map(abs, f['primitive']))))
        if R >= 2:
            need(f['primitive'][0] * R + f['primitive'][1] > 0, "f['primitive'][0] * R + f['primitive'][1] > 0")
            need(f['certificate'] <= R, "f['certificate'] <= R")
        f['first_return_lift'] = lift(z, 0, *f['primitive'])
        macro.append(f)
    n = z - 1
    h = (n - 1) // 2
    hh = h
    hp = [dict(x=hh, o=0)]
    o = 0
    for t in range(7 * K):
        if hh % 2:
            hh = (3 * hh + 1) // 2
            o += 1
        else:
            hh //= 2
        hp.append(dict(x=hh, o=o))
    centers = []
    rejected = []
    for j in range(1, K + 1):
        N = 7 * j
        t = N - 1
        a, E, y = P[N]
        X = y - 1
        s = 5 * j
        Y = hp[t]['x']
        aa = s - hp[t]['o']
        if aa <= 0:
            rejected.append([j, 'nonpositive_odd_count_difference'])
            continue
        center = F(Y) - F(X, 3 ** aa)
        if center <= 0:
            rejected.append([j, 'nonpositive_center'])
            continue
        M, ww = clear(center)
        need(sum(ww) == aa, 'sum(ww) == aa')
        tail = [M]
        btail = 0
        for _ in range(10000):
            if tail[-1] == 1:
                break
            mm = tail[-1]
            btail += mm % 2
            tail.append((3 * mm + 1) // 2 if mm % 2 else mm // 2)
        if tail[-1] != 1:
            rejected.append([j, 'terminal_completion_unresolved'])
            continue
        C = E + a - 2 ** N
        need(2 ** N * X == a * n + C, '2 ** N * X == a * n + C')
        centers.append(dict(t=t, N=N, X=X, Y=Y, s=s, C=C, a=aa, center=str(center), k=len(ww), M=M, word=ww, terminal_path=tail, phase_r=len(tail) - 1, phase_b=btail, tau=len(tail) - 1 - 2 * btail, pd=False, depth=None, floor=False))
    compares = []
    for ii, i in enumerate(centers):
        for j in centers[ii + 1:]:
            rr = comparison(n, i, j, True)
            if rr is None:
                continue
            A, B = rr['primitive_z']
            need(A * z + B and gcd(A, B) == 1, 'A * z + B and gcd(A, B) == 1')
            rr['Q_fraction'] = rr['Qz'] / z
            rr['lifts'] = [ll for T in (i['N'], j['N']) if A % 2 and (ll := lift(z, T, A, B)) is not None]
            compares.append(rr)
    return dict(k=K, z=z, source_bits=source_bits, macros=macro, centers=centers, rejected=rejected, comparisons=compares)

def run(mode):
    start = time.monotonic()
    if mode == 'sections':
        result = paid_sections()
        summary = [{k: r[k] for k in ('z', 'T', 'A', 'd', 'primitive', 'price', 'reduced_price', 'raw_gcd', 'reduced_content', 'row_content', 'precision', 'Q', 'Q_fraction')} for r in result]
    elif mode == 'formal':
        result = formal_tests()
        summary = {name: dict(terminal_small=sum((r['terminal_small'] for r in d['rows'])), R400=d['rows'][-1]['R'], a400=d['rows'][-1]['a'], z400=d['rows'][-1]['zM']) for name, d in result.items()}
    elif mode == 'gebin':
        floors = macro_floors(20)
        rows = [macro_probe(r) for r in floors]
        result = dict(floors=floors, rows=rows)
        summary = []
        for r in rows:
            best = max(r['comparisons'], key=lambda v: v['Qz'], default=None)
            summary.append(dict(k=r['k'], z=r['z'], centers=len(r['centers']), pairs=len(r['comparisons']), best_macro=max((x['Q'] for x in r['macros'])), best_pair=None if best is None else serial(best), lift_count=sum((len(x['lifts']) for x in r['comparisons']))))
    else:
        raise ValueError(mode)
    (TMP / f'{mode}.json').write_text(json.dumps(result, indent=2, default=str) + '\n')
    print(json.dumps(summary, indent=2, default=str))
    print('PASS', mode, 'seconds', round(time.monotonic() - start, 3))
