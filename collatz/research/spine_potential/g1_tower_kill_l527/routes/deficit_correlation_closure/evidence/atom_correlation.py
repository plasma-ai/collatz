#!/usr/bin/env python3
"""THE ATOM CORRELATION, measured directly.

By THEOREM C's collapse, the only part of the Delta-vs-grammar conditional
law not settled exactly by THEOREM A is the ATOM: which cylinders' own
minimal lifts satisfy the (future-reading) grammar.  Concretely, over all
odd R < 2^M -- each R IS the atom of its length-M cylinder, with
Delta_M(cyl) = M - bitlength(R) -- measure

    P( grammar of R's true orbit | bitlength(R) = beta ),  beta = 1..M,

for three grammar events at threshold V:
  G1: the first pd anchor has Q > V            (one-link compliance)
  G2: the first TWO pd anchors have Q > V      (two-link compliance)
  GW: >= 2 POST-TAPE compliant pd anchors      (the witness event itself).

Exact zero correlation would make each row constant in beta; the deviation
profile is the honest measured size of the missing equidistribution input
for the counting route to the repair claim."""

from orbitlib import analyze
from collections import defaultdict

M = 21
Vs = (1, 3, 5, 10)

cnt = defaultdict(int)          # beta -> count
g1 = {V: defaultdict(int) for V in Vs}
g2 = {V: defaultdict(int) for V in Vs}
gw = {V: defaultdict(int) for V in Vs}

for R in range(3, 1 << M, 2):
    st = analyze(R)
    beta = R.bit_length()
    cnt[beta] += 1
    pdl = st["pd_list"]
    for V in Vs:
        c1 = len(pdl) >= 1 and pdl[0]["Q"] > V
        c2 = c1 and len(pdl) >= 2 and pdl[1]["Q"] > V
        if c1: g1[V][beta] += 1
        if c2: g2[V][beta] += 1
        # witness event
        cp = 0
        for A in pdl:
            if A["Q"] > V: cp += 1
            else: break
        post = sum(1 for A in pdl[:cp] if A["r"] >= beta)
        if post >= 2: gw[V][beta] += 1

print(f"per-beta conditional rates, odd R < 2^{M} (row = event@V; col = beta)")
betas = list(range(8, M + 1))
hdr = "beta:      " + " ".join(f"{b:>7}" for b in betas)
print(hdr)
print("counts:    " + " ".join(f"{cnt[b]:>7}" for b in betas))
for V in Vs:
    for name, tab in (("G1", g1[V]), ("G2", g2[V]), ("GW", gw[V])):
        row = " ".join(f"{tab[b]/cnt[b]:>7.4f}" for b in betas)
        print(f"{name}@V={V:<3}   {row}")

# flatness summary: max relative deviation of G1/G2 across beta >= 12
print("\nflatness (beta >= 12): event  mean_rate  max_rel_dev")
for V in Vs:
    for name, tab in (("G1", g1[V]), ("G2", g2[V]), ("GW", gw[V])):
        rates = [tab[b] / cnt[b] for b in betas if b >= 12 and cnt[b]]
        mu = sum(rates) / len(rates)
        dev = max(abs(r - mu) / mu for r in rates) if mu > 0 else float("nan")
        print(f"  {name}@V={V:<3} {mu:>9.5f} {dev:>12.4f}")
