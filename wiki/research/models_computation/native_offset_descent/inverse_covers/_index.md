---
name: research/models_computation/native_offset_descent/inverse_covers
title: "Closed inverse covers and the integer-source gap"
desc: "Complete parametric inverse constructors and a fixed-state mixed-run extension, with rational minimax, local-peak and resonant-integrality boundaries."
tags: []
sources: []
created: 2026-10-28T10:30:00Z
updated: 2026-10-28T14:05:01Z
---

# Closed inverse covers and the integer-source gap

[[research/models_computation/native_offset_descent/_index|..]]

[[research/models_computation/native_offset_descent/inverse_covers/evidence/_index|evidence/]]: Exact native word identities, fixed-state peeling certificates, complete height witnesses, mechanical minima, finite integer peaks and additive controls.

[[research/models_computation/native_offset_descent/inverse_covers/limits|limits]]: Rational minimax, finite balanced integer peaks, shadow congruences, incompatible state scales, and an ordinary additive control isolate the remaining global input.

***

The target is exclusion of positive ordinary nonterminal $3x+1$ cycles.
The strategy chooses a hypothetical cycle of globally least whole maximum
$M=\max_i(3x_i+1)$ and constructs a smaller ordinary nonterminal cycle.
Its hardest open link is a source-dependent global cover selector,
including the integral residue of its inverse cuts. The target is open.

## End-to-end sketch

1. **Held:** a nonterminal ordinary source has $3^n<2^E<4^n$.
   It has $n\geq3$, since the open interval contains no exponent for
   $n=1,2$. Its $D=2^E-3^n$ exceeds one: $D=1$ would give
   $2^E=3^n+1$, impossible modulo eight for $n\geq3$ and $E>n$.
2. **Held on specified domains:** the
   [[research/models_computation/native_offset_descent/global_peak/_index|P/Q and R/Q constructions]]
   and the offset dictionaries give native ordinary targets with strict
   full-height bounds. They do not cover an arbitrary source.
3. **Held:**
   [[theory/models_computation/L9693_parametric_native_inverse_descent/_index|L9693 gives a complete four-rule family]]
   for $A=PQ$, $B=A^kQ$, $L=A^rB$, $H=AB$, under
   $F_A'=a>1$ and $F_A'F_B'=ac<1$. Every mixed positive closed
   preimage word has a same-type image with greater whole maximum.
   Thus an image with a supplied closed ordinary inverse gives strict
   descent. All four rules, including LL, are positive words.
4. **Held, conditional arithmetic:** if C is the reduced numerator of
   $a^2c^2(1+\cdots+a^{r-2})-ac+1$, inverse coefficients are
   integers divided by C. A decoded cut has denominator dividing both
   C and its full decoded conductor. Coprimality suffices; in resonance
   the exact inverse cut must be integral. For a parse consuming p
   source laps the conductor is $2^{pE}-3^{pn}$.
5. **Held:**
   [[theory/models_computation/L9694_fixed_state_mixed_run_descent/_index|L9694 enlarges one image language with a single fixed pair of states]].
   For $A=(1,2)$ and $B=(1,2,2)$ it allows $H=AB$ and every
   $L_j=A^jB$ with $j=2,3,4$ in one closed cover. Its full inverse
   height bound is strict throughout the positive mixed domain.
   Longer single-B runs do not decode for these same maps.
6. **Open:** every globally least ordinary source must have an admissible
   closed inverse cover in this family or another compatible family,
   with its inverse integral, or admit a complementary construction.
   Neither an all-parameter constructor on a block alphabet nor a
   rational example supplies this universal assertion. No theorem makes
   the target renew in the same image language.
7. **Held if step 6 is supplied:** type preservation keeps $E<2n$, so
   the ordinary target is nonterminal. Its strictly smaller complete
   maximum contradicts minimality. Conversely cycle exclusion makes
   a universal supplier vacuous. The supplier is P-equivalent, not a
   known weaker keystone. Excluding divergence remains separate.

The exceptional-order branch is parallel:
[[theory/models_computation/L9683_exceptional_native_order_criteria/_index|L9683 supplies divisor/order criteria]]
and [[theory/models_computation/L9690_odd_order_valuation_filter/_index|L9690 supplies an odd-order valuation restriction]].
Full classification, ordinary-source forcing and a successful native
consumer are still open. None is inferred from the inverse family.

## Why the inverse direction is useful

A complete forward constructor can increase height everywhere on its
positive domain. Its literal word images nevertheless provide exact
decoders for strict descent in the other direction. This shifts the
question from an unspecified positive representation to two identifiable
inputs: a closed image parse and its integral inverse residue.

For the fixed mixed-run states,

$$
G_0(y)=\frac{69984y+43027}{62377},\qquad
G_1(y)=\frac{52488y+48859}{62377},\qquad
62377=7^2\cdot19\cdot67.
$$

For type $(n,E)$, coprimality with its conductor is exactly the three
conditions

$$
2E-n\not\equiv0\pmod6,\quad
E-13n\not\equiv0\pmod{18},\quad
E-39n\not\equiv0\pmod{66}.
$$

Indeed three has order six modulo seven and $2=3^2$ there;
two has orders 18 and 66 modulo 19 and 67, with $3=2^{13}$ and
$3=2^{39}$ respectively. These are sufficient selector tests, not a
proof that one of the permitted types or integral residues occurs.

## The next mathematical object

Keep a globally compatible scale for the affine cut states. For a
candidate edge solve $F_tH_s=H_{s'}F_c$, force its type by its slope,
and run exact positive-numerator peeling. Retain the edge only after
every decoded phase is charged to a valid whole source maximum and
its inverse denominator is known. The mixed-run rules are a successful
test of this mechanism: they accept image words containing three
consecutive twos or an exponent three, outside the base image language.

The unresolved task is to derive such a closed graph from one arbitrary
ordinary source, or to exclude its complement using full integer
closure. Different independent r-state maps cannot simply be spliced;
their slope ratio may contain other primes. Extra return words or new
states must respect the same global coefficient constraints. The
[[research/models_computation/native_offset_descent/inverse_covers/limits|failed repairs and exact scope boundaries]]
identify what these extensions must overcome.

The complementary
[[research/models_computation/native_offset_descent/closed_decoders/_index|delayed integral construction]]
uses a different alphabet, $A=(1,2),B=(1,2,4)$, and an ordinary cut
lattice to remove its odd-prime condition on an unbounded covered
language. Its
[[research/models_computation/native_offset_descent/closed_decoders/arithmetic_limits|denominator and quotient-residue analysis]]
also states precisely why a fixed rational height floor or p-integrality
below a resonance prime cannot replace the actual inverse residue here.

All four supporting claims L9691--L9694 are author-recorded tier 0.
The [[research/models_computation/native_offset_descent/inverse_covers/evidence/_index|evidence is exact and self-contained]],
but neither independent review nor a universal coverage theorem is
asserted.
