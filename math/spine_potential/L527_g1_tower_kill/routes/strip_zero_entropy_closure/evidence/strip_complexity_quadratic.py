#!/usr/bin/env python3
"""Finite shadow of THEOREM Q: the greedy strip witness has quadratic factor
complexity (p_w(K) = O(K^2)), via the rotation-coding law.

Independent build of the route's greedy strip witness (a third
implementation; strip_gap_probe.py beside this script is one of the other
two). Exact integer arithmetic for the word itself (P tracked as a pair of
big integers 3^A / 2^B); the height envelope is measured in log-space floats
and labelled as a float shadow.

Checks:
  1. build cross-validation: N at end of stage 36 equals 43873 (strip_gap
     probe's recorded N) and at stage 48 equals 102989 (the second
     independent build's N);
  2. (B2) every recovery endpoint has 1 <= P < 3/2, exactly;
  3. (Q1a) every stage-j recovery length d lies in {D_j - 1, D_j} with
     D_j = ceil(j/lambda) computed exactly (least d with 3^d >= 2^(j+d));
  4. (Q1b) rotation-coding shadow: per stage, the number of distinct
     length-8 windows of the d-choice sequence is <= 2*8 + 2 (the two-arc
     rotation coding bound), while an iid random control exceeds it;
  5. (Q2) p_w(K) <= 20 K^2 at every swept K, with the ratio p(K)/K^2
     printed as a trend;
  6. deep-region shape count: factors of length K starting at or past the
     start of stage K number <= 2K + 2;
  7. (Q3) envelope shadow: max_N (log2 H*(N) - ((9/8)N)^(1/3)
     - (1/3)log2 N) is bounded (printed; float);
  8. (Q4) shadow: log2 F(K) = log2 H*(p(K)) - K falls at every swept K
     from K = 16 on, using the measured p(K) and the measured envelope.

Usage: strip_complexity_quadratic.py [OUT.json] — with no argument no file
is written; pass an output path to write the results JSON.
"""

import json
import math
import random
import sys

CHECKS = 0
FAILURES = 0


def check(name, ok, data=None):
    global CHECKS, FAILURES
    CHECKS += 1
    tag = "PASS" if ok else "FAIL"
    if not ok:
        FAILURES += 1
    suffix = "" if data is None else f" -- {data}"
    print(f"{tag} {name}{suffix}")
    return ok


def build_word(max_stage):
    """Greedy build, exact. Returns (word bytes over {0,1}, per-stage d lists,
    per-stage D_j, stage end positions, log2P trace at ends, envelope data)."""
    # P = 3^A / 2^B tracked exactly via big integers T3 = 3^A, T2 = 2^B.
    word = bytearray([1])  # the initial '1'
    T3, T2 = 3, 2          # after the initial 1: P = 3/2
    # float shadows for the envelope (labelled float; the word is exact)
    logP = math.log2(3) - 1.0
    S = 1.0 / 3.0          # the initial odd step at k=0 contributes 2^0/3^1
    log_env_max = -1e18
    env_records = []       # (N, log2H*)
    stage_d = {}
    stage_D = {}
    stage_end = {}
    endpoint_ok = True
    dval_ok = True
    for j in range(4, max_stage + 1):
        # D_j = least d with (3/2)^d >= 2^j  <=>  3^d >= 2^(j+d), exact
        d = max(1, int(j / (math.log2(3) - 1)) - 2)
        while not (3 ** d >= 2 ** (j + d)):
            d += 1
        while d > 1 and (3 ** (d - 1) >= 2 ** (j + d - 1)):
            d -= 1
        D_j = d
        stage_D[j] = D_j
        ds = []
        for _ in range(j):
            # append 0^j
            word.extend([0] * j)
            T2 <<= j
            logP -= j
            # least d >= 1 with P*(3/2)^d >= 1  <=>  T3*3^d >= T2*2^d
            est = max(1, int(-logP / (math.log2(3) - 1)))
            d = est
            while not (T3 * 3 ** d >= T2 * (1 << d)):
                d += 1
            while d > 1 and (T3 * 3 ** (d - 1) >= T2 * (1 << (d - 1))):
                d -= 1
            # exactness guard: d is least with the property
            if not (T3 * 3 ** d >= T2 * (1 << d)) or (
                d > 1 and T3 * 3 ** (d - 1) >= T2 * (1 << (d - 1))
            ):
                raise AssertionError("least-d search broken")
            ds.append(d)
            if d not in (D_j - 1, D_j):
                dval_ok = False
            # append 1^d, updating the float S/H shadow odd step by odd step
            for _ in range(d):
                S += (1.0 / 3.0) * (2.0 ** (-logP))
                word.append(1)
                logP += math.log2(3) - 1.0
                logH = logP + math.log2(1.0 + S)
                if logH > log_env_max:
                    log_env_max = logH
                env_records.append((len(word), log_env_max))
            T3 *= 3 ** d
            T2 <<= d
            # (B2): 1 <= P < 3/2 exactly
            if not (T3 >= T2 and 2 * T3 < 3 * T2):
                endpoint_ok = False
        stage_d[j] = ds
        stage_end[j] = len(word)
    return (
        bytes(word),
        stage_d,
        stage_D,
        stage_end,
        endpoint_ok,
        dval_ok,
        env_records,
        log_env_max,
    )


def distinct_windows(seq, w):
    return len({tuple(seq[i : i + w]) for i in range(len(seq) - w + 1)})


def main():
    out_path = sys.argv[1] if len(sys.argv) > 1 else None
    MAX_STAGE = 80
    (
        word,
        stage_d,
        stage_D,
        stage_end,
        endpoint_ok,
        dval_ok,
        env_records,
        log_env_max,
    ) = build_word(MAX_STAGE)
    N = len(word)
    results = {"N": N, "max_stage": MAX_STAGE}

    # 1. cross-validation against the two prior independent builds
    check(
        "build matches the two independent builds at stages 36 and 48",
        stage_end.get(36) == 43873 and stage_end.get(48) == 102989,
        {"end36": stage_end.get(36), "end48": stage_end.get(48), "N": N},
    )

    # 2. (B2) endpoints, exact
    check("every recovery endpoint has 1 <= P < 3/2 (exact integers)", endpoint_ok)

    # 3. (Q1a) two consecutive d-values per stage
    check(
        "every stage-j recovery length lies in {D_j - 1, D_j} (exact)",
        dval_ok,
        {j: (stage_D[j], sorted(set(stage_d[j]))) for j in (4, 20, 50, 80)},
    )

    # 4. (Q1b) rotation-coding window count vs iid control
    w = 8
    rot_counts = {}
    ok4 = True
    for j in range(2 * w + 4, MAX_STAGE + 1):
        seq = [d - (stage_D[j] - 1) for d in stage_d[j]]  # 0/1 letters
        c = distinct_windows(seq, w)
        rot_counts[j] = c
        if c > 2 * w + 2:
            ok4 = False
    rng = random.Random(3312)
    ctrl = [rng.randint(0, 1) for _ in range(MAX_STAGE)]
    ctrl_count = distinct_windows(ctrl, w)
    check(
        "per-stage d-choice window count is <= 2w+2 (rotation coding), iid control exceeds it",
        ok4 and ctrl_count > 2 * w + 2,
        {
            "w": w,
            "max_rotation_count": max(rot_counts.values()),
            "iid_control_count": ctrl_count,
        },
    )
    results["rotation_window_counts"] = {str(k): v for k, v in rot_counts.items()}

    # 5. (Q2) p(K) <= 20 K^2, trend printed
    Ks = [8, 12, 16, 24, 32, 48, 64]
    pK = {}
    ok5 = True
    for K in Ks:
        p = len({bytes(word[i : i + K]) for i in range(N - K + 1)})
        pK[K] = p
        if p > 20 * K * K:
            ok5 = False
    ratios = {K: round(pK[K] / (K * K), 4) for K in Ks}
    check("p(K) <= 20 K^2 at every swept K", ok5, {"p": pK, "p_over_K2": ratios})
    results["pK"] = pK

    # 6. deep-region shape count
    K = 64
    if MAX_STAGE >= K:
        start = stage_end[K - 1]  # start of stage K
        deep = {bytes(word[i : i + K]) for i in range(start, N - K + 1)}
        check(
            "deep-region factors (starts in stages >= K) number <= 2K + 2",
            len(deep) <= 2 * K + 2,
            {"K": K, "count": len(deep), "bound": 2 * K + 2},
        )
    else:
        check("deep-region check skipped (word too short)", False)

    # 7. (Q3) envelope shadow (float)
    worst = max(
        lh - ((9.0 / 8.0) * n) ** (1.0 / 3.0) - math.log2(n) / 3.0
        for n, lh in env_records
        if n >= 64
    )
    check(
        "envelope shadow: log2 H*(N) - ((9/8)N)^(1/3) - (1/3)log2 N bounded (float)",
        worst < 4.0,
        {"worst_excess_bits": round(worst, 3)},
    )
    results["envelope_worst_excess"] = worst

    # 8. (Q4) shadow: log2 F(K) falls using measured p(K) and measured envelope
    env_at = {}
    idx = 0
    env_sorted = env_records
    def env_of(n):
        # log2 H* at position n (env_records is nondecreasing in position)
        lo, hi = 0, len(env_sorted) - 1
        best = env_sorted[0][1]
        while lo <= hi:
            mid = (lo + hi) // 2
            if env_sorted[mid][0] <= n:
                best = env_sorted[mid][1]
                lo = mid + 1
            else:
                hi = mid - 1
        return best
    logF = {K: round(env_of(pK[K]) - K, 3) for K in Ks}
    falls = all(logF[Ks[i + 1]] < logF[Ks[i]] for i in range(2, len(Ks) - 1))
    check(
        "log2 F(K) = log2 H*(p(K)) - K falls from K = 16 on (float shadow)",
        falls and logF[64] < logF[16],
        {"log2_F": logF},
    )
    results["log2_F"] = logF

    if out_path:
        with open(out_path, "w") as f:
            json.dump(results, f, indent=1, default=str)
        print(f"WROTE {out_path}")
    print(f"CHECKS={CHECKS} FAILURES={FAILURES}")
    sys.exit(0 if FAILURES == 0 else 1)


if __name__ == "__main__":
    main()
