#!/usr/bin/env python3
"""CONVERGE attack drivers: the factor-height inequality, the height ceiling,
and the least good q for the presentation-delay gadget.

Definitions from the corpus rows only (L260(T1), L601); exact arithmetic
throughout (Fraction for heights, int elsewhere).  No attack code imported.

Parts
-----
A. FHI  (factor-height inequality):  for every factor v of w[0..N),
       H*_w(N) + 1 > 3^{O(v)} / 2^{|v|}.
   And the matching ceiling:  H*_w(N) + 1 <= 2 (3/2)^{O_N} <= 2 (3/2)^N.
B. The suffix-multiplier identity:
       Y_N = M(0,N) + (1/2) sum_{k<N, w_k=1} M(k+1,N),
       M(i,N) = 3^{O_N - O_i} / 2^{N-i}.
   (The 1/2 is load-bearing: CONVERGE's first draft omitted it and this check
   caught the error.  Equivalently Y_N = M(0,N) + sum_{w_k=1} 3^{O_N-O_{k+1}}/2^{N-k}.)
C. LEAST GOOD q: the smallest q for which the length-L_K parity word of 3^q+1
   carries the full K-language and stays under the L_K^6 height ceiling,
   found by EXHAUSTIVE upward scan from q = 1 -- so every printed row is the
   true minimum, and the default rows K = 2..7 are pinned to their known
   minima (3, 3, 4, 15, 27, 63).  (A bounded local search around a heuristic
   start cannot certify minimality; an earlier draft's q0-anchored scan
   printed false minima at K = 4..7.)  This decides whether the disproof's
   gadget is EFFICIENTLY PRESENTED (R_w(K) <= p_w(K)^{1+o(1)}) and whether
   an added log R price survives it.
"""

from fractions import Fraction
import json
import sys


def parity_word(n, length):
    w, x = [], n
    for _ in range(length):
        b = x & 1
        w.append(b)
        x = (3 * x + 1) // 2 if b else x // 2
    return w


def heights(w):
    """Y_j = H_w(j) for 0 <= j <= len(w), exactly."""
    y, out = Fraction(1), [Fraction(1)]
    for b in w:
        y = (3 * y + 1) / 2 if b else y / 2
        out.append(y)
    return out


def ones_prefix(w):
    O, out = 0, [0]
    for b in w:
        O += b
        out.append(O)
    return out


def full_language_and_height(n, L, K, ceiling):
    """Rich-and-low test on the first L parity bits of n, in one pass.

    Returns (is_rich, is_low, max_height) with exact arithmetic.  Short-circuits
    the height test; the language test needs the whole window.
    """
    w, x = [], n
    y, ymax = Fraction(1), Fraction(1)
    for _ in range(L):
        b = x & 1
        w.append(b)
        x = (3 * x + 1) // 2 if b else x // 2
        y = (3 * y + 1) / 2 if b else y / 2
        if y > ymax:
            ymax = y
    seen = set()
    for j in range(L - K + 1):
        seen.add(tuple(w[j:j + K]))
        if len(seen) == 1 << K:
            break
    return len(seen) == (1 << K), ymax <= ceiling, ymax


def main():
    checks, fails, out = [], 0, {}

    def ck(name, cond, data=None):
        nonlocal fails
        checks.append({"name": name, "pass": bool(cond), "data": data})
        if not cond:
            fails += 1
        print(("PASS " if cond else "FAIL ") + name + ("" if data is None else f" -- {data}"))

    # ------------------------------------------------------------------ Part A/B
    # exercised on a spread of words: sparse seeds, dense seeds, and the L614 tail
    def l614_word(d0, blocks):
        w, d = [], d0
        for _ in range(blocks):
            w += [1] * d + [0]
            d += 1
        return w

    test_words = {
        "2^280+1 prefix 900": parity_word(2 ** 280 + 1, 900),
        "2^64-1 prefix 400": parity_word(2 ** 64 - 1, 400),
        "27 prefix 200": parity_word(27, 200),
        "L614 d0=4 x40": l614_word(4, 40),
        "alternating (10)^200": [1, 0] * 200,
        "all ones 1^120": [1] * 120,
        "all zeros 0^120": [0] * 120,
    }

    fhi_ok = ceil_ok = ident_ok = True
    fhi_tight = []
    for name, w in test_words.items():
        N = len(w)
        Y = heights(w)
        O = ones_prefix(w)
        Hstar = max(Y)
        # A1: ceiling  H* + 1 <= 2 (3/2)^{O_N}
        if not (Hstar + 1 <= 2 * Fraction(3, 2) ** O[N]):
            ceil_ok = False
            print(f"  ceiling FAILS on {name}")
        # A2: FHI over every factor of every length (all windows)
        worst = Fraction(0)
        for i in range(N):
            for j in range(i + 1, N + 1):
                m = Fraction(3 ** (O[j] - O[i]), 2 ** (j - i))
                if m > worst:
                    worst = m
                if not (Hstar + 1 > m):
                    fhi_ok = False
                    print(f"  FHI FAILS on {name} window [{i},{j})")
        fhi_tight.append({"word": name, "H_star": float(Hstar),
                          "max_window_multiplier": float(worst),
                          "ratio": float((Hstar + 1) / worst)})
        # B: the suffix-multiplier identity, exactly.  CORRECTED: the sum carries a
        # factor 1/2, because C_N/2^N = sum 3^{O_N-O_{k+1}}/2^{N-k} = (1/2) sum M(k+1,N).
        for Nn in range(0, N + 1, max(1, N // 17)):
            tot = Fraction(3 ** O[Nn], 2 ** Nn) + sum(
                Fraction(3 ** (O[Nn] - O[k + 1]), 2 ** (Nn - k)) for k in range(Nn) if w[k])
            if tot != Y[Nn]:
                ident_ok = False
                print(f"  identity FAILS on {name} at N={Nn}: {tot} vs {Y[Nn]}")

    ck("FHI: H*_w(N) + 1 > 3^{O(v)}/2^{|v|} for every factor v, all test words", fhi_ok)
    ck("ceiling: H*_w(N) + 1 <= 2 (3/2)^{O_N}, all test words", ceil_ok)
    ck("suffix-multiplier identity Y_N = M(0,N) + (1/2) sum_{w_k=1} M(k+1,N), exact", ident_ok)
    out["fhi_tightness"] = fhi_tight

    # the run corollary, stated separately: a 1^t factor forces (3/2)^t - 1
    run_rows = []
    for t in (4, 8, 16, 32, 64):
        w = [0] * 5 + [1] * t + [0] * 5
        Hstar = max(heights(w))
        run_rows.append({"t": t, "H_star": float(Hstar),
                         "bound_(3/2)^t-1": float(Fraction(3, 2) ** t - 1),
                         "holds": Hstar > Fraction(3, 2) ** t - 1})
    ck("run corollary: 1^t factor forces H* > (3/2)^t - 1", all(r["holds"] for r in run_rows))
    out["run_corollary"] = run_rows

    # ------------------------------------------------------------------ Part C
    # LEAST GOOD q for the gadget, K = 2..K_MAX, by exhaustive upward scan:
    # the first (rich, low) q from q = 1 IS the least, by construction.
    K_MAX = int(sys.argv[2]) if len(sys.argv) > 2 else 7
    rows = []
    for K in range(2, K_MAX + 1):
        L = K * (K + 4) * 2 ** K
        ceiling = Fraction(L) ** 6
        found = None
        q, limit = 1, 4 * L + 4000
        while q <= limit:
            rich, low, ymax = full_language_and_height(pow(3, q) + 1, L, K, ceiling)
            if rich and low:
                found = (q, ymax)
                break
            q += 1
        if found is None:
            rows.append({"K": K, "L_K": L, "least_good_q": None, "searched_to": limit})
            print(f"  K={K}: NO good q found up to {limit}")
            continue
        q, ymax = found
        n = pow(3, 2 * q) * 0 + 2 ** (2 * q) + 1        # the sparse seed of the gadget
        # the gadget's own presentation numbers, exactly
        w = parity_word(n, 2 * q + L + 1)
        Ks = K
        first = {}
        for j in range(len(w) - Ks + 1):
            f = tuple(w[j:j + Ks])
            first.setdefault(f, j)
        p = len(first)
        R = 1 + max(first.values())
        h = R + Ks
        Y = heights(w[:h])
        Hstar = max(Y)
        # B^+ at the horizon, COMPUTED from L601's carry recursion, never assumed
        Cc, Oo, mod = 0, 0, 2 ** h
        for i in range(h):
            Cc = 3 ** w[i] * Cc + w[i] * 2 ** i
            Oo += w[i]
        rplus = (-Cc * pow(pow(3, Oo, mod), -1, mod)) % mod
        rows.append({
            "K": K, "L_K": L, "least_good_q": q, "q_over_L": q / L,
            "log2_2q": (2 * q).bit_length() - 1,
            "p_w(K)": p, "full_language": p == 2 ** K,
            "R_w(K)": R, "horizon": h,
            "R_over_p": R / p,
            "horizon_exceeds_plateau": h > 2 * q,
            "r_plus_is_sparse_seed": rplus == n,
            "B_plus_at_horizon": bin(rplus).count('1'),
            "H_star_log2_floor": Hstar.numerator.bit_length() - Hstar.denominator.bit_length(),
            "H_star_le_2L6": Hstar <= 2 * Fraction(L) ** 6,
        })
        print(f"  K={K:2d} L_K={L:7d} least_good_q={q:8d} (q/L={q/L:.4f}) "
              f"p={p} R={R} R/p={R/p:.2f} log2(2q)={(2*q).bit_length()-1} "
              f"log2 H*~{Hstar.numerator.bit_length()-Hstar.denominator.bit_length()}")

    out["least_good_q"] = rows
    good = [r for r in rows if r.get("least_good_q")]
    ck("every gadget instance found carries the full K-language", all(r["full_language"] for r in good))
    ck("every gadget instance has horizon past the plateau and B^+ = 2 (computed, not assumed)",
       all(r["horizon_exceeds_plateau"] and r["r_plus_is_sparse_seed"]
           and r["B_plus_at_horizon"] == 2 for r in good),
       {"B_plus": [r["B_plus_at_horizon"] for r in good]})
    ck("every gadget instance found satisfies H* <= 2 L_K^6", all(r["H_star_le_2L6"] for r in good))
    PINNED_LEAST_Q = {2: 3, 3: 3, 4: 4, 5: 15, 6: 27, 7: 63}
    ck("least good q (exhaustive from q=1) matches the pinned minima for K = 2..7",
       all(r["least_good_q"] == PINNED_LEAST_Q[r["K"]]
           for r in good if r["K"] in PINNED_LEAST_Q),
       {"(K, least_q)": [(r["K"], r["least_good_q"]) for r in good if r["K"] in PINNED_LEAST_Q]})
    ck("least good q sits below L_K (q < L_K for every K found, integer form)",
       all(r["least_good_q"] < r["L_K"] for r in good),
       {"q": [r["least_good_q"] for r in good], "L_K": [r["L_K"] for r in good]})
    ck("gadget is EFFICIENTLY PRESENTED at these K: R < 4K(K+4) p (integer form)",
       all(r["R_w(K)"] < 4 * r["K"] * (r["K"] + 4) * r["p_w(K)"] for r in good),
       {"R_over_p": [round(r["R_over_p"], 2) for r in good],
        "poly_reference_4K(K+4)": [4 * r["K"] * (r["K"] + 4) for r in good]})

    print(f"CHECKS={len(checks)} FAILURES={fails}")
    if len(sys.argv) > 1:
        with open(sys.argv[1], "w") as fh:
            json.dump({"checks": checks, "failures": fails, "data": out}, fh, indent=1)
        print(f"WROTE {sys.argv[1]}")
    return 1 if fails else 0


if __name__ == "__main__":
    raise SystemExit(main())
