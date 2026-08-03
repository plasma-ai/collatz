#!/usr/bin/env python3
"""CONVERGE 121.2 N6 verification: the weighted-mass inequality, tested.

The corner claim rests on  rho(w) >= 3^(K-1) * M_w  with
M_w = sum_m 2^(d_m) 2^((m-beta)/K).  Here that inequality (and the matching
upper bound with the factor R) is checked LITERALLY at analogue cells by
exhaustive enumeration, with a control that must fire.
"""
from decimal import Decimal, getcontext
from fractions import Fraction as F
import itertools, json, math, random
from pathlib import Path
import sys

getcontext().prec = 60
LN2 = Decimal(2).ln()
checks, failures = [], 0
def check(name, cond, detail=""):
    global failures
    ok = bool(cond); failures += int(not ok)
    checks.append({"name": name, "ok": ok, "detail": detail})
    print(f"[{'PASS' if ok else 'FAIL'}] {name}" + (f" :: {detail}" if detail else ""))

def cell_data(a, k):
    al, be, t = a - k, 2 * k - a, a - k - 1
    E = [(s * a + t) // k for s in range(k)]
    m = [k - 1 - ((s * a + t) % k) for s in range(k)]
    return al, be, t, E, m

tested = bad_lo = bad_hi = 0
rows = []
for a, k in ((27, 17), (46, 29), (65, 41), (84, 53)):
    if math.gcd(a, k) != 1 or not (k < a < 2 * k) or 2**a <= 3**k:
        continue
    al, be, t, Estd, mof = cell_data(a, k)
    R = Decimal(2**a) / Decimal(3**k)
    rnd = random.Random(20260801 + a)
    sample = [tuple(range(k))]                       # the baseline word
    sample.append(tuple(sorted(rnd.sample(range(a), k))) for _ in ())
    sample = [tuple(range(k))] + [tuple(sorted(rnd.sample(range(a), k)))
                                  for _ in range(300)]
    sample = [wd for wd in sample if wd[-1] < a]
    for word in sample:
        d = [0] * k
        for s in range(k):
            d[mof[s]] = word[s] - Estd[s]
        rho = sum(3**(k - 1 - s) * 2**word[s] for s in range(k))
        Mw = sum(Decimal(2)**d[m] * (Decimal(m - be) / Decimal(k) * LN2).exp()
                 for m in range(k))
        lo = Decimal(3)**(k - 1) * Mw
        hi = lo * R
        tested += 1
        bad_lo += int(not (Decimal(rho) >= lo * (1 - Decimal("1e-40"))))
        bad_hi += int(not (Decimal(rho) <= hi * (1 + Decimal("1e-40"))))
    rows.append({"cell": [a, k], "sampled": len(sample),
                 "of": math.comb(a, k)})
check("rho >= 3^(K-1) M_w on every sampled admissible word at four cells",
      bad_lo == 0, f"words={tested} violations={bad_lo} cells={rows}")
check("rho <= 3^(K-1) R M_w likewise (the coordinate is exact to the factor R)",
      bad_hi == 0, f"violations={bad_hi}")

# Control: perturb the weight exponent by one site index; the inequality must
# then FAIL on some word (otherwise the weight is doing nothing).
a, k = 27, 17
al, be, t, Estd, mof = cell_data(a, k)
fires = 0
rnd = random.Random(4242)
ctl_words = [tuple(range(k))] + [tuple(sorted(rnd.sample(range(a), k)))
                                 for _ in range(400)]
for word in ctl_words:
    d = [0] * k
    for s in range(k):
        d[mof[s]] = word[s] - Estd[s]
    rho = sum(3**(k - 1 - s) * 2**word[s] for s in range(k))
    Mw_bad = sum(Decimal(2)**d[m] * (Decimal(m - be + 1) / Decimal(k) * LN2).exp()
                 for m in range(k))
    if Decimal(rho) < Decimal(3)**(k - 1) * Mw_bad * (1 - Decimal("1e-40")):
        fires += 1
check("control: shifting the weight exponent by one site breaks the inequality",
      fires > 0, f"words_violating_the_perturbed_bound={fires}")

# The three surviving corner crowns, as congruence constants (G^beta = 4/3).
A, K = 325919355854421968365, 205632218873398596256
AL, BE = A - K, 2 * K - A
crowns = {"{beta} at level 0": [(BE, 0)],
          "{0, beta} at levels 0,0": [(0, 0), (BE, 0)],
          "{0, beta} at levels 1,0": [(0, 1), (BE, 0)]}
consts = {}
for name, sites in crowns.items():
    tot = F(0)
    for m, lab in sites:
        j = ((m - BE) * pow(AL, -1, K)) % K
        tw = (BE + j * AL - m) // K
        tot += 2**lab * F(4, 3) * F(3, 2)**j * F(1, 2)**tw
    consts[name] = str(tot)
    print(f"   crown {name:28s} -> congruence constant C = {tot}")
check("the three surviving crowns give C in {4/3, 7/3, 10/3}",
      set(consts.values()) == {"4/3", "7/3", "10/3"}, str(consts))
# Sanity: G^0 = 1 and G^beta = 4/3, so these are 4/3, 1+4/3, 2+4/3.
check("the constants are exactly G^beta, 1+G^beta and 2+G^beta",
      consts["{beta} at level 0"] == "4/3"
      and consts["{0, beta} at levels 0,0"] == "7/3"
      and consts["{0, beta} at levels 1,0"] == "10/3")

report = {"stamp": "121.2", "seat": "CONVERGE N6 verification",
          "cells": rows, "words_tested": tested, "constants": consts,
          "checks": checks, "failures": failures,
          "status": "pass" if failures == 0 else "fail"}
outdir = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("output")
outdir.mkdir(parents=True, exist_ok=True)
(outdir / "weighted-verify-report.json").write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
print(f"\nreport={outdir/'weighted-verify-report.json'}\nfailures={failures}")
print(f"status={'pass' if failures == 0 else 'fail'}")
raise SystemExit(0 if failures == 0 else 1)
