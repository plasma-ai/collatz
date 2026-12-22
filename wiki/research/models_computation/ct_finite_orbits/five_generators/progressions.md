---
name: research/models_computation/ct_finite_orbits/five_generators/progressions
title: A common real cut for the five progressions
desc: |
  A common cut synchronizes the indices on both sides of each swap.
  A reserve of prime factors keeps every intended source on its lattice.
tags: []
sources: []
created: 2026-12-16T17:05:37Z
updated: 2026-12-16T17:05:37Z
---

# A common real cut for the five progressions

***

Part of the [[research/models_computation/ct_finite_orbits/five_generators/_index|five-generator proof]].

This step works with the four rational charts
$$
 O=1+x,\quad I=h+hx,\quad S=R+fhx,\quad L=hR+fh^2x,
 \qquad f=(1+h)/(a-h),\quad R=h+f(h-1).
$$
The five physical maps are $D(z)=hz$, $E(z)=az+1-ah$,
$F(z)=f(z-1)+h$, and $B',G'$ of the form $z\mapsto hM(z-1)+h$
for $M=B,G$ respectively.

First fix all local parameters and tests at the finite set of designated
primes. The precision may be increased so $h-1,f,1+f$ are nonzero
with fixed valuations at these primes. For each map impose a rational
lattice in addition to the tests. In the table each source is required
to satisfy
$$
                         z\in c+(\Delta/M_0)\mathbb Z
$$
with a common positive integer $M_0$, supported on designated primes.
$$
\begin{array}{c|c|c|c}
\text{map}&\text{genuine sources}&c&\Delta\\\hline
 D&O,S&1&R-1\\
 E&I,S&h&R-h\\
 F&O,I&1&h-1\\
 B',G'&O&1&1
\end{array}
$$
All source centers in each row equal either $c$ or $c+\Delta$.
At designated primes choose $M_0$ sufficiently divisible that these
conditions already hold on the local source sets. Only fixed lower
bounds on source valuations and the indicated fixed parameter valuations
are needed. One can also impose such bounds first if they only enlarge
the requisite slack on genuine paths.

Now take the rational parameters in those same local neighborhoods with
$1<h<2,\ a>h,\ f>10M_0$, and $B,G>10M_0$.
This is effective by rational approximation with finitely many
congruences. For example use common denominators with prescribed
local valuations times an arbitrarily large multiplier coprime to the
designated primes. The resulting real mesh tends to zero. For $B,G$,
which need only be sufficiently large, denominators supported on
designated primes suffice.

Write $\delta=h-1,\ \epsilon=\delta/(2M_0)$. At the rational cut
$t=1-\epsilon$, both $t$ and its inverse image under each map lie
in the open interval $(c-\Delta/M_0,c)$ for the corresponding row.
Indeed
$$
 D^{-1}(t)=1-(\delta+\epsilon)/h,\qquad
 E^{-1}(t)=h-\epsilon/a,\qquad F^{-1}(t)=1-(\delta+\epsilon)/f.
$$
For $D,E$ use $\Delta=(1+f)\delta,f\delta$ respectively.
For $B',G'$ the preimages equal $1-(\delta+\epsilon)/(hB)$
and $1-(\delta+\epsilon)/(hG)$. Thus there is no source point
between $t$ and its preimage.

Each nonempty intersection of the indicated rational lattice with
the local source congruences is a single rational progression, by
solving congruences on its integer index. For $z=c+si$, a local
condition $v_p(z-a)\ge n$ is automatic on a nonempty intersection
if $n\le v_p(s)$. Otherwise it specifies $i$ modulo $p^{n-v_p(s)}$.
At each prime compatible conditions reduce to the strongest one. Enumerate each such source
from the first point above the cut. Since the map is increasing and
the cut crosses the source and image at the same index, its image
enumeration also starts at the first point above the cut. Applying
$z\mapsto D_0(z-t)$ for a common positive denominator $D_0$
of all differences and steps gives canonical integral residues on
both sides. Disjointness of each pair is retained. The construction
acts on the entire integer line. Points off all prescribed progressions
are fixed.

## Slack at the other primes

For each nondesignated prime $p$, the lattice conditions follow if
$v_p(x)$ is at least a fixed threshold $c_p\ge0$ in the source payload.
Indeed the coefficients multiplying $x$ in the source charts are
$1,h,fh$, and the center contributions already satisfy the lattice
congruences. Take $c_p$ to be the maximum of zero and
$v_p(\Delta)-v_p(g)$ over the applicable source coefficients
$g=1,h,fh$ in their respective rows. Only finitely many primes
need positive thresholds.
Include all primes in $h,a,f,C,A,H$ and the three nontrivial
lattice steps in this finite list. Set
$$
                D_p=\max(|v_p(C)|,|v_p(A)|,|v_p(H)|).
$$
Require $v_p(B)\ge 20D_p,\ v_p(G)\ge0$ at these primes, and
no denominators at any other nondesignated primes. These choices
are possible after $h,a$ are chosen, by CRT with arbitrarily large
positive numerators. They do not change the designated local conditions.

In the even-carry graph a trial starts with $Z=n,\ W\le n$.
It has at most $n$ C steps, $2n$ A steps and at most $4n$
H steps, including the restoration on failure. Every full C step
changes the payload by C even inside a long passage. Each B block
has length $n'/2$, where $n'\ge Tn$ is the next starting size.
It therefore suffices to maintain $v_p(x)\ge c_p+8D_p n$
at every trial start. The C, A and H steps can consume at most
$7D_p n$. G never consumes any. The B block earns at least
$10D_p n'$, enough even if the restoring H steps come after it. Those
steps cost at most $2D_p n\le2D_p n'$, leaving $8D_p n'$ above
the threshold.
This proves the induction and the lower bound $c_p$ also
throughout the trial. At the initial size the finitely many lower
bounds can be met together with the prescribed local payload
conditions by CRT, with no new denominator primes.
