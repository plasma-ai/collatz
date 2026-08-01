#!/usr/bin/env python3
"""Independent audit path for the rung-12 four-crown census.

Second code path (written blind to weighted_census.py's internals during the
adversarial audit that refuted the earlier three-crown census): re-derives the
crown legality rules from (C1)/(C2)/(C3) directly, validates them against a
brute-force enumeration of EVERY word at two analogue cells (zero tolerance),
exhibits the fourth crown's shape among real analogue words, and re-computes
the corner floors for the four survivors and the nearest excluded rows.
"""
from decimal import Decimal, getcontext
from itertools import combinations
import json, sys
from pathlib import Path
getcontext().prec = 60

A = 325919355854421968365
K = 205632218873398596256
AL, BE = A - K, 2 * K - A
T0 = 11235001691093021257301
XSTAR = 17233559145553948757361
LN2 = Decimal(2).ln()
CEIL = Decimal(3) * Decimal(XSTAR) / Decimal(T0)
NS = 400
checks, failures = [], 0
def check(name, cond, detail=""):
    global failures
    ok = bool(cond); failures += int(not ok)
    checks.append({"name": name, "ok": ok, "detail": detail})
    print(f"[{'PASS' if ok else 'FAIL'}] {name}" + (f" :: {detail}" if detail else ""))

def w(m): return (Decimal(m - BE) / Decimal(K) * LN2).exp()
def sigma(m): return (m - AL) % K
def min_arc(start, nsites):
    tot, site, drops = Decimal(0), start, 0
    for _ in range(nsites):
        tot += w(site) / Decimal(2) ** (1 + drops)
        if site < AL: drops += 1
        site = sigma(site)
    return tot

# --- corner geometry facts consumed by the census ------------------------
M4 = (2 * BE - AL) % K
check("corner geometry: beta < alpha, 2beta >= alpha, 2beta-alpha in (0, beta)",
      BE < AL and 2 * BE >= AL and 0 < 2 * BE - AL < BE,
      f"2b-a = {2*BE-AL}")

# --- the fourth crown, exactly -------------------------------------------
c4 = w(BE) + w(M4)
a_gap = min_arc(sigma(BE), 1)          # the single valley site 2beta
a_long = min_arc(sigma(M4), NS)        # the long arc from 3beta-alpha
tot4 = c4 + a_gap + a_long
check("the two-run gap-one crown {beta, 2beta-alpha}(0,0) has floor 13/3 < ceiling",
      abs(tot4 - Decimal(13) / 3) < Decimal("1e-9") and tot4 < CEIL,
      f"crown={c4:.9f} gap-arc={a_gap:.9f} long-arc={a_long:.9f} "
      f"total={tot4:.9f} < {CEIL:.9f}")

# --- nearest excluded configurations (margins printed) --------------------
three_run_floor = Decimal(1) + 2 * w(0) + Decimal("1.4") + 1  # placeholder replaced below
# recompute WAF independently (min over break classes of starts >= beta)
breaks = sorted({(j * AL) % K for j in range(NS + 2)})
starts = sorted({p for p in breaks if p >= BE} | {BE})
WAF = None
for i, p in enumerate(starts):
    nxt = starts[i + 1] if i + 1 < len(starts) else K
    lo = min_arc(p, NS) * (Decimal(-(nxt - p)) / Decimal(K) * LN2).exp()
    WAF = lo if WAF is None or lo < WAF else WAF
gap3 = w(BE) + w((BE - 3 * AL) % K) + min_arc(sigma(BE), 3) + min_arc(sigma((BE - 3 * AL) % K), NS)
run3 = w((BE + 2 * AL) % K) + w((BE + AL) % K) + w(BE) + min_arc(sigma(BE), NS)
check("nearest excluded rows stay excluded: gap-3 two-run and 3-site run {a,0,b}",
      gap3 > CEIL and run3 > CEIL,
      f"gap-3 floor {gap3:.9f}, {{alpha,0,beta}} floor {run3:.9f} > {CEIL:.9f}")
check("three-run hand bound 1 + 2*(3/4) + WAF + 2*(1/2) exceeds the ceiling",
      Decimal(1) + 2 * w(0) + WAF + 1 > CEIL,
      f"{Decimal(1) + 2*w(0) + WAF + 1:.9f} > {CEIL:.9f}")

# --- ground truth: the legality rules against brute force -----------------
def cell_check(Acell, Kcell):
    ALc, BEc = Acell - Kcell, 2 * Kcell - Acell
    tpar = ALc - 1
    E_std = [(s * Acell + tpar) // Kcell for s in range(Kcell)]
    m_of = [Kcell - 1 - ((s * Acell + tpar) % Kcell) for s in range(Kcell)]
    gap1 = shape4 = viol = total = 0
    for q in combinations(range(Acell), Kcell):
        total += 1
        d = [0] * Kcell
        for s in range(Kcell):
            d[m_of[s]] = q[s] - E_std[s]
        if d[BEc] < 0: viol += 1; continue      # C3 puts beta in U, always
        U = {m for m in range(Kcell) if d[m] >= 0}
        runs = []
        for m in U:
            if (m + ALc) % Kcell not in U:
                run, cur = [m], m
                while (cur - ALc) % Kcell in U:
                    cur = (cur - ALc) % Kcell; run.append(cur)
                runs.append(run)
        if not runs: continue                    # the all-elevated words
        for run in runs:
            ex = run[-1]
            if ex >= ALc or d[ex] != 0: viol += 1
            st = (ex - ALc) % Kcell
            if st not in U and d[st] != -1: viol += 1
            for i, m in enumerate(run[:-1]):
                nx = run[i + 1]
                if m >= ALc and d[nx] < d[m]: viol += 1
                if m < ALc and d[nx] < d[m] - 1: viol += 1
        if len(runs) == 2:
            for run in runs:
                nxt = (run[-1] - ALc) % Kcell
                if nxt not in U and (nxt - ALc) % Kcell in U:
                    gap1 += 1
                    if set(run) == {BEc} and (nxt - ALc) % Kcell == (2 * BEc - ALc) % Kcell:
                        shape4 += 1
                    break
    return total, viol, gap1, shape4

t1, v1, g1, s1 = cell_check(12, 7)
t2, v2, g2, s2 = cell_check(16, 9)
check("crown legality rules match brute force at (12,7) and (16,9): zero violations",
      v1 == 0 and v2 == 0, f"words checked {t1}+{t2}, violations {v1}+{v2}")
check("two-run gap-one crowns OCCUR among admissible words (the class is real)",
      g1 > 0 and g2 > 0, f"(12,7): {g1} words, (16,9): {g2} words")
check("the exact {beta,2beta-alpha} shape occurs among admissible words",
      s1 > 0 and s2 > 0, f"(12,7): {s1} words, (16,9): {s2} words")

# --- the fourth congruence constant ---------------------------------------
def crown_sum_mod(N, g, sites_offsets):
    """sum G^m over crown sites given as (j, tw): m = beta + j*alpha - tw*K."""
    tot = 0
    for m in sites_offsets:
        tot = (tot + pow(g, m, N)) % N
    return tot
# verify G^(2beta-alpha) = 32/27 and the crown sum 68/27 in a literal (Z/N)^*
Acell, Kcell = 27, 17
N = 2 ** Acell - 3 ** Kcell
ALc, BEc = Acell - Kcell, 2 * Kcell - Acell
# generator: g^K = 2, g^A = 3
def find_gen(N, Acell, Kcell):
    # g = 2^u 3^(-v) with K u - A v = 1
    for u in range(1, 10 * Acell):
        if (Kcell * u - 1) % Acell == 0:
            v = (Kcell * u - 1) // Acell
            return (pow(2, u, N) * pow(pow(3, v, N), -1, N)) % N
    raise RuntimeError
g = find_gen(N, Acell, Kcell)
assert pow(g, Kcell, N) == 2 % N and pow(g, Acell, N) == 3 % N
m4c = (2 * BEc - ALc) % Kcell
inv27 = pow(27, -1, N)
check("G^(2beta-alpha) = 32/27 and crown sum G^beta + G^(2b-a) = 68/27 in (Z/N)^* at (27,17)",
      pow(g, m4c, N) == (32 * inv27) % N
      and (pow(g, BEc, N) + pow(g, m4c, N)) % N == (68 * inv27) % N,
      f"N={N}")
check("CONTROL fires: the wrong constant 67/27 does NOT match the crown sum",
      (pow(g, BEc, N) + pow(g, m4c, N)) % N != (67 * inv27) % N, "")

report = {"stamp": "121.2", "seat": "REVIEW independent census audit",
          "ceiling": str(CEIL), "fourth_crown_floor": str(tot4),
          "checks": checks, "failures": failures,
          "status": "pass" if failures == 0 else "fail"}
outdir = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("output")
outdir.mkdir(parents=True, exist_ok=True)
(outdir / "census-audit-report.json").write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
print(f"\nreport={outdir/'census-audit-report.json'}\nfailures={failures}")
print(f"status={'pass' if failures == 0 else 'fail'}")
raise SystemExit(0 if failures == 0 else 1)
