---
name: theory/g1_tower/L3587_affine_deep_block_filters
desc: Fixed affine filters on tending deep one-even and two-even blocks, and bounded rational offsets, reduce to clock changes.
tags: []
sources: []
id: L3587
statement: |
  Put r=2/3. Suppose a>0 and b are fixed. If for an unbounded
  set of integer depths d there are integers 0<=k<=d satisfying
  r^k=-b+(a+2b)r^d, then either a=2r^q,b=-r^q,k=q eventually for
  an integer q>=0, or a=(3/2)^j,b=0,k=d-j for an integer j>=0.
  The same alternatives hold if d_i,e_i both tend to infinity and
  0<=u_i<=v_i<=d_i+e_i satisfy
  r^u_i+2r^v_i=-b+a*r^d_i+(2a+4b)r^(d_i+e_i): eventually
  (u_i,v_i)=(q,d_i+q) or (d_i-j,d_i+e_i-j), respectively.
  Further, if 0<a<1 is fixed, the rational offsets b_i are bounded with a
  common finite denominator, d_i tends to infinity, 0<=k_i<=d_i, and
  b_(i+1)=(b_i+r^k_i)/(2r^d_i)-a/2, then eventually
  a=2r^q and b_i=-r^q with k_i=q for one integer q>=2.
  For an integer x>=1 the contracting map z=r^q*(2x+1)-1 is integral
  exactly when 3^q divides 2x+1. When integral, it is positive and
  T^(q+1)(z)=x, with its first q steps odd.
  Here T(x)=(3x+1)/2 for odd x and T(x)=x/2 for even x.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T22:40:00Z
updated: 2026-10-26T22:42:33Z
---

# theory/g1_tower/L3587_affine_deep_block_filters

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3587_affine_deep_block_filters/_proof|_proof]]: Discreteness of powers of two thirds classifies the fixed and bounded-offset word identities.

[[theory/g1_tower/L3587_affine_deep_block_filters/evidence/_index|evidence/]]: Exact finite calibrations of single-even, paired-even, and bounded-offset affine filters.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md)
has not been independently reviewed or formally verified. No conclusion
about the existence of an infinite H1 orbit is claimed.

**Scope.** These are algebraic identities of word maps with fixed
odd and even counts. The proof does not assume the existence of an integer
orbit realizing an infinite prescribed word.

**How to verify.** Read the complete proof. Run the [[theory/g1_tower/L3587_affine_deep_block_filters/evidence/_index|exact retained evidence]]
for the explicitly declared finite calculations. Its scope is separate
from any all-parameter argument.

## Roadmap

The fixed-slope and bounded-offset filters are classified. The
[[research/spine_potential/g1_tower_kill_l527/price_transport/phase_capacity/affine_descent|source-descent sketch]] still lacks an
integer-preserving construction with useful height at the original source;
unbounded offsets, changing counts, and nonlinear filters are outside this
classification.
