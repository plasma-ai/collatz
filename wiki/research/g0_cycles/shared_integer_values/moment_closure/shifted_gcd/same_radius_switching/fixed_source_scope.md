---
name: research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/same_radius_switching/fixed_source_scope
title: "Fixed-source scope and necessary instances"
desc: "Scaling, minimum counts, native coast embedding and rotation multiplicity have distinct logical scopes."
tags: []
sources: []
created: 2026-10-29T10:36:19Z
updated: 2026-10-29T10:36:19Z
---

# Fixed-source scope and necessary instances

***

Use the exact binary system in the
[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/same_radius_switching/_index|ordinary-source exclusion sketch]],
with C=K/5, P,Q,S and D=Q-P>0. Define d0(w)=D/gcd(D,S).
The target T is d0(w) not dividing C for every positive-closing word.
The stronger auxiliary U(C) says d0(w)>C for every such word.
For each positive divisor d of C, let F_d exclude ordinary cycles at
offset d. Then

\[
U(C)\Longrightarrow T\Longrightarrow F_d.
\]

In particular T implies F_1. The converse F_1=>T is not proved here;
an unknown converse is not proof of strict weakening. No implication
from Collatz to U(C), or a proof that no such implication can exist,
is asserted.

## Scaling transfers a specified class of hypotheses

Let a primitive word be ordinary at offset 0<d<=C. Its rational values
at C are C/d times the ordinary values at d. For two distinct phases
sharing a full context c,

\[
|z_i^C-z_j^C|\ge (C/d)M(c)\ge M(c).
\]

The proper-square numerator in
[[theory/g0_cycles/shifted_gcd/L11909_short_square_payment/_index|L11909's payment criterion]]
scales by the same factor. Consequently a universal supplier of either
payment on a class containing every such scaled d-cycle would imply
U(C) on that class. This conclusion requires preservation of the
supplier's hypotheses under the scaling.

Equality with a least source, and the pair of integer reference-coordinate
conditions, need not be preserved when d does not divide C. Thus this
transfer does not eliminate source-conditioned difference proofs of T.
In the toy system with slopes 3/4 and 9/8, word AB at offset five has
ordinary phases (68,56), equal to its radius-one sources, with moduli
(1728,576). Scaling by 7/5 gives (476/5,392/5), whereas the offset-seven
sources are (1132,424). The homogeneous ratios transport; the source
hypothesis does not. This is a changed-system scope control, not an
actual-C cycle.

## Least sources and minimum cuts

The graph of actual full-context zero edges at fixed radius is a partial
permutation. Outgoing determinism uses the whole prescribed future;
incoming determinism follows from v3(z-C)=266+x and the predecessor's
being a unit at three. Its components can still be cycles. Excluding
all of those cycles is equivalent to T, not a method barrier.

A uniform bound of 3330 on the length of every zero path at every radius
would imply T, since a cycle can be followed indefinitely. That path
bound is stronger than acyclicity. It is open here, and no implication
from Collatz to that uniform bound is supplied.

A conditional counting argument illustrates a different limitation.
Assume an input height bound

\[
\log_2 z_{\min}<h=353+15\log_2 m.
\]

This note does not prove that height bound. Put j=floor(h/843).
Since a>2^421, every radius-j modulus exceeds
2^(1+843(j+1))>2^h. Each ordinary minimum is the unique least source
of its context, and a deterministic map has at most one cycle through
it. There are at most

\[
2^{2j+1}\le2^{1+2h/843}<4m^{10/281}
\]

possible minimum contexts. This bounds the number of primitive cycles
of length m; it does not exclude one. Multiplying by m rotations is
invalid after cutting at the unique minimum. An ordinary AB control at
the changed actual-slope offset D(AB) has two rotations but only one
minimum. A repair would need many low phases or an additional multiplicity
theorem, neither of which follows from a minimum-only bound.

## The offset-one native instance

[[theory/g0_cycles/shifted_gcd/L11912_native_coast_embedding/_index|L11912 embeds an ordinary offset-d cycle into the native odd 3x+d map]].
For H=156, M=2^H-1 and y_i=M*z_i/2^H-d, an A letter spells
1^265,157 and a B letter spells 1^266,157. All intermediate odd
values are positive, every valuation is exact, and y_i=-d modulo M.
At d=1 the cycle would be nontrivial, so Collatz implies F_1.

This gives an explicit native arithmetic instance, not its exclusion.
A converse about all native cycles with those coast lengths would also
need the boundary divisibility condition. No converse F_1=>T or
strictly weaker classification is obtained. Exact replay covers 533
native rows for AB and 1866 for 0011011 at their changed least integer
offsets, as well as small exponent controls and native minus/five cycles.

## Rotation multiplicity and Fourier bounds

For fixed counts (m,n), a primitive word satisfying a divisor condition
on S has m distinct rotations satisfying the same condition. Hence
the primitive zero-word count is a multiple of m. The total count may
also include imprimitive words: at changed offset b-a, the actual-slope
word AA is the only word with (m,n)=(2,0) and gives one, not a
multiple of two. Nevertheless total count <m still excludes primitive
m-cycles.

Let f be a residue distribution modulo d, with W=sum f. Parseval gives

\[
\sum_t|\widehat f(t)|^2=d\sum_x f(x)^2\ge dW.
\]

For W<d the nonzero-frequency energy is at least W(d-W). The
Cauchy-Schwarz upper-bound expression for the triangle error therefore
cannot be less than sqrt((d-1)W(d-W))/d. This is a lower bound on
that particular upper-bound certificate, not on the true triangle error.
Using abs(fhat)<=W yields only E1>=1-W/d by this reasoning. It
does not give E1 of order sqrt(W), or rule out signed counting methods.

The finite first test at (m,n)=(19,12), W=50388, uses divisor primes
20231 and 151903. Exact residue distributions have zero words at residue
zero. Numerical FFT triangle errors are approximately 165.7 and 159.3,
above the rotation threshold 19. These numerical values are exploratory,
without certified rounding bounds. Their finite failure closes neither
all Fourier methods nor an asymptotic signed estimate. Because gcd(19,12)=1,
all words in this particular test are primitive.

The [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/same_radius_switching/evidence/_index|shared evidence retains the complete source controls and finite counting inputs]].
All implications in this note keep their displayed hypotheses; no
source-dependent payment theorem is asserted.
