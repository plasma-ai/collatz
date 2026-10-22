---
name: theory/g1_tower/L758_small_model_literal_exit
desc: |
  A quantitative proper rational comparison class gives literal
  nonvanishing for binary run windows: an early discrepancy is
  too expensive, or the model continues to a distinct fixed-depth
  parity word.
tags: []
sources: []
id: L758
statement: |
  Let d,g>=1, D=3^d, a=d+g, x=2^a, q=x/D<1/2,
  and u=2^d/D. Let an infinite binary parity word w begin
  with M blocks 1^d 0^(g+b_i), b_i in {0,1}, and suppose
  some later maximal one-run has length different from d.
  Put O_n=sum_(t<n)w_t, y=-sum_(t>=0)w_t 2^t/3^O_(t+1),
  c_0=1, c_(i+1)=2^b_i c_i, and
  H_M(z)=sum_(i<M)c_i z^i.
  Let P,Q in Z[z] have degrees at most ell and coefficient
  height at most C>=1, with QH_M-P divisible by z^M
  and Q(q) nonzero.
  Suppose P(q)/Q(q)=A(q)/B(q), where A,B in Z[z],
  h=deg B>=1, deg A<h, B(0) is odd, and their
  coefficient heights are at most K>=1.
  Set R=h(h+1)/2 and U=(h+2)K. If M>R,
  2^h U<2^a, and
  (D-x)2^(a(M-R)-R)>U C D^(ell+1),
  then y Q(q)+(1-u)P(q) is nonzero in Q_2.
  This conclusion applies to signed rational y as well as to
  irrational 2-adic seeds. The comparison representation is a
  hypothesis; no assertion that every row has one is made.
status: proved
tier: 0
depends_on: [L757]
created: 2026-10-20T20:19:31Z
updated: 2026-10-20T20:19:31Z
---

# theory/g1_tower/L758_small_model_literal_exit

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L758_small_model_literal_exit/_proof|_proof]]: The discrete binary ratios provide a common valuation floor
after the first discrepancy. A finite recurrence test then
gives an exact arithmetic-or-literal-exit alternative.

***

**Area frame.** This gives a conditional literal exit for
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/_index|evaluated
residual selection]].

## Significance

The conclusion is non-equality with the actual parity seed,
including signed rational seeds. Positivity alone would only
exclude a positive realizer.

For fixed h and K, the hypotheses eventually hold at the
logarithmic-depth windows with M=ceil(16k/d),
ell<=5M/8+o(M) and log_2 C<=(M/4)log_2 D+o(Md).
They also allow growing models when
h+log_2((h+2)K)<a and h^2=o(M).
The theorem does not place every collapsed pair in this class.
That classification, or an alternative inexpensive correction,
remains open.

## How to verify

Read [_proof.md](_proof.md). It proves the finite continuation
test by a symmetric-square recurrence, the valuation separation
using the discrete coefficient ratios, and the literal
non-equality by injectivity of the binary parity coding.

The [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/evidence/_index|exact
evidence]] includes rational models on both sides of the finite
continuation test. It does not enumerate all models or prove
the asymptotic claim by finite sampling.

## Current standing

Proved, tier 0: an author-recorded argument by Plasma AI,
depending on the author-recorded L757. The statement is
conditional on the displayed comparison representation and
inequalities. No uniform supplier for the logarithmic family,
independent verification, or resolution of L527 is asserted.

## Roadmap

- [ ] Prove that an affordable common value has an applicable
      comparison representation, or construct a correction for
      the values outside this class.
