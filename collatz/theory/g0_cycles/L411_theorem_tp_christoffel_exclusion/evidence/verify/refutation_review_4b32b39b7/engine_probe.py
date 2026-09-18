"""Attack (5): the ENGINE clause.  X(u, v) is undefined in the subject.  Probe the
natural candidate X = rho_u D_v - rho_v D_u = D_u D_v (x_u - x_v) and record,
over ALL binary words w of length <= LMAX and EVERY factorization w = u v
(u, v nonempty), whether g = gcd(rho(w), D(w)) divides X, divides gcd(D_u,D_v) X,
and how often g > 1 at all.  Also the identity D_u D_v rho(uv) = Q X (mod D(uv)),
Q = 3^{b_v} D_u, is checked (so g | gcd(D_u, D_v) * X is a theorem; g | X is not).
"""
import itertools, sys
from math import gcd

def rho_D(w):
    n = len(w); b = sum(w)
    rho = 0
    for k in range(n):
        if w[k]:
            rho += 3 ** sum(w[k + 1:]) * 2 ** k
    return rho, 2 ** n - 3 ** b

LMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 14
tot = 0; g_gt1 = 0; divX = 0; notdivX = []; div_gX = 0; identity_fail = 0
for n in range(2, LMAX + 1):
    for w in itertools.product((0, 1), repeat=n):
        rw, Dw = rho_D(w)
        g = gcd(rw, abs(Dw))
        for cut in range(1, n):
            u, v = w[:cut], w[cut:]
            ru, Du = rho_D(u); rv, Dv = rho_D(v)
            X = ru * Dv - rv * Du
            Q = 3 ** sum(v) * Du
            if (Du * Dv * rw - Q * X) % Dw != 0:
                identity_fail += 1
            tot += 1
            if g > 1:
                g_gt1 += 1
            if X % g == 0:
                divX += 1
            else:
                notdivX.append((''.join(map(str, w)), cut, g, X, Du, Dv, gcd(Du, Dv)))
            if (gcd(Du, Dv) * X) % g == 0:
                div_gX += 1
print(f"words of length 2..{LMAX}, all factorizations: {tot}")
print(f"identity D_u D_v rho(uv) == Q X (mod D(uv)) failures: {identity_fail}")
print(f"factorizations with gcd(rho(w), D(w)) > 1: {g_gt1}")
print(f"g | X (X = rho_u D_v - rho_v D_u): {divX}/{tot};  g | gcd(D_u,D_v) X: {div_gX}/{tot}")
print("examples where g does NOT divide X:")
for e in notdivX[:8]:
    print("  ", e)
