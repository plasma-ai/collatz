---
name: bennett_2001_pillai_exponential_equations
title: "Bennett (2001): On Some Exponential Equations of S. S. Pillai"
desc: |
  Bennett (2001): Pillai's equation a^x - b^y = c has at most two solutions
  in positive integers x, y for fixed a, b >= 2 and nonzero c, with explicit
  one-solution ranges for large c, small c and prime a.
tags: []
sources: []
license: reserved
created: 2026-07-23T19:53:05Z
updated: 2026-10-28T08:57:57Z
---

# Bennett (2001): On Some Exponential Equations of S. S. Pillai

[[_index|..]]

***

## Source

The copy's URL and retrieval date were not recorded. The copy read was
`bennett_2001_pillai_exponential_equations.pdf`
(215,727 bytes). Page 1 prints "©Canadian Mathematical Society 2001."; no
license is stated.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Digest and reading status

Michael A. Bennett, *On Some Exponential Equations of S. S. Pillai*,
Canad. J. Math. 53 (2001) 897-922 (the journal typesetting, 26 pp.;
printed pages 897-922 are file pages 1-26). Results on Pillai's
equation a^x - b^y = c for fixed a, b >= 2: at most two solutions in
positive integers x, y for nonzero c (Theorem 1.1, page 898), at most
one when c >= b^{2a^2 log a}, or c >= b^a for a prime (Theorem 1.3,
page 899), and at most one for 1 <= c <= 100 outside ten listed triples
(Theorem 1.5, page 899), via
lower bounds for linear forms in two logarithms, an elementary gap
principle between consecutive solutions and continued-fraction
computations. The paper states no bound on the size of |2^a - 3^b|.
The corpus's dagger thresholds 80/662 are self-derived from the in-tree
measures (L376/L328), not from this paper. The following older hooks
remain comparisons rather than consumed premises:
[[../wiki/research/g1_tower/break_rewrite_dissolved_l379/doors/break_ledger/_index|the
break-ledger door's extreme m = 1 corner IS the Catalan equation,
where the door expects no elementary closure; this paper cites Catalan
(c = 1 in four unknowns) as essentially solved by Tijdeman and treats
only fixed a, b, c, with c = 1 inside Theorem 1.5]], and
[[../wiki/theory/g2_divergence/L568_coset_minimum_reduction/_index|L568's S-unit
conductor ladder D = |2^A - 3^K|, whose rungs are values of the Pillai
expression at (a, b) = (2, 3); this paper counts the solutions of
2^x - 3^y = c for fixed c and bounds no gap]].

**Consumed specialization.** Proposition 2.1, printed page 900, implies
that for every positive integer c other than 5 and 13, the equation
2^x-3^y=c has at most one solution in positive integers x,y.
The proposition allows the four exceptional triples (3,2,1), (2,3,5),
(2,3,13), (2,5,3), and a further alternative requiring a>2;
at a=2,b=3 only c=5,13 remain. Theorem 1.1 bounds those exceptional
equations by two pairs. Their complete lists are (3,1),(5,3) for c=5
and (4,1),(8,5) for c=13.

[[../wiki/theory/models_computation/source_elimination/L10365_negative_offset_terminal_payment/_index|The negative-offset terminal payment]]
uses Theorem 1.1 at c=13 to identify its sole admissible original.
[[../wiki/theory/models_computation/source_elimination/L10366_odd_power_three_odd_terminals/_index|The odd-power terminal classification]]
uses Proposition 2.1 and those two exception lists for its first two
odd letters; its third-odd step needs additional logarithmic estimates.
[[../wiki/theory/models_computation/source_elimination/L10368_unpaid_terminal_unique_pillai_pair/_index|The unpaid original terminal]]
uses Proposition 2.1 at c=808182895 to refute a universal second-pair
supplier. Each is an author-recorded application, not a reconstruction
of Bennett's proof or an independent tier.

**Printed qualification.** Theorem 1.6 on page 900 prints an at-most-one
statement for positive c, prime a and b congruent to either sign of 1
modulo a, but its three listed exceptions omit (2,5,3).
The exact identities 2^3-5=2^7-5^3=3 contradict that printed
generality. Proposition 2.1 includes this exception, and the consumed
bases-2-and-3 specialization above is unaffected. This is a local
qualification of the printed statement, not an author-issued correction.

Read status: claims checked — the statement the corpus's hooks rest on, Theorem
1.1 (with 1.3): a^x - b^y = c has at most two solutions in positive integers for
fixed a, b >= 2 and nonzero c, essentially sharp in the print's words (the
eleven known two-solution equations listed as (1.2), page 898), with the
explicit-Pillai uniqueness clause of Theorem 1.3 (page 899): for positive a, b,
c with a, b >= 2, at most one solution when c >= b^{2a^2 log a}, or when a is
prime and c >= b^a — read on the page images of the print, printed pages
898-899 (file pages 2-3). Proposition 2.1 and the printed Theorem 1.6
qualification were checked on page 900 (file page 4), including the
prime-base alternative and all four exceptions of the proposition.
Only their stated consequences, not their proofs, support the terminal
applications above. L579's pillai_source_pass lead transcribed the same
two theorems from an author PDF, its pages 1-6 (a tier-0 report of facts, every
transcription sourced). Among the other comparisons, L427's
bounded_type_hop_ceiling route cites the at-most-two ceiling only as a
consistency check on its in-vivo type census (max two distinct occurrences),
L591's import row and L428's route name it as "the sharper Pillai-equation
cross-check, not an input to (I.8)", L393's wave_minima_sunit_count lead records
that it supplies no theorem for a correlated chain, and the corpus's dagger
thresholds are self-derived from L376/L328. L527's pair_rigidity_saturation
route also names two proof-internal displays as one printed form of its
two-instance modulus-forcing engine, and consumes neither as an input: display
(3.5) (page 904: for consecutive solutions (x_i, y_i), (x_{i+1}, y_{i+1}) of
(1.1), a^{x_{i+1} - x_i} == 1 (mod b^{y_i}) and b^{y_{i+1} - y_i} == 1 (mod
a^{x_i})) and Lemma 4.1 (page 906, cited by the print to Ribenboim: for
relatively prime a, b >= 2 and positive integers N, M >= 2 with M >= m(a, b) and
b^N == 1 (mod a^M), N is divisible by n(a, b)a^{M - m(a, b)}, where b^{n(a, b)}
= 1 + l a^{m(a, b)} with gcd(l, a) = 1, m(a, b) >= 2 and n(a, b) minimal), both
read on the page images, file pages 8 and 10. Proof not verified.
