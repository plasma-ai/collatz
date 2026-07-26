"""H1 go/no-go probe: Hankel determinant size vs 2-adic valuation.

The H1 contradiction shape (it2 plan) needs v_2(D_m^(N)) > log_2
|D_m^(N)| for all large m unless D_m^(N) = 0, i.e. ~c m^2 valuation
growth with c > log_2 lambda (permutation bound, Lemma H1.a). This
probe measures both sides exactly on real orbits of the three maps:

- collapse controls (eventually periodic => Kronecker rank collapse,
  T0.8 rank law re-verified empirically),
- the D2 stand-in (5x+1 orbit of 7, the K1 control orbit),
- wild transients (3x+1 orbit of 27 inside its preperiod window),
- the climb-window vanish check (Lemma H1.c: a window inside one
  T-norm climb is rank <= 2, so m >= 3 minors vanish).

All determinants exact ints; floats only in display columns marked
[FLOAT]. lambda_proxy convention (pinned for this instrument, resolving
a recorded audit ambiguity): lambda_proxy(K) =
(a_K / a_0)^(1/K) over the stated norm's value sequence, K stated.

Rerun: python3 probe.py > probe_report.txt  (~1 s).
"""

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from orbits import orbit, c_step, t_step, odd_density
from hankel import (det_exact, det_profile, hankel_matrix,
                    hankel_rank_window, rank_f2, v2)

# battery rows: (label, a, k, seed, step, steps to generate)
COLLAPSE_CASES = [
    ("3x+1 n=1  C", 3, 1, 1, c_step, 60),
    ("3x+1 n=6  C", 3, 1, 6, c_step, 60),
    ("3x-1 n=5  C", 3, -1, 5, c_step, 60),
    ("3x-1 n=3  C", 3, -1, 3, c_step, 60),
]
WILD_CASES = [
    ("5x+1 n=7  C", 5, 1, 7, c_step),
    ("5x+1 n=7  T", 5, 1, 7, t_step),
    ("3x+1 n=27 C", 3, 1, 27, c_step),
    ("3x+1 n=27 T", 3, 1, 27, t_step),
]
M_MAX = 48          # wild-case determinant profile depth
SHIFTS = (0, 1)     # N values probed per wild case


def lambda_proxy(vals):
    """[FLOAT] pinned convention: (a_K/a_0)^(1/K), K = len - 1."""
    K = len(vals) - 1
    return (vals[K] / vals[0]) ** (1.0 / K), K


def collapse_report(label, a, k, seed, step, steps):
    """Kronecker collapse control: profile until an all-zero tail,
    plus the stabilized window rank (must match across two windows)."""
    seq = orbit(seed, steps, a, k, step)
    prof = det_profile(seq, 12)
    first_zero_tail = next((m for m, _ in prof
                            if all(d == 0 for mm, d in prof if mm >= m)),
                           None)
    r1 = hankel_rank_window(seq, 16)
    r2 = hankel_rank_window(seq, 20)
    ok = first_zero_tail is not None and r1 == r2
    print(f"  {label}: zero-tail from m={first_zero_tail}, "
          f"window rank {r1} (stable: {r1 == r2}) "
          f"{'PASS' if ok else 'FAIL'}")
    return ok


def wild_report(label, a, k, seed, step):
    """v_2 vs log_2|D_m| profile on a non-collapsing window."""
    steps = 2 * M_MAX + max(SHIFTS)
    seq = orbit(seed, steps, a, k, step)
    lam, K = lambda_proxy(seq)
    dens = odd_density(seq[:-1])
    print(f"  {label}: lambda_proxy={lam:.4f} (K={K}) [FLOAT], "
          f"odd density {float(dens):.4f}, need c > log2(lam) = "
          f"{math.log2(lam):.4f}")
    for N in SHIFTS:
        prof = det_profile(seq, M_MAX, N)
        zeros = [m for m, d in prof if d == 0]
        print(f"    N={N}: zero dets at m in {zeros or 'NONE'}")
        nz = [(m, d, v2(d)) for m, d in prof if d != 0]
        coranks = {m: m - rank_f2(hankel_matrix(seq, m, N))
                   for m, _, _ in nz}
        for m, d, vv in nz:
            assert vv is not None and vv >= coranks[m], \
                "Smith certificate violated"
            if m % 4 != 0:
                continue
            lg = math.log2(abs(d))
            print(f"      m={m:2d}  v2={vv:4d}  f2-corank={coranks[m]:2d}"
                  f"  log2|D|={lg:9.1f} [FLOAT]  v2/m={vv / m:6.3f}  "
                  f"v2/m^2={vv / m**2:7.4f}")
        # full-scan envelope over EVERY m (the mod-4 grid above is
        # display only; isolated off-grid v2 spikes are real data)
        vmax = max(vv for _, _, vv in nz if vv is not None)
        spikes = [(m, vv) for m, _, vv in nz
                  if vv is not None and vv >= 6]
        cmax = max(coranks.values())
        print(f"    N={N} full scan m<=48: v2 max={vmax} at "
              f"{[m for m, v in spikes if v == vmax] or '<=5 everywhere'}"
              f"; v2>=6 at {spikes or 'NONE'}; f2-corank max={cmax}")
        # crude growth verdict: v2 slope over the last half of the range
        half = [(m, vv) for m, _, vv in nz
                if m >= M_MAX // 2 and vv is not None]
        if len(half) >= 2:
            (m0, v0), (m1, v1) = half[0], half[-1]
            slope = (v1 - v0) / (m1 - m0)
            need = math.log2(lam) * (m0 + m1)   # d/dm of m^2 log2(lam)
            if lam <= 1:
                print(f"    N={N}: window contracts (lambda_proxy <= 1),"
                      f" no D2 gate; v2 slope {slope:.2f}/step for"
                      f" reference")
            else:
                print(f"    N={N} verdict: v2 slope {slope:.2f}/step over"
                      f" m in [{m0},{m1}]; an m^2-fuel mechanism needs "
                      f"~{need:.1f}/step there "
                      f"=> {'M2-FUEL PLAUSIBLE' if slope > need / 4 else 'NO M2 FUEL'}")
    return True


def climb_window_check():
    """Lemma H1.c empirical check: T-norm climb => window rank <= 2.

    3x+1 T-orbit of 27: v_2(31 + 1) = 5, so s = 3..7 is one climb
    (31, 47, 71, 107, 161), a_s + 1 = 32 (3/2)^(s-3) exactly; the
    m = 3 window at N = 3 sits inside it => D_3^(3) = 0 and rank 2."""
    seq = orbit(27, 12, 3, 1, t_step)
    assert seq[3:8] == [31, 47, 71, 107, 161]
    assert all((seq[s] + 1) * 3 == (seq[s + 1] + 1) * 2 for s in
               range(3, 7))
    d = det_exact(hankel_matrix(seq, 3, 3))
    r = hankel_rank_window(seq, 3, 3)
    ok = d == 0 and r == 2
    print(f"  climb window (27 T, N=3, m=3): det={d}, rank={r} "
          f"{'PASS' if ok else 'FAIL'}")
    return ok


if __name__ == "__main__":
    print("== H1 probe: collapse controls (Kronecker sanity) ==")
    oks = [collapse_report(*case) for case in COLLAPSE_CASES]
    print("== H1 probe: climb-window vanish (H1.c) ==")
    oks.append(climb_window_check())
    print("== H1 probe: wild profiles (v2 vs log2|D|) ==")
    for case in WILD_CASES:
        wild_report(*case)
    print(f"== sanity gates: {'ALL PASS' if all(oks) else 'FAILURES'} ==")
