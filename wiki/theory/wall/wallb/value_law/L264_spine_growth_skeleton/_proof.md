---
name: theory/wall/wallb/value_law/L264_spine_growth_skeleton/_proof
title: Proof of L264 (spine-growth skeleton)
desc: |
  Proof of L264: the rung census with leaf exclusions, the
  prepend bijection behind the two-path B computation, the
  monotone floor lemma, the P1 box corollary with the exactness
  of the tabulated budgets, the frontier-law verification
  bookkeeping with rung-cutoff soundness, the entry-tie and
  parity-void arithmetic, and the honest-negative scoping of the
  mechanism probe.
tags: []
sources: []
created: 2026-07-24T00:20:00Z
updated: 2026-10-07T21:00:49Z
---

# Proof of L264 (spine-growth skeleton)

***

Conventions as in the statement; chain, word, rho, census, and
equality-locus objects as fixed on
[[theory/wall/wallb/value_law/L253_margin_collatz_comparison/_index|L253]]
and
[[theory/wall/wallb/value_law/L243_mu_equality_locus/_index|L243]],
letter-box reduction as on
[[theory/wall/wallb/value_law/L254_letter_residue_shift_invariance/_index|L254]].
Fix q = 3 except where a claim is stated q-generally. The
backward walk from an anchor a along the walk word
(f_1, ..., f_r) is v_0 = a, v_j = (2^{f_j} v_{j-1} - c)/q; the
word realizes an INTO-a chain iff every v_j is a positive odd
integer.

## 1. Rungs and leaves

An anchor preimage of 1 at letter f is u = (2^f - c)/q when that
is an odd positive integer; it is a RUNG when additionally u != 1
and q does not divide u, and a backward LEAF when q | u (a
q-divisible value has no backward predecessors: (2^e u - c)/q is
integral only if 2^e u = c mod q, impossible at q | u since
c = +-1; so the census below a leaf is empty). Scanning f gives the
stated censuses: at (3, +1) the integral preimages sit at even f,
and f = 2 gives u = 1 (the anchor loop), f = 6 gives 21 and
f = 12 gives 1365 (both divisible by 3, leaves), leaving
(5, 4), (85, 8), (341, 10), (5461, 14), (21845, 16) as the rungs
with e_u <= 16; at (3, -1) the preimages sit at odd f, f = 1
gives u = 1, f = 3 gives 3, f = 9 gives 171 and f = 15 gives
10923 = 3 x 3641 (leaves), leaving
(11, 5), (43, 7), (683, 11), (2731, 13), (43691, 17),
(174763, 19) with e_u <= 19. At (5, +1): f = 4 gives 3, f = 8
gives 51 = 3 x 17, f = 12 gives 819 -- all coprime to 5, all
rungs (51 is divisible by 3, but 3 is not the modulus here; the
leaf test is divisibility by q).

## 2. The prepend bijection (two-path B computation)

**Lemma.** For a rung u with q u + c = 2^{e_u}, prepending the
letter e_u to a walk word w = (f_1, ..., f_r) realized into u
yields the walk word (e_u, f_1, ..., f_r) realized into 1, of
depth r + 1, budget e_u + E(w), and first walk letter e_u;
conversely every depth-(r + 1) INTO-1 word with first walk letter
e_u arises this way, uniquely.

*Proof.* From anchor 1, the first walk letter e_u forces the
first backward value (2^{e_u} - c)/q = u exactly; the remaining
r letters then walk backward from u. Both directions are the
same computation read in two orders. QED.

Hence B_u(r) = min {E - e_u : depth-(r + 1) INTO-1 words with
first walk letter e_u, budget E} wherever both windows cover the
cell -- the identity behind the two-path agreement check, which
computes the left side by DFS from u and the right side from the
INTO-1 table and compares on every doubly-windowed cell.

## 3. Monotone floor lemma

**Lemma (all odd q >= 3, c = +-1, every anchor u).**
B_u(r + 1) >= B_u(r) + 1 wherever both sides are defined.

*Proof.* Let w = (f_1, ..., f_{r+1}) be an argmin word at depth
r + 1, so E(w) = B_u(r + 1). The prefix (f_1, ..., f_r) is
realized into u (realization is checked step by step from the
anchor outward; removing the last, source-end letter removes the
last constraint and no other), has depth r, and has budget
E(w) - f_{r+1} <= B_u(r + 1) - 1 since every letter is >= 1.
A realized depth-r word bounds the min: B_u(r) <= B_u(r + 1) - 1.
QED.

The machine leg replays exactly this construction: for every
doubly-defined cell it checks dB >= 1 AND that the argmin prefix
replays realized with budget <= B_u(r).

## 4. P1 box corollary

**Corollary (all odd q >= 3, both signs, every anchor coprime to
q).** B_u(r) is attained by a word in the letter box
[1, D_r]^r, D_r = ord_{q^r}(2).

*Proof.* Take any realized depth-r word into u. While some letter
exceeds D_r, apply the P1 down-shift of
[[theory/wall/wallb/value_law/L254_letter_residue_shift_invariance/_index|L254]]
at that position: the word stays realized, the position's letter
drops by D_r, and no other letter moves. The process terminates
(the budget strictly decreases) with every letter in [1, D_r],
i.e. in the box, and with budget no larger than the start. Apply
this to an argmin word: the reduced word is realized, lies in the
box, and its budget is <= B_u(r), hence = B_u(r). QED.

**Exactness fence.** The tabulated in-window B values are exact
wherever the box fits inside the enumeration window, i.e.
r D_r <= E_WIN: at q = 3 this holds for r <= 2 (D_1 = 2,
2 D_2 = 12 <= 34) and fails from r = 3 (3 D_3 = 54 > 34). So the
box corollary PROVES the r <= 2 table entries are the true
B_u(r), and at every r the enumeration's own budget bound already
settles it: the window caps the total budget E <= E_WIN, so a
word cheaper than a tabulated B <= E_WIN lies inside the window
and would have been found -- every tabulated B (and likewise B~,
whose base cells sit inside E_HI) is exact; the window-stability
sweep is a consistency check.

## 5. The frontier law: derivation and status

For loop-admitting (q, c) with loop letter s, the equality locus
EQ_c(r, E) of
[[theory/wall/wallb/value_law/L243_mu_equality_locus/_index|L243]] holds
iff the ladder value q mu(r, E) + 2^E attains the image-cell
minimum mu(r + 1, E + s). A failure means some NON-ladder branch
undercuts: a chain into the image cell whose first walk letter is
not the pair (s, anchor 1) -- equivalently, by the prepend
bijection, an entry letter e_u through some rung u followed by a
depth-r word into u. Such a branch lands ON the image cell over a
realized base cell exactly when its INTO-u word is
ladder-defined, so the cheapest undercutting budget available at
depth r is F(r) = min_u [e_u + B~_u(r)], the min over rungs of
entry letter plus ladder-defined spine budget.

**The law** E_fail(r) = F(r) - s says the first EQ failure sits
exactly at the first budget where such a branch exists. This is
NOT proved in general: a branch existing at the cell does not by
itself undercut the ladder (values must compare), and no growth
mechanism for B~ is known. What IS established, exhaustively and
in exact arithmetic at all 14 (sign, r) pairs in-window:

- E_fail(r), computed from the equality locus alone, equals
  F(r) - s, computed from the B~ tables alone -- two aggregation
  paths over one census, agreeing at every pair;
- the undercut at every frontier cell is STRICT: the image-cell
  minimum is strictly below the ladder value there;
- the achiever and slack tables are as stated, the c = +1
  achiever is unique at every cell, and the c = -1, r = 4 cell is
  the two-achiever tie.

**Rung-cutoff soundness.** A rung u contributes at least
e_u + B~_u(r) >= e_u + 1 to F. Every rung omitted from the stated
censuses has e_u >= 20 (c = +1: the next integral non-leaf
preimage after f = 16 is f = 20, since f = 18 gives 87381, a
leaf) resp. e_u >= 23 (c = -1: f = 21 gives 699051, a leaf), and
every in-window frontier value satisfies F <= 18 resp. 19, so no
omitted rung can achieve the min: the finite censuses suffice.

## 6. The entry tie and the value-law form

At c = -1, r = 4 the two cheapest rung branches tie on budget:
e_11 + B~_11(4) = 5 + 9 and e_43 + B~_43(4) = 7 + 7, both 14. The
achiever of a budget-min is therefore NOT well-defined at this
cell. The branches separate on VALUE: composing each branch's
cheapest ladder-defined word with its entry letter gives INTO-1
chains at cell (5, 14) with rho = 383 through 43 and rho = 869
through 11; 383 < 869, and 383 = mu(5, 14) -- the 43-branch
attains the image-cell minimum. Consequence, permanent: any
spine-growth law is stated on the values E_fail and F. A law
naming achievers is refutable at this cell before it prices
anything; a law on values passes through the tie untouched. (The
c = +1 achiever sets are singletons in-window, so the u = 5
stabilization language of
[[theory/wall/wallb/value_law/L254_letter_residue_shift_invariance/_index|L254]]
remains well-posed on its own sign.)

## 7. The parity-void cell

At (3, -1), u = 11: an INTO-11 letter e satisfies
2^e 11 = -1 mod 3, i.e. 2^e = 1 mod 3, i.e. e even; a realized
rank-1 INTO-1 budget E satisfies 2^E = -1 mod 3, i.e. E odd. The
base cell of a depth-1 ladder-defined word into 11 is
(1, 5 + e - 1) = (1, e + 4), which needs e + 4 odd, i.e. e odd --
contradiction. So B~_11(1) is VOID while B_11(1) = 2 exists (the
word (2): (4 x 11 + 1)/3 = 15). The ladder-defined constraint is
load-bearing: dropping it would change the r = 1 frontier
competition.

## 8. The mechanism probe: honest-negative scoping

The increment tables dB_u(r) over r <= 7 wobble in {1, 2, 3, 4} with no visible
period (statement (5) lists the three deepest tables). What this refutes,
in-window: eventual constancy of the increments, and any increment period tied
to D_r small enough to show at r <= 7. What it does not touch: any statement
about r >= 8, and the existence of a governing mechanism of a different shape --
a magnitude-driven or event-driven law would be invisible to a period scan. The
in-window slope ~ 2 both signs is recorded as an observation. The open question
-- what arithmetic governs the increments, equivalently (by the box corollary)
the shortest-vector structure of the realized residue-class complex mod D_r --
is the
[[research/wall/wallb/value_law/spine_growth_skeleton_l264/doors/spine_growth_mechanism/_index|spine_growth_mechanism]]
door.
