---
name: theory/spine_potential/L1544_inverse_conductor_obstructions
desc: Exact conductor lifts block bounded extra odd counts at prescribed prefixes, while genuine positive approximations make the inverse minimum discontinuous.
tags: []
sources: []
id: L1544
statement: |
  Use E(y), c(v) and V(y) from L1543 for the shortcut 3x+1 map.
  If an actual word w from n_0 to y_0 has length N, odd count O and
  c(w)=V(y_0), then for integers K,R>=0 the same word is actual from
  n_0+2^N*3^K*R to y_R=y_0+3^(O+K)*R, and no word in E(y_R)
  with at most O+K odd symbols has cost strictly below c(w).
  For each K>=1 and p>=1, put M=2^(2K-1), let a be the least positive
  residue of 2*3^(-p) modulo M, and set n=2^p*a-1. The word
  w=1^p*(10)^(K-1)*1 is actual from n to
  y=2+3^K*(3^p*a-2)/M, with c(w)=2^(p+2K-1)/3^(p+K) and
  c(w)*y>n>=2^(p+1)-1. If V_K restricts V to words of odd count at
  most K, then V_K is constant on positive residue classes modulo 3^K.
  One has V(2)=2/3, but there are positive y_K tending to 2 in Z_3
  with V(y_K) tending to zero. In particular V is not lower
  semicontinuous at 2. No statement about gains at all future times,
  or divergence of the minimum physical values y_K*V(y_K), is asserted.
status: proved
tier: 0
depends_on: [L1543]
created: 2026-10-26T10:05:00Z
updated: 2026-10-26T10:21:39Z
---

# theory/spine_potential/L1544_inverse_conductor_obstructions

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L1544_inverse_conductor_obstructions/_proof|_proof]]: Binary source lifts preserve full capped ternary conductors, and explicit positive words separate ternary approximation from a bounded physical source.

***

The first assertion concerns a prescribed prefix, with a growing original
source. It leaves open depth bounds depending on that source and gains at
later endpoints. The second assertion gives actual positive words, but
their displayed physical costs escape any bounded source budget.

**Standing.** Author-recorded, tier 0; no independent review or Lean
verification. The complete argument is in [_proof.md](_proof.md).

**Dependency roles.**
[[theory/spine_potential/L1543_finite_positive_inverse_spectrum/_index|L1543 supplies the attained inverse minimum and positive-source bound]].
The conductor lifting and explicit word formulas use no convergence
premise or asymptotic density theorem.

**How to verify.** Read the congruence comparison at the full modulus
3^p, and follow each branch of the explicit positive word. From the
repository root run:

```sh
uv run --no-sync python -O wiki/research/spine_potential/adjacent_pair_trace/arithmetic_correction/inverse_height_spectrum/evidence/main.py
```

The
[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/inverse_height_spectrum/_index|inverse-height attempt]]
states the remaining moving-endpoint requirement and the additional
finite calibration at source 27.

## Roadmap

The stated obstructions are proved at author standing. They refute the
specified capped-conductor and lower-semicontinuity inferences, not
unbounded source-specific constructions.
