"""Exact finite remainder for arbitrary two constant-padding blocks.

The infinite tail uses the published Rhin bound recorded in the corpus.
This script checks only its exact constants and the complete finite remainder.
"""
import json
from fractions import Fraction as F
from math import gcd
from pathlib import Path
REPO = next(p for p in Path(__file__).resolve().parents if (p/'pyproject.toml').exists())
BASE = Path(__file__).resolve().parents[1]
OUT = BASE/'output'
OUT.mkdir(exist_ok=True)
MATCHED = REPO/'wiki/research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/matched_paths/evidence'



def need(ok, label):
    if not ok:
        raise ArithmeticError(label)


def row(a):
    alpha, u = 3 ** (a + 4), 2 ** (a + 8)
    return alpha, u, alpha + 2 ** (a + 1)


def power_row(a, r):
    alpha, u, c = row(a)
    ap, up = alpha**r, u**r
    return ap, up, c * ((ap-up)//(alpha-u))


need(3**77 > 2**122, "lambda_3 > 2^(1/11)")
need(3**11 > 2**12, "lambda_(b+1)/lambda_b > 2^(1/11)")
need(3**124 > 6000*(252*31)**14, "uniform tail base r=31")
need(3**4 * 31**14 > 32**14, "uniform tail induction")
constants = []
for a in range(3):
    alpha, u, c = row(a)
    g = gcd(c, u-alpha)
    n, d = c//g, (u-alpha)//g
    need(F(alpha, u) > F(1, 4), "low slope lower bound")
    gamma3 = n + F(d*2203, 139)
    need(0 < gamma3 < 6000, "all-b cancellation coefficient bound")
    constants.append(dict(a=a, n=n, d=d, gamma_max=str(gamma3)))

count = positive = odd_positive = survivors = 0
minimum_q = None
missing = []
best_ratio = None
by_a = []
for a in range(3):
    n, d = constants[a]['n'], constants[a]['d']
    acount = apos = 0
    for r in range(1, 31):
        pa, ua, ca = power_row(a, r)
        # The strict necessary count bound is (b-2)*s < 22*r.
        for b in range(3, 22*r+2):
            beta, v, cb = row(b)
            ps = vs = 1
            for s in range(1, (22*r-1)//(b-2)+1):
                ps *= beta
                vs *= v
                cs = cb * ((ps-vs)//(beta-v))
                E, L = (a+8)*r+(b+8)*s, (a+4)*r+(b+4)*s
                D = ua*vs-pa*ps
                count += 1
                acount += 1
                if D <= 0:
                    continue
                positive += 1
                apos += 1
                odd_positive += (r+s) % 2
                C = ps*ca+ua*cs
                K = d*cs-n*(vs-ps)
                need(D*(d*C-n*D) == ua*K*D, "cancellation identity")
                need(0 < K < 6000*ps, "strict K bound on finite cases")
                need(E < 252*r, "total exponent bound")
                q = D//gcd(C, D)
                if minimum_q is None or q < minimum_q['q']:
                    minimum_q = dict(a=a, b=b, r=r, s=s, q=q)
                ratio = F(D, K)
                if best_ratio is None or ratio < best_ratio[0]:
                    best_ratio = (ratio, dict(a=a, b=b, r=r, s=s, D=D, K=K))
                if K % D == 0:
                    survivors += 1
                    raise ArithmeticError(f"necessary divisor survives at {(a,b,r,s)}")
                if (r+s) % 2 and D % 43 == 0:
                    G = (C+D)//258
                    dd, gg, vd, vg = D, G, 0, 0
                    while dd % 43 == 0:
                        dd //= 43
                        vd += 1
                    while gg % 43 == 0:
                        gg //= 43
                        vg += 1
                    if vg == vd-1 and len(missing) < 6:
                        # Clearing the actual complete source multiplies K by q.
                        need((q*K) % D == 0, "full-forcing clearing survives")
                        missing.append(dict(a=a, b=b, r=r, s=s, q=q,
                                            anchor=str(F(C,D)), v43D=vd, v43G=vg))
    by_a.append(dict(a=a, tested=acount, positive=apos))

out = dict(constants=constants, tested=count, positive=positive,
           odd_positive=odd_positive, surviving_divisors=survivors,
           by_a=by_a, minimum_q=minimum_q,
           minimum_D_over_K=str(best_ratio[0]), minimizer=best_ratio[1],
           missing43_cleared_controls=missing)
(OUT/'two_blocks.json').write_text(json.dumps(out, indent=2)+'\n')
print(json.dumps(out, indent=2))
