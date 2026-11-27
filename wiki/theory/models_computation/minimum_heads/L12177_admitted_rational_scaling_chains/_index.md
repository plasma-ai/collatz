---
name: theory/models_computation/minimum_heads/L12177_admitted_rational_scaling_chains
desc: "Exact admission and complete prices for rational scaling chains, with fixed-parse restrictions and grouped classes."
tags: []
sources: []
id: L12177
statement: |
  Let one positive divergent shortcut-Collatz source n have finite L(n)
  and actual word product_i 1^d_i R_i, where d_i are nonnegative
  integers, R_i starts0 and 1<=|R_i|<=B for a fixed integer B>=1.
  Write D(W)=C(W)-3^O(W)+2^|W|. Fix an integer A, positive coprime
  integers p,q prime to6, and integer states a_i,e_i with a_i<=A.
  Suppose u_i=(p/q)3^e_i, d_i>=a_i, and 0-starting words R'_i satisfy
  a_(i+1)=|R'_i|-|R_i|, u_(i+1)=u_i3^(O(R'_i)-O(R_i)-a_i),
  and D(R'_i)=u_(i+1)D(R_i). If alpha_0=u_0/2^a_0 is below1
  and b=alpha_0(n+1)-1 is a positive integer, then its literal word
  is product_i 1^(d_i-a_i)R'_i, it diverges, and L(b)=alpha_0 L(n).
  The fixed prime-to6 denominator q divides n+1 and every D(R_i).
  These conclusions allow later ternary fractions and temporary
  expansion. In particular the repeated stretch pairs
  (0001,01100), (0010,01100), (001110,011100) give prices
  11/14,33/34,75/113 with respective guards7,17,113 dividing n+1;
  the first two require d_i>=1, the third d_i>=0. Grouping is part
  of the last class and is not constrained by the ungrouped deposit gcd.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T17:07:35Z
updated: 2026-10-29T17:07:35Z
---

# theory/models_computation/minimum_heads/L12177_admitted_rational_scaling_chains

[[theory/models_computation/minimum_heads/_index|..]]

[[theory/models_computation/minimum_heads/L12177_admitted_rational_scaling_chains/_proof|_proof]]: Complete argument for L12177, including admission, original prices and precise limitations.

***

The statement concerns one ordinary positive source and its complete history.
It supplies conditional descents in the minimum-source sketch; it does not
assert the missing source incidence, E_min9, or H1 DOMAIN.

[[theory/models_computation/minimum_heads/L12177_admitted_rational_scaling_chains/_proof|The proof]] gives the full words, admission conditions,
clock comparison and native controls.

## Standing and verification

Author-recorded, tier 0. No independent review or formal verification is
claimed. [[research/minimum_source_descent/paid_families/evidence/_index|The exact evidence]] checks the
coefficient identities, complete ordinary histories and stated finite
compiler tests. The all-parameter reduction remains part of the proof.
From the repository root:

```sh
uv run --no-sync python -O wiki/research/minimum_source_descent/paid_families/evidence/main.py
```

## Roadmap

The stated conditional construction is closed at author standing.
[[research/minimum_source_descent/paid_families/_index|The paid-family sketch]] retains the open incidence
obligation and the tested limits of proposed extensions.
