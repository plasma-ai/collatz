---
name: theory/g2_divergence/L950_surplus_defect_selection
title: Paid selection throughout a surplus defect family
desc: |
  L950: all 6553 positions in a qualifying one-defect family at
  r=8191 have a full integral quotient, a modulo-23 selector below
  2^20525 and a full rational integer span below 2^20536.
tags: []
sources: []
id: L950
statement: |
  Let r=8191 and a^0_0,...,a^0_(3r) be the initial segment of the
  literal word in L803/evidence/assets/window.json. For every integer
  0<=h<=6552 put N=3r-h, delta=-2a^0_N and change only a^0_N
  to its negative, obtaining a^h and Fh=sum a^h_j X^j. Put
  M_h[i,k]=a^h_(2r+1+i-k), 0<=i<r, 0<=k<=2r.
  The differences starting at a^h_2-a^h_1 have an actual F_23
  complexity jump from 8190 at length 16380 to 8191 at length
  16381, with associated level r. Both ranks over F_23 are r
  for M_h and r+1 after appending the ones row. At length 3r-1
  their complexity is at least 2r-h-1>=6r/5-1. Over all
  i,k,t>=1 and sigma in {-1,1} with i+k+t-1<=3r and
  a^h_(i+j)=sigma a^h_(i+k+j) for 0<=j<t, the maximum of
  1750t-231(i+k) is exactly 14630, attained at (8,12,11,-1).
  Hence E_r=max(7t-log_2(243/128)(i+k))<14630/250<r/10.
  With G=(1-X^8144)(1+X^16+X^32+X^48) and
  J=trunc_(r+1)(G F0), L949 gives the full h+2 parameter
  integral quotient and its unique section for ker_Z M_h.
  For each of the two L808 polynomials Q_i*, put k_i=Q_i*(0),
  epsilon=2/delta, and
  Q_(i,h)=Q_i*+G trunc_h((epsilon k_i X^h-Q_i*)/G).
  These are integral kernel polynomials of degree at most r+1+h
  and height below 2^20525<2^(3r), with respective sums 7 and 21
  modulo 23. The backward-shift construction in the proof, together
  with X^(h+1)G,...,X^(r-1)G, supplies r+h+1 integer polynomials
  spanning all ker_Q M_h, each of height below 2^20536<2^(3r).
  In particular every member of this finite family satisfies the
  selector budget H(Q)^2<=2^(9r) at the same prime and level.
  No arbitrary-source or unbounded-level height assertion is made.
status: proved
tier: 0
depends_on: [L803, L808, L949]
created: 2026-10-21T13:44:56Z
updated: 2026-10-21T13:44:56Z
---

# Paid selection throughout a surplus defect family

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L950_surplus_defect_selection/_proof|_proof]]: A uniform signed-run argument qualifies every defect position.
Two paid quotient seeds and an integral reciprocal correction
give direct selectors and all rational quotient directions.

[[theory/g2_divergence/L950_surplus_defect_selection/evidence/_index|evidence/]]: Complete small quotient controls, fresh literal qualification,
exact seed reconstruction, complete h=1,2 congruence lattices
and boundary controls for direct and backward-shift lifts.

***

**Standing.** Author proof and exact finite evidence by Plasma AI,
tier 0. The [proof](_proof.md) gives a uniform construction over the
whole parameter interval; the [evidence](evidence/_index.md) checks
the retained inputs, complete qualification data, quotient controls
and original coefficient reconstruction. No independent verification
is recorded.

**Dependency roles.**
[[theory/g2_divergence/L803_actual_jump_height_separation/_index|L803
supplies the literal base, actual jump and complete signed-run bound]].
[[theory/g2_divergence/L808_short_sum_zero_image_separation/_index|L808
supplies the two paid seed vectors at the final defect]].
[[theory/g2_divergence/L949_integral_defect_position_quotient/_index|L949
supplies the complete integer quotient and integral triangular section]].
Their author standing is retained throughout this composition.

Here F0 means the unmodified literal prefix, not Fh at h=0. The
two seed vectors belong to the latter, whose final sign is flipped.
The actual signs are used throughout. There is no switch to a weighted
kernel or to a formal polynomial-degree jump.

This answers the specified family test of the all-surplus height
assertion positively. It also pays all rational quotient directions,
although it does not assert that the displayed short family is an
integral basis. The exact integral lattice remains the full congruence
lattice of L949.

**How to verify.** From the repository root run:

```sh
uv run --no-sync python -O wiki/theory/g2_divergence/L950_surplus_defect_selection/evidence/main.py
```

## Roadmap

The parameter-range theorem is complete at author standing. The
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/surplus_defect_quotient/_index|research
account]] states the remaining source-uniform height link. Separate
extensions of these finitely many prefixes do not provide unbounded
good levels on one fixed source, and no L528 solution follows.
