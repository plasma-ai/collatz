---
name: research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/symbolic_limits
title: "Exact symbolic precision and its limits"
desc: "Exponent-adic quantifiers, sparse numerators at arbitrary burst depth, a computable discounted order and the missing undiscounted estimate."
tags: []
sources: []
created: 2026-10-26T23:00:00Z
updated: 2026-10-26T23:00:00Z
---

# Exact symbolic precision and its limits

***

The positive-source argument in the
[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/_index|full transport sketch]]
requires an all-source occupation estimate or an actual smaller-merger
supplier. Exact symbolic formulas do not construct that estimate, but
finite residue obstructions do not prohibit such formulas at arbitrary
depth. All arguments on this page are author-recorded.

## Exponent precision is a chosen congruence, not a symbolic horizon

For odd positive r put n(r)=(3^r+1)/4. For distinct odd r,s,

\[
\nu_2(3^r-3^s)=\nu_2(r-s)+2,\qquad
\nu_2(n(r)-n(s))=\nu_2(r-s).
\tag{1}
\]

To prove this, for d>=1 successively square starting from 3^2=1 mod8;
this gives v2(3^(2^d)-1)=d+2. Factoring an odd multiple of the
exponent does not change the valuation. Therefore odd r modulo 2^K
map bijectively onto odd n modulo 2^K, for every K>=1.

The K-letter parity map is a bijection on residues modulo 2^K.
Two integers with matching parity have their difference multiplied by
an odd number and divided by two. Its valuation drops by exactly one
until the first differing parity. Hence n(r) realizes exactly the
K-letter words beginning with O. A subclass r=r0 mod2^D realizes
only extensions of its fixed D-letter prefix, not every word.

For the burst top E(r)=3^r-1 and D>=1, the common parity-prefix
length of E(r) and E(r+2^D) is exactly D+2. Choosing D to be the
bitlength of r is a precision choice. It is not a maximal amount of
symbolic information carried by an ordinary integer exponent.

For nonzero integral alpha, e>=1, and a class r=r0 mod2^e on which
(alpha*3^r+beta)/2^gamma is integral, its binary closure is

\[
\frac{\alpha3^{r_0}+\beta}{2^\gamma}
 +2^{e+2+\nu_2(\alpha)-\gamma}\mathbb Z_2.
\tag{2}
\]

Here the powers 3^(2^e t) fill every residue of 1+2^(e+2)Z2,
by the same valuation and finite-count argument as (1). With e=0
one can have two balls instead; with alpha=0 the closure is a singleton.
A ball need not contain any specified bad point: r=1 mod4 gives
n(r)=1 mod4, so its closure excludes -1. Every binary ball does
contain some nonterminating 2-adic points, obtained by extending a finite
parity prefix by all O's and taking the nested residue limit. This is
not a theorem about positive ordinary members of the ball.

Indeed r=1 mod4, r>=5 gives a uniform local descent:

\[
T^2(n(r))=\frac{3n(r)+1}{4}<n(r).
\tag{3}
\]

This is descent below n(r), not below its much smaller original source
2^r-1. The valid original-source obstruction is instead the clock bound

\[
T^t(3^r-1)<2^r-1
\quad\Longrightarrow\quad
2^t>\frac{3^r-1}{2^r-1},
\tag{4}
\]

because T(x)>=x/2 on positive integers. No uniformly bounded clock
decides this descent for an unbounded exponent progression. Variable
lengths, source-dependent exact words and all-depth transport estimates
remain outside that obstruction. Density or binary closure of positive
parameters does not transfer a termination assertion to all 2-adic points.

## Sparse exact numerators survive arbitrary burst depth

Let z0=2^r v-1, with r>=1 and v positive odd. For each complete
actual burst, write z_b+1=P_b/2^D_b with P0=2^r v,D0=0, and set

\[
k_b=\nu_2(z_b+1),\qquad
\ell_b=\nu_2\left(3^{k_b}\frac{z_b+1}{2^{k_b}}-1\right).
\]

Both valuations are positive. Adding one to the next actual odd endpoint
gives the exact recurrence

\[
D_{b+1}=D_b+k_b+\ell_b,\qquad
P_{b+1}=3^{k_b}P_b+2^{D_b+k_b+\ell_b}-2^{D_b+k_b}.
\tag{5}
\]

Thus P_b is a signed sum of at most 2b+1 monomials in 2 and 3;
the original v remains in the first coefficient. This follows by
induction: each step multiplies existing terms by one power of 3 and
adds at most two terms. Cancellations can only lower the count. Every
valuation guard is retained, and pi at an endpoint uses its actual
ternary valuation. This is a formula for a positive integer orbit, not
an unconstrained rational or freely selected word.

The exact check covers odd r=3,...,1201 with v=1, up to six bursts
or arrival at 1: 3597 transitions agree, using at most 13 terms.
The recurrence, rather than that finite check, proves arbitrary depth.
The missing input is an inequality for its coupled valuations and for
mergers among different original labels. Term count alone supplies none.

## Orders and discounted envelopes

For any injective natural rank f with the absorber least, existence of
a later strictly smaller f-value from every nonabsorbing state is
equivalent to termination. This is a well-founded-induction interface,
not a prohibition on constructing a supplier.

One alternative height is U(j,v)=3^j v. For odd r>1,
U(Q(r,1))=3(3^r+1)/4<3^r. Nevertheless its power envelopes fail.
For x=(j,v), j>=2, the fiber member m=2^(j-1)*3v-1 has an
incoming state y with top U(y)=4m+1=6*2^j v-3. Its odd endpoint
is m, so Qy=x. For phi=U^-kappa, kappa>0,

\[
\frac{L\phi(x)}{\phi(x)}
\ge\left(\frac{3^jv}{6\cdot2^jv-3}\right)^\kappa
>\left(\frac{(3/2)^j}{6}\right)^\kappa.
\tag{6}
\]

This refutes those power envelopes, not all computable proper orders.
In fact a bounded ratio alone is easy even in the presence of controls.
With the killed pushforward and the source a from the full sketch, set

\[
b=\frac1{16}\sum_{t\ge0}2^{-t}L^t a.
\tag{7}
\]

Since ||a||1<2, b>0, ||b||1<1/4 and Lb=2b-a/8<=2b.
It is computable by truncating time and initial sources; omitted source
mass for j<=J,v<=V is at most 2^(1-J)+1/V, and time has a
geometric tail. No eventual stopping-time oracle is used.

An injective integer order can also be extracted. Enumerate states by
canonical rank. Compute rational 0<l<=b(x)<=u<=2l and choose a
dyadic qx=2^-k with qx<=l<2qx. Then qx<=b(x)<4qx and
sum qx<1/4. Assign f(x)=2^k+m, with m the number of earlier
states assigned this k. There are fewer than 2^(k-2) such states;
the dyadic blocks are disjoint, f is computable and injective, and

\[
q_x/2<1/f(x)\le q_x,\qquad
\phi(x)=1/f(x)\le b(x)<8\phi(x),\qquad L\phi\le16\phi.
\tag{8}
\]

Set f(o)=1. The condition b(x)>0 makes each finite approximation
search terminate without comparing unknown real weights for equality.
This example uses incoming graph information but proves no contraction.

Removing the discount requires a new estimate. On the infinite ray
Q(n)=n+1 with source 2^-n,

\[
b_\alpha(n)=\sum_{k=1}^n\alpha^{n-k}2^{-k}
\]

is in c0 for every alpha<1, but as alpha tends to one it approaches
1-2^-n, which is not in c0. On a positive cycle the undiscounted
occupation is infinite. Both controls coexist with (7)--(8).

## Standing and evidence

The representation (5) is exact; its required global valuation or energy
estimate remains open. The closure prohibition and universal order
prohibition are invalid inferences. Equations (4) and (6) give their
actual narrower failure scopes. The full source diagonal cannot be
discarded: one surviving original atom forces at least linear energy.

The [[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/excursions/_index|exact evidence suite]]
checks the exponent bijections, first parity disagreements, sparse
numerators and discounted-ray arithmetic. No finite panel is offered
as an asymptotic estimate. The
[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/pair_returns|coupled-return construction]]
retains actual source compatibility while attacking a different local
input to the same global production problem.
