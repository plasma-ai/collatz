---
name: theory/spine_potential/L10512_binary_polynomial_clearing_obstruction/_proof
title: "Polynomial clearing cannot make aperiodic binary coefficients decay \u2014 proof"
desc: "Reduction modulo a prime rules out coefficient decay after a nonzero polynomial multiplier, for aperiodic binary series and their affine state series."
tags: []
sources: []
created: 2026-10-28T22:50:00Z
updated: 2026-10-28T22:50:00Z
---

# Polynomial clearing cannot make aperiodic binary coefficients decay — proof

***

Suppose the coefficients of $DF$ tended to zero. Multiply $D$ by
a fixed scalar to make its coefficients integral with at least one
unit. Reduction modulo the maximal ideal then makes
$\overline D\,\overline F$ a polynomial, with
$\overline D\ne0$. Remove any initial power of $z$ from
$\overline D$. Its nonzero constant coefficient gives a recurrence
determining each sufficiently late binary digit from finitely many
previous digits over the finite residue field. The finite-state
recurrence is eventually periodic. As 0 and 1 remain distinct in
every residue field, the original literal word is eventually
periodic too, a contradiction.

If $DY$ had decaying coefficients, multiply it by $128-243z$ and
subtract the polynomial $128y_0D$. The result $115zDF$ would have
decaying coefficients. Division by the fixed nonzero scalar 115
and a shift preserve decay, contradicting the first clause. This
includes primes 5 and 23; no unit assumption on 115 is needed.

The result rules out this polynomial-multiplier repair. It does not
prove analytic continuation, and imports no meromorphic rationality
criterion as a stopping theorem for GE_bin.
