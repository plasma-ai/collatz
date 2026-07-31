#!/usr/bin/env python3
"""THEOREM M+ certification: the whole rigid greedy family fires.

Own re-implementation (imports nothing from any other driver); stdlib only;
exact integers and Fraction throughout.  Every loop bound is fixed in the
tables below (schedule prefix lengths, K lists, M exponents) -- no unbounded
search.

Certifies, at exactly the enumerated finite scopes:
  [A] family membership (DIV* + tending H1 + pd structure) for schedules at
      the high height rows: SUPERLIN (D_i = 22 + i^2, theta = 2/3) and GEO
      (D_{i+1} = D_i + floor(D_i/2), theta = 1), plus LIN (22 + i, the
      critical face) and SQRT (22 + ceil(sqrt(i+1)), main.py's S1 -- the
      cross-validation member);
  [B] the position bound p_w(K) <= r_{i_K} + 2K + 3 (i_K = first block with
      D_i >= K), with exact stabilized p_w(K);
  [C] the deep-start factor count <= 2K + 3;
  [D] the two-variants-per-depth fact;
  [E] D_{i_K} <= max(D_0, floor(3(K-1)/2));
  [F] FIRING at every tabulated K on every schedule, by BOTH
      (i) the peak certificate (all blocks with r_j <= p -- the block
          containing p is included, so no mid-run peak is skipped) and
      (ii) the exact threshold Theta_w(K) = min_{n<=p} ((2^K+1)2^n - c_n)/3^{O_n}
          via the carry recursion c_{n+1} = 3^{w_n} c_n + w_n 2^n
          (identity self-tested against the Fraction definition);
  [G] the slope datum p_w(K)/K on GEO (informational).

Run: python3 family_kill.py [results.json] -- with no argument, no results
file is written.
"""
import json
import sys
from fractions import Fraction

NCHECK, FAIL = 0, []


def check(name, cond, extra=""):
    global NCHECK
    NCHECK += 1
    tag = "PASS" if cond else "FAIL"
    print(f"{tag} {name}" + (f" -- {extra}" if extra else ""))
    if not cond:
        FAIL.append(name)
    return cond


# --------------------------------------------------- certified log2(3) bracket
# Each candidate p/q is classified by an exact power comparison; the fast
# path in ge3 can never be assigned the wrong side.
CANDS = [(2, 1), (84, 53), (485, 306), (1054, 665), (24727, 15601),
         (176251, 111202), (301994, 190537)]
LO = max((Fraction(p, q) for p, q in CANDS if 3 ** q > 2 ** p))
HI = min((Fraction(p, q) for p, q in CANDS if 3 ** q < 2 ** p))
check("log2(3) bracket certified by exact power comparison", LO < HI,
      f"{LO} < log2 3 < {HI}")
LO_N, LO_D = LO.numerator, LO.denominator
HI_N, HI_D = HI.numerator, HI.denominator


def ge3(O, n):
    """3^O >= 2^n, decided by the certified bracket with exact fallback."""
    if O * LO_N >= n * LO_D:
        return True
    if O * HI_N < n * HI_D:
        return False
    return 3 ** O >= 2 ** n


# ------------------------------------------------------------------- schedules
def sched_lin(n):
    return [22 + i for i in range(n)]


def sched_sqrt(n):
    out = []
    for i in range(n):
        v = 1
        while v * v < i + 1:
            v += 1
        out.append(22 + v)
    return out


def sched_superlin(n):
    return [22 + i * i for i in range(n)]


def sched_geo(n):
    out, D = [], 22
    for _ in range(n):
        out.append(D)
        D = D + D // 2
    return out


SCHEDULES = {
    "SQRT(theta=1/3)": (sched_sqrt, 1460),
    "LIN(theta=1/2)": (sched_lin, 260),
    "SUPERLIN(theta=2/3)": (sched_superlin, 24),
    "GEO(theta=1)": (sched_geo, 16),
}
K_LIST = {
    "SQRT(theta=1/3)": [40, 60],
    "LIN(theta=1/2)": [40, 100, 200],
    "SUPERLIN(theta=2/3)": [40, 100, 200],
    "GEO(theta=1)": [40, 100, 200],
}
M_EXP = {  # seed exponents to certify (peak certificate), per (schedule, K).
    # Chosen BELOW the theorem's floor log2 Theta >= K - lambda*D_iK - O(log K)
    # (e.g. GEO@200: 200 - 0.585*244 ~ 57; exact Theta measured higher).
    ("LIN(theta=1/2)", 200): 120, ("SUPERLIN(theta=2/3)", 200): 100,
    ("GEO(theta=1)", 40): 18, ("GEO(theta=1)", 200): 90,
    ("SQRT(theta=1/3)", 60): 40,
}


# ------------------------------------------------------------------ word build
def build(depths):
    """Greedy block word (maximal-filler rule): own implementation."""
    word, N, O, blocks = bytearray(), 0, 0, []
    for D in depths:
        m = 0
        # maximal m with 3^{O+D+m} >= 2^{N+D+1+3m}; try m+1 while admissible
        while ge3(O + D + m + 1, N + D + 1 + 3 * (m + 1)):
            m += 1
        start = len(word)
        word.extend(b"\x01" * D + b"\x00" + b"\x01\x00\x00" * m)
        blocks.append(dict(D=D, m=m, start=start, peak_n=start + D,
                           peak_O=O + D, N_after=len(word), O_after=O + D + m))
        N, O = len(word), O + D + m
    return bytes(word), blocks


def anchors_of(word):
    out, k, n = [], 0, len(word)
    while k < n:
        if word[k]:
            d = 0
            while k + d < n and word[k + d]:
                d += 1
            out.append((k, d))
            k += d
        else:
            k += 1
    return out


def depth_array(word):
    dep = [0] * len(word)
    for r, d in anchors_of(word):
        for j in range(d):
            dep[r + j] = d - j
    return dep


def pd_set(word):
    """k is pd iff its score B_k = 3*dep[k] - 2k is a right-record."""
    dep = depth_array(word)
    out, run = set(), -(10 ** 18)
    for k in range(len(word) - 1, -1, -1):
        B = 3 * dep[k] - 2 * k
        if B >= run:
            out.add(k)
        run = max(run, B)
    return out


def clearance_direct(anch, r, d):
    """L577(B): Q at the even exit e = r + d, direct suffix maximum."""
    e = r + d
    return max([0] + [3 * dr - 2 * (rho - e) for rho, dr in anch if rho > e])


def complexity(word, K):
    return len({word[i:i + K] for i in range(len(word) - K + 1)})


# ------------------------------------------------------------- [A] membership
def verify_membership(depths, tag):
    word, blocks = build(depths)
    anch = anchors_of(word)
    pdset = pd_set(word)
    dep = depth_array(word)
    main = [(b["start"], b["D"]) for b in blocks]
    mainstarts = {r for r, _ in main}
    cut = blocks[-2]["start"]
    check(f"{tag} (3.1): nondecreasing, D0>=22, increments <= D_i/2",
          depths[0] >= 22 and all(
              0 <= depths[i + 1] - depths[i] and
              2 * (depths[i + 1] - depths[i]) <= depths[i]
              for i in range(len(depths) - 1)))
    O, okP = 0, True
    for n, ltr in enumerate(word):
        if not ge3(O, n):
            okP = False
            break
        O += ltr
    check(f"{tag} P_n >= 1 at all {len(word)} positions", okP)
    check(f"{tag} boundary P in [1, 8/3) at every block",
          all(ge3(b["O_after"], b["N_after"])
              and 3 ** b["O_after"] * 3 < 2 ** b["N_after"] * 8
              for b in blocks))
    check(f"{tag} m_i >= 1 on every block", all(b["m"] >= 1 for b in blocks))
    check(f"{tag} every main anchor pd; no filler anchor pd; no stray pd",
          all(r in pdset for r, _ in main if r < cut)
          and not [r for r, _ in anch
                   if r < cut and r not in mainstarts and r in pdset]
          and not [k for k in pdset if k < cut and
                   not any(r <= k < r + D for r, D in main)])
    Qs, okQ, okmin = [], True, True
    for i in range(len(blocks) - 2):
        b = blocks[i]
        Qc = 3 * blocks[i + 1]["D"] - 2 * (1 + 3 * b["m"])
        okQ &= Qc == clearance_direct(anch, b["start"], b["D"])
        okmin &= min(dep[k] for k in range(b["start"], b["start"] + b["D"])
                     if k in pdset) == -(-Qc // 5)
        Qs.append(Qc)
    check(f"{tag} Q_i == L577(B) direct max; min pd depth == ceil(Q/5)",
          okQ and okmin)
    check(f"{tag} tending horn: Q_i > 3D_i/7 - 8 > 0 at every block",
          min(Qs) > 0 and all(Qs[i] > Fraction(3 * blocks[i]["D"], 7) - 8
                              for i in range(len(Qs))),
          f"Q_0={Qs[0]}, Q_last={Qs[-1]}, minQ={min(Qs)}")
    incs, O = [], 0
    for b in blocks:
        incs.append(Fraction(2 ** b["start"], 3 * 3 ** O))
        O = b["O_after"]
    check(f"{tag} DIV*: per-block S increment > 1/8",
          min(incs) > Fraction(1, 8))
    # [D] two variants per depth value
    by_depth = {}
    for b in blocks:
        by_depth.setdefault(b["D"], set()).add(b["m"])
    check(f"{tag} at most two m-variants per depth value",
          max(len(v) for v in by_depth.values()) <= 2,
          f"max variants={max(len(v) for v in by_depth.values())}")
    return word, blocks


# ------------------------------------- [B] stabilized p_w(K) + position bound
def p_infinite(sched_fn, sched_len, K, extras=(3, 5, 8)):
    """Exact p_w(K) of the infinite word by deep-block stabilization: a
    prefix through >= 2 blocks of depth >= K (with 3m > K) carries every
    length-K factor; confirmed by extending the prefix."""
    depths = sched_fn(sched_len)
    i_star = next(i for i, D in enumerate(depths) if D >= K)
    counts, keep = [], None
    for extra in extras:
        assert i_star + extra <= len(depths), "schedule prefix too short"
        w, blocks = build(depths[:i_star + extra])
        assert all(3 * b["m"] > K and b["D"] >= K
                   for b in blocks[i_star:]), "deep-block premise violated"
        counts.append(complexity(w, K))
        if keep is None:
            keep = (w, blocks, i_star)
    return counts, keep


# ------------------------------------------------- [F] firing, two certifiers
def firing_peaks(blocks, K, M, p):
    """Sufficient exact test: 3^{O_j}(3M + p) < 3 * 2^{n_j + K} at the peak
    of EVERY block starting at or before p (the block containing p is
    included -- its full peak dominates any partial run up to p)."""
    worst = None
    for b in blocks:
        if b["start"] > p:
            break
        n_j, O_j = b["peak_n"], b["peak_O"]
        lhs, rhs = 3 ** O_j * (3 * M + p), 3 * 2 ** (n_j + K)
        if lhs >= rhs:
            return False, ("violated at peak", n_j)
        margin = rhs.bit_length() - lhs.bit_length()
        if worst is None or margin < worst[1]:
            worst = (n_j, margin)
    return True, worst


def theta_exact(word, K, p):
    """Exact Theta_w(K) = min_{0<=n<=p} ((2^K+1)*2^n - c_n)/3^{O_n} with the
    carry recursion c_{n+1} = 3^{w_n} c_n + w_n 2^n (c_0 = 0).  Returns the
    Fraction and the largest fired integer seed ceil(Theta) - 1."""
    A = (1 << K) + 1
    c, O, pw2 = 0, 0, 1
    best = Fraction(A)  # n = 0 term: (A*1 - 0)/3^0
    for n in range(p):
        if word[n]:
            c = 3 * c + pw2
            O += 1
        pw2 <<= 1
        val = Fraction(A * pw2 - c, 3 ** O)
        if val < best:
            best = val
    m_max = -((-best.numerator) // best.denominator) - 1  # ceil(best) - 1
    return best, m_max


def selftest_carry():
    """Identity x_n = (3^{O_n} M + c_n)/2^n against the Fraction definition
    x_n = P_n (M + S_n) on a small word, exhaustively."""
    w = bytes([1, 1, 0, 1, 0, 0, 1, 1, 1, 0, 1, 0])
    for M in (1, 2, 7):
        P, S = Fraction(1), Fraction(0)
        c, O, pw2, ok = 0, 0, 1, True
        for n in range(len(w)):
            lhs = P * (M + S)
            rhs = Fraction(3 ** O * M + c, pw2)
            ok &= lhs == rhs
            if w[n]:
                S += Fraction(1, 3) / P
                P *= Fraction(3, 2)
                c = 3 * c + pw2
                O += 1
            else:
                P /= 2
            pw2 <<= 1
        check(f"carry identity x_n == (3^O M + c)/2^n (M={M})", ok)


# ============================================================== run everything
def main(out_path):
    results = {}
    print("=== [A] membership at the new height rows (and cross-validation) ===")
    built = {}
    for tag, (fn, nlen) in SCHEDULES.items():
        nblocks = {"SQRT(theta=1/3)": 60, "LIN(theta=1/2)": 60,
                   "SUPERLIN(theta=2/3)": 20, "GEO(theta=1)": 14}[tag]
        verify_membership(fn(nblocks), tag)
        built[tag] = (fn, nlen)

    print("=== carry-identity self-test ===")
    selftest_carry()

    print("=== [B]/[C]/[E] position bound, deep-start count, D_{i_K} cap ===")
    pos_rows = []
    for tag, (fn, nlen) in built.items():
        depths_full = fn(nlen)
        for K in K_LIST[tag]:
            counts, (w, blocks, i_star) = p_infinite(fn, nlen, K)
            check(f"{tag} p_w({K}) stabilizes over +3/+5/+8 blocks",
                  len(set(counts)) == 1, f"counts={counts}")
            p = counts[0]
            r_iK = blocks[i_star]["start"]
            D_iK = blocks[i_star]["D"]
            check(f"{tag} POSITION BOUND p_w({K}) <= r_iK + 2K + 3",
                  p <= r_iK + 2 * K + 3,
                  f"p={p}, r_iK={r_iK}, bound={r_iK + 2 * K + 3}")
            check(f"{tag} D_iK <= max(D_0, floor(3(K-1)/2)) at K={K}",
                  D_iK <= max(depths_full[0], 3 * (K - 1) // 2),
                  f"D_iK={D_iK}")
            deep = {w[i:i + K]
                    for b in blocks[i_star:]
                    for i in range(b["start"],
                                   min(b["N_after"], len(w) - K + 1))}
            check(f"{tag} deep-start factor count <= 2K+3 at K={K}",
                  len(deep) <= 2 * K + 3, f"deep={len(deep)}, cap={2 * K + 3}")
            pos_rows.append(dict(tag=tag, K=K, p=p, r_iK=r_iK, D_iK=D_iK,
                                 deep=len(deep)))
    results["position"] = pos_rows

    print("=== [F] firing: fixed peak certificate + exact Theta ===")
    fire_rows = []
    for tag, (fn, nlen) in built.items():
        for K in K_LIST[tag]:
            counts, (w, blocks, i_star) = p_infinite(fn, nlen, K)
            p = counts[0]
            # need the built prefix to cover position p
            check(f"{tag} prefix covers p_w({K})={p}", len(w) > p)
            Mexp = M_EXP.get((tag, K), 24)
            ok, worst = firing_peaks(blocks, K, 1 << Mexp, p)
            check(f"{tag} FIRES at K={K} for every seed M <= 2^{Mexp} "
                  f"(peak certificate, all blocks starting <= p)",
                  ok, f"p={p}, tightest margin={worst}")
            theta, m_max = theta_exact(w, K, p)
            check(f"{tag} exact Theta_w({K}) exceeds 2^{Mexp}",
                  m_max >= (1 << Mexp),
                  f"max fired seed has {m_max.bit_length()} bits")
            fire_rows.append(dict(tag=tag, K=K, p=p, Mexp=Mexp,
                                  theta_bits=m_max.bit_length()))
    results["firing"] = fire_rows

    print("=== [G] slope datum on GEO (informational) ===")
    fn, nlen = built["GEO(theta=1)"]
    slopes = []
    for K in (40, 60, 100, 140, 200):
        counts, _ = p_infinite(fn, nlen, K)
        slopes.append((K, counts[0], counts[0] / K))
        print(f"  GEO p_w({K}) = {counts[0]}  slope p/K = {counts[0] / K:.4f}")
    check("GEO slope datum recorded (informational)", True,
          f"min slope over sample = {min(s for _, _, s in slopes):.4f}")
    results["geo_slopes"] = [(K, p) for K, p, _ in slopes]

    if out_path:
        with open(out_path, "w") as fh:
            json.dump(results, fh, indent=1)
        print(f"WROTE {out_path}")
    print(f"CHECKS={NCHECK} FAILURES={len(FAIL)}")
    if FAIL:
        print("FAILED:", FAIL)
        sys.exit(1)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
