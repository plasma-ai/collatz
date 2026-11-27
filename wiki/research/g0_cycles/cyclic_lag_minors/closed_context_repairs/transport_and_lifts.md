---
name: research/g0_cycles/cyclic_lag_minors/closed_context_repairs/transport_and_lifts
desc: "Least-lift and moving-context recurrences, first-contraction height and the exact failures of sign and order shortcuts."
tags: []
sources: []
created: 2026-10-27T16:20:00Z
updated: 2026-10-27T16:20:00Z
---

# research/g0_cycles/cyclic_lag_minors/closed_context_repairs/transport_and_lifts

***

Use odd rows \(\mu x_i+c=2^{e_i}x_{i+1}\), with positive odd
\(\mu\ge3\), odd nonzero forcing \(c\), and \(e_i\ge1\). All numerical
examples below are reconstructed from their words by the shared evidence.
The general proofs are author-recorded, not independently reviewed.

## Two-period least lifts

For a positive unit multiplier-three word with \(K\) rows and total
\(A\), let \(D=2^A-3^K>0\), \(x_i=S_i/D=n_i/q\). Since
\(E_j\le A-K+j\),

\[
 S_i\le2^{A-K}(3^K-2^K)<2^{2A-K}.
\]

Thus every label is below \(M=2^{2A+1}\). Let \(\rho_i\) be the least
positive ordinary lift of two repetitions of the word from phase \(i\),
modulo \(M\). Exact valuations require the extra dyadic bit. If these
lifts close, uniqueness of the affine fixed point gives \(\rho_i=x_i\).
Conversely, an ordinary closed source is below \(M\) and is its least
lift. This is an equivalence for a fixed word, not a proof that every
nontrivial word is nonordinary.

For \(q>1\), put \(w_i=(n_i-q\rho_i)/M\in\mathbb Z\). Both positive
numbers \(x_i,\rho_i\) lie below \(M\), and the first is nonintegral,
so \(0<|w_i|<q\). Since \(q\) is prime to six,

\[
 N(x_i-\rho_i)=\operatorname{core}_6(w_i)/q<1.
\]

The nonzero conclusion depends on \(q>1\); this cannot be assumed to
exclude a hypothetical ordinary source. The auxiliary polynomial has
coefficient height up to \(M\), with homogeneous representation

\[
 x_i-c\rho_i=(1+3\rho_i)x_i-2^{e_i}\rho_i x_{i+1}.
\]

Its raw degree is one, its largest coefficient is at most
\(1+M\max(3,2^{e_i})\), and literal offset clearing multiplies its value
by \(q\). It is not automatically one minor of a prescribed small family.

## Full-period carries and a sign counterexample

For a period modulus \(M\) and exact lifts \(\rho_i\), define

\[
 j_i=(\mu\rho_i+c-2^{e_i}\rho_{i+1})/M,\qquad
 w_i=(n_i-q\rho_i)/M.
\]

The difference of the rational row and the lifted row gives exactly
\(2^{e_i}w_{i+1}=\mu w_i+qj_i\), including the closing seam.
The zero state is not excluded by this identity. An ordinary closed source
whose labels are the chosen lifts has \(w=j=0\).

The assertion that all one-period defects are negative is false even for
a positive primitive rational cycle above one. The word

\[
 (4,1,1,1,1,2,2,1,2,1,1,2,1,1,1,2,3)
\]

has \(K=17,A=27,D=q=5077565\),
\(x_0=1106233681/5077565\), and
\(\min x_i=207736163/5077565>1\). The nonconstant prime-length word is
primitive. Its ordinary open lift 165 ends at 167. At phase zero the
one-period least lift is 165 and \(w_0=1\); other defects are negative.
A short-word search through length six finds no such positive defect,
which demonstrates the limit of that finite search.

## Moving a two-sided context

Fix \(h\ge0,l\ge1\). At phase \(k\), let \(C_p,E_p\) be the unit
translation and exponent sum of its \(h\) past rows, and \(C_f,F_k\)
those of its \(l\) future rows. The full ordinary designated class has
modulus \(\Delta_k=\mu^h2^{F_k+1}\) and residues

\[
 m\equiv cC_p2^{-E_p}\pmod{\mu^h},\qquad
 m\equiv(2^{F_k}-cC_f)\mu^{-l}\pmod{2^{F_k+1}}.
\]

This follows from backward integrality for the past and an odd terminal
label for the future. Every intervening row is then integral and odd,
so the specified exponents are exact. Choose \(0<r_k<\Delta_k\), and put

\[
 G_k=\mu^h2^{F_k-e_k+1},\quad
 j_k=\frac{(\mu r_k+c)/2^{e_k}-r_{k+1}}{G_k},\quad
 t_k=(x_k-r_k)/\Delta_k.
\]

The two overlapping contexts imply \(j_k\in\mathbb Z\): the difference
has the future modulus \(2^{F_k-e_k+1}\), and the transported past
contains the new last \(h\) past rows. Moreover
\(\Delta_{k+1}=2^{e_{k+l}}G_k\) and
\((\mu/2^{e_k})\Delta_k=\mu G_k\). Subtracting the residue row yields

\[
 2^{e_{k+l}}t_{k+1}=\mu t_k+j_k.
\]

At \(c=1\) the least-positive-representative bounds give
\(-2^{e_{k+l}}<j_k<\mu\). Both overlap indices have been retained.
For every control, the homogeneous pair based on the unit-forcing residue
\(r_{\rm unit}\) is

\[
 f(x_k)=\frac{(1+\mu r_{\rm unit})x_k
                   -2^{e_k}r_{\rm unit}x_{k+1}}{\Delta_k}
        =\frac{x_k-cr_{\rm unit}}{\Delta_k},\qquad f+c.
\]

Literal clearing gives \(qf,q(f+1)\) from a unit source. No nonzero
ordinary value has subunit norm. Positive, negative and zero carries all
occur on the rational control. Ordinary offset-five, native \(3x-1\)
through 17, and native \(5x+1\) through 13 have zero carries throughout
at \((h,l)=(2,2)\). A sign-definite contraction is not supplied.

## A minimum-sensitive first contraction

On a positive unit cycle rooted at its minimum \(m\), there is a first
prefix of length \(j\) whose multiplier is contracting:
\(2^B>3^j\). Indeed the full positive cycle has positive \(D\).
If its translation is \(S\), the actual later label satisfies

\[
 x_j=(3^jm+S)/2^B\ge m,\qquad
 m\le H=S/(2^B-3^j).
\]

This is a genuine source-conditioned upper height. Let \(r\) be the least
positive ordinary lift of this prefix modulo \(2^{B+1}\). The inequality
\(r>H\) would exclude the source. On the 306-state control, the first
contracting prefix from its minimum has length 306, so this upper bound
arrives only at the closing seam.

A uniform inequality \(r>H\) for all first-contracting words with
\(H\ge3\) is **open here**. It would additionally settle a coefficient-stopping
assertion for nonclosed ordinary prefixes; that stronger
quantifier is not justified by the closed-source target. The analogous
shortcut issue appears as Conjecture 2.9 and its loop discussion in
[[../library/terras_1976_stopping_time_problem/_index|Terras's stopping-time
paper]]. This is contextual attribution, not an imported theorem or a
premise from an unrefereed later source. Exact finite tests cover 1281
first-contracting words through length twelve and 99999 odd starting
labels below 200001; they prove no uniform separation.

The simplest order repair is false. Moving one exponent from position
\(i+1\) to \(i\), while keeping the total weight, changes the translation by
\(\Delta S=3^{j-2-i}2^{E_{i+1}}>0\), but changes the least residue by
\(-\Delta S\,3^{-j}\) modulo \(2^{B+1}\). Modular wrapping permits both
signs in the ratio \(r(2^B-3^j)/S\):

| word transfer | S | D | least residue | ratio |
| --- | --- | --- | --- | --- |
| (1,1,3) to (1,2,2) | 19 to 23 | 5 | 55 to 43 | 275/19 to 215/23, decreasing |
| (1,1,1,1,4) to (1,1,1,2,3) | 211 to 227 | 13 | 95 to 175 | 1235/211 to 2275/227, increasing |

A wrap-aware closed-source estimate remains possible, but neither
monotonicity direction can be used without extra hypotheses.

## Realization floors do not forbid closed-source height bounds

A certificate sound on ordinary local realizations cannot exclude an
ordinary realization in its own class. All side conditions, including a
designated minimum, must remain in that class. This is a local ceiling;
it does not prohibit the implication

\[
 \text{closed source}\Longrightarrow m\le H,
 \qquad\text{its certified context}\Longrightarrow m>H.
\]

A calibration is the one-run family \(W=(1^{K-1},b)\), \(D>0\).
Ordinariness of its increasing run gives \(m+1=2^Kt\), \(t\ge1\).
Closure then gives \(Dt=2^{b-1}-1\). For \(1\le K<65536\), exact
arithmetic at the least contracting \(b\) leaves only \((K,b)=(1,2)\)
under the necessary condition \(D<2^{b-1}\). Increasing \(b\) only
increases \(D-2^{b-1}\). For \(K=1,b>2\), the ordinary fixed point is
\(1/(2^b-3)<1\), so it is not a positive integer.
For \(K\ge65536\), **assuming** the full L2921 bound,
\(m<(2^{18433}/3)K^{17/3}\le2^{18433+K/2}/3<2^{K-1}\), because
\(K^{12}\le2^K\) there. This contradicts \(m\ge2^K-1\).
It is a restricted calibration, not a new uniform result or a novelty
claim. The two-block repair and its precise remaining cover obligation
are in [[theory/g0_cycles/L2956_repeated_expanding_contexts/_index|L2956]].

**Standing of the gaps.** Local realization soundness and the displayed
transport identities are proved. A ban on every selected-minor proof is
unproved, the all-negative-defect and monotone-order premises are false,
and the positive unit closed-source separation remains unknown.
