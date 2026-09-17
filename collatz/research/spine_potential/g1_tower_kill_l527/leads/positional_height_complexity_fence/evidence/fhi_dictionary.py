#!/usr/bin/env python3
"""The height/suffix-excess dictionary, checked exactly.

CLAIM (two-sided).  For every parity word w and every N >= 1, writing
    excess(i, N) := (O_N - O_i) * log2(3) - (N - i)          (a real number)
    E_suf(N)     := max over i in {0} u {k+1 : k < N, w_k = 1} of excess(i, N)
one has
    E_suf(N) - 1  <=  log2 H_w(N)  <=  E_suf(N) + log2(1 + O_N).

The check avoids floating log2(3) entirely: every comparison is made on the
exact rational H_w(N) against the exact rational 2^{excess} written as
3^{O_N - O_i} / 2^{N - i}.  So the tested inequalities are
    (1/2) * max_i 3^{O_N-O_i}/2^{N-i}  <=  H_w(N)
    H_w(N)  <=  (1 + O_N) * max_i 3^{O_N-O_i}/2^{N-i}
which are exactly the displayed bounds with log2 removed.

Definitions from the corpus rows only (L260(T1) parity convention, L601's
coordinates).  No attack code, and no code from the sibling drivers.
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


def l614_word(d0, blocks):
    w, d = [], d0
    for _ in range(blocks):
        w += [1] * d + [0]
        d += 1
    return w


def sturmian(slope_num, slope_den, length):
    """Mechanical word of rational slope, standing in for a Sturmian word."""
    return [((j + 1) * slope_num // slope_den) - (j * slope_num // slope_den)
            for j in range(length)]


def main():
    checks, fails = [], 0

    def ck(name, cond, data=None):
        nonlocal fails
        checks.append({"name": name, "pass": bool(cond), "data": data})
        if not cond:
            fails += 1
        print(("PASS " if cond else "FAIL ") + name + ("" if data is None else f" -- {data}"))

    words = {
        "2^280+1 prefix 700": parity_word(2 ** 280 + 1, 700),
        "2^64-1 prefix 300": parity_word(2 ** 64 - 1, 300),
        "27 prefix 200": parity_word(27, 200),
        "L614 d0=4 x30": l614_word(4, 30),
        "(10)^150": [1, 0] * 150,
        "1^100": [1] * 100,
        "0^100": [0] * 100,
        "mechanical slope 5/7 len 400": sturmian(5, 7, 400),
        "mechanical slope 12/19 len 400": sturmian(12, 19, 400),
        "mechanical slope 2/3 len 400": sturmian(2, 3, 400),
    }

    lower_ok = upper_ok = True
    tight = []
    for name, w in words.items():
        N_total = len(w)
        O = [0]
        for b in w:
            O.append(O[-1] + b)
        # H_w by the recursion, exactly
        H, y = [Fraction(1)], Fraction(1)
        for b in w:
            y = (3 * y + 1) / 2 if b else y / 2
            H.append(y)
        worst_lo = worst_hi = None
        for N in range(1, N_total + 1):
            starts = [0] + [k + 1 for k in range(N) if w[k]]
            best = max(Fraction(3 ** (O[N] - O[i]), 2 ** (N - i)) for i in starts)
            lo = best / 2                       # E_suf - 1
            hi = best * (1 + O[N])              # E_suf + log2(1 + O_N)
            if not (lo <= H[N]):
                lower_ok = False
                print(f"  LOWER fails on {name} at N={N}")
            if not (H[N] <= hi):
                upper_ok = False
                print(f"  UPPER fails on {name} at N={N}")
            r_lo = H[N] / best                  # in [1/2, 1 + O_N]
            if worst_lo is None or r_lo < worst_lo:
                worst_lo = r_lo
            if worst_hi is None or r_lo > worst_hi:
                worst_hi = r_lo
        tight.append({"word": name, "N": N_total,
                      "min H/2^E": float(worst_lo), "max H/2^E": float(worst_hi),
                      "1+O_N": 1 + O[N_total]})
        print(f"  {name}: H/2^E ranges over [{float(worst_lo):.4f}, {float(worst_hi):.4f}], "
              f"1+O_N = {1 + O[N_total]}")

    ck("dictionary LOWER bound (1/2)*2^{E_suf} <= H_w(N), every N, every word", lower_ok)
    ck("dictionary UPPER bound H_w(N) <= (1+O_N)*2^{E_suf}, every N, every word", upper_ok)
    ck("lower constant 1/2 is not improvable to 1 (some word/N has H < 2^E)",
       any(t["min H/2^E"] < 1 for t in tight),
       {"witnesses": [t["word"] for t in tight if t["min H/2^E"] < 1][:3]})

    # MUTATION CONTROLS: the bounds must FAIL when the constants are tightened
    mut_lo = mut_hi = False
    for name, w in words.items():
        O = [0]
        for b in w:
            O.append(O[-1] + b)
        H, y = [Fraction(1)], Fraction(1)
        for b in w:
            y = (3 * y + 1) / 2 if b else y / 2
            H.append(y)
        for N in range(1, len(w) + 1):
            starts = [0] + [k + 1 for k in range(N) if w[k]]
            best = max(Fraction(3 ** (O[N] - O[i]), 2 ** (N - i)) for i in starts)
            if not (best <= H[N]):                      # mutant lower: drop the 1/2
                mut_lo = True
            if not (H[N] <= best * max(1, O[N])):       # mutant upper: (1+O_N) -> O_N
                mut_hi = True
    ck("mutation: lower bound WITHOUT the 1/2 is violated somewhere", mut_lo)
    ck("mutation: upper bound with (1+O_N) -> max(1,O_N) is violated somewhere", mut_hi)

    # The RUNNING-MAX form: max over j <= N of E_suf(j) is exactly the max excess
    # over ALL factors of w[0..N), so the dictionary upgrades FHI to a two-sided
    # statement about H*_w(N).  Checked directly, over every factor of every length.
    star_lo = star_hi = True
    star_rows = []
    for name, w in words.items():
        N_total = len(w)
        O = [0]
        for b in w:
            O.append(O[-1] + b)
        H, y = [Fraction(1)], Fraction(1)
        for b in w:
            y = (3 * y + 1) / 2 if b else y / 2
            H.append(y)
        Hstar = [H[0]]
        for j in range(1, N_total + 1):
            Hstar.append(max(Hstar[-1], H[j]))
        # E(N) over ALL factors of w[0..N), incrementally.  The EMPTY factor is
        # admitted (multiplier 3^0/2^0 = 1): H_w(0) = 1 is the empty window's own
        # value, and without it the upper bound fails at N=1 on any word starting
        # with a zero, and on 0^n throughout.  CONVERGE's first draft omitted it and
        # this check caught the omission.
        best_all, worst_ratio, best_ratio = Fraction(1), None, None
        for N in range(1, N_total + 1):
            for i in range(N):
                m = Fraction(3 ** (O[N] - O[i]), 2 ** (N - i))
                if m > best_all:
                    best_all = m
            if not (best_all / 2 <= Hstar[N]):
                star_lo = False
                print(f"  STAR LOWER fails on {name} at N={N}")
            if not (Hstar[N] <= (1 + O[N]) * best_all):
                star_hi = False
                print(f"  STAR UPPER fails on {name} at N={N}")
            r = Hstar[N] / best_all
            worst_ratio = r if worst_ratio is None or r < worst_ratio else worst_ratio
            best_ratio = r if best_ratio is None or r > best_ratio else best_ratio
        star_rows.append({"word": name, "min H*/2^E": float(worst_ratio),
                          "max H*/2^E": float(best_ratio), "1+O_N": 1 + O[N_total]})
        print(f"  star {name}: H*/2^E in [{float(worst_ratio):.4f}, {float(best_ratio):.4f}], "
              f"1+O_N = {1 + O[N_total]}")
    ck("running-max dictionary LOWER: (1/2)*2^{E(N)} <= H*_w(N), all factors, every N",
       star_lo)
    ck("running-max dictionary UPPER: H*_w(N) <= (1+O_N)*2^{E(N)}, all factors, every N",
       star_hi)

    # REGRESSION CONTROL (proof-step pin).  The lower half of the running-max
    # dictionary is NOT provable per-time from the expansion: a maximizing
    # window over ALL factors absorbs ones leftward (extending across a one
    # raises the excess by log2(3) - 1 > 0), so its start i has i = 0 or
    # w_{i-1} = 0 -- and windows starting after a ZERO are exactly the ones
    # absent from the expansion, whose starts are 0 and one-successors only.
    # On w = 0^m 1 the per-time bound (1/2)*2^{E(N)} <= H_w(N) FAILS (at
    # N = m+1 for m >= 3: H = 3/2^{m+1} + 1/2 < 3/4 = (1/2)*2^{E}), while the
    # H*-form holds.  So the lower bound routes through the factor-height
    # inequality (H* + 1 > 2^{E}) plus H* >= H_w(0) = 1, never through the
    # expansion's coefficients.
    per_time_fail = False
    star_still_ok = True
    for m in (1, 2, 3, 10):
        w = [0] * m + [1]
        O = [0]
        for b in w:
            O.append(O[-1] + b)
        H, y = [Fraction(1)], Fraction(1)
        for b in w:
            y = (3 * y + 1) / 2 if b else y / 2
            H.append(y)
        Hstar = [H[0]]
        for j in range(1, len(w) + 1):
            Hstar.append(max(Hstar[-1], H[j]))
        best_all = Fraction(1)
        for N in range(1, len(w) + 1):
            for i in range(N):
                mult = Fraction(3 ** (O[N] - O[i]), 2 ** (N - i))
                if mult > best_all:
                    best_all = mult
            if H[N] < best_all / 2:
                per_time_fail = True
            if Hstar[N] < best_all / 2 or Hstar[N] > (1 + O[N]) * best_all:
                star_still_ok = False
    ck("regression: per-time lower bound over ALL windows FAILS on 0^m 1 "
       "(the expansion cannot carry the maximiser; the proof goes through FHI)",
       per_time_fail)
    ck("regression: the H*-form dictionary still holds on 0^m 1 "
       "(min ratio 2/3 at m = 2)", star_still_ok)

    # DIV* sandwich, read at the H*-level: E -> infinity forces H* -> infinity
    # (the lower half), and DIV* implies E + log2(1+O_N) -> infinity (the
    # upper half).  E -> infinity does NOT imply DIV*: E is a prefix maximum
    # and survives any later collapse of H -- the consequence control below
    # pins the counterexample.  Measured on the L614 word (DIV*) and on
    # (10)^n (not DIV*).
    sandwich = []
    for name in ("L614 d0=4 x30", "(10)^150", "1^100"):
        w = words[name]
        O = [0]
        for b in w:
            O.append(O[-1] + b)
        H, y = [Fraction(1)], Fraction(1)
        for b in w:
            y = (3 * y + 1) / 2 if b else y / 2
            H.append(y)
        pts = []
        for N in [len(w) // 4, len(w) // 2, 3 * len(w) // 4, len(w)]:
            starts = [0] + [k + 1 for k in range(N) if w[k]]
            best = max(Fraction(3 ** (O[N] - O[i]), 2 ** (N - i)) for i in starts)
            pts.append({"N": N,
                        "log2_H_floor": H[N].numerator.bit_length() - H[N].denominator.bit_length(),
                        "log2_2E_floor": best.numerator.bit_length() - best.denominator.bit_length()})
        sandwich.append({"word": name, "points": pts})
        print(f"  sandwich {name}: {[(p['N'], p['log2_H_floor'], p['log2_2E_floor']) for p in pts]}")
    ck("sandwich table produced for three reference words", len(sandwich) == 3)

    # CONSEQUENCE CONTROL (the one-way reading is load-bearing).  On the word
    # w = prod_{i>=1} 1^i 0^{2i+2}, the prefix through block i contains the
    # factor 1^i, so 2^{E(N)} >= (3/2)^i -> infinity; yet the exact height at
    # each block end obeys H <= (1/2)(3/8)^i -> 0, so H_w has a subsequence
    # tending to 0 and DIV*(w) is FALSE.  Hence E_w(N) -> infinity forces only
    # H*_w(N) -> infinity (the dictionary's lower half), never DIV*(w); the
    # sharper implication must stay out of the dictionary's consequences.
    ok_collapse = ok_star = True
    per_block = []
    y = Fraction(1)
    Hstar = Fraction(1)
    for i in range(1, 21):
        for _ in range(i):                       # the block's 1^i run
            y = (3 * y + 1) / 2
            Hstar = max(Hstar, y)
        for _ in range(2 * i + 2):               # its 0^{2i+2} gap
            y = y / 2
            Hstar = max(Hstar, y)
        mult = Fraction(3, 2) ** i               # 1^i is a factor: 2^E >= (3/2)^i
        ok_collapse &= y <= Fraction(1, 2) * Fraction(3, 8) ** i
        ok_star &= Hstar + 1 > mult              # FHI at the 1^i factor
        if i <= 4:
            per_block.append((i, str(mult), str(y)))
    ck("consequence control: on prod 1^i 0^{2i+2} the window excess is unbounded "
       "(2^E >= (3/2)^i) yet block-end H <= (1/2)(3/8)^i -> 0 -- so E -> infinity "
       "does NOT imply DIV*; it forces only H* -> infinity",
       ok_collapse and ok_star,
       {"(i, 2^E lower bound, H at block end)": per_block})

    print(f"CHECKS={len(checks)} FAILURES={fails}")
    if len(sys.argv) > 1:
        with open(sys.argv[1], "w") as fh:
            json.dump({"checks": checks, "failures": fails,
                       "tightness": tight, "sandwich": sandwich}, fh, indent=1)
        print(f"WROTE {sys.argv[1]}")
    return 1 if fails else 0


if __name__ == "__main__":
    raise SystemExit(main())
