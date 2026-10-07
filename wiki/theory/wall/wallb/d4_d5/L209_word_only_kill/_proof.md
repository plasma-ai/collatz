---
name: theory/wall/wallb/d4_d5/L209_word_only_kill/_proof
title: Proof -- L209 (word-only wholesale kill + separation)
desc: |
  Proof of L209: the four window words computed from the family
  definitions (each an exact congruence fact); the general-q climb
  congruence; the zero-direction-coefficient argument and the
  verbatim LP closure; the separation witnesses with forward
  replays and the fiber genericity; minimality; the terrain
  conclusion routing the live residue to the s1 frame.
tags: []
sources: []
created: 2026-07-24T03:22:19Z
updated: 2026-10-07T20:19:41Z
---

# Proof -- L209 (word-only wholesale kill + separation)

***

Conventions per
[[theory/wall/wallb/d4_d5/L206_completion_criterion/_index|L206]]. K = 5
throughout. The four kill families and the recession template
(C1)-(C4) with its closed LP combination are L167's committed kill,
consumed as stated there (bare cite); everything proved here is the
window-word arithmetic, the closure implication, and the separation.

## 1. The four window words (exact congruence facts)

The window word of a start x is the parity word of the K-window of
the mixed even/odd step at q = 3 (odd x steps to (3x + 1)/2, even x
to x/2); 1 marks an odd step.

**CLIMB, x = 2^t(2w+1) - 1 (t >= 2): word 1^K for every t >= K + 1.**
Write x = 2^s u - 1 with u = 2w + 1 odd, s = t. Then x == 3 mod 4
when s >= 2, and one odd step gives (3x + 1)/2 = 3*2^{s-1} u - 1 --
the same shape with s decremented. Inductively x_i = 3^i 2^{s-i} u - 1
is odd for every i < s, so the first s - 1 = t - 1 letters are 1; for
t - 1 >= K the K-window word is 1^K, independent of (t, w). (This is
the in-shell run-length formula of
[[theory/wall/wallb/d4_d5/L208_point_fixed_truth_flip/_index|L208]](iii),
re-derived; the grid t >= 10 sits far inside.)

**DESC, x = 2^t(2w+1): word 0^K for every t >= K.** The first t
steps halve; for t >= K the K-window sees only even values.

**JUMP_X1, x = 2^K(2^t(2w+1) - 1): word 0^K.** The factor 2^K
forces exactly K halvings before the odd core is exposed; the
K-window is spent inside them.

**JUMP_X, x = 2^{K-1} z with z = (2^{t+1} w~ - 1)/3 odd: word
0^{K-1}1.** K - 1 halvings expose z at the window's last slot; z is
odd, so the last letter is 1. (The interior point z exists for each
t: among w~ in {1, 3, 5} some 2^{t+1} w~ - 1 is divisible by 3 with
odd quotient, by inspection of the residues of 2^{t+1} mod 3 -- the
evidence re-derives it per t.)

In all four families the word is a constant of the family: the
family parameter w and the jump parameter t move only which integers
realize the word, and -- the point of the kill families -- the value
potentials nu_2(x + 1) (CLIMB/JUMP_X1 direction) and nu_2(x)
(DESC/JUMP_X direction), which the letters never read.

**General-q leg.** At odd q, the q-adapted climb anchor satisfies
x == -(q - 2)^{-1} mod 2^t, i.e. (q - 2)x + 1 == 0 mod 2^t. Then
qx + 1 = ((q - 2)x + 1) + 2x, where the first summand has 2-adic
valuation at least t and the second exactly 1 (x odd), so
nu_2(qx + 1) = 1 once t >= 2: the letter is 1. The image
x' = (qx + 1)/2 = ((q - 2)x + 1)/2 + x satisfies
(q - 2)x' = (q - 2)x + (q - 2)((q - 2)x + 1)/2 == -1 mod 2^{t-1}
(the first term is -1 mod 2^t, the second is divisible by
2^{t-1}) -- the same congruence one level down. Inductively the
letter word is 1^m for any window m <= t - 1; the committed form is
1^8, and the machine leg verifies it on the progression at
q in {3, 5, 9}, constant along the family and in w.

## 2. Theorem A: the closure implication

Let Phi be word-only: Phi(V) = f(word(V)). Along each family and
both jump directions the window word is constant (Section 1), so
Phi is constant there: its response, written in the recession
template's affine form, has ALL direction coefficients zero (a
constant is affine with zero slopes). The recession inequalities
(C1)-(C4) compare direction coefficients against the family gains;
with zero coefficients Phi contributes nothing to either side, so
the inequalities hold exactly as in the observable-free case, and
the committed LP combination closes verbatim, yielding
0 <= -L_3 < 0 with L_3 = log_2(3) > 1 (L167) -- a contradiction, so
no word-only observable passes the bar. The subclass dies at the
pre-test, wholesale: no
per-candidate work is ever needed. (Conditional on L167's committed
kill; the implication from "zero direction coefficients" to "closes
verbatim" is complete here.)

## 3. Theorem B: separation

The 1-state read-once first-letter machine M(V) = e_0 is the
simplest nonconstant word machine. It does not factor through
(r, E): the following realized pairs share (r, E) and differ in
e_0.

Forward, two odd-map steps, c = +1. At q = 3: x = 9 has word
(2, 1) (27 + 1 = 28 = 2^2 * 7, then 22 = 2 * 11), x = 11 has word
(1, 2) (34 = 2 * 17, then 52 = 2^2 * 13); both (r, E) = (2, 3),
e_0 = 2 vs 1. At q = 5: x = 7 word (2, 1), x = 9 word (1, 2). At
q = 9: x = 11 word (2, 1), x = 13 word (1, 2).

INTO-1, q = 3, c = +1, pair convention (every value odd, interiors
> 1): 227 -> 341 -> 1 with ORBIT word (1, 10), since
3*227 + 1 = 682 = 2*341 and 3*341 + 1 = 1024 = 2^10; and
213 -> 5 -> 1 with ORBIT word (7, 4), since
3*213 + 1 = 640 = 2^7 * 5 and 3*5 + 1 = 16 = 2^4. Both have
(r, E) = (2, 11); e_0 = 1 vs 7. The pair is found inside the
backward-tree fence (depth <= 4, letters e <= 20) at depth 2, and
the E = 11 fiber over (r, q) = (2, 3) contains further words -- the
coincidence of (r, E) with distinct first letters is generic.

**Minimality.** A 0-state machine has constant output, which
factors through anything; M is the first machine that can fail to
factor, and it does. So the separation is achieved at the minimal
state count.

## 4. Terrain conclusion

Theorem B shows s2's index set strictly exceeds (r, E): word data
is genuinely finer than the aggregate. Theorem A shows the finer
data is worthless to the bar when it is consumed alone: the kill
families fix the word while the jumps move nu_2(x + 1) and
nu_2(x) -- the value potentials the recession test forces a
candidate to answer -- so any word-only output is blind exactly
where the bar looks. (r, E)-factoring was never the operative death
test; VALUE-BLINDNESS is. What remains alive in the s2 lane is a
machine whose word state couples to value or realization data. A
word-state/value coupling indexed by realization structure is the
s1 completion-reader frame of
[[theory/wall/wallb/d4_d5/L206_completion_criterion/_index|L206]], where
the classification duty applies to any concrete build; a bare value
coupling must itself pass the reduction test (as the row-adjacent
s4 verdict illustrates: the fixed-point coordinate scalars reduce
to nu_2 of affine forms and die with the standard potentials).
