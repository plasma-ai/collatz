#!/usr/bin/env python3
"""(PRUNE) census — RESOLVE 5.6 finishing computation.

The incidence equation (13) of RUNG_TRANSFER.md (the exact re-entry law for
the beta/phase walk, the DL-POSITION sharpening) reads, at a consecutive rung
pair (k-1, k):

    3^{beta - beta'} == tau * sigma' * 2^{r - delta_k}   (mod D_{k-1}),
    subject to the window  3^{beta'} 2^{r + t_+} < D_{k-1}.

(PRUNE), a corollary of the projection lemma (PROJ): for EVERY divisor
m | D_{k-1} with m > 1, gcd(m,6) = 1, a re-entry cell requires

    s * 3^b  in  <2>_m,     where  s = tau * sigma',  b = beta - beta'.

In the quotient Q_m = (Z/m)^*/<2>_m with q_m = ord(3<2>_m):
  s = +1  =>  b == 0 (mod q_m);
  s = -1  =>  b == b0 (mod q_m) for the unique b0 with (3H)^{b0} = -H,
              IF -H lies in <3H>; otherwise NO b exists (lane empty).
Intersecting over divisors confines b to one class mod lcm(q_m), or empties
the lane. No factorization of D_{k-1} is needed — any known divisor bites,
at arbitrary depth.

This script: (i) reconstructs the Stern-Brocot spine (path to log_2 3,
(11,7) omitted) and confirms the 9 recorded rungs; (ii) at every pair whose
predecessor conductor has a divisor below the stated bound, computes q_m,
the surviving b-classes per sign, the intersected constraint, and the
certified-dead lane fraction; (iii) consistency-checks the known re-entry
ground truth at the two recorded re-entry pairs against the lemma.

Exact integer arithmetic, stdlib only. Search bounds are set on the command
line; every reported number is derived in this run.
"""
import argparse, json, sys
from math import gcd, lcm
from pathlib import Path

def E(w): return 2**w[0] - 3**w[1]

def sb_spine(n):
    """Stern-Brocot path (A,K) toward log_2 3 (2^A vs 3^K exact), (11,7)
    omitted, starting at (3,2): the transport spine's generating rule."""
    lo, hi = (1, 1), (2, 1)          # A/K bounds: 1/1 < log2 3 < 2/1
    path = []
    while len(path) < n + 4:
        med = (lo[0] + hi[0], lo[1] + hi[1])
        path.append(med)
        if 2**med[0] < 3**med[1]: lo = med   # med < log2 3
        else: hi = med
    return [w for w in path if w != (11, 7) and w[0] >= 3][:n]

def subgroup2(m):
    H, x = set(), 1
    while True:
        H.add(x); x = (2 * x) % m
        if x == 1: break
    return H

def quotient_data(m):
    """q_m = ord(3H); b0 with (3H)^{b0} = -H if it exists, else None."""
    H = subgroup2(m)
    q, y = 1, 3 % m
    while y not in H:
        q += 1; y = (y * 3) % m
    b0 = None
    z = 1
    for b in range(q):
        if (m - z) % m in H:      # 3^b * H == -H
            b0 = b; break
        z = (z * 3) % m
    return q, b0, len(H)

def small_divisors(D, bound):
    """All m <= bound, m > 1, gcd(m,6)=1, m | D — direct enumeration."""
    out = []
    for m in range(5, bound + 1):
        if m % 2 == 0 or m % 3 == 0: continue
        if D % m == 0: out.append(m)
    # keep only divisor values not properly contained in a larger listed
    # divisor with identical projection power (keep all; report all)
    return out

def mode_of(rr, vv, cur):
    u = (cur[0] - vv[0], cur[1] - vv[1])
    det = lambda p, q_: p[0]*q_[1] - p[1]*q_[0]
    assert abs(det(vv, rr)) == 1 and abs(det(vv, u)) == 1
    return ("turn" if det(vv, u) == -det(vv, rr) else "straight"), u

def pair_report(rr, vv, cur, bound):
    """Pruning data for the pair vv -> cur (modulus D_{k-1} = |E(vv)|)."""
    Dp = abs(E(vv))
    mode, u = mode_of(rr, vv, cur)
    eps = 1 if E(cur) > 0 else -1
    eta = 1 if E(rr) > 0 else -1
    # B2 closed form: sigma' as a function of sigma (verified in resolve_verify)
    sig_factor = (eps * eta) if mode == "turn" else (-eps * eta)
    divs = small_divisors(Dp, bound)
    rows, qs = [], []
    for m in divs:
        q, b0, hsize = quotient_data(m)
        rows.append(dict(m=m, q=q, b0_minus=b0, coset_size=hsize))
        qs.append((m, q, b0))
    # intersect: b-classes surviving per sign product s
    def intersect(sign):
        mod, cls = 1, 0
        for m, q, b0 in qs:
            want = 0 if sign == +1 else b0
            if want is None: return None            # lane empty
            g = gcd(mod, q)
            if (want - cls) % g != 0: return None   # incompatible -> empty
            l = lcm(mod, q)
            # CRT-style merge on (cls mod mod) & (want mod q)
            step = mod
            x = cls
            while x % q != want % q:
                x += step
            mod, cls = l, x % l
        return (cls, mod)
    plus, minus = intersect(+1), intersect(-1)
    return dict(pair=f"{vv}->{cur}", mode=mode, Dp_bits=Dp.bit_length(),
                eps=eps, eta=eta, sigma_prime_of_plus=sig_factor,
                divisors=rows, lane_plus=plus, lane_minus=minus)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--depth", type=int, default=60, help="spine length")
    ap.add_argument("--bound", type=int, default=200000,
                    help="divisor search bound for deep rungs")
    ap.add_argument("--bound-recorded", type=int, default=1000000,
                    help="divisor search bound for the recorded spine")
    args = ap.parse_args()
    out = Path(args.out); out.mkdir(parents=True, exist_ok=True)

    spine = sb_spine(args.depth)
    RECORDED = [(3,2),(5,3),(8,5),(19,12),(27,17),(46,29),(65,41),(84,53),(149,94)]
    ok = spine[:9] == RECORDED
    print(f"spine reconstruction: first 9 == recorded 9: {ok}")
    if not ok: sys.exit(1)
    print(f"spine depth generated: {len(spine)} rungs, deepest {spine[-1]} "
          f"({abs(E(spine[-1])).bit_length()} bits)")

    reports = []
    # recorded spine pairs (higher divisor bound; small conductors)
    for k in range(2, 9):
        rep = pair_report(spine[k-2], spine[k-1], spine[k], args.bound_recorded
                          if abs(E(spine[k-1])) < 10**13 else args.bound)
        reports.append(rep)
    # deep pairs: every further pair whose predecessor has a divisor in bound
    for k in range(9, len(spine)):
        rep = pair_report(spine[k-2], spine[k-1], spine[k], args.bound)
        if rep["divisors"]:
            reports.append(rep)

    print(f"\n{'pair':34s} {'mode':9s} {'D_p bits':>8s}  divisors (m:q)"
          f"        lane s=+1        lane s=-1")
    interesting = 0
    for r in reports:
        dv = ", ".join(f"{d['m']}:{d['q']}" for d in r["divisors"]) or "-"
        lp = ("b==%d mod %d" % r["lane_plus"]) if r["lane_plus"] else "EMPTY"
        lm = ("b==%d mod %d" % r["lane_minus"]) if r["lane_minus"] else "EMPTY"
        qmax = max((d["q"] for d in r["divisors"]), default=1)
        if qmax > 1: interesting += 1
        print(f"{r['pair']:34s} {r['mode']:9s} {r['Dp_bits']:>8d}  {dv:20s}"
              f"  {lp:15s} {lm:15s}")
    print(f"\npairs with a nontrivially pruning divisor (q_m > 1): {interesting}"
          f" of {len(reports)} reported")

    # ---- ground-truth consistency at the two recorded re-entry pairs ----
    # (5,3)->(8,5): recorded re-entry at current beta=1 -> beta'=0 (b=1),
    #               with a sign swap.  (84,53)->(149,94): beta=53..69 ->
    #               beta'=0..16 (b=53 throughout), with a sign swap.
    print("\nground-truth consistency (recorded re-entry cells):")
    for vv, cur, rrr, b, swap in [((5,3),(8,5),(3,2),1,True),
                                  ((84,53),(149,94),(65,41),53,True)]:
        Dp = abs(E(vv))
        divs = small_divisors(Dp, args.bound_recorded if Dp < 10**13 else args.bound)
        verdicts = []
        for m in divs:
            q, b0, _ = quotient_data(m)
            # a sign swap means tau = -sigma', so s = tau*sigma' = -1
            want = b0 if swap else 0
            okc = (want is not None) and (b % q == want % q)
            verdicts.append((m, q, okc))
        print(f"  {vv}->{cur}: b={b}, swap={swap}: "
              + (", ".join(f"m={m} q={q} {'CONSISTENT' if okc else 'VIOLATED'}"
                           for m, q, okc in verdicts) or "no divisors in bound"))

    artifact = out / "prune_census.json"
    artifact.write_text(json.dumps(reports, indent=1), encoding="utf-8")
    readback = json.loads(artifact.read_text(encoding="utf-8"))
    nontrivial = sum(
        any(divisor["q"] > 1 for divisor in row["divisors"])
        for row in readback
    )
    deep_c1 = {
        "(3647, 2301)->(4701, 2966)": {(601, 3)},
        "(6809, 4296)->(7863, 4961)": {(961, 6)},
        "(13133, 8286)->(14187, 8951)": {(8719, 6)},
        "(22619, 14271)->(23673, 14936)": {(43, 3), (5953, 3)},
        "(25781, 16266)->(50508, 31867)": {(5167, 6)},
        "(125743, 79335)->(176251, 111202)": {(42937, 3)},
    }
    indexed = {row["pair"]: row for row in readback}
    deep_ok = all(
        pair in indexed
        and required.issubset(
            {(entry["m"], entry["q"]) for entry in indexed[pair]["divisors"]}
        )
        for pair, required in deep_c1.items()
    )
    if len(readback) != 38 or nontrivial != 14 or not deep_ok:
        print(
            "FAIL read-back gate: "
            f"rows={len(readback)} (expected 38), "
            f"nontrivial={nontrivial} (expected 14), "
            f"deep_C1={sum(pair in indexed for pair in deep_c1)}/6, "
            f"witnesses_ok={deep_ok}"
        )
        sys.exit(1)
    print(
        "\nPASS read-back gate: 38 rows, 14 nontrivial rows, "
        "and all six deep C1 witness rows"
    )
    print("done; JSON written and read back")

if __name__ == "__main__":
    main()
