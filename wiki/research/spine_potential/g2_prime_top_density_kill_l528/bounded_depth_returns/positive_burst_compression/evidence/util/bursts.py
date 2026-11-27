"""First test: grouped positive-burst Subspace products on actual orbits.

Map q x + c shortcut with z-coordinate where z scales by q/2 on odd steps.
  3x+1: z=n+1, identity X+sum U = 2^D v   (sign +1)
  3x-1: z=n-1, identity X-sum U = 2^D v   (sign -1)
  5x+1: z=3n+1, identity X+sum U = 2^D v  (q=5, sign +1)
Burst i: z_i = 2^k_i v_i, q^k_i v_i + sign*(2^e_i - 1) = 2^(e_i) z_{i+1}.
"""

from guards import require
from fractions import Fraction as Fr
import itertools


def v(p, x):
    if x == 0:
        raise ValueError('finite valuation requires a nonzero integer')
    c = 0
    while x % p == 0:
        x //= p
        c += 1
    return c


def bursts_from_z(z0, q, sign, nb, stop_z=None):
    """Return list of bursts (z, k, vv, e) starting at z0; stops after nb bursts."""
    out = []
    z = z0
    for _ in range(nb):
        k = v(2, z)
        vv = z >> k
        if k == 0:
            raise ValueError('z odd: not a burst start %d' % z)
        if q == 3 and sign == 1:
            nk = q**k * vv - 1
        elif q == 3 and sign == -1:
            nk = q**k * vv + 1
        elif q == 5:
            nk = (q**k * vv - 1) // 3
        else:
            raise ValueError('unsupported multiplier and sign')
        e = v(2, nk)
        if e == 0:
            raise ValueError('bad')
        zn = q**k * vv + sign * (2**e - 1)
        require(zn % 2**e == 0, 'bursts: zn % 2 ** e == 0')
        zn //= 2**e
        out.append((z, k, vv, e))
        z = zn
        if stop_z is not None and z == stop_z:
            out.append((z, v(2, z), z >> v(2, z), None))
            break
    else:
        out.append((z, v(2, z), z >> v(2, z), None))
    return out


def core(g, q):
    g = abs(g)
    require(g > 0, 'primitive core requires a nonzero integer')
    while g % 2 == 0:
        g //= 2
    while g % q == 0:
        g //= q
    return g


def window_vectors(B, q, sign, part):
    """B: bursts list (len r, last has e None ok). part: list of (s,t) contiguous groups covering 0..r-2.
    Returns X, groups G, total, D."""
    r = len(B)
    k = [b[1] for b in B]
    e = [b[3] for b in B]
    vv = [b[2] for b in B]
    N = sum(k[: r - 1])
    X = q**N * vv[0]
    A = [sum(k[1 : j + 1]) + sum(e[:j]) for j in range(r - 1)]
    Bq = [sum(k[j + 1 : r - 1]) for j in range(r - 1)]
    U = [(2 ** e[j] - 1) * 2 ** A[j] * q ** Bq[j] for j in range(r - 1)]
    D = sum(k[1:r]) + sum(e[: r - 1])
    tot = X + sign * sum(U)
    require(tot == 2**D * vv[r - 1], 'bursts: tot == 2 ** D * vv[r - 1]')
    G = [sum(U[s : t + 1]) for s, t in part]
    return (X, G, tot, D, A)


def product_direct(B, q, sign, part):
    X, G, tot, D, A = window_vectors(B, q, sign, part)
    num = core(X, q)
    for g in G:
        num *= core(g, q)
    return (Fr(num, 2**D), X, G, D, A)


def product_identity(B, q, sign, part):
    """Exact cost identity: P = z0 prod rho_l / (2^{sum_b k_b} q^{v_q(z0)+sum v_q(E_l)})."""
    r = len(B)
    z = [b[0] for b in B]
    k = [b[1] for b in B]
    e = [b[3] for b in B]
    P = Fr(z[0])
    den2 = k[0] + k[r - 1]
    vq = v(q, z[0])
    for li, (s, t) in enumerate(part):
        L = sum(k[s : t + 1]) + sum(e[s : t + 1])
        odd_steps = sum(k[s : t + 1])
        E = sign * (2**L * z[t + 1] - q**odd_steps * z[s])
        require(E > 0, 'bursts: E > 0')
        P *= Fr(E, 2**L)
        vq += v(q, E)
        if li > 0:
            den2 += k[s]
    return P / (2**den2 * q**vq)


def contiguous_parts(n, m):
    """all partitions of 0..n-1 into m contiguous nonempty groups"""
    for cuts in itertools.combinations(range(1, n), m - 1):
        b = (0,) + cuts + (n,)
        yield [(b[i], b[i + 1] - 1) for i in range(m)]
