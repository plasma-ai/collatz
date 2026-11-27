---
name: research/models_computation/source_arithmetic_tools/logarithms/arc_quantifiers
title: "Pointwise rational-power arcs and ordinary carry rows"
desc: "The exact open-arc dictionary, its missing uniform margin, and a native positive-original counterexample to an omitted carry constant."
tags: []
sources: []
created: 2026-10-30T01:06:39Z
updated: 2026-10-30T01:06:39Z
---

# Pointwise rational-power arcs and ordinary carry rows

***

Let p>q>1 be coprime, R=p-q and r=p/q. The arc dictionary uses pointwise strict inequalities. For an
infinite positive integral binary path put beta=q/p and

    f_n=(1-beta) sum_(k>=0) e_(n+k) beta^k,
    zeta=lim y_n beta^n/q, x_n=(y_n+e_n)/q.

Then x_n is integral and

    delta_n=zeta r^n-x_n=(f_n-e_n)/q=(f_(n+1)-e_n)/p.

A constant binary tail would force y_m=0 or -1 by divisibility by every
q-power. Thus 0<f_n<1, and the sign of delta_n determines e_n; in particular
|delta_n|<1/p at every n. Conversely, round zeta r^n to x_n, set
e_n=[delta_n<0], and use the four sign cases in

    qx_(n+1)-p x_n=p delta_n-q delta_(n+1).

The right side is an integer strictly between -2 and 2. Same signs force
zero; opposite strict signs force the respective +/-1. Cases containing a
zero satisfy the same identity or are impossible. Hence it equals
e_(n+1)-e_n and y_n=qx_n-e_n obeys the original recurrence. Positive zeta
makes y_n tend to infinity. Also y_0 cannot be negative: x_0>=0, and x_0=0
would give y_0=0 and an identically zero path. Therefore y_0>0. Invariance of
y modulo R follows from gcd(q,R)=1.

The all-class termination statement is consequently equivalent to

    for every zeta>0, there exists n>=0 with ||zeta r^n|| >= 1/p.    (A*)

The native statement restricts to the corresponding class y_0=-9 mod115.

## The uniformity gap

Replacing (A*) by sup_n ||zeta r^n||>=1/p or
limsup>=1/p loses information. These weaker assertions follow from (A*) but the converse does not follow from
the dictionary: all values can be strictly below 1/p and approach it.
The logical interchange is false, as the elementary sequence
(1-1/(n+2))/p shows. This sequence is a logical countermodel, not asserted
to be a rational-power orbit. The claimed reverse implications for the
actual rational powers are unproved here, not refuted by that countermodel.

There is an exact description of the missing uniformity. For a non-eventually
constant binary word, unbounded lengths of constant runs imply
limsup |delta_n|=1/p: immediately before a run of length L, the magnitude is
at least (1-beta^L)/p. Conversely, a bound L on every run leaves every f_n
between (1-beta)beta^L and 1-(1-beta)beta^L, and gives a uniform strict gap.
Thus an assertion that each ceiling-3/2 source gives sup<1/3
would need a uniform run-length bound. What is proved is pointwise <1/3.
This still refutes any universal pointwise arc exclusion at p/q=3/2.

[[../library/dubickas_2009_powers_small_interval/_index|Dubickas's journal Theorem 1 supplies the width comparison]]: it excludes each
closed torus arc of length 1/p when 1<q<p<q^2. It does not exclude the
open arc of length 2/p required by (A*). This statement-level comparison
uses the source card's stated read scope; it imports no source proof and
makes no claim about every published method. The pointwise statement is
the retained equivalence; the weaker replacements do not acquire its warrant.

## The ordinary carry correction

Equal length-m factors of s_n=e_(n+1)-e_n do give

    q^m | x_j-x_i, provided x_j-x_i is nonzero.

For the native ratio the x_n are strictly increasing; for general p>q this
holds eventually, and it is enough to take m large in the repeat argument.
At 3/2 and source 1, x_0,x_1,x_2 are 1,1,2, so blanket strict increase
from index zero is false.

Calling this literally the norm-two centered y-row loses a correction. Equal
carry factors mean e_(j+t)-e_(i+t)=c throughout the two blocks. Either c=0,
or both binary blocks are constant and opposite. The ordinary row is

    q(x_j-x_i)=y_j-y_i+c,

and only c=0 is the uncorrected two-term y-row. Exact native counterexample:
word 000111, y_0=271694121926656, original n=85052072950951. Carries at
positions 0,1 and 3,4 are both 0,0, but y_3-y_0=1587262066262015 is
-1 mod128, while x_3-x_0=12400484892672 is divisible by128^2. The +1
restores the full ordinary identity. The carry repeat argument survives, with this ordinary constant correction paid.

Binary real coding has the following limited scope:
every word supplies real candidates and bounded errors, while common
integrality is an extra condition. It does not supply an ordinary source.

The [[theory/models_computation/L11246_periodic_inverse_square_ideal/evidence/_index|exact carry and sign checks]] retain the positive ordinary fixture. The pointwise derivation is author-recorded; no strict supremum bound for actual rational powers is asserted.
