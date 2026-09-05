#!/usr/bin/env python3
"""The pd ladder / reach law, and the W-star witness.

A. THE PD LADDER (reach law).  For a parity word with depth profile v_k and
   score A_k = 3 v_k - 2k, the pd predicate is A_k = max_{l>=k} A_l.  Along
   consecutive pd times k_i < k_{i+1} with gap g_i:

       3 v_{i+1} <= 3 v_i + 2 g_i                        (always)
       3 v_{i+1} >  3 v_i + 2 g_i - 5                     (if v_i >= 2, g_i >= 2)

   telescoping to  v_last >= (2/3) N - (5/3) #pd(N) + O(1): a pd-density floor
   of 2/5 once the height is polynomial.  Every test below is an integer
   comparison.

B. THE W-STAR WITNESS.  An explicit word in DIV* + H1 whose height is
   provably polynomial -- the sub-class the 1.13 attack's P2 left open.

       super-block i:  1^{D_i} 0 (1 0 0)^{m_i}
       D_i = ceil(log2(i+2)) + 20
       m_i = the LARGEST m >= 0 with 3^{O+D_i+m} >= 2^{N+D_i+1+3m}

   The rule keeps 3^{O_N} >= 2^N (P_N >= 1) at every N and pins log2 P into
   [0, 3-log2 3) at super-block boundaries.  Exact integer arithmetic; the
   only floats are in NOTE lines, never in a PASS/FAIL test.
"""

from __future__ import annotations

import json
import math
import sys
from pathlib import Path

LINES: list[str] = []
FAILURES: list[str] = []


def check(name: str, ok: bool, detail: str = "") -> None:
    LINES.append(f"{'PASS' if ok else 'FAIL'} {name}{(' -- ' + detail) if detail else ''}")
    if not ok:
        FAILURES.append(name)


def note(text: str) -> None:
    LINES.append(f"NOTE {text}")


def depth_profile(word: list[int]) -> list[int]:
    v = [0] * len(word)
    run = 0
    for k in range(len(word) - 1, -1, -1):
        run = run + 1 if word[k] else 0
        v[k] = run
    return v


def pd_times(word: list[int], margin: int) -> tuple[list[int], list[int]]:
    v = depth_profile(word)
    A = [3 * v[k] - 2 * k for k in range(len(word))]
    suf = [-(1 << 62)] * (len(A) + 1)
    for k in range(len(A) - 1, -1, -1):
        suf[k] = max(A[k], suf[k + 1])
    pd = [k for k in range(len(A) - margin) if A[k] >= suf[k + 1]]
    return pd, v


def l614_word(length: int, d0: int = 4) -> list[int]:
    word: list[int] = []
    d = d0
    while len(word) < length:
        word.extend([1] * d + [0])
        d += 1
    return word[:length]


def ramp_word(length: int) -> list[int]:
    word: list[int] = []
    i = 0
    while len(word) < length:
        word.extend([1] * (2 * i + 2) + [0])
        i += 1
    return word[:length]


def greedy_word(length: int) -> list[int]:
    word: list[int] = []
    D = j = 0
    while len(word) < length:
        d = 2 if 3**D < (1 << (D + j)) * (j + 2) ** 2 else 1
        word.extend([1] * d + [0])
        D += d
        j += 1
    return word[:length]


def wstar(length: int, shift: int = 20):
    """W-star, built by its exact integer greedy rule."""
    word: list[int] = []
    params: list[tuple[int, int]] = []
    N = O = 0
    pow3 = 1  # 3^O
    i = 0
    while len(word) < length:
        D = (i + 1).bit_length() + shift  # ceil(log2(i+2)) + shift
        m = 0
        p3 = pow3 * 3**D
        while p3 * 3 ** (m + 1) >= (1 << (N + D + 1 + 3 * (m + 1))):
            m += 1
        block = [1] * D + [0] + [1, 0, 0] * m
        word.extend(block)
        N += len(block)
        O += D + m
        pow3 = p3 * 3**m
        params.append((D, m))
        i += 1
    return word[:length], params


def pd_ladder_test(name: str, word: list[int], margin: int) -> dict:
    pd, v = pd_times(word, margin=margin)
    up_ok = low_ok = True
    low_tested = 0
    for a in range(len(pd) - 1):
        k, k2 = pd[a], pd[a + 1]
        g = k2 - k
        if 3 * v[k2] > 3 * v[k] + 2 * g:
            up_ok = False
        if v[k] >= 2 and g >= 2:
            low_tested += 1
            if not 3 * v[k2] > 3 * v[k] + 2 * g - 5:
                low_ok = False
    check(f"pd ladder UPPER bound on {name}", up_ok, f"{len(pd)} pd times")
    check(f"pd ladder LOWER bound on {name}", low_ok,
          f"{low_tested} steps with v>=2 and g>=2")
    dens = len(pd) / pd[-1] if pd else 0.0
    half = min(v[k] for k in pd[len(pd) // 2:]) if pd else 0
    note(f"{name}: pd density {dens:.4f}; min pd depth on the tail half {half}")
    return {"pd_count": len(pd), "pd_density": round(dens, 4),
            "min_pd_depth_tail_half": half}


def main() -> int:
    LEN = 30_000
    out: dict[str, object] = {}

    note("A. the pd ladder, exact integers, on three live words + W-star")
    out["pd_ladder"] = {
        "L614_saturation": pd_ladder_test("L614_saturation", l614_word(LEN), 900),
        "AP_ramp_a1b2g1": pd_ladder_test("AP_ramp_a1b2g1", ramp_word(LEN), 900),
        "near_critical_greedy": pd_ladder_test(
            "near_critical_greedy", greedy_word(LEN), 900),
    }

    note("B. W-star: the DIV* + H1 word with provably polynomial height")
    word, params = wstar(LEN)
    out["wstar_params_head"] = params[:10]
    out["wstar_params_tail"] = params[-3:]
    note(f"W-star (D_i, m_i) head {params[:6]} ... tail {params[-2:]}; "
         f"{len(params)} super-blocks in {LEN} letters")

    # boundary positions and one-counts
    Ns, Os = [0], [0]
    n = o = 0
    for D, m in params:
        n += D + 1 + 3 * m
        o += D + m
        Ns.append(n)
        Os.append(o)

    # B1/B2: the invariant and the band, exactly, at every boundary
    floor_ok = band_ok = True
    for t in range(1, len(Ns) - 1):
        if not 3 ** Os[t] >= (1 << Ns[t]):
            floor_ok = False
        if not 3 ** (Os[t] + 1) < (1 << (Ns[t] + 3)):
            band_ok = False
    check("W-star: 3^{O} >= 2^{N} at every super-block boundary", floor_ok,
          f"{len(Ns)-2} boundaries")
    check("W-star: log2 P < 3 - log2 3 at every super-block boundary "
          "(greedy maximality)", band_ok)

    # B1': P_N >= 1 at EVERY N, by the within-block monotonicity argument,
    # tested exactly at every position (incremental powers, no re-exponentiation)
    pow3 = 1
    floor_all = True
    worst = None
    for k, bit in enumerate(word):
        if pow3 < (1 << k):
            floor_all, worst = False, k
            break
        if bit:
            pow3 *= 3
    check("W-star: P_k >= 1 at every one of the "
          f"{LEN} positions (3^{{O_k}} >= 2^k)", floor_all,
          "" if floor_all else f"first failure k={worst}")

    # B3: polynomial height.  The peak of log2 P inside a block is at the end of
    # the run, so test 3^{O} <= 2^{k}(k+2) exactly at every run end (and, for
    # the sharper exponent, 3^{5O} <= 4^5 2^{5k} (k+2)^3, i.e. P_k <= 4(k+2)^{3/5}).
    peaks = []
    pos = 0
    o = 0
    for D, m in params:
        o += D
        pos += D                      # position just after the run's last one
        peaks.append((pos, o))
        o += m
        pos += 1 + 3 * m
    # P_k <= 2^21 (k+2)^{3/5}  <=>  3^{5 O} <= 2^{105} 2^{5k} (k+2)^3
    peak_ok = all(3 ** (5 * oo) <= (1 << (105 + 5 * p)) * (p + 2) ** 3
                  for p, oo in peaks)
    check("W-star: P_k <= 2^21 (k+2)^{3/5} at every in-block peak "
          "(polynomial height, exponent 3/5 > log2(3/2))", peak_ok,
          f"{len(peaks)} peaks")
    # the constant is the shift's price, not a growth defect; the peak/log2(k)
    # ratio trend toward log2(3/2) = 0.585 is a float READING, not a verdict
    # (an exact version would need integer power brackets and the trend is not
    # load-bearing: the exact polynomial-height check above carries the claim).
    ratios = [round((oo * math.log2(3) - p) / math.log2(p + 2), 3)
              for p, oo in peaks]
    note("W-star: peak log2 P / log2 k trend (float, for reading only): "
         f"at 1/4 of the way {ratios[len(ratios)//4]} -> last {ratios[-1]} "
         "(asymptote log2(3/2) = 0.585)")
    note("W-star peak log2 P (float, for reading only): "
         + str([round(oo * math.log2(3) - p, 2) for p, oo in peaks[-4:]]))

    # B4: H1 -- via its EXACT per-block criterion (a finite prefix cannot
    # exhibit the growth: the min pd depth is ~0.1 D_i and D_i ~ log2 i).
    pd, v = pd_times(word, margin=900)
    pd_set = set(pd)
    depths = [v[k] for k in pd]
    q = len(pd) // 10
    tenths = [min(depths[j * q:(j + 1) * q]) for j in range(10)] if q else []
    note(f"W-star min pd depth by tenth of the pd list: {tenths} "
         "(flat on any computable prefix -- see the criterion below)")
    # criterion: run point j of block i is pd iff 5j <= 5 D_i - 3 D_{i+1} + 6 m_i + 2
    starts = []
    pos = 0
    for D, m in params:
        starts.append(pos)
        pos += D + 1 + 3 * m
    crit_ok = gap_ok = True
    crit_vals = []
    reported = len(word) - 900          # pd_times only reports below this
    for i in range(len(params) - 2):
        D, m = params[i]
        D2 = params[i + 1][0]
        r = starts[i]
        if r + D >= reported:           # truncation, not a block: skip
            continue
        bound = 5 * D - 3 * D2 + 6 * m + 2
        jmax = bound // 5
        predicted_min_depth = D - min(jmax, D - 1)
        actual = [D - j for j in range(D) if (r + j) in pd_set]
        if not actual or min(actual) != predicted_min_depth:
            crit_ok = False
        # no gap one is pd: needs gap length 1+3m < (3 D_{i+1} - 3)/2
        if any((r + D + 1 + 3 * t) in pd_set for t in range(m)):
            gap_ok = False
        crit_vals.append(predicted_min_depth)
    check("W-star: the exact pd criterion (5j <= 5D_i - 3D_{i+1} + 6m_i + 2) "
          "predicts the min pd depth in every block", crit_ok,
          f"{len(crit_vals)} blocks")
    check("W-star: no one inside a (100)^m gap is ever pd", gap_ok)
    # H1 holds iff the criterion's complement grows: min depth >= (3D_{i+1} - 6m_i - 2)/5
    growth = [(3 * params[i + 1][0] - 6 * params[i][1] - 2)
              for i in range(len(params) - 2)]
    check("W-star: H1's driver 3 D_{i+1} - 6 m_i - 2 is positive in every "
          "block and grows with D (so min pd depth -> infinity)",
          all(g > 0 for g in growth)
          and sum(growth[-50:]) / 50 > sum(growth[:50]) / 50,
          f"mean over first 50 blocks {sum(growth[:50])/50:.1f} -> "
          f"last 50 {sum(growth[-50:])/50:.1f}; min pd depth = "
          f"ceil(driver/5), measured {crit_vals[:6]}...{crit_vals[-3:]}")
    note("W-star: with m_i/D_i -> 1/(3-log2 3) * log2(3/2) = 0.4134..., the "
         "driver is (3 - 6*0.4134) D_i + O(1) = 0.52 D_i + O(1), so the min pd "
         "depth is ~0.104 D_i -> infinity: H1 holds, at rate ~0.104 log2 i")
    out["wstar_h1_criterion"] = {
        "min_depth_head": crit_vals[:8], "min_depth_tail": crit_vals[-4:],
        "driver_head": growth[:8], "driver_tail": growth[-4:]}
    out["wstar_pd"] = {"pd_count": len(pd),
                       "pd_density": round(len(pd) / pd[-1], 4),
                       "min_depth_by_tenth": tenths}
    note(f"W-star: pd density {len(pd)/pd[-1]:.4f}; "
         f"gap ones are never pd (checked via the profile)")
    out["pd_ladder"]["W_star"] = pd_ladder_test("W_star", word, 900)

    # B5: DIV*.  S_N = (1/3) sum_{ones k} 1/P_k >= (1/3) sum_{ones k} 1/(k+2)
    # by B3, so S_N diverges (analytic; not finitely certifiable).  Exact
    # integer witness at four marks: S_N = C_N / 3^{O_N} computed by the carry
    # recursion C_{N+1} = 3^{w_N} C_N + w_N 2^N, compared exactly by
    # cross-multiplication.  (A termwise harmonic lower bound 1/(3(k+2)) on
    # the one-position increments is FALSE -- deep stretches make 2^k/3^{O_{k+1}}
    # smaller -- so no such surrogate series is used: the sums are exact.)
    marks_at = (1_000, 5_000, 15_000, LEN)
    marks = {}
    C, O = 0, 0
    for N, b in enumerate(word):
        if N + 1 > LEN:
            break
        if b:
            C = 3 * C + (1 << N)
            O += 1
        if N + 1 in marks_at:
            marks[N + 1] = (C, O)
    mk = sorted(marks)
    # S_{N1} < S_{N2}  <=>  C_{N1} * 3^{O_{N2}-O_{N1}} < C_{N2}  (O nondecr.)
    strictly_up = all(
        marks[a][0] * 3 ** (marks[b][1] - marks[a][1]) < marks[b][0]
        for a, b in zip(mk, mk[1:])
    )
    check("W-star: S_N computed exactly at four marks is strictly increasing "
          "(finite scope; unboundedness of S_N is B3's analytic statement, "
          "not certified by this finite check)",
          strictly_up,
          f"marks N={mk}, O_N={[marks[k][1] for k in mk]}")
    note("W-star: DIV* then follows from P_N >= 1 (B1') and S_N -> infinity "
         "(B3, analytic), since P_N(1+S_N) >= 1 + S_N -> infinity")
    out["wstar_S_exact_marks"] = {
        str(k): {"O_N": marks[k][1], "C_N_bits": marks[k][0].bit_length()}
        for k in mk
    }

    # B6: the transfer's remaining leg, MEASURED (not proved): complexity
    prefix = word[:30_000]
    cx = {K: len({tuple(prefix[i:i + K]) for i in range(len(prefix) - K + 1)})
          for K in (8, 16, 32, 64, 128, 256)}
    slopes = {f"{a}->{b}": round(math.log(cx[b] / cx[a]) / math.log(b / a), 3)
              for a, b in zip(sorted(cx), sorted(cx)[1:])}
    note(f"W-star factor counts over a 30k prefix: {cx}")
    note(f"W-star log-log complexity slopes: {slopes}  "
         "(measured, a LOWER bound on p_w(K); polynomial growth is NOT proved)")
    out["wstar_factor_counts"] = {str(k): vv for k, vv in cx.items()}
    out["wstar_cx_slopes"] = slopes

    # B7: W-star's cylinder representatives, by running T
    def stepT(x: int) -> int:
        return (3 * x + 1) // 2 if x & 1 else x // 2

    def parities(seed: int, length: int) -> list[int]:
        res = []
        x = seed
        for _ in range(length):
            res.append(x & 1)
            x = stepT(x)
        return res

    W = 384
    r = 0
    reps = [0]
    uniq = True
    for N in range(W):
        hits = [c for c in (r, r + (1 << N))
                if parities(c, N + 1) == word[:N + 1]]
        if len(hits) != 1:
            uniq = False
            break
        r = hits[0]
        reps.append(r)
    check(f"W-star: unique lift at all {W} hops, R_N found by running T", uniq,
          f"R_{W}: {r.bit_length()} bits, {r.bit_count()} ones")
    check("W-star: R_N nondecreasing with jumps in {0, 2^N}",
          all(reps[N + 1] - reps[N] in (0, 1 << N) for N in range(W)))
    out["wstar_R_384"] = {"value": str(r), "bits": r.bit_length(),
                          "ones": r.bit_count()}

    print("\n".join(LINES))
    ntest = sum(1 for line in LINES if line.startswith(("PASS", "FAIL")))
    print(f"\nchecks={ntest} failures={len(FAILURES)}")
    if FAILURES:
        print("FAILED: " + "; ".join(FAILURES))
    Path(sys.argv[1] if len(sys.argv) > 1 else "reach_law.json").write_text(
        json.dumps({**out, "lines": LINES, "failures": FAILURES,
                    "result": "PASS" if not FAILURES else "FAIL"}, indent=2) + "\n")
    return 1 if FAILURES else 0


if __name__ == "__main__":
    raise SystemExit(main())
