"""Saturated source images, with every original bank retained."""
from math import gcd
from flint import fmpz_mat
from util.common import need, orbit


def zkernel(T):
    H, U = T.transpose().hnf(transform=True)
    return [[int(U[j, i]) for i in range(T.ncols())] for j in range(H.nrows()) if all((H[j, t] == 0 for t in range(H.ncols())))]

def image(rows):
    H = fmpz_mat(rows).hnf()
    basis = [[int(H[j, i]) for i in range(H.ncols())] for j in range(H.nrows()) if any((H[j, i] for i in range(H.ncols())))]
    r = len(basis)
    idx = abs(int(fmpz_mat(basis).det())) if r == H.ncols() else None
    return dict(rank=r, basis=[[str(a) for a in v] for v in basis], index=str(idx) if idx is not None else None)

def one_test(N, p, q, c, y, e, g=None, label=''):
    L, b = (3 * N // 4, N + 1)
    need(all((q * y[j + 1] == p * y[j] + c * e[j] for j in range(len(e)))), 'Exact obligation: all((q * y[j + 1] == p * y[j] + c * e[j] for j in range(len(e))))')
    T = fmpz_mat([[e[b + t - i] for i in range(b)] for t in range(L)])
    K = zkernel(T)
    pairs = []
    triples = []
    for a in K:
        s = sum((a[i] * y[b - i] for i in range(b)))
        need(s % q ** L == 0, 'Exact obligation: s % q ** L == 0')
        phi = s // q ** L
        r = sum((a[i] * e[b + L - i] for i in range(b)))
        z = sum((a[i] * y[b + L - i] for i in range(b)))
        zp = sum((a[i] * y[b + L + 1 - i] for i in range(b)))
        need(z == p ** L * phi, 'Exact obligation: z == p ** L * phi')
        need(q * zp == p * z + c * r, 'Exact obligation: q * zp == p * z + c * r')
        need((p ** (L + 1) * phi + c * r) % q == 0, 'Exact obligation: (p ** (L + 1) * phi + c * r) % q == 0')
        pairs.append([phi, r])
        if g is not None:
            Gamma = sum((a[i] * g[b - i] for i in range(b)))
            ge = sum((a[i] * g[b + L - i] for i in range(b)))
            gep = sum((a[i] * g[b + L + 1 - i] for i in range(b)))
            need(ge == p ** L * Gamma, 'Exact obligation: ge == p ** L * Gamma')
            need(gep == p * ge - (p - 1) * r, 'Exact obligation: gep == p * ge - (p - 1) * r')
            triples.append([Gamma, phi, r])
    ans = dict(label=label, N=N, L=L, p=p, q=q, c=c, dimK=len(K), gcd_phi=str(gcd(*(r[0] for r in pairs))), pair_image=image(pairs), joint_image=image(triples) if triples else None)
    if ans['pair_image']['index'] is not None:
        idx = int(ans['pair_image']['index'])
        need(idx % q == 0, 'Exact obligation: idx % q == 0')
        ans['index_over_congruence'] = str(idx // q)
    return ans

def native(seed, N, m=3, c=1):
    n, g, Y, d = orbit(seed, N + 3 * N // 4 + 5, m, c)
    bank = 0
    odds = 0
    for j in range(len(n) - 1):
        bit = n[j] % 2
        bank = m * bank + c * 2 ** j if bit else bank
        odds += bit
        need(2 ** (j + 1) * n[j + 1] == m ** odds * seed + bank, 'Exact obligation: 2 ** (j + 1) * n[j + 1] == m ** odds * seed + bank')
    return one_test(N, m, 2, c, Y, d, g, label=f'native {m}x{c:+d}, source {seed}')

def ceiling(N):
    p, q, c = (3, 2, 1)
    y = [2]
    e = []
    for _ in range(N + 3 * N // 4 + 5):
        e.append(y[-1] % 2)
        y.append((p * y[-1] + e[-1]) // q)
    return one_test(N, p, q, c, y, e, label='fixed ceiling source 2')
