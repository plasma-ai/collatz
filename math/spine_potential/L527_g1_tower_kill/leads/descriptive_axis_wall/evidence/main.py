#!/usr/bin/env python3
"""CONVERGE 3.12 independent checks (this seat's own implementation).

Nothing here imports or reuses the attack's code.  Four blocks:

  A. Independent validation of the plus-lane cylinder residue R_N.  R_N is
     recomputed by BRUTE FORCE (search every residue in [0,2^N) and read its
     parity word off the shortcut-T orbit) and compared against the closed
     formula R_N = -C_N 3^{-O_N} mod 2^N used by the attack's THEOREM C0/C.

  B. Vacuity of C0's hypothesis on the target class: for integer seeds M the
     residue sequence R_N stabilises at M, so the exponential supply demand
     SD_c fails at every c>0 for every integer-realised word.  (The
     complexity half -- realisable => computable => zero lower constructive
     dimension -- is an argument, recorded in CONVERGENCE.md, not a check.)

  C. L614's saturation word 1^{d_0} 0 1^{d_0+1} 0 1^{d_0+2} 0 ... : anchor
     scores strictly decrease (every anchor pd), clearance Q_i = 3 d_{i+1} - 2
     grows, endpoint P -> infinity (DIV*), factor complexity is quadratic and
     log2(H*(p(K))/2^K) rises without bound -- i.e. the word is a COMPUTABLE
     member of the fence's residual cell C_res.

  D. The STRATA-section-2 greedy strip witness: same measurements, opposite
     verdict -- log2(H*(p(K))/2^K) falls, so that word is in the FIRING class.

Exact integer arithmetic everywhere except the positional height exponents,
which are computed in log2 space with log-sum-exp (labelled FP below).
"""

from __future__ import annotations

import json
import math
import sys
from pathlib import Path

CHECKS: list[dict[str, object]] = []


def check(name: str, ok: bool, detail: object = "") -> None:
    CHECKS.append({"name": name, "ok": bool(ok), "detail": detail})
    print(("PASS " if ok else "FAIL ") + name + (f" -- {detail}" if detail else ""))


L3 = math.log2(3.0)


def parity_word(seed: int, n: int) -> list[int]:
    """Shortcut-T parity word: 1 at odd x (x -> (3x+1)/2), 0 at even (x -> x/2)."""
    w, x = [], seed
    for _ in range(n):
        if x % 2:
            w.append(1)
            x = (3 * x + 1) // 2
        else:
            w.append(0)
            x //= 2
    return w


def closed_residue(word: list[int]) -> int:
    """R_N = -C_N 3^{-O_N} mod 2^N with C_0=0, C_{k+1} = 3^{w_k} C_k + w_k 2^k."""
    n = len(word)
    mod = 1 << n
    c, o = 0, 0
    for k, bit in enumerate(word):
        if bit:
            c = 3 * c + (1 << k)
            o += 1
        # even step leaves C and O alone
    inv3 = pow(pow(3, o, mod), -1, mod) if mod > 1 else 0
    return (-c * inv3) % mod


# ---------------------------------------------------------------- block A
for n in range(1, 13):
    brute: dict[tuple[int, ...], int] = {}
    for r in range(1 << n):
        brute.setdefault(tuple(parity_word(r, n)), r)
    ok_bij = len(brute) == (1 << n)
    ok_formula = all(closed_residue(list(w)) == r for w, r in brute.items())
    check(f"A: brute-force residue map is a bijection at N={n}", ok_bij,
          {"distinct_words": len(brute)})
    check(f"A: closed formula matches brute force at N={n}", ok_formula)

# ---------------------------------------------------------------- block B
stab_rows = []
worst = 0
for m in range(1, 257):
    n = m.bit_length() + 4
    r = closed_residue(parity_word(m, n))
    if r != m:
        worst += 1
    stab_rows.append({"M": m, "N": n, "R_N": r})
check("B: R_N = M for every integer seed 1..256 once 2^N > M", worst == 0,
      {"seeds": 256, "mismatches": worst})
# The demand SD_c(w) asks R_N >= 2^{floor(cN)} eventually; at a stabilised
# R_N = M this fails for every c > 0.  Exhibit the failure explicitly.
fail_rows = []
for m in (1, 7, 27, 55, 175, 27 * 2 ** 10 + 1):
    # SD_c at c = 1/100 asks R_N >= 2^{floor(N/100)} for all large N; take N past
    # the crossover 100*(log2 M + 1) so the demand is non-trivial.
    n = 100 * (m.bit_length() + 1)
    r = closed_residue(parity_word(m, n))
    fail_rows.append({"M": m, "N": n, "R_N": r, "demand_2^(N/100)": 1 << (n // 100),
                      "demand_met": r >= 1 << (n // 100)})
check("B: SD_c fails at c=1/100 for every integer-realised word tested",
      all(not row["demand_met"] for row in fail_rows), fail_rows)


# ------------------------------------------------- positional measurements
def positional_profile(word: bytes) -> tuple[list[float], float]:
    """(log2 H_n for n=0..len, max log2 H) in log space.  H_n = P_n(1+S_n)."""
    log_p = 0.0          # log2 P_n
    log_s = -math.inf    # log2 S_n
    out = []
    for n, bit in enumerate(word):
        # H_n before consuming bit n
        log_h = log_p + (0.0 if log_s == -math.inf else
                         (log_s + math.log2(1.0 + 2.0 ** min(0.0, -log_s))
                          if log_s > 0 else math.log2(1.0 + 2.0 ** log_s)))
        out.append(log_h)
        if bit:
            term = -L3 - log_p            # log2( 1/(3 P_n) )
            if log_s == -math.inf:
                log_s = term
            else:
                hi, lo = max(log_s, term), min(log_s, term)
                log_s = hi + math.log2(1.0 + 2.0 ** (lo - hi))
            log_p += L3 - 1.0
        else:
            log_p -= 1.0
    return out, max(out)


def factor_counts(word: bytes, ks: list[int]) -> dict[int, int]:
    return {k: len({word[i:i + k] for i in range(len(word) - k + 1)}) for k in ks}


def fence_functional(word: bytes, ks: list[int], label: str) -> list[dict[str, object]]:
    """log2( H*(p(K)) / 2^K ) with H* the running max of the positional height."""
    profile, _ = positional_profile(word)
    running = []
    best = -math.inf
    for v in profile:
        best = max(best, v)
        running.append(best)
    counts = factor_counts(word, ks)
    rows = []
    for k in ks:
        p = counts[k]
        idx = min(p, len(running) - 1)
        rows.append({"K": k, "p(K)": p, "log2_H*(p(K))": round(running[idx], 3),
                     "log2_F(K)": round(running[idx] - k, 3),
                     "p(K)/K^2": round(p / k ** 2, 4)})
    print(f"  [{label}] " + json.dumps(rows[-6:]))
    return rows


# ---------------------------------------------------------------- block C
D0 = 4
l614 = bytearray()
depths, starts = [], []
d = D0
while len(l614) < 60000:
    starts.append(len(l614))
    depths.append(d)
    l614 += b"\x01" * d + b"\x00"
    d += 1
l614 = bytes(l614)
scores = [3 * depths[i] - 2 * starts[i] for i in range(len(depths))]
check("C: L614 anchor scores strictly decrease (every anchor is pd)",
      all(scores[i + 1] < scores[i] for i in range(len(scores) - 1)),
      {"anchors": len(scores), "first": scores[0], "last": scores[-1]})
clearances = [3 * depths[i + 1] - 2 for i in range(len(depths) - 1)]
check("C: L614 clearances Q_i = 3 d_{i+1} - 2 grow without bound",
      all(clearances[i + 1] > clearances[i] for i in range(len(clearances) - 1)),
      {"first": clearances[0], "last": clearances[-1]})
# DIV*: endpoint P_{N_i} = prod_{j<i} 3^{d_j} / 2^{d_j+1}, every factor > 1.
endpoint_ok, endpoint_vals = True, []
num, den = 1, 1
for i, dd in enumerate(depths[:40]):
    num *= 3 ** dd
    den *= 2 ** (dd + 1)
    if num <= den:
        endpoint_ok = False
    if i in (0, 9, 19, 39):
        endpoint_vals.append({"block": i, "log2_P_endpoint":
                              round(math.log2(num) - math.log2(den), 3)})
check("C: L614 endpoint P exceeds 1 and grows (exact integer certificates)",
      endpoint_ok, endpoint_vals)
ks = [8, 12, 16, 20, 24, 28, 32, 40, 48]
l614_rows = fence_functional(l614, ks, "L614 saturation word")
check("C: L614 log2 F(K) rises without bound (word lies in the residual C_res)",
      all(l614_rows[i + 1]["log2_F(K)"] > l614_rows[i]["log2_F(K)"]
          for i in range(len(l614_rows) - 1)) and l614_rows[-1]["log2_F(K)"] > 0,
      {"log2_F": [r["log2_F(K)"] for r in l614_rows]})
check("C: L614 factor complexity is quadratic in K (p(K)/K^2 bounded)",
      all(0.05 < r["p(K)/K^2"] < 5.0 for r in l614_rows),
      {"p_over_K2": [r["p(K)/K^2"] for r in l614_rows]})

# ---------------------------------------------------------------- block D
greedy = bytearray([1])
o, n = 1, 1
for j in range(4, 49):
    for _ in range(j):
        greedy += b"\x00" * j
        n += j
        dd = 0
        while 3 ** (o + dd) < 2 ** (n + dd):
            dd += 1
        greedy += b"\x01" * dd
        n += dd
        o += dd
greedy = bytes(greedy)
greedy_rows = fence_functional(greedy, ks, "STRATA-2 greedy strip witness")
check("D: greedy strip witness has log2 F(K) falling (word lies in C_fire)",
      all(greedy_rows[i + 1]["log2_F(K)"] < greedy_rows[i]["log2_F(K)"]
          for i in range(len(greedy_rows) - 1)) and greedy_rows[-1]["log2_F(K)"] < 0,
      {"log2_F": [r["log2_F(K)"] for r in greedy_rows], "N": len(greedy)})
exps = []
for a, b in zip(greedy_rows, greedy_rows[1:]):
    exps.append(round(math.log(b["p(K)"] / a["p(K)"]) / math.log(b["K"] / a["K"]), 3))
check("D: greedy witness complexity exponent is strictly below 3",
      all(e < 3.0 for e in exps), {"local_exponents": exps})

out = (Path(sys.argv[1]) if len(sys.argv) > 1
       else Path(__file__).resolve().parent / "output" / "results.json")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(json.dumps({"checks": CHECKS, "l614": l614_rows,
                           "greedy": greedy_rows, "stabilisation": stab_rows[:8]},
                          indent=1) + "\n")
fails = sum(1 for c in CHECKS if not c["ok"])
print(f"WROTE {out}")
print(f"CHECKS={len(CHECKS)} FAILURES={fails}")
sys.exit(1 if fails else 0)
