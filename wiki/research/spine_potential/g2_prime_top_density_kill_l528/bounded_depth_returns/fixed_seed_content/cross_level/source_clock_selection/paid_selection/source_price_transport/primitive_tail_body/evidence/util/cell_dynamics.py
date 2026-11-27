"""Exact cell transport, consumer coordinates, and paid witness reconstruction.

Author tests, not an asymptotic supplier or a verification of a source theorem.
Run directly; all outputs are JSON on stdout. No floating decisions.
"""
from fractions import Fraction as F
from math import gcd, lcm
import json

from body_arithmetic import orbit, v, need, body_price, local


def primitive(a, b):
    g = gcd(a, b)
    return a // g, b // g, g


def pullback(z, p, ys, aa, ee, t, al, be):
    A, B, G = primitive(aa[t]*al, ee[t]*al + 2**t*be)
    V = A*z+B
    need(V*G == 2**t*(al*ys[t]+be), 'whole source evaluation')
    return A, B, G, V


def member(z, p, ys, aa, ee, ks, t, M0, q, al, be):
    Y, k = ys[t], ks[t]
    S = al*Y+be
    need(al > 0 and S > 0 and gcd(al, be) == 1, 'local domain')
    A, B, G, V = pullback(z, p, ys, aa, ee, t, al, be)
    nu = v(V, 2)
    Q = F(2**nu, A+abs(B))
    actual = A % 2 == 1 and nu >= M0 and Q >= F(1, q)
    j, w = v(S, 2), v(al, 2)
    d = S // (2**j * p**min(v(S, p), k))
    C, rho = F(ee[t], aa[t]), F(2**t, aa[t])
    proposed_nu = t+j-w
    lower = rho*S*(d-q)/(d*(z-1))
    upper = rho*S*(d+q)/(d*(z+1))
    proposed = min(j, w) == 0 and proposed_nu >= M0 and lower <= al <= upper
    need(actual == proposed, 'exact local criterion, including even alpha')
    if actual:
        need(nu == proposed_nu, 'eligible precision')
        need(d == V//2**nu, 'original core, not merely fully stripped S core')
        exactQ = rho*S / (d*(al+abs(al*C+rho*be)))
        need(Q == exactQ, 'signed local formula for original quality')
        # The primitive original is fixed. Its cell parameters alone move.
        r = min(k, v(A, p))
        h = A//p**r
        expect = (2**max(t-nu, 0)*h,
                  2**max(nu-t, 0)*p**(k-r)*d - 2**max(t-nu, 0)*h*Y)
        need(expect == (al, be), 'original cell reconstruction')
    return actual, (A, B, G, V, nu, Q, d)


def det(M):
    return (M[0][0]*(M[1][1]*M[2][2]-M[1][2]*M[2][1])
            -M[0][1]*(M[1][0]*M[2][2]-M[1][2]*M[2][0])
            +M[0][2]*(M[1][0]*M[2][1]-M[1][1]*M[2][0]))


def embed(z, ys, aa, ee, M0, A, B):
    inds = (M0-1, M0, M0+1)
    mat = [[2**i*ys[i] for i in inds], [aa[i+1] for i in inds],
           [2**(i+1)*ys[i+1] for i in inds]]
    D = det(mat)
    need(D != 0, 'first bank has rank three')
    target = (0, A, A*z+B)
    sol = []
    for j in range(3):
        mm = [row[:] for row in mat]
        for i in range(3):
            mm[i][j] = target[i]
        sol.append(F(det(mm), D))
    sigma = lcm(*(u.denominator for u in sol))
    row = [int(sigma*u) for u in sol]
    output = (sum(c*aa[i+1] for c, i in zip(row, inds)),
              sum(c*ee[i+1] for c, i in zip(row, inds)))
    need(output == (sigma*A, sigma*B), 'complete output coordinates')
    need(gcd(*output) == sigma and gcd(*row) == 1, 'both contents')
    need(sigma % 2 == sum(row) % 2 == 1, 'odd scalar and root')
    need(sum(c*2**i*ys[i] for c, i in zip(row, inds)) == 0, 'literal zero')
    U = max(i for c, i in zip(row, inds) if c)
    Jc = F(sum(abs(c)*(aa[i+1]+ee[i+1]) for c, i in zip(row, inds)), sigma)
    Je = F((aa[U+1]+ee[U+1])*sum(abs(c) for c in row), sigma)
    need(A+abs(B) <= Jc <= Je, 'distinct fully paid norms')
    return {'support': inds, 'row': row, 'scalar': sigma, 'row_content': gcd(*row),
            'output_content': gcd(*output), 'endpoint': U,
            'J_column': str(Jc), 'J_endpoint': str(Je)}, Jc, Je


res = {}
count = members = moved = 0
division_counts = {}
for p, x in ((3, 27), (3, 31), (3, 703), (5, 7)):
    z = (p-2)*x+1
    ys, aa, ee, ks = orbit(z, p, 75)
    M0 = v(z, 2)
    for t in (0, 1, 2, 9, 11, 15, 20, 23, 26, 40, 60):
        for q in (2, 8):
            for al in range(1, 17):
                for be in range(-16, 17):
                    if gcd(al, be) != 1 or al*ys[t]+be <= 0:
                        continue
                    ok, data = member(z, p, ys, aa, ee, ks, t, M0, q, al, be)
                    count += 1
                    if not ok:
                        continue
                    members += 1
                    A, B, G, V, nu, Q, d = data
                    even = ys[t] % 2 == 0
                    an, bn, g = primitive(2*al, p*be if even else be-al)
                    if even:
                        expectedg = (2 if be % 2 == 0 else 1)*(p if al % p == 0 else 1)
                    else:
                        expectedg = 2 if (al % 2 and be % 2) else 1
                    need(g == expectedg, 'exact step content')
                    okn, dn = member(z, p, ys, aa, ee, ks, t+1, M0, q, an, bn)
                    need(okn and dn[:2] == (A, B) and dn[3] == V and dn[5] == Q,
                         'bijective whole-body transport preserves original and quality')
                    S, Sn = al*ys[t]+be, an*ys[t+1]+bn
                    need(Sn*g == (p if even else 1)*S, 'local evaluation transport')
                    division_counts[str((p, 'E' if even else 'C', g))] = division_counts.get(
                        str((p, 'E' if even else 'C', g)), 0)+1
                    # Exact price-to-original and paid-comparison factor.
                    hloc = gcd(2**t*A, aa[t]*B-A*ee[t])
                    need(hloc == 2**min(t, nu)*p**min(ks[t], v(A, p)), 'full local content')
                    if p == 3:
                        n = z-1
                        unshiftA, unshiftB = A, A+B
                        unshiftal, unshiftbe = al, al+be
                        need(unshiftA*n+unshiftB == V, 'unshifted evaluation')
                        need(unshiftal*(ys[t]-1)+unshiftbe == S, 'unshifted local evaluation')
                        Qu = F(2**nu, unshiftA+abs(unshiftB))
                        need(Q/2 <= Qu <= 2*Q, 'exact coordinate quality comparison')
                        need(max(unshiftal, abs(unshiftbe)) <= 2*max(al, abs(be)),
                             'intrinsic consumer coefficient comparison')
                    moved += 1
res['local_and_transport'] = {'pairs': count, 'members': members,
                             'transitions': moved, 'divisions': division_counts}

# The prescribed ordinary fixed-dual replay, independent of optimizer code.
ys, aa, ee, ks = orbit(61356, 3, 7)
beta = (F(-55, 1656616), F(-5061925, 9), F(15185665, 1656616))
col5 = (2**5*ys[5], aa[6], 2**6*ys[6])
ratio = sum(b*c for b, c in zip(beta, col5))/(aa[6]+ee[6])
need(ratio == F(5, 3), '61356 violation')
res['fixed_dual_replay'] = {'z': 61356, 'column': 5, 'state': ys[5], 'ratio': str(ratio)}

# Complete renewals: retain every original coefficient and actual paid endpoint.
renewals = []
for p, x, q, cuts in ((3, 27, 2, (9, 11, 23, 26)),
                      (3, 27, 8, (23, 26)), (3, 31, 2, (11, 15)),
                      (5, 7, 2, (40, 81))):
    z = (p-2)*x+1
    ys, aa, ee, ks = orbit(z, p, max(cuts)+5)
    M0 = v(z, 2)
    for t in cuts:
        rows, nslices = body_price(z, p, q, M0, t, ys[t], ks[t])
        selected = []
        for price, A, B in rows:
            al, be = local(z, aa, ee, t, A, B)
            need(price == max(al, abs(be)), 'intrinsic witness price')
            ok, data = member(z, p, ys, aa, ee, ks, t, M0, q, al, be)
            need(ok, 'selected original eligible')
            paid, Jc, Je = embed(z, ys, aa, ee, M0, A, B)
            h = gcd(2**t*A, aa[t]*B-A*ee[t])
            comparison = F(max(2**t, aa[t]+ee[t]), h)
            need(price <= comparison*(A+abs(B)) <= comparison*Jc <= comparison*Je,
                 'complete local-to-paid comparison retains prefix and content')
            selected.append({'A': A, 'B': B, 'local': (al, be), 'price': price,
                             'nu': data[4], 'Q': str(data[5]), 'core': data[6],
                             'local_content': h, 'comparison_factor': str(comparison),
                             'paid': paid})
        need(selected[0]['A']*selected[1]['B'] != selected[1]['A']*selected[0]['B'],
             'independent nonconstant nonzero originals')
        renewals.append({'p': p, 'x': x, 'q': q, 'cut': t, 'Y': ys[t],
                         'Bq': max(r[0] for r in rows), 'selected': selected})
res['renewals'] = renewals

print(json.dumps(res, indent=2))
