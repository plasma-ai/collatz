#!/usr/bin/env python3
"""RESOLVE 1.18 driver R3: the desert word w_D — H1's density dichotomy.

Construction (runs-encoded; exact big-integer arithmetic throughout):

  anchors 1^{d_i} at positions n_i, separated by pure zero deserts 0^{g_i};
  d_1 = 3, d_{i+1} = d_i^2 (fast growth);
  delta_i in {1, 2} fixed by parity, g_i = (3 d_{i+1} - 5 d_i + delta_i)/2.

Purpose: settle CONVERGE's open remainder #6 (does H1 alone force a density
floor?).  Claims verified here:

  desc        : a(n_{i+1}) = a(n_i) - delta_i, delta_i in {1,2} > 0
                (anchor scores strictly descend)
  gap_dom     : every desert zero scores strictly below the next anchor
                (worst zero: 2 g_i - 3 d_{i+1} = -5 d_i + delta_i < 0)
  pd_set      : pd times are EXACTLY the anchor starts (delta < 5, so no
                in-anchor offset j >= 1 qualifies)
  h1_strong   : pd depths are d_i, strictly increasing -> infinity
                (non-vacuous H1 in the strong reading)
  reanchor    : worst re-anchor distance/length ratio g_i/d_{i+1} < 3/2 and
                -> 3/2 (THEOREM E's constant is approached)
  peaks_2_5   : prefix ones-density peaks (at anchor ends) strictly decrease
                to 2/5: upper density = 2/5 EXACTLY (THEOREM E's floor is
                attained -> the 2/5 bound is SHARP)
  troughs_0   : prefix density at desert ends -> 0 (H1 alone forces NO
                positive lower density)
  literal     : blocks 1..3 built literally; the raw suffix-max pd audit on
                the literal word equals the closed form (horizon = anchor 4)

Usage: python3 resolve_r3_desert.py <output-dir> [IMAX]
Default IMAX = 12 (d_12 = 3^{2^11}, ~3247 bits — exact throughout).
Exit 0 iff FAILURES == 0.
"""

import json
import os
import sys
from fractions import Fraction

CHECKS = 0
FAILURES = 0
REPORT = {}


def check(name, ok, detail=""):
    global CHECKS, FAILURES
    CHECKS += 1
    status = "PASS" if ok else "FAIL"
    if not ok:
        FAILURES += 1
    print(f"{status} {name}" + (f": {detail}" if detail else ""))
    REPORT.setdefault("checks", []).append(
        {"name": name, "ok": bool(ok), "detail": str(detail)}
    )
    return ok


def build_rle(imax):
    """Exact run-length geometry: list of (n_i, d_i, g_i, delta_i)."""
    rows = []
    d = 3
    n = 0
    ds = [3]
    for i in range(1, imax + 1):
        d_next = d * d
        # delta in {1,2} with 3 d_next - 5 d + delta even
        delta = 2 if (3 * d_next - 5 * d) % 2 == 0 else 1
        g = (3 * d_next - 5 * d + delta) // 2
        rows.append({"i": i, "n": n, "d": d, "g": g, "delta": delta,
                     "d_next": d_next})
        n = n + d + g
        d = d_next
        ds.append(d)
    return rows


def main():
    outdir = sys.argv[1] if len(sys.argv) > 1 else "output"
    imax = int(sys.argv[2]) if len(sys.argv) > 2 else 12
    os.makedirs(outdir, exist_ok=True)

    rows = build_rle(imax)
    REPORT["imax"] = imax
    REPORT["d_last_bits"] = rows[-1]["d_next"].bit_length()
    print(f"built w_D geometry: blocks 1..{imax}, "
          f"d_{imax+1} has {rows[-1]['d_next'].bit_length()} bits")

    # gaps positive and integral (integrality is by construction; check > 0)
    check("gaps_positive", all(r["g"] > 0 for r in rows),
          f"g_1 = {rows[0]['g']}")

    # anchor-score descent: a(n_i) - a(n_{i+1}) computed two ways
    ok_desc = True
    for r in rows:
        n_next = r["n"] + r["d"] + r["g"]
        drop = (3 * r["d"] - 2 * r["n"]) - (3 * r["d_next"] - 2 * n_next)
        if drop != r["delta"] or not (1 <= r["delta"] <= 2):
            ok_desc = False
            break
    check("desc", ok_desc, "a(n_{i+1}) = a(n_i) - delta_i, delta in {1,2}")

    # gap domination: worst zero is the first desert position;
    # a(zero) - a(next anchor) = 2 g_i - 3 d_{i+1} = -5 d_i + delta_i < 0
    ok_gap = True
    for r in rows:
        worst = 2 * r["g"] - 3 * r["d_next"]
        if worst != -5 * r["d"] + r["delta"] or worst >= 0:
            ok_gap = False
            break
    check("gap_dom", ok_gap, "worst zero margin = -5 d_i + delta_i < 0")

    # pd set: delta_i < 5 means no offset j >= 1 has 5 j <= delta_i;
    # pd times are exactly the anchor starts, depths d_i strictly increasing
    check("pd_set", all(r["delta"] < 5 for r in rows),
          "pd times = anchor starts exactly (delta < 5)")
    depths = [r["d"] for r in rows]
    check("h1_strong", all(depths[i + 1] > depths[i]
                           for i in range(len(depths) - 1)),
          f"pd depths strictly increase: {depths[:5]}... (d_i -> infinity)")

    # re-anchor ratio: g_i / d_{i+1} < 3/2, -> 3/2 (THEOREM E near-extremal)
    ratios = [Fraction(r["g"], r["d_next"]) for r in rows]
    gap32 = [Fraction(3, 2) - x for x in ratios]
    ok_lt = all(x < Fraction(3, 2) for x in ratios)
    ok_to = all(gap32[i + 1] < gap32[i] for i in range(len(gap32) - 1))
    check("reanchor", ok_lt and ok_to,
          f"g/d' < 3/2 always; 3/2 - g/d' shrinks: first {float(gap32[0]):.3f}"
          f" last {float(gap32[-1]):.3e}")

    # density peaks (anchor ends) and troughs (desert ends), exact fractions
    peaks = []
    troughs = []
    ones_cum = 0
    for r in rows:
        ones_cum += r["d"]
        peak_at = r["n"] + r["d"]
        peaks.append(Fraction(ones_cum, peak_at))
        troughs.append(Fraction(ones_cum, peak_at + r["g"]))
    REPORT["peaks_float"] = [float(p) for p in peaks]
    REPORT["troughs_float"] = [float(t) for t in troughs]
    two5 = Fraction(2, 5)
    ok_peak = (all(p > two5 for p in peaks)
               and all(peaks[i + 1] < peaks[i]
                       for i in range(len(peaks) - 1))
               and peaks[-1] - two5 < Fraction(1, 10 ** 6))
    check("peaks_2_5", ok_peak,
          f"peaks strictly decrease to 2/5: first {float(peaks[0]):.4f}, "
          f"last - 2/5 = {float(peaks[-1] - two5):.3e}")
    ok_trough = (all(troughs[i + 1] < troughs[i]
                     for i in range(len(troughs) - 1))
                 and troughs[-1] < Fraction(1, 10 ** 9))
    check("troughs_0", ok_trough,
          f"troughs strictly decrease to 0: first {float(troughs[0]):.4f}, "
          f"last {float(troughs[-1]):.3e}")

    # in-block density monotonicity (the peak/trough envelope is exact):
    # inside an anchor the prefix density rises, inside a desert it falls,
    # so sup over any tail [n_i, infinity) of prefix densities is peak_i,
    # and limsup = lim peaks = 2/5; liminf = lim troughs = 0. Recorded as
    # the analytic envelope; the literal audit below corroborates block 1..3.

    # literal corroboration: blocks 1..3 + anchor 4, raw scan
    lit_rows = rows[:3]
    word = bytearray()
    for r in lit_rows:
        word.extend([1] * r["d"])
        word.extend([0] * r["g"])
    d4 = lit_rows[-1]["d_next"]
    n4 = len(word)
    word.extend([1] * d4)
    word.append(0)  # one zero so the last run is not cut
    n = len(word)
    v = [0] * (n + 1)
    for i in range(n - 1, -1, -1):
        v[i] = v[i + 1] + 1 if word[i] == 1 else 0
    a = [3 * v[i] - 2 * i for i in range(n)]
    m = [0] * n
    cur = a[-1]
    for i in range(n - 1, -1, -1):
        if a[i] > cur:
            cur = a[i]
        m[i] = cur
    pd_lit = [t for t in range(n4) if a[t] == m[t]]
    expected = [r["n"] for r in lit_rows]
    check("literal", pd_lit == expected,
          f"raw pd audit over blocks 1..3 (horizon anchor 4 at {n4}): "
          f"{pd_lit} == anchor starts {expected}")

    # prefix-density envelope on the literal word: running peak at anchor
    # ends matches the exact fractions
    ones = 0
    lit_peaks = []
    for i, w in enumerate(word[:n4]):
        ones += w
        for r in lit_rows:
            if i + 1 == r["n"] + r["d"]:
                lit_peaks.append(Fraction(ones, i + 1))
    check("literal_peaks", lit_peaks == peaks[:3],
          f"literal prefix densities at anchor ends = exact peaks")

    REPORT["CHECKS"] = CHECKS
    REPORT["FAILURES"] = FAILURES
    with open(os.path.join(outdir, "desert_report.json"), "w") as f:
        json.dump(REPORT, f, indent=1, default=str)
    print(f"CHECKS={CHECKS} FAILURES={FAILURES}")
    sys.exit(0 if FAILURES == 0 else 1)


if __name__ == "__main__":
    main()
