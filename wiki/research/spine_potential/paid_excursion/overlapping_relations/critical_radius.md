---
name: research/spine_potential/paid_excursion/overlapping_relations/critical_radius
title: "Critical-radius source mass can escape"
desc: "Exact finite row correction does not restore source pairing in the critical-radius limit."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-30T02:38:52Z
---

# Critical-radius source mass can escape

***

For shortcut T(x)=x/2 at even x and (3x+1)/2 at odd x, fix one
positive integer m. Put X_n=T^(4n)(m), O_n equal to the number of odd steps
before time 4n, p_n=3^(O_(n+1)-O_n), and

    16X_(n+1)=p_n X_n+b_n,  Y_n=X_n/3^O_n,  g_n=b_n/3^O_(n+1).

The coefficient stopping time sigma(m) is the first u>=1 with 3^o_u<2^u.
A positive coefficient survivor means sigma(m)=infinity. Every local word,
state and endpoint below belongs to this same original.

At the critical radius r=1/16 the compactness tail argument in L12945 fails. Indeed on
a hypothetical survivor define a vector supported only at J by

    a^(J)_J=1/Y_J.

Its source pairing is 1 and its critical norm is

    16^(-J)/Y_J=1/Gamma_J<=1/m.

Every fixed carry row tends to zero, because

    0<=g_(i+J)/Y_J
      =b_(i+J)3^(O_J-O_(i+J+1))/X_J <=65/X_J ->0.

Here X_J->infinity follows from the distinct-state positive-survivor
argument. Yet every coefficient tends to zero coordinatewise. Source mass
has escaped to infinity; this sequence has no nonzero analytic limit.
This calculation refutes an extension of the compactness proof using only
critical norm and small fixed-row residuals. These vectors are approximate
annihilators, not exact finite carry relations.

The [[research/spine_potential/paid_excursion/overlapping_relations/failed_repairs|formal word and its exact real-boundary calculation]] define the control used below.

There is also a completely explicit local-data control using the formal
quadratic-growth word (all literal 3-multiplier carries retained), with real
initial value 1. It is not admitted as an ordinary positive orbit. At
J=8,16,32,64,120, the critical norms are approximately

    .35878, .33243, .31695, .30878, .30468,

whereas the r=17/256 norms are

    .58272, .87692, 2.20556, 14.9520, 439.8635.

The largest of the first four row residuals decreases from .009093 to
.00006537. The formal word has Gamma_J converging to a finite positive
limit, so the critical norm remains bounded while the strictly larger-radius
norm grows exponentially. No conclusion about admission of its coherent
2-adic source as an ordinary integer is drawn.

Exact finite row cancellation does not repair this critical-radius problem.
Here is the complete boundary calculation, not a proposed new target optimum.
For a fixed h, the infinite rows Y,g,shift(g),...,shift^(h-1)(g) are linearly
independent over Q: a relation without Y makes G rational, and a relation with
Y gives the nonzero recurrence polynomial from L11425, whose value at 1/16
is 1. Therefore some h+1 finite columns form an invertible rational matrix.
Correct a^(J) on just those columns to preserve source value 1 and kill its
first h residuals exactly. The right-hand side tends to zero, so the fixed
correction coefficients and their critical weighted norm tend to zero.
Clearing the finite rational coefficients after undoing the factors 3^O_j
gives an actual integer relation on an admitted original, if one is assumed.

Consequently, with L=lim Gamma_J in [m,infinity], the exact critical-norm
infimum at every fixed h is 1/L (interpreted as 0 when L=infinity). The lower
bound is simply 1=|sum a_jY_j|<=L sum |a_j|16^(-j); the corrected tail vectors
give the upper bound. Thus critical norm contains no growing-row obstruction
of the kind L12945 needs. This is a control on the replacement consumer, not an
upper bound on the original paid optimum or on a strictly larger-radius cost.

On the explicit formal growth word, G is nonrational without any admission
claim: rationality would make the literal block sequence eventually periodic
by the finite-projective-window argument in L11424, whereas
O_n/n -> log_3(16) is irrational. Also X_n=3^O_nY_n tends to infinity, and
L is finite by the inverse-square carry-mass bound. It therefore supplies a
concrete counterexample to the general analytic lemma with r=1/16, even when
every finite row is killed exactly. The exact correction test at h=6 gives
critical costs .72505, .42678, .35568, .32309 at J=16,32,64,120. The source is
exactly 1 and all six rows vanish as rational identities. At each fixed h,
larger J gives the proved limiting bound; no monotonicity is asserted.
Choosing J separately at every h can make the corrections arbitrarily small,
while the source still escapes. This is a formal-word counterexample, not a
positive ordinary Collatz counterexample.

Thus the strict radius is a real additional cost. Setting r=1/16 after
the estimates, or losing the original source in a weak limit, is not a repair.

[[theory/spine_potential/paid_excursion/L12951_critical_tight_source_consumer/_index|L12951 restores the source by uniform critical tightness]],
which the escaping examples lack. A fixed slowly diverging weight, or a
polynomial Hilbert weight with summable squared reciprocals, supplies that
tightness. Its native upper bound remains open; it is not a consequence of
the bare critical norm considered here.
