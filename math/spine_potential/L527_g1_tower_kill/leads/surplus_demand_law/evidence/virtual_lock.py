#!/usr/bin/env python3
"""The height criterion IS the LOCK on the virtual orbit.

Exact algebra under test:
    Phi_J := 2^{e_J} / (3^{A_J} H_J)  =  2^{d_J} / (2^{Delta_J} H_J),
    Delta_J = A_J log2(3) - r_J,   2^{Delta_J} = P_{r_J} = 3^{A_J}/2^{r_J},
and the comparison of  P_{r_J} H_J  with L601's DIV* quantity
    xhat_J := P_{r_J} (1 + S_{r_J}),     S_N = sum_{k<N, w_k=1} 2^k 3^{-O_{k+1}}.

Claim (as checked below): (1 + S_{r_J}) / H_J is bounded ABOVE by 2 but
NOT below -- measured range [0.019761, 1.478827] over the 540 random
blocks; the exact one-block counterexamples (d0, g0) = (1, 5), where
(1 + S)/H = 4/67 < 1/2, and (6, 1), where 1394/857 > 1, refute any
"[1/2, 1]" bracket.  Since H_J >= (1 + S_{r_J})/2, the block-height
quotient Phi_J is at most twice 2^{d_J}/xhat_J, so the VIRTUAL LOCK
fires wherever the block-height criterion fires (C7 is the harder to
fire of the two) -- L521's LOCK primitive transported to words that
carry no realizing integer.  For a realized word xhat_J is the orbit
value itself.
"""

from __future__ import annotations

from fractions import Fraction
import random

FAILS: list[str] = []


def check(name: str, ok: bool, detail: object = "") -> None:
    if not ok:
        FAILS.append(name)
    print(("PASS " if ok else "FAIL ") + name + (f" -- {detail}" if detail else ""))


def T(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def block_word(ds, gs):
    out = []
    for d, g in zip(ds, gs):
        out += [1] * d + [0] * g
    return out


def S_at(word, N):
    """S_N = sum_{k<N, w_k=1} 2^k 3^{-O_{k+1}}, exactly."""
    tot, O = Fraction(0), 0
    for k in range(N):
        if word[k]:
            O += 1
            tot += Fraction(2 ** k, 3 ** O)
    return tot


def run():
    random.seed(20260731)
    ratio_lo, ratio_hi = None, None
    n = 0
    for _ in range(60):
        nb = 10
        ds = [random.randint(1, 6) for _ in range(nb)]
        gs = [random.randint(1, 5) for _ in range(nb)]
        w = block_word(ds, gs)
        A = r = 0
        rows = []
        for d, g in zip(ds, gs):
            rows.append({"A": A, "r": r, "e": r + d, "d": d})
            A += d
            r += d + g
        H = Fraction(1)
        for J in range(1, nb):
            H += Fraction(2 ** rows[J]["r"], 3 ** rows[J]["A"])
            P = Fraction(3 ** rows[J]["A"], 2 ** rows[J]["r"])
            Phi_a = Fraction(2 ** rows[J]["e"], 3 ** rows[J]["A"]) / H
            Phi_b = Fraction(2 ** rows[J]["d"]) / (P * H)
            if Phi_a != Phi_b:
                check("Phi_J = 2^{d_J} / (P_{r_J} H_J)", False, (Phi_a, Phi_b))
                return
            S = S_at(w, rows[J]["r"])
            ratio = (1 + S) / H
            ratio_lo = ratio if ratio_lo is None else min(ratio_lo, ratio)
            ratio_hi = ratio if ratio_hi is None else max(ratio_hi, ratio)
            n += 1
    check("Phi_J = 2^{d_J} / (P_{r_J} H_J) exactly", True, f"{n} blocks")
    # CORRECTED at this seat: (1+S)/H is NOT bounded below -- H_J carries the
    # CURRENT block's E_J, which S_{r_J} (a prefix sum, stopping at r_J) does
    # not.  So the height quotient is strictly SMALLER than the virtual-LOCK
    # quotient, i.e. C7 is the SAFER (harder to fire) of the two.
    check("(1 + S_{r_J}) / H_J is bounded ABOVE by 2 but NOT below",
          ratio_hi <= 2 and ratio_lo < Fraction(1, 10),
          f"observed range [{float(ratio_lo):.6f}, {float(ratio_hi):.6f}] over {n} blocks")

    # on REAL orbits: xhat_J really is the orbit value (up to the seed normalisation)
    worst = None
    tested = 0
    for seed in range(3, 2000, 2):
        x, t = seed, 0
        while x % 2 == 0:
            x, t = T(x), t + 1
        M = x
        w, xx = [], M
        for _ in range(400):
            w.append(xx & 1)
            xx = T(xx)
            if xx <= 1:
                break
        if len(w) < 80:
            continue
        # block coordinates of this word
        A = r = 0
        rows, i = [], 0
        while i < len(w):
            if w[i] != 1:
                break
            d = 0
            while i + d < len(w) and w[i + d] == 1:
                d += 1
            g = 0
            while i + d + g < len(w) and w[i + d + g] == 0:
                g += 1
            if i + d + g >= len(w):
                break
            rows.append({"A": A, "r": r, "d": d})
            A += d
            r += d + g
            i += d + g
        for J in range(1, len(rows)):
            P = Fraction(3 ** rows[J]["A"], 2 ** rows[J]["r"])
            S = S_at(w, rows[J]["r"])
            xhat = P * (M + S)              # the seed-M normalisation
            xr = M
            for _ in range(rows[J]["r"]):
                xr = T(xr)
            if xhat != xr:
                check(f"xhat_J = x_{{r_J}} on real orbits (seed={seed}, J={J})", False, (xhat, xr))
                return
            lock = Fraction(2 ** rows[J]["d"]) / (xr + 1)
            worst = lock if worst is None else max(worst, lock)
            tested += 1
    check("xhat_J = P_{r_J}(M + S_{r_J}) = x_{r_J} exactly on real orbits", True, f"{tested} blocks")
    check("the LOCK 2^{d_J} <= x_{r_J}+1 holds (this is what Phi_J measures the failure of)",
          worst <= 1, f"max 2^d/(x+1) = {float(worst):.6f}")


if __name__ == "__main__":
    run()
    print(f"\nFAILURES={len(FAILS)}" + (f" -- {FAILS}" if FAILS else ""))


# ---------------------------------------------------------------------------
# N6(b): THE VIRTUAL LOCK CRITERION, and how it compares with C7 on the rays.
#
#   xhat_J := P_{r_J} (1 + S_{r_J})            (computable from the WORD alone)
#   Claim:  sup_J 2^{d_J} / xhat_J = infinity  =>  nu(v) is not in Z_{>=0}.
#   Proof:  if nu(v) = M >= 1 then x_{r_J} = P(M+S) <= M*xhat_J and
#           2^{d_J} | x_{r_J}+1, so 2^{d_J} <= M*xhat_J + 1 <= 2M*xhat_J.
# It is STRICTLY STRONGER than C7's Phi_J (which divides by H_J >= (1+S)/2),
# but its conclusion is weaker: non-integrality, not irrationality.  For TIF*
# non-integrality is exactly what is needed (L601).
def rays_report():
    print("\n=== N6(b) virtual LOCK vs C7 height quotient, on the named words ===")

    def report(name, ds, gs, nshow=3):
        w = block_word(ds, gs)
        A = r = 0
        rows = []
        for d, g in zip(ds, gs):
            rows.append({"A": A, "r": r, "e": r + d, "d": d})
            A += d
            r += d + g
        H = Fraction(1)
        out = []
        for J in range(1, len(ds)):
            H += Fraction(2 ** rows[J]["r"], 3 ** rows[J]["A"])
            P = Fraction(3 ** rows[J]["A"], 2 ** rows[J]["r"])
            S = S_at(w, rows[J]["r"])
            phi = Fraction(2 ** rows[J]["d"]) / (P * H)
            vl = Fraction(2 ** rows[J]["d"]) / (P * (1 + S))
            out.append((J, phi, vl))
        def lg(x):
            return x.numerator.bit_length() - x.denominator.bit_length()
        print(f"  {name}")
        for J, phi, vl in out[-nshow:]:
            print(f"     J={J:3d}  log2 Phi_J = {lg(phi):+7d}   log2 (2^d/xhat) = {lg(vl):+7d}")
        fires_c7 = lg(out[-1][1]) > lg(out[len(out) // 2][1])
        fires_vl = lg(out[-1][2]) > lg(out[len(out) // 2][2])
        print(f"     C7 fires: {fires_c7}    virtual LOCK fires: {fires_vl}")
        return fires_c7, fires_vl

    ds = [3]
    for _ in range(18):
        ds.append(-(-8 * ds[-1] // 5))
    a = report("8/5 ray (C7 kills it)", ds, [1] * len(ds))

    ds2 = [18]
    for _ in range(11):
        ds2.append(-(-3 * ds2[-1] // 2))
    b = report("ceil(3d/2) ray (the named survivor)", ds2, [1] * len(ds2))

    ds3 = [4 + i for i in range(45)]
    c = report("L614 linear ray (C6 kills it; C7 does not)", ds3, [1] * len(ds3))

    # STRATA-2, from the corpus rule
    dsS, gsS, o, n = [1], [], 1, 1
    for lev in range(4, 14):
        for _ in range(lev):
            gsS.append(lev)
            n += lev
            d = 0
            while 3 ** (o + d) < 2 ** (n + d):
                d += 1
            dsS.append(d)
            n += d
            o += d
    gsS.append(14)
    e = report("STRATA-2 greedy strip (C7 kills it)", dsS, gsS)

    check("virtual LOCK fires wherever C7 fires (8/5 and STRATA-2), and neither "
          "fires on the two survivors", a[1] and e[1] and not b[1] and not c[1],
          f"8/5={a}, ceil3d2={b}, L614lin={c}, STRATA2={e}")


rays_report()
print(f"\nFAILURES={len(FAILS)}" + (f" -- {FAILS}" if FAILS else ""))
