---
name: theory/g0_cycles/shifted_gcd/L11915_fixed_prime_filter_control/_proof
title: "Proof: A complete word passing every fixed-offset prime filter"
desc: "One primitive positive rational word passes the full valuation tests at all five primes of C but has a nonordinary phase."
tags: []
sources: []
created: 2026-10-29T13:25:00Z
updated: 2026-10-29T13:25:00Z
---

# Proof: A complete word passing every fixed-offset prime filter

***

Use the conventions on the [claim page](_index.md).


## Complete word and local valuations

The two nonempty constant blocks make w primitive: a proper repetition
would repeat its two cyclic changes. Put alpha=a/b and beta=3a/(2b).
Exact integer comparisons give 3/4<alpha<4/5, 9/8<beta<6/5,
and alpha*beta<24/25, proving positive closure.

For each certified prime p dividing C, modular binary powering of the
affine maps (alpha,1) and (beta,1) modulo p^3 gives

\[
v_p(1-(\alpha\beta)^E)=2,\qquad
v_p\left(\beta^E\sum_{j=0}^{E-1}\alpha^j+
                    \sum_{j=0}^{E-1}\beta^j\right)=2.
\]

These quantities are D/Q and S/Q respectively; Q is a p-adic unit.
The exact E, five moduli, residues and nonzero quotients by p^2
are recomputed by the shared evidence. It is a finite exact modular
calculation for one completely specified word, without expanding E
letters. It proves the displayed valuations and gcd(d0,C)=1.

## A noninteger phase

Solving for the phase y just after the A block gives

\[
\frac yC=
\frac{\alpha^E(\beta^E-1)/(\beta-1)
                 +(1-\alpha^E)/(1-\alpha)}
     {1-(\alpha\beta)^E}.
\]

The first numerator summand is less than (24/25)*8=192/25;
the second is less than five. The denominator exceeds 1/25.
Consequently y<317C<512C<2^422; the last inequality is exact
integer arithmetic for the stated C.

Every fixed rational phase of a positive-closing word has denominator
prime to six. In the expansion of its S, the first summand has unique
least dyadic valuation, namely 422+x for its first letter x; since
C and D are odd, this is also the phase's exact dyadic valuation.
A positive integer phase would therefore be at least 2^422, contradicting
the displayed bound. The word is nonordinary despite passing every
prime-power test supported on C. Primes outside C remain essential.

## Scope

The same whole word supplies all five local tests; these are not five
independent lifts. It fails the ordinary high-source condition and
therefore refutes only the sufficiency of those local prime filters.
It does not refute their combination with an additional ordinary-source
selection theorem. No native 3x-1 or 5x+1 exclusion is asserted.
