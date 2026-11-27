from .checks import need

"""First test of the slab consumer (SC) on the paired calibration chart.

Q y' = P y + R eps, P=243, Q=128, R=115.  For c in Z^(n+1) with
sum_i c_i eps_(h+i) = 0 (h<t), phi(c)=sum c_i rho^i = N/Q^n.
SC: if |phi| > lambda^t ||c||_pm then E0=sum c_i y_i is a nonzero multiple
of Q^t and y0+1 > (Q^t - lambda^t ||c||_pm)/|phi|.
Every claim is checked exactly against the actual integers y_i."""
from flint import fmpz_mat
P, Q, R = (243, 128, 115)

def realize(w, coset=None):
    L = len(w)
    A = sum((e * Q ** i * P ** (L - 1 - i) for i, e in enumerate(w)))
    mod = Q ** L
    y0 = -R * A * pow(P ** L, -1, mod) % mod
    if coset is not None:
        k = (coset - y0) * pow(mod, -1, 115) % 115
        y0 += k * mod
    if y0 == 0:
        y0 = mod * (115 if coset is not None else 1)
    ys = [y0]
    for e in w:
        num = P * ys[-1] + R * e
        need(num % Q == 0, 'num % Q == 0')
        ys.append(num // Q)
    return ys

def kernel(w, t, n):
    W = 1 << 60
    rows = []
    for i in range(n + 1):
        rows.append([1 if j == i else 0 for j in range(n + 1)] + [W * w[h + i] for h in range(t)])
    B = fmpz_mat(rows).lll()
    out = []
    for r in range(B.nrows()):
        v = [int(B[r, j]) for j in range(n + 1 + t)]
        if all((x == 0 for x in v[n + 1:])) and any(v[:n + 1]):
            out.append(v[:n + 1])
    return out

def word_of(y0, J):
    w, y = ([], y0)
    for _ in range(J):
        e = 0 if y % Q == 0 else 1 if (y + 1) % Q == 0 else None
        if e is None:
            return None
        w.append(e)
        y = (P * y + R * e) // Q
    return w

def least_survivor_words(J):
    res = [(0, 0)]
    for j in range(J):
        Pj = pow(P, j, Q)
        inv = pow(Pj, -1, Q)
        new = []
        for r, yj in res:
            for e in (0, 1):
                k = (-e - yj) * inv % Q
                rr = r + k * Q ** j
                y = yj + P ** j * k
                new.append((rr, (P * y + R * e) // Q))
        res = new
    return sorted((r if r > 0 else Q ** J for r, _ in res))
