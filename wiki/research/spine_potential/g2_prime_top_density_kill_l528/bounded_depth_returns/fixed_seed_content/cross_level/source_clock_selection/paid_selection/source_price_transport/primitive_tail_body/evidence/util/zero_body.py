"""Exact zero-evaluation face of the paid body, on whole ordinary prefixes.

Every check is active with Python optimization. No infinite DIV source is
claimed. Finite full-pd labels use a verified eventual 2,3 shifted cycle.
"""

from fractions import Fraction as F
from math import gcd
import json


def need(ok, message):
    if not ok:
        raise AssertionError(message)


def v2(n):
    n = abs(n)
    need(n > 0, "valuation of zero")
    return (n & -n).bit_length() - 1


def orbit(z, p, horizon, stop_cycle=False):
    zs, aa, ee = [z], [1], [0]
    for t in range(horizon):
        y, a, b = zs[-1], aa[-1], ee[-1]
        if y % 2 == 0:
            zs.append(p*y//2)
            aa.append(p*a)
            ee.append(p*b)
        else:
            zs.append((y+1)//2)
            aa.append(a)
            ee.append(b+2**t)
        need(aa[-1]*z+ee[-1] == 2**(t+1)*zs[-1], "literal prefix")
        if stop_cycle and zs[-1] == 2:
            # Include the actual complete cycle and one further E column.
            if len(zs) >= 4 and zs[-3] == 2:
                break
    return zs, aa, ee


def fullpd_flags(zs):
    need(zs[-3:] == [2, 3, 2], "verified entire future cycle")
    ans = [False]*len(zs)
    # Beyond the displayed endpoint the maximum is no larger than its 3-2t.
    peak = 3-2*(len(zs)-1)
    for t in reversed(range(len(zs))):
        value = 3*v2(zs[t])-2*t
        peak = max(peak, value)
        ans[t] = value == peak
    return ans


def check_pair(z, p, zs, aa, ee, T, N):
    need(zs[T] % 2 == zs[N] % 2 == 0, "two actual E columns")
    a, b = aa[T], aa[N]
    c, d = F(ee[T], a), F(ee[N], b)
    need(d > c, "nonzero slope change")
    delta = d-c
    x0, x1 = 2**T*zs[T], 2**N*zs[N]
    gg = gcd(x0, x1)
    row = (x1//gg, -x0//gg)
    need(gcd(*row) == 1, "primitive coefficient row")
    A = row[0]*aa[T+1]+row[1]*aa[N+1]
    B = row[0]*ee[T+1]+row[1]*ee[N+1]
    need(A > 0 and B == -z*A, "complete zero-evaluation output")
    need(gcd(A, B) == A, "complete output content")
    need(A % 2 == 1, "odd scalar at eligible later E")
    need(row[0]*x0+row[1]*x1 == 0, "literal root")
    k0, k1 = aa[T+1]+ee[T+1], aa[N+1]+ee[N+1]
    col = F(k0*abs(row[0])+k1*abs(row[1]), A)
    end = F(k1*(abs(row[0])+abs(row[1])), A)
    closed_col = ((1+c)*(z+d)+(1+d)*(z+c))/delta
    closed_end = (1+d)*(F(b, a)*(z+d)+(z+c))/delta
    need(col == closed_col, "exact column formula")
    need(end == closed_end, "complete actual endpoint formula")
    # A two-coordinate dual, valid on EVERY actual intermediate column.
    u = (c+d+2*c*d)/delta
    v = -(2+c+d)/delta
    need(u-v*z == col, "zero-ray dual objective")
    for j in range(T, N+1):
        kk = aa[j+1]+ee[j+1]
        need(abs(u*aa[j+1]+v*ee[j+1]) <= kk, "full-bank weighted dual")
    # Local image of the primitive zero ray, with full local content.
    al, be = 2**T, -aa[T]*z-ee[T]
    local_g = gcd(al, be)
    need((al//local_g, be//local_g) == (1, -zs[T]), "local zero-ray price")
    return {"T": T, "N": N, "depth": v2(zs[T]), "delta": str(delta),
            "scalar": A, "row": list(row), "column": str(col),
            "endpoint": str(end), "endpoint_ratio": str(end/col),
            "local_price": zs[T]}


out = {"ordinary_three": {}, "native_five": {}, "signed_controls": {}}
for p in (3, 5):
    total, full, finite_floor, later = 0, 0, 0, 0
    examples = []
    sources = (1, 3, 7, 27, 97, 871, 61355, 77671, 837799)
    for x in sources:
        z = (p-2)*x+1
        zs, aa, ee = orbit(z, p, 800 if p == 3 else 180, stop_cycle=p == 3)
        pd = fullpd_flags(zs) if p == 3 else [False]*len(zs)
        for T in range(len(zs)-3):
            if zs[T] % 2:
                continue
            e = v2(zs[T])
            C = T+e
            N = C
            if N >= len(zs)-1:
                continue
            while N < len(zs)-1 and zs[N] % 2:
                N += 1
            if N >= len(zs)-1:
                continue
            result = check_pair(z, p, zs, aa, ee, T, N)
            need(F(aa[N], aa[T]) == p**e, "first-return multiplier")
            c, d = F(ee[T], aa[T]), F(ee[N], aa[N])
            need(F(result["endpoint_ratio"]) <= p**e*(1+d)/(1+c),
                 "bounded-depth endpoint factor")
            total += 1
            full += pd[T]
            finite_floor += min(zs[:N+2]) >= z
            if x == 27 and pd[T] and len(examples) < 6:
                examples.append({"x": x, "full_pd": True, **result})
            candidates = [j for j in range(N+1, min(len(zs)-1, N+24))
                          if zs[j] % 2 == 0]
            if candidates:
                check_pair(z, p, zs, aa, ee, T, candidates[-1])
                later += 1
    out["ordinary_three" if p == 3 else "native_five"] = {
        "first_return_checks": total, "later_E_checks": later,
        "certified_full_pd_checks": full, "finite_whole_floor_checks": finite_floor,
        "examples": examples}

# Signed periodic controls have L=z+C_infinity=0, so the positive asymptotic
# blow-up argument must not apply. Check the literal two-E row separately.
for z in (-4, -16):
    zs, aa, ee = orbit(z, 3, 80)
    rows = 0
    for T in range(30):
        if zs[T] == 0 or zs[T] % 2:
            continue
        for N in range(T+1, 50):
            if zs[N] == 0 or zs[N] % 2 or F(ee[N], aa[N]) <= F(ee[T], aa[T]):
                continue
            x0, x1 = 2**T*zs[T], 2**N*zs[N]
            gg = gcd(x0, x1)
            row = (x1//gg, -x0//gg)
            A = row[0]*aa[T+1]+row[1]*aa[N+1]
            B = row[0]*ee[T+1]+row[1]*ee[N+1]
            need(A*z+B == 0 and gcd(A, B) == abs(A), "signed zero control")
            need(abs(F(ee[N], aa[N])+z) < abs(F(ee[T], aa[T])+z),
                 "signed shadow converges to -z")
            rows += 1
            break
    out["signed_controls"][str(z)] = {"zero_rows": rows, "L": 0}

print(json.dumps(out, indent=2))
