---
name: g2_divergence/L561_coset_segment_dichotomy/leads/coset_is_full_mod9_fibre/evidence
desc: |
  Machine evidence for the full-fibre lead: exact set equality
  C_n = S_n on a declared conductor grid, the conductor-free order
  statistics at every rank, the counting identity, the pinned
  positions of the value 5, and the exact best-window table B(n,L)
  recomputed by block decomposition.
tags: []
sources: []
created: 2026-07-27T00:00:00Z
updated: 2026-07-27T00:00:00Z
---

# g2_divergence/L561_coset_segment_dichotomy/leads/coset_is_full_mod9_fibre/evidence

[[g2_divergence/L561_coset_segment_dichotomy/leads/coset_is_full_mod9_fibre/_index|..]]

[[g2_divergence/L561_coset_segment_dichotomy/leads/coset_is_full_mod9_fibre/evidence/main.py|main.py]]: deterministic
exact-integer checks for the lead.

***

`main.py` is deliberately independent of the parent claim's evidence program:
representatives come from the closed forms \(2^{-1}=(3^n+1)/2\) and
\(8^{-1}=((3^n+1)/2)^3\), certified by direct multiplication with no
modular-inverse builtin; the period is certified by first return; and window
minima use block decomposition.  It uses exact Python integers and the shared
`tools.Checker` harness, with no random sampling and no Python `assert`
statements.

Quick mode checks conductors \(2\le n\le9\): the set equality \(C_n=S_n\)
with each value visited exactly once, every order statistic against the
closed form, the counting identity exhaustively in \(X\) for \(n\le8\) and at
61 deterministic points for \(n=9\), the pinned positions of the value 5, and
the exact best-window rows \(B(n,L)\) for \(4\le n\le9\).

Full mode widens the grid to \(2\le n\le13\) and the best-window table to all
fifty pinned rows: \(4\le n\le13\) and \(L=\max(1,\lfloor P_n/3^j\rfloor)\)
for \(0\le j\le4\).

Run from this lead directory:

```sh
python evidence/main.py --quick
python evidence/main.py
```

Exit 0 means every stated check on the selected finite grid passed.  The
bounded runs cannot prove the equality for all \(n\), any statement about
arbitrary proper segments, or the probe's suggested scaling law: the
universal counting argument rests on the lead's proof paragraph, and the
scaling reading remains computational evidence only.  The program proves
nothing about Collatz divergence.
