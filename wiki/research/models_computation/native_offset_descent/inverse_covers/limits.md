---
name: research/models_computation/native_offset_descent/inverse_covers/limits
title: "Exact limits of local and inverse-cover repairs"
desc: "Rational minimax, finite balanced integer peaks, shadow congruences, incompatible state scales, and an ordinary additive control isolate the remaining global input."
tags: []
sources: []
created: 2026-10-28T10:30:00Z
updated: 2026-10-28T10:30:00Z
---

# Exact limits of local and inverse-cover repairs

***

These limitations concern links in the
[[research/models_computation/native_offset_descent/inverse_covers/_index|least-whole-height construction]],
not the truth of the ordinary cycle-exclusion target.

## Mechanical minima and local peaks

[[theory/models_computation/L9691_mechanical_whole_height_minimax/_index|L9691 proves the mechanical whole-height minimum at every positive type]],
unchanged under any multiplication of that type. Arbitrarily high
mechanical rational cycles therefore obstruct a strict height certificate
that uses only a fixed lower threshold on labels. They need not be the
only words where a proposed constructor fails.

[[theory/g0_cycles/L375_c1_kernel/_index|L375 supplies the separate integer exclusion for mechanical cycles]]
in the slope range [1,2]. It excludes the entire closed mechanical word;
it does not exclude a mechanical factor near a peak of a different cycle.
In fact [[theory/models_computation/L9692_balanced_finite_integer_peaks/_index|L9692 gives arbitrary finite balanced neighborhoods with a strict ordinary interior peak]].
Thus fixed-radius balance plus ordinary local valuations cannot carry
the missing global exclusion. A restriction depending on the entire
cycle or a proved height-dependent bound would be additional input.

## What periodic shadow congruences do supply

Let a positive rational native cycle u have type $(m,B)$, multiplier
$\lambda=3^m/2^B<1$, and a reduced cut $N/q$ with $q>1$.
On an exact ordinary path of k copies of u,

$$
y_j-N/q=\lambda^j(y_0-N/q).
$$

Putting $d_j=qy_j-N$ gives $2^{kB}d_k=3^{km}d_0$.
All cuts and N are odd, so $d_k$ is even, and therefore

$$
2^{kB+1}\mid d_0\ne0,\qquad
|y_0-N/q|\geq 2^{kB+1}/q.
$$

If $2^{kB+1}>N$, positivity rules out a negative $d_0$, so the lap
cuts decrease. Every phase in lap j is its template value plus a
positive coefficient times $\lambda^j(y_0-N/q)$. Thus full lap
maxima are strictly monotone whenever the discrepancy is nonzero,
even for rational paths. Integrality excludes exact agreement with
the nonintegral template; it does not create this monotonicity.

More generally, suppose an ordinary cut y and a rational template cut
$N/q$ share K incoming exponents and an outgoing word of exponent
sum A, with the template denominator q coprime to six. Subtracting
the outgoing affine identities gives $2^{A+1}\mid qy-N$.
Subtracting the incoming identities gives $3^K\mid qy-N$.
Consequently

$$
2^{A+1}3^K\mid qy-N.
$$

For $q>1$ this discrepancy is nonzero. These are useful lower bounds
on the discrepancy, but no upper bound on y follows. A peak strictly
inside repeated template laps is already incompatible with strict lap
monotonicity. Extending that observation to nonperiodic balanced windows
would contradict L9692 unless additional global information is supplied.

## Resonant inverse integrality

The reduced denominator is the same at every phase of a rational native
cycle, because it is coprime to six. Changing the phase or repeating the
same decoded cycle cannot turn a nonintegral inverse into an integer one.

A precise additive control shows why source integrality alone is not
an affine substitute for the inverse condition. Take the base r=2
preimage word $LHLHLHH$, with type $(41,65)$. Its rational image has
reduced denominator $q=22131145802542991$, while its preimage has
denominator $19q$. Scale all labels and the additive constant by q.
The result is an ordinary native $3x+q$ source cycle beginning at
22785830751654908597, with whole maximum 119444969575286714204.
Its affine inverse begins at $364625035073295549935/19$ and has
whole maximum $2151697705832850830036/19$. Every inverse phase has
denominator 19. Height strictly decreases but ordinary integrality fails.
The [[research/models_computation/native_offset_descent/inverse_covers/evidence/_index|evidence reconstructs and checks both complete cycles]].

This is not a counterexample for an ordinary $3x+1$ source. It refutes
automatic inverse integrality as a general affine argument, and identifies
the residue condition that must use offset one if it is to distinguish
the control. No all-source resonance theorem is proved here.

## Incompatible scales and identity-boundary patches

For affine states of slopes $\mu_s$, a positive-word identity implies

$$
\mu_{s'}/\mu_s
=3^{n_{\mathrm{out}}-n_{\mathrm{in}}}
 2^{E_{\mathrm{in}}-E_{\mathrm{out}}}.
$$

Thus any two states connected by a path have slope ratio supported on
two and three. For $A=(1,2)$, $B=(1,2,2)$, the independent r=3 and
r=2 state-zero slopes have ratio

$$
1030457/1060409=1030457/(17\cdot62377),
$$

which fails that condition. They cannot simply be installed as states
of one connected affine decoder. The fixed-state mixed-run construction
avoids this obstruction by keeping both state maps unchanged.

Nor can a nontrivial positive-word patch retain identical coordinates
at both of its boundaries. If $F_u=F_v$, equality of slopes forces
the same type, and equality of constants plus unique numerator peeling
forces $u=v$. At an ordinary cut, native determinism also forces the
continuation. A useful new cycle needs a globally nontrivial cut map.

For the fixed states, the extension $A^uB^v$ was tested for
$1\leq u\leq8$, $1\leq v\leq5$. Twenty-five blocks send
$319/13$ above itself. Positive peeling for both states followed by
comparison of all production envelopes on $x>319/13$ admits only
$(u,v)=(2,1),(3,1),(4,1)$. The exact finite check is retained in the
evidence entry point. It neither excludes unbounded multiple-B words
nor new compatible states. The larger source-dependent selector is open.

## Controls and consequence

The positive-offset height argument uses expanding A and contracting H
on positive labels. The recorded positive $3x-1$ cycles have the
opposite conductor sign on their words. The particular mixed-run words
have $E<2n$ and cannot support a positive $5x+1$ cycle, which requires
$2^E>5^n$. Terminal repetitions contain no expanding A and have equal
height. The general parametric construction can be expressed for other
odd coefficients too; its algebra is not a coefficient-three exclusion
principle by itself.

Both signed native cycles, the $5x+1$ cycles through 13 and 17,
the native 33-to-17 descent, terminal repetitions, and the two
matched-width rational height directions are retained as complete
controls. A smaller anchor alone does not lower whole height: the
$1469/1319\to697/1319$ example increases its maximum from
$14444/1319$ to $27980/1319$; the separate 6005-denominator example
decreases it from $141728/6005$ to $107492/6005$.

The surviving route uses actual closed inverse words with complete
height control. Coverage and the inverse's ordinary residue remain
the missing inputs. No failed finite search supplies their negation,
and no successful rational example supplies an ordinary source.
