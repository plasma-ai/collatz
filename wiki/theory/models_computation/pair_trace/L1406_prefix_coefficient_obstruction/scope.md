---
name: theory/models_computation/pair_trace/L1406_prefix_coefficient_obstruction/scope
desc: "Scoped extensions to continuous reservoirs and fixed leading digits, with the distinction between finite prefixes and full integer information."
tags: []
sources: []
created: 2026-10-24T20:45:00Z
updated: 2026-10-24T20:45:00Z
---

# theory/models_computation/pair_trace/L1406_prefix_coefficient_obstruction/scope

***

These author arguments extend or delimit
[[theory/models_computation/pair_trace/L1406_prefix_coefficient_obstruction/_index|the
prefix-coefficient theorem]]. No theorem here excludes every endpoint law.

## Continuous fixed-discount reservoir coefficients

Suppose V=Q+f L^2+g on the witnesses below, where f is a continuous
function at the rational-cycle vector of finitely many variables

~~~text
F_theta(x)=sum theta^j a(T^j x),
W_theta(x)=sum theta^j a(T^j x)^2,
B_theta(x)=(1-theta)F_theta(x)+theta/(1-theta),
C_eta(x)=(1-eta)sum eta^j v_3(T^j x+1),
~~~

at X,Y and the fixed state d=0,s=s_0. Every discount is fixed in (0,1).
Require g=o(L^2) at the starts of the following prefixed shadows and at
both ends of the following returns. Then the same coercive bounded-drift
supplier is impossible.

Use the shadow congruence with p=22r proportional to k and M=k-p also
proportional to k. Use the return with R=floor(k/88). Add, in both cases,
the extra congruence n=alpha modulo 3^13 by adding 2^k times a bounded
integer. The denominator 117733 is prime to 3. Such a correction is at
most 3^13-1, so it changes logarithmic height by O(1) only. The remainder
hypotheses must apply to these corrected families, not only to the
uncorrected binary witnesses.

Binary parity matching does not fix all a-values to the end of its
prefix. The maximum a-value on the two rational cycles is 12, so remove
13 steps at the boundary. Then all remaining a-values match. The omitted
F,B,W tails are bounded by a polynomial in k times theta^(c k-O(1))
for a fixed c>0. An explicit boundary check shows why the margin matters:
at the shadow splice the Y-side a-values are 4 and 10 for the actual and
rational endpoints; two steps earlier they are 6 and 12, and one step
earlier they are 5 and 11. These terms need not coincide.

The maximum b-value on the two rational cycles is also 12. The additional
congruence modulo 3^13 makes b agree throughout each matched prefix:
the difference gains factors 3 at odd steps and divides only by 2.
The C tails are O(k eta^(c k-O(1))). Consequently every reservoir vector
at the shadow start and both return endpoints tends to the same finite
rational-cycle vector. Continuity makes f tend to one value f_alpha.
Coercivity on the shadow forces f_alpha>0, while expanding return drift
forces f_alpha<=0. This proves the stated corollary.

## A fixed number of leading binary digits

The core theorem also allows f to observe the first B binary mantissa
digits of each endpoint, where B is fixed. Require the remainder bounds
on the finitely many selected-bin witness families below, uniformly over
their finite choices.

Replace k=ell-2 by k=ell-B-2. Choose the bounded upper multiplier of
2^k to put the shadow in any chosen dyadic top-bit bin. All prescribed
low bits remain unchanged, so the shadow gives the same fixed positive
lower bound for every bin coefficient at every sufficiently large ell.
Let f_min(ell) be the least of these finitely many coefficients.

Start a return from a bin attaining f_min(ell). Its endpoint lies in
some bin at a strictly larger bit length ell'. At both ends v_2(X)=1;
the adjacent integers X,X+1 therefore cannot straddle one of the large
dyadic bin boundaries. The end coefficient is at least f_min(ell'),
and the proof's contraction inequality applies to f_min. The finite
uniform remainder bounds give the same contradiction.

This statement concerns actual fixed top-bit precision. An arbitrary
finite partition of mantissas need not have cells containing intervals;
the bit adjustment argument and a deterministic induced map on such
cells are not established. No corollary for arbitrary partitions is held.

## Error size and complete input information

The hypothesis g=o(L^2) does not permit discarding g with an O(L) error.
For example F(L)=L^(3/2), g(L)=-L^(3/2) give F+g=0 and g=o(L^2),
although F is not O(L). A proposed quantitative height bound derived by
discarding such a remainder needs a stronger hypothesis or a new proof.
The core contraction proof retains the error and does not use that step.

A complete parity prefix of length ell=bit_length(x) determines the
positive integer x. Along a word of length ell,

~~~text
T^ell(x)=(3^A x+C)/2^ell,
x = -C*(3^A)^(-1) mod 2^ell.
~~~

The residue has a unique representative 0<=x<2^ell, and the given
positive integer is that representative. Thus full parity data already
determines the deterministic future. This is an information statement,
not a finite formula for bounding all future energy. The theorem excludes
a proper fixed fraction of the parity bits in the specified coefficient
shape. It says nothing general about h(ell)=ell, h(ell)=(1-o(1))ell,
arbitrary full endpoint functions, or original-annulus comparison.
