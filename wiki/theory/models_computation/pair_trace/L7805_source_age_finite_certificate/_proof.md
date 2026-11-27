---
name: theory/models_computation/pair_trace/L7805_source_age_finite_certificate/_proof
desc: "Proof of L7805: A complete-source enclosure verifies the source-age Bellman inequality at 800 edges and all noncyclic inputs through 513 times 2^256."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/models_computation/pair_trace/L7805_source_age_finite_certificate/_proof

***

## Enclosing every source at a finite set of edges

Use \(f_A\) from
[[theory/models_computation/pair_trace/L7804_source_age_transfer/_index|L7804's source-age construction]].
Complete the integer orbits of sources \(1\le y\le Y=512\) to
their first repetition, checking that this repetition is in \(\{1,2\}\).
Retain each triple \((x,h_x(y),\tau_x(y))\) exactly. The retained
program checks 18556 such triples, with union \(U_Y\) of 800 endpoints
and maximum 19682. Its finite loop bound is only a failure guard: reaching
the guard is a failed certificate, never assumed termination.

For each endpoint, sum the retained rational terms after rounding down
to denominator \(D=2^{512}\); add one unit per term for an upper
enclosure. This bounds the exact partial sum without accumulating an
untracked rounding error.

For an omitted source \(y>Y\) hitting an even input \(x\), the
first-hit comparison at \(z=Tx\) gives a contribution to
\(f_A(z)-f_A(x)\) at least \(-1/(y^2 2^y)\). Indeed, transferring
its hit loses at most \(\Delta q_y\le2^{-y}\) times a normalized
clock at most \(y^{-2}\). If the first hit of \(z\) is earlier,
its clock and its age weight are at least those of this transferred hit,
by the positive-cycle first-hit comparison. Summing the omitted sources
therefore costs at most

\[
\epsilon_Y=\frac{2^{-Y}}{(Y+1)^2}.                          \tag{1}
\]

At an odd input, each omitted source hitting \(x\) contributes at
least

\[
g(x)^2\frac{h_x(y)^2q_y(t)}{x^2}
 \left(1-g(x)^6-\frac1{2^y+t+1}\right)                     \tag{2}
\]

to \(f_A(z)-g(x)^8f_A(x)\). This is nonnegative whenever
\((2^{Y+1}+1)^{-1}\le1-g(x)^6\). The program checks this rational
inequality at every tested odd input. Sources hitting \(z\) but not
\(x\) only improve the bound.

If \(z>Y\), add its new self-source \(1/z^2\) to the lower
bound. This is legitimate on these tested edges because their completed
orbits show that \(z>Y\ge2\) is noncyclic and cannot reach its
predecessor \(x\). The program therefore compares

\[
f_{A,\le Y}^{\rm lower}(z)-g(x)^8f_{A,\le Y}^{\rm upper}(x)
 +\mathbf1_{z>Y}z^{-2}-\mathbf1_{x\text{ even}}\epsilon_Y.
\]

Every one of these 800 rational lower bounds is strictly positive. The
smallest after multiplication by \(z^2\), at \(2\to1\), exceeds
\(5663/10000\); at \(4616\to2308\) it exceeds \(99995/100000\).
These thresholds and the counts are checked by the evidence entry point.

## Analytic extension outside the completed union

If \(x\notin U_Y\), no source \(y\le Y\) hits \(x\). For a
noncyclic \(x\), its successor \(z\) is a new source relative
to \(x\). Thus at an even input

\[
f_A(z)-f_A(x)\ge4/x^2-\epsilon_Y.
\]

At an odd input, (2) is nonnegative for all sources hitting \(x\)
if \(3x+1\le2^{Y+1}+1\), since
\(1-g^6\ge1-g=(3x+1)^{-1}\). The new self-source is positive.
Take \(R=(Y+1)2^{Y/2}=513\cdot2^{256}\). Direct integer arithmetic
gives \(R^2\epsilon_Y=1\) and \(3R+1<2^{513}+1\).
This proves the stated inequality for every noncyclic \(x\le R\)
outside the union, and the explicit certificate covers its inputs inside
the union. The known cycle edges were already checked separately.

The hypothesis of noncyclicity outside \(U_Y\) is essential to this
argument's use of the new self-source. No classification of unknown
cycles is inferred. Increasing this finite envelope requires control of
additional original sources; it is not an asymptotic bootstrap.
