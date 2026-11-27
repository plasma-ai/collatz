---
name: theory/models_computation/moving_scale_hubs/L5418_exit_pair_distance/_proof
title: "Complete entrance-pair distance and integer spacing: argument"
desc: "Exact argument, quantifiers, and limitations for the claim."
created: "2026-10-26T20:59:22Z"
updated: 2026-10-26T21:08:04Z
---

# Complete entrance-pair distance and integer spacing: argument

***


## 1. Complete paths and the cut identity

Use the exact source set from
[[theory/models_computation/moving_scale_hubs/L5416_unit_entrance_cap/_index|L5416]].
Every surviving path below \(H=2A\) is simple: a repeated vertex would
trap it in a cycle. Halve the initial endpoint to its odd part, then
compress odd-to-odd segments, stopping as soon as an ordinary step reaches
\(H\). Distinct endpoints in \([A/4,A/2)\) have distinct odd parts,
since two powers-of-two multiples cannot lie in that half-open band.

Two endpoints with the same upper label have a first common odd vertex:
the last odd vertex before that exit is uniquely determined by the label.
Their prefixes before the first common odd vertex are disjoint, and their
suffixes thereafter coincide. Initial even halvings have zero cost.
If their first ordinary meeting is even, its path to the first common
odd vertex has zero cost, so the same definition results.

At an odd vertex \(v\), removing its outgoing edge separates \(h(v)\)
sources from \(g(v)-h(v)\) sources in that exiting component. Exactly
\(2h(v)(g(v)-h(v))\) ordered pairs use that edge on one unshared arm.
Summing its cost proves

\[
Z=2\sum_v\omega(v)h(v)(g(v)-h(v)).                               \tag{1}
\]

A final common-stem vertex has \(h=g\) and contributes zero.
The total \(\omega\)-mass of all odd vertices below \(2^K\) is
\(1+(K-1)/2=(K+1)/2\). Each pair's disjoint prefixes use a subset
of those vertices. There are \(J-N_s\) off-diagonal ordered pairs, giving
the stated upper comparison with \(J\).

## 2. The first-meeting formula

Let \(s(v)\) indicate a source's odd part, let \(u\to v\) range over
incoming odd children in the complete exiting forest, and let \(\ell(v)\)
sum, over sources reaching \(v\), their distances before \(v\).
Then

\[
h(v)=s(v)+\sum_{u\to v}h(u),\qquad
\ell(v)=\sum_{u\to v}\bigl(\ell(u)+h(u)\omega(u)\bigr).
\]

Pairs first meeting at \(v\) either use different children or meet a
source at \(v\). Charging each arm's length in both pair orientations yields

\[
Z=2\sum_v\sum_{u\to v}
 (h(v)-h(u))\bigl(\ell(u)+h(u)\omega(u)\bigr).                     \tag{2}
\]

This is a second exact expansion of the same complete pair sum.
For \(A=128\), the three surviving endpoints \(41,55,62\) have odd
parts \(41,55,31\), common exit \(350\), and \(Z=5/8\).
The cut at \(55\) contributes \(2(1/32)\cdot1\cdot2=1/8\).
Its next odd vertex \(83\) has only the occupied child \(55\), and
is not a source. An immediate-sibling replacement would incorrectly
erase this contribution. Formula (2) instead carries the length through
\(83,125\) to the actual meeting at \(47\).

## 3. Short distances force ordinary integer spacing

Fix \(0<\eta\le1/4\), and put \(D=\lfloor2A\eta\rfloor\).
If \(d_A(b,c)\le\eta\), the two arms have at most \(D\) odd inputs
in total, since every cost is at least \(1/v>1/(2A)\).
For an incoming shortcut path to the common odd vertex \(v\),

\[
v=(3^k/2^t)bF_b,\qquad
F_b=\prod_{\text{odd inputs }n}\left(1+\frac1{3n}\right).
\]

Initial even halvings are included in \(t\). The logarithms of the two
products differ by at most \(\eta/3\). Therefore, for integers \(d,e\),

\[
\frac cb=\frac{3^d}{2^e}R,\qquad
|d|\le D,\qquad 1-\eta\le R\le(1-\eta)^{-1}.                     \tag{3}
\]

No bound on even-step counts is imposed. Because \(b,c\in[A/4,A/2)\),
the possible \(\kappa=3^d/2^e\) lie in
\(((1-\eta)/2,2/(1-\eta))\). Its endpoint ratio is at most
\(64/9<8\), so for fixed \(d\) there are at most three integers \(e\).
For fixed \(b,\kappa\), the possible integers \(c\) lie in

\[
[\kappa b(1-\eta),\kappa b/(1-\eta)]\cap[A/4,A/2).
\]

If this intersection is nonempty, \(\kappa b\le2A/3\).
The interval length is at most \(16A\eta/9<2A\eta\), hence it contains
at most \(1+2A\eta\) integers. There are exactly \(A/4\) possible \(b\)'s.
The total number of ordered pairs with distance at most \(\eta\) is thus
at most

\[
\frac{3A}{4}(2D+1)(1+2A\eta).
\]

This counts a superset of the actual surviving pairs. Its only spacing
input is that the starting values are ordinary integers. Every remaining
pair has distance greater than \(\eta\), so there are at most \(Z/\eta\)
of them. Using \(2D+1\le1+4A\eta\) proves the assertion.

Set \(t=(1+Z)^{1/3}\). If \(t\le A\), take \(\eta=t/(4A)\).
The two terms are at most \((9/4)At^2\) and \(4At^2\), respectively.
If \(t>A\), the trivial \(J\le(A/4)^2\) suffices. In both cases
\(J\le(25/4)A(1+Z)^{2/3}\).

## 4. Controls and the remaining tail

The same spacing proof works with \(3^d\) replaced by \(q^d\) for
\(3x-1\) and \(5x+1\). For the former,
\(|\log(1-1/(3n))|\le1/(3n-1)\le1/(2n)\); for the latter the
positive logarithm is at most \(1/(5n)\). These both give (3).
The graph formulas allow cycles as killed outcomes, and make no claim
that a finite quinary trace diverges.

All arms remain in (1) and (2). At \(A=2048\), the \(1082\) unordered
distinct pairs include \(313\) source-ancestry pairs. Of the \(1082\),
\(875\) have an arm longer than \(\lfloor\log_3(2A)\rfloor=7\), and
\(153\) have both arms longer. Discarding either population would change
the quantity. The exact value \(Z=88617/256\), and also
\(Z=815/64\) at \(A=512\), refutes the constant-one bound
\(Z\le A^{3/8}\) at those heights. No eventual unspecified constant
is refuted by these finite witnesses.
