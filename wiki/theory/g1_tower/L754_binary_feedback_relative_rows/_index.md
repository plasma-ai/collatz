---
name: theory/g1_tower/L754_binary_feedback_relative_rows
desc: |
  Arbitrary binary feedback blocks supply cheap relative rows with a
  surviving pole outside every dyadic-binomial divisor class.
tags: []
sources: []
id: L754
statement: |
  For an integer M>=288 put L=floor(5M/8), h=ceil((M+1)/6)
  and p_max=floor((M-L-2h-3)/2). Choose 1<=p<=p_max and
  any B(t)=sum_(j=0)^p e_j t^j with e_j in {0,1}, e_0=e_p=1.
  Put S={h} union {2h+j:e_j=1}, and let the M-1 transition
  bits be b_(2n)=1_(n+1 in S), b_(2n+1)=1-1_(n+1 in S).
  Set c_0=1, c_(i+1)=2^(b_i)c_i and H_M=sum_(i<M)c_i z^i.
  With t=2z^2 define Q=(1-t)(1-t^h B(t)) and
  P=(1+z)(1-t^h B(t))+z t^(h-1)(1-t).
  These are coprime integer polynomials, P(0)=Q(0)=1,
  deg P=2(h+p)+1, deg Q=2(h+p+1)<=L, their joint
  coefficient height is 2^(h+p+1), and QH_M-P=0 mod z^M.
  If j_0 is the least positive index with e_(j_0)=1, the
  rational series P/Q has binary successive ratios through
  K=6h+2j_0-1 coefficients and first forbidden ratio 3.
  For every 0<q<=1/4 one has N(Q)<2, Q(q)>=55/64>3/4 and
  |Q(q)|>N(Q)(2q)^M/(1-2q). Also
  sum_(j>=1)|Q_j|7^(-j)<Q(0).
  Every order-M contact pair of degrees at most L with nonzero
  denominator represents P/Q. After any common-factor cancellation,
  its denominator still has a positive root which is not a root of
  any 1-2^s z^r with integers r>=1 and 0<=s<=r. Consequently
  no such denominator is a nonzero scalar times a monomial times
  a rational divisor of any finite product of those binomials.
status: proved
tier: 0
lean: Collatz.L754.claim
depends_on: []
created: 2026-10-21T00:16:15Z
updated: 2026-10-21T00:26:15Z
---

# theory/g1_tower/L754_binary_feedback_relative_rows

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L754_binary_feedback_relative_rows/_proof|_proof]]: Binary feedback blocks, exact contact, relative estimates and
a surviving pole derived from an algebraic unit.

***

**Conventions.** The word has M-1 transitions and M coefficients.
Contact is divisibility by z^M, and N(Q)=sum_j |Q_j|2^(-j).
A competing pair may have real coefficients. Its denominator is
nonzero; its degrees and contact order are literal. The polynomial
B is in the auxiliary variable t; Q is in z.

**Scope.** The feedback block e_1,...,e_(p-1) is arbitrary within
its degree range. The resulting full window is prescribed, and
has complementary pairs of transition bits. This is not arbitrary
choice of all M-1 transitions. The non-binomial conclusion includes
rational divisors of products of arbitrarily large degree.

## Significance

The [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/binary_feedback/_index|coupled
feedback construction]] realizes the general poles needed after
[[theory/g1_tower/L753_binomial_divisor_coverage/_index|the
binomial-divisor coverage failure]]. Its row has exponential
coefficient height, passes the weak signed cone, and passes relative
escape on the entire allowed q interval. Coprimality and contact
uniqueness make the non-binomial pole unavoidable on these windows.

The row is affordable under the relative-width sketch's larger
height budget. Its positive-realizer implication keeps that
sketch's provisional literal normalization and moving-height
premises. No conclusion about all signed rational realizers follows.

## How to verify

Read [_proof.md](_proof.md). The proof derives the complete binary
prefix, the exact first failed transition, the contact and height
prices, and the algebraic-unit obstruction to a binomial root.

The finite entry point is:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/binary_feedback/evidence/main.py
```

Its retained inputs include complete words and sparse rows at
M=288 and the actual n=11 window M=1928. Finite checks support the
identities; the written argument establishes the unbounded family.

## Current standing

Proved, tier 0: an author-recorded argument by Plasma AI.
The declaration named in the `lean:` field, `Collatz.L754.claim`,
exists in the Lean corpus and passes the axiom audit (propext,
Classical.choice, Quot.sound; no sorry, no native_decide). No
`Fidelity.lean` pins and no independent whole-statement fidelity audit
of that declaration are retained, so the tier stays as recorded.
The uniform relative supplier and L527 remain open.

## Roadmap

- [x] Construct affordable relative rows with genuinely general poles.
- [ ] Supply such rows uniformly over arbitrary binary windows,
  with their integer height and all cancellations priced.
