"""Exact retained finite checks; output is diagnostic, never a premise."""
from common import ASSETS, OUTPUT, require, load_basis
from pathlib import Path
import sys, json
from math import gcd, log2
from common import M, params, kernel_basis, pair_rows, lll
from flint import fmpz_mat, fmpz_poly
sys.set_int_max_str_digits(0)

def polypair(row, n):
    return (fmpz_poly(row[:n + 1]), fmpz_poly(row[n + 1:]))

def cross(U, V, T):
    p = U[0] * V[1] - V[0] * U[1]
    require(all((p[i] == 0 for i in range(T))), 'all((p[i] == 0 for i in range(T)))')
    return [int(p[i]) for i in range(T, len(p))]

def coords(U, U1, U2, T, b):
    F = cross(U, U2, T)
    H = [-x for x in cross(U, U1, T)]
    require(len(F) <= b and len(H) <= b, 'len(F) <= b and len(H) <= b')
    return F + [0] * (b - len(F)) + H + [0] * (b - len(H))

def hnf(rows):
    return [[int(x) for x in row] for row in fmpz_mat(rows).hnf(transform=True)[0].tolist() if any(row)]

def cf(m, d):
    qs = []
    while d:
        a, m, d = (m // d, d, m % d)
        qs.append(a)
    return qs

def main(k):
    T, r, c, b, h = params(k)
    eps = M.signs(r, True)
    bases = {}
    for j in (1, 2, 4):
        n = c + j
        rows = lll(pair_rows(kernel_basis(eps, T, n), eps, T, n))
        bases[j] = [polypair(row, n) for row in rows]
    U1, U2 = bases[1]
    Delta = cross(U1, U2, T)
    require(len(Delta) == 1, 'len(Delta) == 1')
    delta = Delta[0]
    d = abs(delta) // 2
    rows2 = [coords(U, U1, U2, T, 2) for U in bases[2]]
    require(all((x % 2 == 0 for row in rows2 for x in row)), 'all((x % 2 == 0 for row in rows2 for x in row))')
    C2 = hnf([[x // 2 for x in row] for row in rows2])
    ss = fmpz_mat(C2).snf()
    require([int(ss[i, i]) for i in range(4)] == [1, d, d, d], '[int(ss[i, i]) for i in range(4)] == [1, d, d, d]')
    print('k', k, 'd bits', log2(d), 'HNF diagonal', [C2[i][i] for i in range(4)], flush=True)
    generator = None
    pivot = None
    for row in C2:
        for j, x in enumerate(row):
            if gcd(x, d) == 1:
                g = [y * pow(x, -1, d) % d for y in row]
                if all((all(((rr[l] - rr[j] * g[l]) % d == 0 for l in range(4))) for rr in C2)):
                    generator = g
                    pivot = j
                    break
        if generator is not None:
            break
    require(generator is not None, 'generator is not None')
    m0, m1, n0, n1 = generator
    determinant = (m0 * n1 - m1 * n0) % d
    print('pencil pivot', pivot, 'gcd resultant,d', gcd(determinant, d), 'resultant bits', log2(determinant) if determinant else 0, flush=True)
    reports = {}
    for C in (2, 4):
        rows = [coords(U, U1, U2, T, C) for U in bases[C]]
        Z = hnf([[x // 2 for x in row] for row in rows])
        gens = [[d * int(i == j) for i in range(2 * C)] for j in range(2 * C)]
        for j in range(C - 1):
            v = [0] * (2 * C)
            v[j] = m0
            v[j + 1] = m1
            v[C + j] = n0
            v[C + j + 1] = n1
            gens.append(v)
        H = hnf(gens)
        require(H == Z, 'H == Z')
        S = fmpz_mat([row for row in gens[2 * C:]])
        SZ = S * fmpz_mat(Z).transpose()
        dual_card_log = (C + 1) * log2(d)
        wrong_card_log = (C - 1) * log2(d)
        reports[C] = {'det_L': str(abs(int(fmpz_mat(Z).det()))), 'dual_code_log_size': dual_card_log, 'pencil_code_log_size': wrong_card_log}
    clocks = []
    for a in (3, 5):
        A = 2 ** (2 * k + 25)
        B = a ** (2 * k + 18)
        me = (B * m0 + A * m1) % d
        ne = (B * n0 + A * n1) % d
        content = gcd(gcd(me, ne), d)
        modred = d // content
        mr = me // content
        nr = ne // content
        if gcd(mr, modred) == 1:
            residue = nr * pow(mr, -1, modred) % modred
            qq = cf(residue, modred)
            clocks.append({'a': a, 'common': content, 'modulus': str(modred), 'residue': str(residue), 'max_partial': str(max(qq)), 'max_partial_log': log2(max(qq))})
        elif gcd(nr, modred) == 1:
            residue = mr * pow(nr, -1, modred) % modred
            qq = cf(residue, modred)
            clocks.append({'a': a, 'common': content, 'chart': 'm/n', 'modulus': str(modred), 'residue': str(residue), 'max_partial': str(max(qq)), 'max_partial_log': log2(max(qq))})
        else:
            clocks.append({'a': a, 'common': content, 'gcd_m': gcd(mr, modred), 'gcd_n': gcd(nr, modred)})
    out = {'k': k, 'delta': str(delta), 'd': str(d), 'pencil': list(map(str, generator)), 'resultant_gcd': str(gcd(determinant, d)), 'profiles': reports, 'clocks': clocks, 'minimal_pair': [[list(map(int, U[0].coeffs())), list(map(int, U[1].coeffs()))] for U in (U1, U2)]}
    OUTPUT.joinpath((OUTPUT / f'pencil_{k}.json').name).write_text(json.dumps(out, indent=2) + '\n')
    print('clocks', clocks, flush=True)
if __name__ == '__main__':
    main(int(sys.argv[1]))
