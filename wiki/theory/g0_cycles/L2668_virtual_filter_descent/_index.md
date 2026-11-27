---
name: theory/g0_cycles/L2668_virtual_filter_descent
desc: "A virtual zero word isolates the fifth and gives full-prime-power admission plus a strict rank theorem for positive nonrotation filters."
tags: []
sources: []
id: L2668
statement: |
  Let b>0 be odd and let 3*x_i+b=2^e_i*x_(i+1) be a positive odd
  integer cycle of primitive period K whose cyclic word consists of blocks
  11 2^t with t>=2. Set S_i=sum_(j<i)e_j, A=sum e_i,
  D=2^A-3^K, M=max x_i, W_i=2^S_i,
  C_i=W_i*x_i. Let Z be the second-one positions, h=1_Z, U_i=2^(S_i+h_i)
  and J=6*(Y+2)^(-1)*C in the full algebra Y^K=2^A. Then (Y+2)U=6W,
  (Y-3)J=bU, 5J and (Y+2)J are integral vectors. Let R be the rationals
  whose reduced denominators are prime to D. If F is a polynomial over R,
  F(-2)/5 is in R, and FU is a positive-power-of-two forcing vector with
  positive adjacent exponents, then the literal target given by FJ/FU is
  a positive odd integer cycle. Independently of this admission condition,
  if the unique degree<K representative of F has nonnegative coefficients
  and its forcing is literal and positive, the target maximum is at most M.
  It is strictly less than M if the support has at least three shifts or
  two nonadjacent shifts modulo K. Adjacent two-shift literal outputs are
  source rotations; a monomial cannot give a positive literal output. Every
  admitted nonrotation positive filter therefore lowers original rank.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T10:29:46Z
---

# theory/g0_cycles/L2668_virtual_filter_descent

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2668_virtual_filter_descent/_proof|_proof]]: A virtual zero word isolates the fifth and gives full-prime-power admission plus a strict rank theorem for positive nonrotation filters.

***

**Standing.** Author-recorded proof, tier 0. No independent
verification or Lean warrant is claimed. The argument is in
[_proof.md](_proof.md).

The admission lemma permits signed F. The automatic rank theorem requires nonnegative coefficients. Both preserve full source support without restricting the gcd of the counts.

**Conventions.** (YH)_i=H_(i+1), with H_K=2^A*H_0. The vector quotient
FJ/FU is coordinatewise. A power forcing has entries 2^a_i with integer
a_i, including negative exponents; an initial dyadic normalization makes
its first entry one. Positivity of the adjacent exponents includes the wrap.

The [[research/g0_cycles/trace_integrality/segment_filters/_index|source-conditioned filter sketch]] states the remaining
ordinary-source supplier and distinguishes changed-forcing controls from
ordinary integer cycles. The [[research/g0_cycles/trace_integrality/segment_filters/evidence/_index|evidence contract]]
states the exact finite domains. From the repository root, run:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/trace_integrality/segment_filters/evidence/main.py
```

## Roadmap

The stated result is complete at author standing. The general ordinary
supplier and source-shape coverage remain open in the linked research.
