#!/usr/bin/env python3
"""Runnable check for the staged transport_window_induction blocks.

Self-contained, stdlib only, exact integer arithmetic.  Prints every claim it
checks and exits nonzero on any failure.  Covers: the loss-law reconciliation
at the rung-transfer dossier's witnesses (raw carry = r + lambda D_p at each);
the beta-general guarded census of the canonical-range and exact-drift clauses;
the fixed-window vacuity; the anti-telescope guard monotonicity; the redundancy
of gcd(e', D_p) = 1; the minimal-hypothesis floor for a general denominator;
denominator rigidity within the scanned multiplier box (the exhaustive
seven-pair census is evidence/denominator_census.py); and the
exponent census of the floor against the exact guarded minima.
"""

from __future__ import annotations

import sys
from math import gcd

SPINE = ((3, 2), (5, 3), (8, 5), (19, 12), (27, 17), (46, 29), (65, 41), (84, 53), (149, 94))
PINNED_WINDOW = 200_000
failures: list[str] = []


def check(label: str, ok: bool, detail: str = "") -> None:
    print(f"{'ok  ' if ok else 'FAIL'} {label}" + (f"   [{detail}]" if detail else ""))
    if not ok:
        failures.append(label)


def E(w):
    return 2 ** w[0] - 3 ** w[1]


def ceil_div(a, b):
    return -((-a) // b)


def carry(prev, cur, sigma, beta, t):
    """The raw carry s and its Euclidean decomposition r + lambda D_p."""
    ap, kp = prev
    a, k = cur
    ep, e = E(prev), E(cur)
    dp, d = abs(ep), abs(e)
    eps = 1 if e > 0 else -1
    eprime = 2 ** (a - ap) - 3 ** (k - kp)
    assert e == 2 ** (a - ap) * ep + 3 ** kp * eprime
    u = 3 ** beta * 2 ** t
    y = sigma * u * pow(dp, -1, d) % d
    num = y * dp - sigma * u
    assert num % d == 0
    s = num // d
    r = s % dp
    lam = (s - r) // dp
    res = (-sigma * eps * pow(3, beta - kp, dp) * pow(eprime, -1, dp)
           * pow(2, t, dp)) % dp
    assert r == res != 0
    return dict(dp=dp, d=d, u=u, y=y, s=s, r=r, lam=lam, guarded=u < d)


def is_head(y, m):
    return y % 2 == 1 and 2 * y < m


# -- the dossier's witnesses: the raw carry IS r + lambda D_p ----------------

WITNESSES = (
    ("LIFT   sigma=+1 t=9", (5, 3), (8, 5), +1, 9, (512, False, 1, -39, 1, -8)),
    ("COLL   sigma=+1 t=1", (5, 3), (8, 5), +1, 1, (2, True, 3, 1, 1, 0)),
    ("COLL   sigma=+1 t=9", (5, 3), (8, 5), +1, 9, (512, False, 1, -39, 1, -8)),
    ("CHAIN  sigma=-1 t=0", (5, 3), (8, 5), -1, 0, (1, True, 5, 2, 2, 0)),
)
for label, P, C, sg, t, want in WITNESSES:
    c = carry(P, C, sg, 0, t)
    got = (c["u"], c["guarded"], c["y"], c["s"], c["r"], c["lam"])
    check(f"reconciliation at {label}: s = r + lambda*D_p", got == want,
          f"s={c['s']} = {c['r']} + ({c['lam']})*{c['dp']}, guarded={c['guarded']}")

c = carry((5, 3), (8, 5), -1, 0, 0)
check("(CHAIN) is guarded, and its canonical carry is not a previous chain head",
      bool(c["guarded"]) and is_head(c["y"], c["d"]) and not is_head(c["s"], c["dp"]),
      f"y={c['y']} head, s={c['s']} even")
check("(LIFT) and the unguarded (COLL) cell lie outside the guard",
      not carry((5, 3), (8, 5), +1, 0, 9)["guarded"], "2^9 = 512 > 13")

# -- beta-general guarded census: canonical range, zero lift, exact drift ----

cells = param_cells = 0
for i in range(2, len(SPINE)):
    P, C = SPINE[i - 1], SPINE[i]
    d = abs(E(C))
    beta = 0
    while 3 ** beta < d:
        for sg in (+1, -1):
            param_cells += 1
            t = 0
            while 3 ** beta * 2 ** t < d:
                c = carry(P, C, sg, beta, t)
                assert 1 <= c["s"] <= c["dp"] - 1 and c["r"] == c["s"] and c["lam"] == 0
                assert c["y"] * c["dp"] == c["d"] * c["s"] + sg * c["u"]
                cells += 1
                t += 1
        beta += 1
check("guarded census: canonical range, zero lift and exact drift hold in every cell",
      (cells, param_cells) == (20544, 456), f"{cells} offset cells / {param_cells} parameter cells")

# -- the fixed pinned window is outside the guard at every non-seed pair -----

vac = 0
for i in range(2, len(SPINE)):
    P, C = SPINE[i - 1], SPINE[i]
    dp, d = abs(E(P)), abs(E(C))
    if 2 ** (PINNED_WINDOW - 1) >= d and ceil_div(d - 2 ** (PINNED_WINDOW - 1), dp) <= 0:
        vac += 1
check("the fixed 200000-offset window is unguarded at every non-seed pair",
      vac == 7, "direct floor nonpositive at 7/7")

# -- anti-telescope: guard monotonicity -------------------------------------

D = [abs(E(r)) for r in SPINE]
T = [d.bit_length() - 1 for d in D]
depths = []
for k in range(2, len(SPINE)):
    j, steps = 1, 0
    while k - j >= 0 and D[k - j] > 2 ** T[k]:
        steps += 1
        j += 1
    depths.append(steps)
check("anti-telescope: the guarded descent depth at the natural window is 0 at every pair",
      depths == [0] * 7, f"depths={depths}, windows={T[2:]}")
dmin = min(d for d in D if d > 1)
check("a window telescopes to the smallest non-unit spine conductor only for T <= 2",
      (dmin - 1).bit_length() - 1 == 2, f"smallest conductor {dmin}")

# -- gcd(e', D_p) = 1 is implied by gcd(D, D_p) = 1 -------------------------

coprime = witnesses_against = 0
for ap in range(1, 27):
    for kp in range(1, 27):
        dp = abs(E((ap, kp)))
        if dp <= 1 or gcd(dp, 6) != 1:
            continue
        for a in range(ap + 1, 31):
            for k in range(kp + 1, 31):
                d = abs(E((a, k)))
                if d <= 1 or gcd(d, 6) != 1 or gcd(d, dp) != 1:
                    continue
                coprime += 1
                if gcd(abs(2 ** (a - ap) - 3 ** (k - kp)), dp) != 1:
                    witnesses_against += 1
check("gcd(e', D_p) = 1 is implied by gcd(D, D_p) = 1: no counterexample",
      witnesses_against == 0, f"{coprime} coprime exponent pairs scanned")

# -- the general-denominator floor, and denominator rigidity ----------------

improved = 0
exponents = []
for idx in range(2, len(SPINE)):
    P, C = SPINE[idx - 1], SPINE[idx]
    dp, d = abs(E(P)), abs(E(C))
    Tk = d.bit_length() - 1
    inv = pow(dp, -1, d)
    zs = {}
    for i in range(0, 31):
        if 3 ** i >= d:
            break
        for j in range(0, Tk + 1):
            z = 3 ** i * 2 ** j * dp % d
            if z > 1 and gcd(z, d) == 1:
                zs.setdefault((i, j), z)
    for sg in (+1, -1):
        true_min, old, new = d, d, d
        for t in range(Tk + 1):
            u = 2 ** t
            y = sg * u * inv % d
            true_min = min(true_min, y)
            f0 = ceil_div(d + u, dp) if sg == +1 else max(1, ceil_div(d - u, dp))
            old = min(old, f0)
            best = f0
            for (i, j), z in zs.items():
                uu = 3 ** i * 2 ** (t + j)
                if uu >= d or uu % z == 0:
                    continue
                f = ceil_div(d + uu, z) if sg == +1 else max(1, ceil_div(d - uu, z))
                best = max(best, f)
            new = min(new, best)
        assert old <= true_min and new <= true_min
        if new > old:
            improved += 1
        exponents.append((P, C, sg, old.bit_length() / d.bit_length(),
                          true_min.bit_length() / d.bit_length()))
check("denominator rigidity (scanned box i <= 30): no scanned z beats z = D_p on any cell",
      improved == 0, "0 of 14 (pair,sign) cells improve")
check("the floor's bit-length ratio stays below the true minimum's on every cell",
      all(fl <= tr for _, _, _, fl, tr in exponents),
      "; ".join(f"{P}->{C} s={sg:+d}: {fl:.3f} vs {tr:.3f}" for P, C, sg, fl, tr in exponents[:4])
      + " ...")
worst = max(tr - fl for _, _, _, fl, tr in exponents)
check("the exponent deficit reaches 0.7 or more on the recorded spine",
      worst >= 0.7, f"max deficit {worst:.3f}")

print()
if failures:
    print(f"FAILED: {len(failures)} check(s): {failures}")
    sys.exit(1)
print("ROUTE_EVIDENCE_ALL_CHECKS_PASS")
