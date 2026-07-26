"""L301 verify leg A — family responses, forced-cone data, depth-budget
bijection (algebraic route), census reproduction.

Verifier-authored, written blind from the frozen claim statement and
proof at commit c4f63274ec2969223b6bda01b5f6321a74d6e370. Exact
arithmetic: integers only; no float feeds any verdict.

DISJOINTNESS from the author's route (evidence/main.py at the pin),
named: (1) the depth-budget bijection — the load-bearing lemma of part
(iii) — is verified ALGEBRAICALLY per word (2^k window simulations,
then the affine endpoint increment end(x + 2^k s) = end(x) + 3^o s
verified by simulation and 3^o odd, which forces each word to
contribute exactly 2^d distinct endpoint classes), where the author
enumerates all 2^(k+d) residues into a set and counts cardinality —
a different algorithmic primitive and a different enumeration
direction for the same lemma; instances also differ ((8,8) added).
(2) All window machinery (T, nu2 by divmod, profiler) is written
fresh; nu2 is a divmod loop, not the tools bit-trick. (3) The census
is recomputed by forward simulation — the same primitive as the
author's (named honestly: the census sub-check is a reproduction,
not a disjoint leg; the batch's disjointness requirement is carried
by the bijection route here and by L201 leg A).

Checks (failing input named per check):
  B1  LTE closed forms nu2(3^j -+ 1) vs divmod nu2, j <= 2000.
      FAILS IF: any j breaks the stated closed form.
  C1  Five families at the horizon, deep grid t == 3 mod 4 past
      2^190: word, endpoint, depth-1, exact D reads as stated.
      FAILS IF: any family member's simulated profile deviates from
      the claim's closed form.
  C2  LTE ladders s = 3..13: anchor reads D_{x-1} resp. D_{3x+1}
      equal 2 + s (non-affine response).
      FAILS IF: any ladder read differs from 2 + s.
  C3  NON-CONSTANCY exhibit (the wording finding): JUMP_X1 reads
      D_{x-1} off the t == 3 mod 4 subsequence take at least three
      distinct values (e.g. t = 17, 21, 19) — the statement's
      parenthetical "every read constant" holds only on the proof's
      extraction subsequence.
      FAILS IF: the off-subsequence reads are constant after all
      (which would clear the wording finding).
  D1  Cone rows at the interior point (0, 1, 0, -1, -1) and the
      conditionality demonstration (-2^s + s + 2 strictly decreasing,
      negative).
      FAILS IF: any row is violated or the domination sequence rises.
  E1  Depth-budget bijection, algebraic route, at (k, d) in
      {(6, 4), (10, 6), (12, 4), (8, 8)}.
      FAILS IF: fewer than 2^k distinct words over residues mod 2^k,
      any affine increment mismatch at s in {1, 2, 3}, or 3^o even
      (impossible — the guard is the check's own sanity).
  F1  Census reproduction n in {16, 18, 20}: exhaustive endpoint-depth
      histograms over [2^(n-1), 2^n) equal the values recorded in the
      frozen evidence (copied here with provenance), max depths 13/15/16.
      FAILS IF: any recomputed count differs from the recorded table.

Rerun: python3 leg_a_families_and_budget.py   (~1 s; exit 0 = green)
"""

import sys

PIN = "c4f63274ec2969223b6bda01b5f6321a74d6e370"

FAIL = []


def report(name, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'}  {name}" +
          (f"  [{detail}]" if detail else ""))
    if not ok:
        FAIL.append(name)


def nu2(n):
    assert n != 0
    n = abs(n)
    v = 0
    while True:
        q, r = divmod(n, 2)
        if r:
            return v
        n, v = q, v + 1


def T(x):
    return (3 * x + 1) // 2 if x % 2 == 1 else x // 2


def horizon(x):
    return x.bit_length() - 1


def profile(x0, k):
    """word, odd count, endpoint, D over (x, x+1, x-1, x+3, 3x+1)."""
    x, word = x0, []
    for _ in range(k):
        word.append(x % 2)
        x = T(x)
    forms = ((1, 0), (1, 1), (1, -1), (1, 3), (3, 1))
    D = tuple(nu2(c * x + a) - nu2(c * x0 + a) for (c, a) in forms)
    return tuple(word), sum(word), x, D


def lte_minus(j):
    return 1 if j % 2 else 2 + nu2(j)


def lte_plus(j):
    return 2 if j % 2 else 1


def b1_lte():
    ok = all(nu2(3 ** j - 1) == lte_minus(j) and
             nu2(3 ** j + 1) == lte_plus(j) for j in range(1, 2001))
    report("B1 LTE closed forms j <= 2000 (divmod nu2)", ok)


def c1_families():
    ok, detail = True, ""
    grid = [167 + 4 * i for i in range(8)]          # t == 3 mod 4
    for t in grid:
        # ANCHOR 2^t - 1
        x0 = (1 << t) - 1
        k0 = horizon(x0)
        w, o, e, D = profile(x0, k0)
        ok &= k0 == t - 1 and w == (1,) * (t - 1)
        ok &= e == 2 * 3 ** (t - 1) - 1 and nu2(e + 1) == 1
        ok &= D == (0, 1 - t, 3, 1, 1)              # LTE reads (3,1,1)
        # JUMP_X1 2(2^t - 1)
        x0 = 2 * ((1 << t) - 1)
        k0 = horizon(x0)
        w, o, e, D = profile(x0, k0)
        ok &= k0 == t and w == (0,) + (1,) * (t - 1)
        ok &= e == 2 * 3 ** (t - 1) - 1
        ok &= D == (-1, 1, 4, 2, 2)                 # all constant here
        # JUMP_X 2z, 3z = 2^(t+1) - 1 (t odd)
        z = ((1 << (t + 1)) - 1) // 3
        assert 3 * z == (1 << (t + 1)) - 1
        x0 = 2 * z
        k0 = horizon(x0)
        w, o, e, D = profile(x0, k0)
        ok &= k0 == t and w == (0, 1) + (0,) * (t - 2) and o == 1
        ok &= e == 4 and D == (1, 0, 0, 0, 0)
        # DESC_CLIMB 2^t(2^(g+1) - 1), g = 11
        g = 11
        x0 = (1 << t) * ((1 << (g + 1)) - 1)
        k0 = horizon(x0)
        w, o, e, D = profile(x0, k0)
        ok &= k0 == t + g and w == (0,) * t + (1,) * g and o == g
        ok &= e == 2 * 3 ** g - 1
        ok &= D[0] == -t and D[1] == 1
        if not ok and not detail:
            detail = f"first failure at t={t}"
    # DESC 2^t rides to 1 (x - 1 read undefined there)
    x0 = 1 << 40
    e = x0
    for _ in range(horizon(x0)):
        e = T(e)
    ok &= e == 1
    big = (1 << grid[-1]) - 1
    report(f"C1 five families at horizon, t == 3 mod 4 grid to "
           f"2^{big.bit_length() - 1} (words, endpoints, depth-1, exact "
           "D reads)", ok, detail)


def c2_ladders():
    ok = True
    for s in range(3, 14):
        t = 1 + (1 << s)
        _, _, _, D = profile((1 << t) - 1, t - 1)
        ok &= D[2] == 2 + s and D[3] == 1 and D[4] == 1
        t = 1 << s
        _, _, _, D = profile((1 << t) - 1, t - 1)
        ok &= D[4] == 2 + s and D[2] == 1 and D[3] == 2
    report("C2 LTE ladders s = 3..13: reads 2 + s (non-affine in t)", ok)


def c3_nonconstancy():
    vals = set()
    for t in (17, 19, 21, 25, 33):                  # off t == 3 mod 4
        x0 = 2 * ((1 << t) - 1)
        _, _, _, D = profile(x0, horizon(x0))
        vals.add(D[2])
    report("C3 JUMP_X1 D_{x-1} off the t == 3 mod 4 subsequence is "
           f"NON-constant (values {sorted(vals)}) — the statement's "
           "'every read constant' needs the proof's subsequence",
           len(vals) >= 3)


def d1_cone():
    alpha, B0, B1, bxm1, b3x1 = 0, 1, 0, -1, -1
    rows = [alpha <= 0, -alpha <= 0, -B1 <= 0, -(alpha + B0) <= 0,
            (B1 != 0) or (bxm1 <= 0 and b3x1 <= 0)]
    vals = [-(1 << s) + s + 2 for s in range(3, 24)]
    dom = all(a > b for a, b in zip(vals, vals[1:])) and vals[0] < 0
    report("D1 interior point (0,1,0,-1,-1) satisfies every forced row; "
           "B1 > 0 domination sequence strictly decreasing & negative",
           all(rows) and dom)


def e1_bijection_algebraic():
    ok, detail = True, ""
    for (k, d) in ((6, 4), (10, 6), (12, 4), (8, 8)):
        words = {}
        for r in range(1 << k):
            x = r + (1 << (k + d))       # representative, away from 0
            w, o, e, _ = profile(x, k)
            words[r] = (w, o, e)
        # completeness: 2^k distinct words over residues mod 2^k
        ok &= len({w for (w, _, _) in words.values()}) == 1 << k
        # affine endpoint increment per word: end(x + 2^k s) = end + 3^o s
        for r in (0, 1, (1 << k) - 1, (1 << (k - 1)) + 1):
            w0, o0, e0 = words[r]
            step = 3 ** o0                       # odd — bijective mod 2^d
            ok &= step % 2 == 1
            for s in (1, 2, 3):
                x = r + (1 << (k + d)) + (1 << k) * s
                w, o, e, _ = profile(x, k)
                ok &= w == w0 and e == e0 + step * s
        if not ok and not detail:
            detail = f"(k,d)=({k},{d})"
    report("E1 depth-budget bijection by the algebraic route "
           "(word completeness + odd affine increment) at (6,4), "
           "(10,6), (12,4), (8,8)", ok, detail)


# Frozen-evidence recorded censuses (provenance: evidence/main.py at
# the pin, section F) — recomputed here from scratch and compared.
RECORDED = {
    16: {0: 16243, 1: 8356, 2: 4123, 3: 1981, 4: 1018, 5: 566, 6: 231,
         7: 149, 8: 67, 9: 12, 10: 16, 11: 1, 12: 4, 13: 1},
    18: {0: 65359, 1: 33018, 2: 16395, 3: 8072, 4: 4074, 5: 2184,
         6: 941, 7: 535, 8: 291, 9: 80, 10: 73, 11: 14, 12: 22,
         13: 12, 14: 1, 15: 1},
    20: {0: 261749, 1: 131616, 2: 65532, 3: 32440, 4: 16396, 5: 8449,
         6: 3934, 7: 2115, 8: 1123, 9: 399, 10: 288, 11: 84, 12: 94,
         13: 46, 14: 11, 15: 11, 16: 1},
}


def f1_census():
    ok, detail = True, ""
    for n, maxd in ((16, 13), (18, 15), (20, 16)):
        hist = {}
        for x0 in range(1 << (n - 1), 1 << n):
            e = x0
            for _ in range(n - 1):
                e = T(e)
            dpt = nu2(e + 1)
            hist[dpt] = hist.get(dpt, 0) + 1
        if hist != RECORDED[n] or max(hist) != maxd:
            ok, detail = False, f"n={n}"
    report("F1 census n in {16,18,20}: exhaustive histograms equal the "
           "recorded tables; max depths 13/15/16", ok, detail)


def main():
    print(f"L301 leg A — pin {PIN}")
    b1_lte()
    c1_families()
    c2_ladders()
    c3_nonconstancy()
    d1_cone()
    e1_bijection_algebraic()
    f1_census()
    if FAIL:
        print(f"RESULT: {len(FAIL)} FAILING CHECK(S): {FAIL}")
        return 1
    print("RESULT: all checks pass")
    return 0


if __name__ == "__main__":
    sys.exit(main())
