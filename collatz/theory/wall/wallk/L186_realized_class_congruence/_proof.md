---
name: theory/wall/wallk/L186_realized_class_congruence/_proof
desc: |
  Proof of L186 (realized class congruence): the margin identity by
  downward induction on the chain, reduction mod 3^r to the
  congruence rho == c 2^E, disjointness of the two signs' residue
  classes from 3 not dividing 2^(E+1), and the forced separation of
  per-class minima -- with a closing remark on exactly what the
  congruence does not decide (the class-shift question).
tags: []
sources: []
created: 2026-07-23T21:00:00Z
updated: 2026-07-24T21:55:27Z
---

# theory/wall/wallk/L186_realized_class_congruence/_proof

[[theory/wall/wallk/L186_realized_class_congruence/_index|..]]

***

Notation as on the claim page: q = 3, sign c in {+1, -1}, Syracuse
block form v -> (3v + c)/2^e with e = v_2(3v + c) >= 1, INTO-1 odd
chain v_0 -> ... -> v_r = 1, word V = (e_0, ..., e_{r-1}) in orbit
order, partial sums E_i = e_0 + ... + e_i with E_{-1} = 0,
E = E_{r-1}, and rho(V) = sum_{i=0}^{r-1} 3^{r-1-i} 2^{E_{i-1}}.

**Part 1: the margin identity.** Every realized INTO-1 odd chain
satisfies 2^E - 3^r v_0 = c rho(V). Induct on r. For r = 1 the
single step reads 3 v_0 + c = 2^{e_0} v_1 = 2^{e_0}, so
2^{e_0} - 3 v_0 = c = c rho((e_0)), since rho of a one-letter word
is 3^0 2^0 = 1. For r > 1, apply the inductive hypothesis to the
suffix chain v_1 -> ... -> v_r = 1 of length r - 1, whose word is
(e_1, ..., e_{r-1}) with exponent total E - e_0 and rho value
rho' = sum_{i=1}^{r-1} 3^{r-1-i} 2^{E_{i-1} - e_0}:
2^{E - e_0} - 3^{r-1} v_1 = c rho'. Multiply through by 2^{e_0} and
substitute 2^{e_0} v_1 = 3 v_0 + c:

2^E - 3^{r-1} (3 v_0 + c) = c 2^{e_0} rho',

so 2^E - 3^r v_0 = c (3^{r-1} + 2^{e_0} rho'). The parenthesis is
exactly rho(V): the i = 0 summand of rho(V) is 3^{r-1} 2^0, and for
i >= 1 the summand 3^{r-1-i} 2^{E_{i-1}} is 2^{e_0} times the
corresponding summand of rho'. QED (Part 1).

**Part 2: the congruence.** Reduce the margin identity mod 3^r. The
term 3^r v_0 dies, leaving 2^E == c rho(V) (mod 3^r); multiplying by
c (a unit, c^2 = 1) gives rho(V) == c 2^E (mod 3^r). QED (Part 2).

**Part 3: disjointness and the minima.** Fix (r, E) with r >= 1. The
two candidate residues are 2^E and -2^E mod 3^r; their difference is
2^{E+1}, which is prime to 3, and 3^r > 2 for r >= 1, so
2^E and -2^E are distinct mod 3^r. By Part 2 every rho realized at
sign c in class (r, E) lies in the class c 2^E mod 3^r; the two
signs' realized rho values therefore lie in disjoint residue classes
mod 3^r. Two integers in disjoint residue classes are distinct, so
whenever both signs realize the class (r, E), the minima satisfy
mu_+(r, E) != mu_-(r, E). QED (Part 3).

**Why the hypotheses are needed.** Realization is essential in
Part 1: the margin identity is a statement about chains that
actually reach 1, and the congruence inherits that scope -- for an
abstract word nothing confines rho to either class. Full extraction
(e_i = v_2(3 v_i + c), not merely "some divisor") is what makes v_1
odd and the suffix induction available. And the modulus is exactly
3^r, no more: mod 3^{r+1} the term 3^r v_0 survives and the residue
of rho genuinely depends on v_0, which is why the congruence reads
only (r, E, c) while anything finer must read realized values.

**What the congruence does not decide.** It confines each sign to a
residue class; it does not say which elements of the class are
attained, nor how the two signs' minima compare beyond being
distinct. Because 2^{3^{r-1}} == -1 (mod 3^r) (2 is a primitive root
mod 3^r and 3^{r-1} is half its order -- see the proof of
[[theory/wall/wallk/L185_blind_bar_attainment/_index|L185]], part (II)), the
class constraint for sign c at exponent total E coincides with the
constraint for sign -c at E + 3^{r-1}: c 2^E == -c 2^{E + 3^{r-1}}
(mod 3^r). The congruence is therefore compatible with the sign flip
acting on per-class minima as the pure relabeling
E -> E + 3^{r-1} -- but does not prove it. That is the class-shift
question, recorded with its evidence and fences at this page's door.
