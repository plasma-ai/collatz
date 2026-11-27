"""Exact guarded-supplier comparison and shifted full-parity donor families."""
from fractions import Fraction as F
from .clipped_records import forest, require
from .guarded_donor_refund import guarded_donors



def rich_root_comparison(N=8192):
    edges = forest(N)
    A = [F(0) for _ in range(N + 1)]
    Ug = [F(1) for _ in range(N + 1)]
    W = [F(1) for _ in range(N + 1)]
    parents = [[] for _ in range(N + 1)]
    a = F(9, 4) * F(15, 16) ** 6
    R = F(265, 192)
    c = (a - R) / (1 + F(13, 4) * (a - 1))
    d = 1 - F(13, 4) * c
    require(c > 0 and d > 0, 'positive universal comparison constants')
    require((a - 1) * d == R + c - 1, 'inductive constant identity')
    shallow = deep = 0
    for z in range(1, N + 1):
        if z % 3 == 2:
            Rz, terms, k = guarded_donors(z)
            g6 = F(2*z-1, 2*z) ** 6
            W[z] = 1 + max(F(0), g6*A[z] - Rz)
            if z % 9 != 8:
                x = (2*z-1)//3
                require(parents[z] == [x], 'shallow endpoint has only mandatory parent')
                require(Ug[x] == W[x] == 1, 'mandatory parent is a birth root')
                require(Ug[z] == 1 + F(9, 4)*g6, 'complete shallow source mass')
                shallow += 1
            else:
                require(k == 1 and Rz == R, 'every deeper target has constant supplier')
                require(g6*F(9, 4) >= a, 'deep mandatory coefficient floor')
                deep += 1
        require(W[z] >= c*Ug[z] + d, 'full guarded recurrence retains unaged mass')
        if edges[z] and edges[z][0] <= N:
            v, o, m, b = edges[z]
            k2 = F(3**(2*o), 1 << (2*m))
            gv6 = F(2*v-1, 2*v) ** 6
            A[v] += k2*W[z]
            Ug[v] += gv6*k2*Ug[z]
            parents[v].append(z)
    return {'N': N, 'c': str(c), 'd': str(d), 'deep_minimum': str(a),
            'shallow_targets': shallow, 'deep_targets': deep}


def shifted_donors(z, ell):
    """All one-odd-block free families with final even run ell."""
    den = 1 << ell
    r = den*z + 1
    k = 0
    while r % 3 == 0:
        r //= 3
        k += 1
    terms = []
    for j in range(1, k+1):
        u = (1 << j)*(den*z+1)//(3**j)-1
        y, m = u, 0
        while y < den*z:
            y *= 2
            m += 1
        x, b, o, early = y, 0, 0, False
        bits = [0]*m + [1]*j + [0]*ell
        for t, bit in enumerate(bits):
            require(x & 1 == bit, 'complete shifted-donor parity guard')
            early |= x == z
            if bit:
                x = (3*x+1)//2
                b = 3*b + (1 << t)
                o += 1
            else:
                x //= 2
            require(x <= y, 'shifted donor stays in its source interval')
        require(x == z, 'shifted donor endpoint')
        require((1 << len(bits))*z == 3**o*y+b, 'shifted donor full affine identity')
        if not early:
            h2 = F(3**(2*j), 1 << (2*len(bits)))
            require(h2 <= F(1, 4**ell), 'per-family clock bound')
            terms.append({'source': y, 'oddpart': u, 'j': j, 'ell': ell,
                          'm': m, 'carry': b, 'h2': str(h2)})
    return F(4, 3)*sum((F(t['h2']) for t in terms), F(0)), terms, k
