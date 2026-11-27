---
name: research/g0_cycles/nonaffine_words/quotient_images/component_repairs
desc: "Seven-normalizer failure, the pointwise product obstruction and the finite context-state repair with exact rejected words."
tags: []
sources: []
created: 2026-10-27T19:33:11Z
updated: 2026-10-27T19:33:11Z
---

# research/g0_cycles/nonaffine_words/quotient_images/component_repairs

***

## Seven-normalizer inverse fold — conditional construction, incomplete integrality

The first tested dictionary was

    (2) -> (2),
    (1,1,(2,1)^(r-1),3) -> (1,2)^r(2),   r>=1,

with boundary map (9x-2)/7. Direct return identities close the target.
On its source language, each positive block peak Z maps to a target
peak (6Z-7)/7. Intervening exponent-two runs decrease from that block's
exit, giving strict global maximum descent. At a block's source index j, its target phase is
(9X_j-2)/7 for j=0, (9X_j-4)/7 for odd j, and
(9X_j-7)/14 for positive even j. These literal identities give the
quotient rows tested in the evidence. Ordinary integrality follows
if 7 does not divide the *full* D, or if one boundary X is 1 modulo 7.
The latter condition propagates to every block boundary. Full ordinary
closure alone was not shown to supply it.

The exact control formed from r=(1,2) has source word
(1,1,3,1,1,2,1,3), D=1631, source denominator 233 and target denominator
1631. Multiplying by 233 gives an integer 3x+233 source of maximum
4741, but the prescribed target has denominator seven and maximum
26815/7. The residues fail the quotient congruence. Thus ordinary-shaped
integer input under changed forcing, a lower maximum and a reduced
source denominator coprime to seven do not suffice. This is not a
counterexample on unit ordinary sources. The displayed formulas and witness are checked by
`evidence/util/seven_fold.py` through the owning evidence entry point.

Post-mortem: the inverse fold introduced an actual prime obstruction.
The [[theory/g0_cycles/L2801_four_state_closure_component/_index|four-state construction]] uses only denominator-six states, so full
ordinary closure settles integrality without any seven-normalizer premise.

## All-phase pointwise contraction — impossible at unchanged counts

A first denominator-six state repair required 0<Y_i<X_i at every
aligned phase. Such a positive same-(K,A) pair cannot exist, irrespective
of integrality:

    2^A=product_i(3+1/X_i),
    2^A=product_i(3+1/Y_i),

and every factor of the second product would be strictly larger.
This proves the failure of that attempted guard, rather than merely
recording a negative search. The preliminary graph in
`evidence/util/contracting_states.py` had 414 states and 902 edges and found no
admissible positive retained source. Its claimed unit coverage must not
be revived by increasing its constant bounds.

The repair permits some phases to grow and compares them to later source
peaks. Several target phases can use the same source peak, so the product
obstruction does not apply. The A state of the new four-state dictionary
is exactly such a growing phase.

## General finite context graph — a supplier on its accepted language

For discovery, use states (a,b) with -2<=a<=2, -128<=b<=128 and

    H_(a,b)(x) = (7*2^max(a,0) x+b)/(9*2^max(-a,0)).

Keep states positive for x>=3 and with the necessary ordinary parity
(b even at a=0, b odd otherwise). For source exponent e and target
exponent f=a+e-a'>=1, include the edge when

    beta'=(3beta+1-alpha)/2^f

equals the next state's constant term. This gives 414 states and 1175
edges for source exponents 1 through 12. At each source index require
one of the next at most six actual source-prefix maps F(x)=A x+B to
satisfy A>=alpha and 3(A-alpha)+B-beta>0. A closed state walk then
proves positivity, the literal closed target, ordinary integrality,
nontriviality through A<2K, and strict global maximum exactly as above.

Besides U_12, it accepts the old G_7 terminal-four control and the word
(1,1,3), whose output is a rotation of (1,2,2). The latter's three states
are (0,40),(-1,61),(-2,97); their context lengths are 2,1,3. Thus the
same-count image may raise the minimum while lowering the maximum.

The graph rejects the seven-normalizer mixed control, the denominator
14303 rank minimum, the forcing-295 normalized source, and the new U_12
target. These failures survive both increasing the lookahead to one
whole source lap and enlarging the state range to -3<=a<=3,
-256<=b<=256. `evidence/util/context_states.py` replays every stated rejection,
including the constructed target, in both graph sizes and context lengths.
Their source minima are respectively 1663/233, 1152985/14303,
977/295 and 17269355/2428309, all greater than three. Hence positivity
alone does not imply recognition by either finite graph. These are
rational controls, not refutations of ordinary-only coverage.
