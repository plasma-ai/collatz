---
name: theory/g1_tower/L3964_rectangular_single_component_certificates
desc: "Explicit rectangular forms give quadratic paid gain on affine-depth, constant-gap tapes."
tags: []
sources: []
id: L3964
statement: |
  Fix positive integers d0,h,g and the formal shortcut parity word
  product_(k>=0) 1^(d0+hk) 0^g. Its compatible 2-adic source s is
  irrational. More precisely put q=(2/3)^h, z=2^g(2/3)^(d0+h),
  c=(2^g-1)(2/3)^d0 and f_k=q^(k(k-1)/2)z^k, so
  s=-1-c sum_(k>=0) f_k. For n>=1, m=2n, let
  b_j=(-1)^j q^(mj) [n choose j]_q z^j, 0<=j<=n,
  B=sum b_j and A=sum_(k=0..m) sum_(j=0..min(n,k)) b_j f_(k-j).
  Clear the pair (B,B+cA) by its least positive denominator L and
  divide its full coefficient gcd G, obtaining a primitive integer
  pair (U,V). Then G is odd and U s+V is nonzero with exact valuation
  H_n=h(4n^2+n)+(g+d0+h)(3n+1)+d0. Its complete coefficient charge
  h_n=(L/G)sum_(j=0..n)|b_j|(2+c sum_(k=0..m-j)f_k)
  dominates |U|+|V| and satisfies
  H_n-log2(h_n)>=h(4-(5/2)log2(3))n^2-O(n),
  with constants depending only on d0,h,g. The leading coefficient
  is positive since 3^5<2^8. For all sufficiently large n both U,V
  are positive, so the original-source root is negative. After any
  fixed complete prefix the full pullback has the same positive
  quadratic gain, with its full gcd and actual precision retained.
  Each certificate already applies to every integer realizing the
  first 3n+2 complete run-gap blocks of the displayed word, regardless
  of its later continuation. For g=1 and n>=4 the explicit bound
  h_n<=16*3^(d0+h(5n^2-n)/2+2n(d0+h)) holds.
  Consequently no positive integer shortcut orbit has an eventual
  affine-depth, constant-gap tail. No arbitrary-H1 supplier is asserted.
  [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-10-28T02:45:11Z
updated: 2026-11-26T21:53:56Z
---

# theory/g1_tower/L3964_rectangular_single_component_certificates

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3964_rectangular_single_component_certificates/_proof|_proof]]: A q-binomial contact polynomial with explicit denominator and valuation budgets.

[[theory/g1_tower/L3964_rectangular_single_component_certificates/evidence/_index|evidence/]]: Exact rectangular contacts, source values, full contents, paid heights and controls.

***

**Standing.** Author-recorded proof, tier 0. No independent verification,
external irrationality theorem, claim of priority or proof of L527 is
asserted.

The [proof](_proof.md) constructs every coefficient and pays the full
original-source lift. The numerator degree is twice the denominator degree;
the positive quadratic margin does not require an unproved odd-content
divisor. This is a single-component calibration for the
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/primitive_content/_index|open joint content and paid-height problem]].
The one-component portion of the theta framework in
[[theory/g1_tower/L602_quasi_affine_reach_package/_index|L602 provides comparison context]];
none of its external conditional irrationality input is consumed here.

## How to verify

From the repository root run
`uv run --no-sync python wiki/theory/g1_tower/L3964_rectangular_single_component_certificates/evidence/main.py`.
The written proof supplies the infinite statement. The exact finite checks
exercise cancellation, denominator clearing, actual source valuation,
complete content, coefficient charge, prefix pullback and controls.

## Roadmap

The stated single-component result has no open proof step. Extending its
contact cancellations to non-affine H1 tapes, including shallow bursts,
remains an open problem; bounded depth defects do not preserve them.
