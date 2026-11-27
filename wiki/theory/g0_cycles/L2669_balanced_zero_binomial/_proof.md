---
name: theory/g0_cycles/L2669_balanced_zero_binomial/_proof
desc: "Balanced virtual-zero windows supply fully admitted nonrotation binomials and exclude tails two through four for a least ordinary source."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/L2669_balanced_zero_binomial/_proof

***

Use [[theory/g0_cycles/L2668_virtual_filter_descent/_index|L2668's virtual source, full-D admission and rank law]].
If c_i counts zeros in the n-window beginning at i, then
U_(i+n)/U_i=2^(2(n-c_i)). For c_i=r or r+1 the two terms in
(Y^n+2^j)U differ by exactly one power of two. Dividing their sum
by three therefore gives a power of two at every phase.

At a virtual zero, no zero enters the window at distance n, so the
count drops from r+1 to r and the new exponent is one. At a virtual
two, the count stays fixed or increases by one, giving exponent two
or one. The word is positive. The count cannot be constant: that
would make the nonempty zero set invariant under n and violate the
distance condition.

The sole odd denominator of F is three, a unit modulo D. If 5|D,
the full-D criterion follows from

```text
(-2)^n+2^j=0 mod 5  iff  n+2r=1 mod 4.
```

If 5 does not divide D it holds without this congruence. L2668 now
gives admission and strict rank for nonadjacent shifts. The distance
condition itself excludes n=0 modulo K.

For tails 2,3,4 the cyclic zero gaps are 4,5,6. Every seven-position
window contains one or two zeros, and no two zeros are distance seven.
Take n=7,r=1. A shift by -2 and dyadic normalization give the stated
Gamma. One may check each block directly using

```text
Delta=(Y^6+2Y^5+4Y^4+16Y^3-128Y-512)/(64Y^2(Y+2)),
rho_Qt=Gamma*rho_Pt+Delta*(2^(2t+2)-Y^(t+2)), t=2,3,4.
```

The cyclic cocycle cancels Delta, proving every forcing and cofactor
row. The boundary law is z=(847*x+215*b)/576, also an independent
prime-power admission check since D is prime to six.

The positive primitive small case with adjacent shift seven is K=6,
word 112222; it must be retained as a rotation exception at general b.
At b=1 its starting value 221/59 is not integral. K=4 and K=8 with
only tail-two blocks have negative D, K=7 is impossible, and K=5
has nonadjacent shifts (its ordinary value is 283/13). Larger positive
primitive cases have nonadjacent shift seven. Thus any supposed least
nontrivial ordinary source in this shape would have a nonfixed admitted
lower-rank target, a contradiction. This is a shape exclusion for the
least source; no general source-shape theorem is inferred.

The [[research/g0_cycles/trace_integrality/segment_filters/balanced_windows|explicit window constructions]]
include a genuine period-26 to period-13 integer target at E=25 and
record the longer-tail failures without conflating the sufficient
certificate with necessary target admission.
