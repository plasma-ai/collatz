"""Finite, exact certificates for original-source descent on 8^N-5.

B=2^(3N-2), U=B-1.  A state has core a*B-b and depth D.
Binary guards are calculated at B=0, and ternary guards on one fixed
source cylinder B=r mod 3^K.  All coefficients and guards are rational
and exact.  A budgeted miss is not a proof of noncoverage.
"""

import heapq
import time
from fractions import Fraction as F

INF = 10**9


def vp(z, p):
    z = F(z)
    if not z:
        return INF
    a, b, v = (abs(z.numerator), z.denominator, 0)
    while a % p == 0:
        a //= p
        v += 1
    while b % p == 0:
        b //= p
        v -= 1
    return v


def oracle(a, b, r, K):
    precision = K + vp(a, 3)
    v = vp(a * r - b, 3)
    return (min(v, precision), v < precision)


def T(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2


def psi(x):
    w = x + 1
    a = vp(w, 2)
    b = vp(w, 3)
    return (w // (2**a * 3**b), a + b)


def trace(x, t):
    for _ in range(t):
        x = T(x)
    return x


def replay(r, K, path, minM, endpoint, terminal=None):
    """Produce two actual members of the original exponent family."""
    modulus = 3**K
    period = 3 ** max(K - 2, 0)
    residue = next(j for j in range(period) if 2 * pow(64, j, modulus) % modulus == r)
    j = residue
    while 6 * j + 1 < minM:
        j += period
    out = []
    for jj in (j, j + period):
        M = 6 * jj + 1
        B = 2**M
        U = B - 1
        n = 4 * U - 1
        W, D = (U, 2)
        A = Z = 0
        for kind, h, valuation in path:
            if kind == "I":
                R = 2 ** (D - h + 1) * 3**h * W - 1
                b = vp(R, 3)
                if valuation >= 0:
                    if not b == valuation:
                        raise RuntimeError("b == valuation")
                elif not b >= -valuation - 1:
                    raise RuntimeError("b >= -valuation - 1")
                Wnew, Dnew = (R // 3**b, b)
                aa, bb = (b + 1, h)
            else:
                x = (3**D * W - 1) // 2
                a = vp(x + 1, 2)
                b = vp(x + 1, 3)
                if not a == h:
                    raise RuntimeError("a == h")
                if valuation >= 0:
                    if not b == valuation:
                        raise RuntimeError("b == valuation")
                elif not b >= -valuation - 1:
                    raise RuntimeError("b >= -valuation - 1")
                Wnew, Dnew = psi(x)
                aa, bb = (b, D + 1)
            A, Z = (aa + max(A - bb, 0), Z + max(bb - A, 0))
            W, D = (Wnew, Dnew)
        m = 2**D * W - 1
        if not 0 < W < U:
            raise RuntimeError("0 < W < U")
        if not trace(m, A) == trace(n, Z):
            raise RuntimeError("trace(m, A) == trace(n, Z)")
        out.append(
            {
                "N": 2 * jj + 1,
                "M": M,
                "source_steps": A,
                "attachment": Z,
                "original_bits": n.bit_length(),
                "output_bits": m.bit_length(),
                "output_depth": D,
            }
        )
    return out


def search(r, K, budget=20000, cap=256, maxsteps=80):
    start = (F(1), F(1), 2)
    q = [(F(1), 0, 0, start, 1, ())]
    known = {start: F(1)}
    serial = popped = 0
    unknown = 0
    begun = time.monotonic()
    while q and popped < budget:
        peak, length, _, state, minM, path = heapq.heappop(q)
        if known[state] != peak:
            continue
        popped += 1
        a, b, D = state
        if not (a > 0 and b > 0 and (vp(b, 2) == 0)):
            raise RuntimeError("a > 0 and b > 0 and (vp(b, 2) == 0)")
        v, exact = oracle(a, b, r, K)
        if not (exact and v == 0):
            raise RuntimeError("exact and v == 0")
        options = []
        for h in range(D + 1):
            f = 2 ** (D - h + 1) * 3**h
            options.append(("I", h, f * a, f * b + 1, minM, None))
        fa, fb = (3**D * a, 3**D * b - 1)
        if not fb > 0:
            raise RuntimeError("the rational negative shadow remains below -1")
        alpha = vp(fb, 2) - 1
        if not alpha >= 0:
            raise RuntimeError("alpha >= 0")
        newmin = max(minM, vp(fb, 2) + 1 - vp(fa, 2))
        options.append(
            ("F", alpha, fa / 2 ** (alpha + 1), fb / 2 ** (alpha + 1), newmin, alpha)
        )
        for kind, h, aa, bb, MM, baseD in options:
            v, exact = oracle(aa, bb, r, K)
            if not v >= 0:
                raise RuntimeError("v >= 0")
            anew, bnew = (aa / 3**v, bb / 3**v)
            action = (kind, h, v if exact else -v - 1)
            newpath = path + (action,)
            if anew < 1:
                threshold = (
                    1 / (1 - anew) if not exact else max(F(0), (1 - bnew) / (1 - anew))
                )
                while 2**MM <= threshold:
                    MM += 1
                row = {
                    "r": r,
                    "K": K,
                    "found": True,
                    "popped": popped,
                    "peak": str(max(peak, anew)),
                    "leading": str(anew),
                    "negative_center": str(bnew),
                    "minM": MM,
                    "exact_terminal_valuation": exact,
                    "path": newpath,
                    "unknown_branches": unknown,
                    "seconds": time.monotonic() - begun,
                }
                row["replays"] = replay(r, K, newpath, MM, (anew, bnew), not exact)
                return row
            if not exact:
                unknown += 1
                continue
            E = v if kind == "I" else baseD + v
            newstate = (anew, bnew, E)
            newpeak = max(peak, anew)
            if newpeak > cap or length + 1 >= maxsteps:
                continue
            if newstate not in known or newpeak < known[newstate]:
                known[newstate] = newpeak
                serial += 1
                heapq.heappush(q, (newpeak, length + 1, serial, newstate, MM, newpath))
    return {
        "r": r,
        "K": K,
        "found": False,
        "popped": popped,
        "queue_left": len(q),
        "budget": budget,
        "cap": cap,
        "maxsteps": maxsteps,
        "unknown_branches": unknown,
        "seconds": time.monotonic() - begun,
    }
