#!/usr/bin/env python3
"""Independent property checks for the 121.2 candidate proof.

This intentionally does not import main.py.  It checks the rotation carry
formula, the R/T crown parameterization, and the general endpoint telescope by
different enumerations.  Optional argv[1] is the output directory.
"""

from fractions import Fraction as F
import itertools
import json
import math
from pathlib import Path
import sys


checks = []
failures = 0


def check(name, value, detail=""):
    global failures
    ok = bool(value)
    failures += int(not ok)
    checks.append({"name": name, "ok": ok, "detail": detail})
    print(f"[{'PASS' if ok else 'FAIL'}] {name}" + (f" :: {detail}" if detail else ""))


def p2(x):
    return F(2**x) if x >= 0 else F(1, 2**(-x))


def sigma(m, alpha, k):
    return (m - alpha) % k


print("=== independent long-source carry audit ===")
# A medium exact model with the same three strict slope inequalities.
A0, K0 = 27, 17
al0, be0 = A0 - K0, 2 * K0 - A0
check("audit cell has the corner rotation regime",
      math.gcd(A0, K0) == 1 and 2 * al0 > K0
      and al0 < 2 * be0 and 2 * al0 < 3 * be0,
      f"alpha={al0} beta={be0}")

carry_bad = 0
prefix_bad = 0
for m0 in range(al0):
    m = m0
    shorts = 0
    for r in range(1, al0 + 1):
        # Directly move from this long source to the next long source.
        v = sigma(m, al0, K0)
        if v >= al0:
            shorts += 1
            v = sigma(v, al0, K0)
        m = v
        predicted = (m0 + r * be0) // al0
        carry_bad += int(shorts != predicted)
        if r == 2:
            prefix_bad += int(shorts < 1)
        if r == 3:
            prefix_bad += int(shorts < 2)
check("direct long-source walk equals telescoping floor carry count",
      carry_bad == 0, f"violations={carry_bad}")
check("every start forces one short by long 2 and two by long 3",
      prefix_bad == 0, f"violations={prefix_bad}")


print("\n=== independent exhaustive R/T crown audit ===")

def direct_extension(U, lab):
    """Construct by (C1,C2) recurrence only; None means the crown is impossible."""
    if be0 not in U:
        return None
    d = [None] * K0
    d[be0] = lab[be0]
    u = be0
    for _ in range(K0 - 1):
        v = sigma(u, al0, K0)
        lower = d[u] - int(u < al0)
        if v in U:
            if lab[v] < lower:
                return None
            d[v] = lab[v]
        else:
            if lower >= 0:
                return None
            d[v] = lower
        u = v
    if lab[be0] < d[u] - int(u < al0):
        return None
    if d[0] > 1:
        return None
    return tuple(d)


def rt_predicate(U, lab):
    delta = al0 - be0
    R = {m for m in U if m < al0}
    T = {m - al0 for m in U if m >= al0}
    if be0 not in R or not T <= R or not T <= set(range(be0)):
        return False
    if any(lab[t] < lab[al0 + t] for t in T):
        return False
    for r in R:
        if lab[r] == 0:
            continue
        target = r + be0
        if target < al0:
            if target not in R or lab[target] < lab[r] - 1:
                return False
        else:
            root = target - al0
            if root not in T or lab[target] < lab[r] - 1:
                return False
    return True


equiv_bad = ext_bad = 0
valid = 0
signature_counts = {}
sites = range(K0)
for size in range(1, 5):
    for others in itertools.combinations([m for m in sites if m != be0], size - 1):
        U = {be0, *others}
        for bits in itertools.product((0, 1), repeat=size):
            lab = dict(zip(sorted(U), bits))
            ext = direct_extension(U, lab)
            rt = rt_predicate(U, lab)
            equiv_bad += int((ext is not None) != rt)
            if ext is None:
                continue
            valid += 1
            ext_bad += int({m for m, x in enumerate(ext) if x >= 0} != U)
            E = sum(2 ** lab[m] for m in U)
            sig = (sum(v == 0 for v in lab.values()),
                   sum(v == 1 for v in lab.values()))
            signature_counts[str(sig)] = signature_counts.get(str(sig), 0) + 1
            # When the actual theorem's mass consequence E<=4 is imposed, no
            # signature outside the six-row list may remain.
            if E <= 4 and not (sig[0] >= 1 and sig[0] + 2 * sig[1] <= 4):
                ext_bad += 1

check("R/T bullets are equivalent to direct cyclic extension",
      equiv_bad == 0, f"binary crowns tested={sum(math.comb(16,n-1)*2**n for n in range(1,5))} bad={equiv_bad}")
check("every accepted extension has exactly its prescribed crown and six-row consequence",
      ext_bad == 0, f"valid={valid} bad={ext_bad}")


print("\n=== independent general telescope audit ===")

def telescope_check(a, k, word):
    terms = [3 ** (k - 1 - s) * 2 ** word[s] for s in range(k)]
    splits = [s for s in range(k - 1) if word[s + 1] - word[s] != 1]
    # General (not merely gap-two) collected boundary coefficient.
    candidate = 3 * terms[0] - 2 * terms[-1]
    candidate += sum((2 ** (word[s + 1] - word[s]) - 2) * terms[s]
                     for s in splits)
    return sum(terms), candidate, splits


tel_bad = 0
tel_rows = []
# Deterministic words with gap sizes 1,2,3 at two unrelated cells.
for a, k in ((46, 29), (65, 41)):
    for gaps in ((2,), (3,), (2, 1, 3), (3, 2, 2, 1)):
        word = [0]
        gi = iter(gaps)
        planted = {2 + 3 * j: g for j, g in enumerate(gaps)}
        for s in range(k - 1):
            word.append(word[-1] + planted.get(s, 1))
        if word[-1] >= a:
            continue
        direct, candidate, splits = telescope_check(a, k, tuple(word))
        tel_bad += int(direct != candidate)
        tel_rows.append({"cell": [a, k], "gaps": list(gaps),
                         "splits": splits, "equal": direct == candidate})
check("general endpoint formula survives size-two and size-three defects",
      tel_bad == 0 and len(tel_rows) >= 6,
      f"rows={len(tel_rows)} bad={tel_bad}")

# Mutation through the same formula path.
word = tuple(range(10))
direct, candidate, _ = telescope_check(16, 10, word)
mutated = candidate + 1
check("independent formula mutation flips the equality verdict",
      direct == candidate and direct != mutated)


report = {
    "stamp": "121.2",
    "seat": "ATTACK independent adversarial check",
    "checks": checks,
    "failures": failures,
    "status": "pass" if failures == 0 else "fail",
    "rotation_model": {"A": A0, "K": K0, "alpha": al0, "beta": be0},
    "valid_binary_crowns": valid,
    "signature_counts": signature_counts,
    "telescope_rows": tel_rows,
}
outdir = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("output")
outdir.mkdir(parents=True, exist_ok=True)
(outdir / "audit-report.json").write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
print(f"\nreport={outdir / 'audit-report.json'}")
print(f"failures={failures}")
print(f"status={'pass' if failures == 0 else 'fail'}")
raise SystemExit(0 if failures == 0 else 1)
