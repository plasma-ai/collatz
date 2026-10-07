---
name: theory/wall/wallk/L263_ola3_termwise_identification/_proof
title: Proof of L263 (OLA-3 termwise identification and certified bracket)
desc: |
  Proof of L263: one-line inductions for both channel closed forms,
  the increment-equals-generation-term identification with the
  placement-gap bijection, the termwise-minimum argument via the
  per-triple survivor table, the reduction of the three mass-factor
  comparisons to certified integer-interval inequalities at 2^-160,
  and the wall-program reading through the face identification of
  L223.
tags: []
sources: []
created: 2026-07-23T22:27:09Z
updated: 2026-10-07T20:19:54Z
---

# Proof of L263 (OLA-3 termwise identification and certified bracket)

***

Notation as on the claim page: menu words over the 2-of-3-filtered
even alphabet, placements S_i = e_1 + ... + e_i, channel object rho
by the append recursion R -> 2^(e) R + 3^(i-1) at generation i,
inventory weight 3^(theta r) 2^(-theta E), generating function
f_menu(z) = sum over menu letters of z^e, generation factor
M_menu(theta) = 3^theta f_menu(2^(-theta)).

## 1. The identification (clause 1)

**Closed forms.** Let w = (e_1, ..., e_r) and let R_i denote the
recursion value after i letters (R_0 = 0). Induction on i for the
suffix form: R_i = sum_(j=1..i) 3^(j-1) 2^(e_(j+1) + ... + e_i).
Base i = 0 is empty; the step multiplies every existing term by
2^(e_(i+1)) -- extending each suffix sum by the new letter -- and
appends the new term 3^i 2^0. For the prefix form, substitute
j' = r + 1 - j and read the word reversed: the same sum re-indexes as
sum_(j=1..r) 3^(r-j) 2^(S'_(j-1)) where S' are the prefix sums of
the reversed word. Both equalities are the same one-line induction;
the machine exhibit replays all 6 + 36 + 216 + 1296 = 1554 formal
words of depth <= 4 over letters {2, ..., 12}.

**Increment = generation term.** Appending letter e to a depth-i
word does two things, by definition of the two apparatuses: it
multiplies the inventory weight by 3^theta 2^(-theta e), and it
sends R -> 2^e R + 3^i. Under the closed form, the new rho term is
3^i 2^(S_i - S_i) = 3^i at birth, and every later letter multiplies
its 2-part by 2^(new letter): after the word completes, the term
born at generation i carries 2^(placement gap sum). The weight
3^(theta r) 2^(-theta E) of the finished word is therefore exactly
the theta-grading of the rho ladder read term by term: r counts the
generation terms, E their total placement. The inventory is the
counting shadow of rho -- no leg of either object exists that the
other does not grade.

**Bijection.** A depth-r menu word (e_1, ..., e_r) with total E
determines the placement sequence 0 = S_0 < S_1 < ... < S_r = E
with gaps S_i - S_(i-1) = e_i in the menu, and conversely the gaps
of such a sequence spell the word: the correspondence is
definitional, and the machine leg counts both sides independently
(word DP against placement DFS) at depth <= 4, E <= 40, exhaustively
equal.

## 2. Kill-smallest is the termwise minimum (clause 2)

**Generating functions.** In each triple {6t + 2, 6t + 4, 6t + 6},
kill-smallest keeps {6t + 4, 6t + 6}, so
f_ks(z) = sum_(t>=0) (z^(6t+4) + z^(6t+6)) = (z^4 + z^6)/(1 - z^6);
similarly (1 - z^6) f_k4 = z^2 + z^6 and (1 - z^6) f_k6 =
z^2 + z^4. The machine leg verifies all three as exact polynomial
identities to degree 195 (the truncation of the rational-function
identity; degree is a cap of the exhibit, not of the identity).

**Termwise domination.** Sort each surviving menu increasingly. In
the n-th triple the survivors are, per policy: ks (6t + 4, 6t + 6),
k4 (6t + 2, 6t + 6), k6 (6t + 2, 6t + 4) -- position by position
ks's letter is >= the other policy's letter, so the n-th smallest
surviving letter under kill-smallest dominates the n-th under
either alternative, every n. For z in (0, 1), z^a <= z^b when
a >= b, so summing over n gives f_ks(z) <= min(f_k4(z), f_k6(z))
term by term. Multiplying by 3^theta at z = 2^(-theta):
M_ks(theta) <= min(M_k4(theta), M_k6(theta)) for every theta > 0.
The machine leg checks the letter table to n = 66 (menus to letter
200); the triple-by-triple argument above is unbounded.

## 3. The certified bracket (clause 3)

**Reduction to integer comparisons.** With A = 3^theta and
W = 2^theta, multiply M_menu(theta) > 1 through by the positive
quantity W^k (1 - W^(-6)), with k = 6, 6, 4 for the three lines:
M_ks > 1 iff A (W^2 + 1) > W^6 - 1;
M_k4 > 1 iff A (W^4 + 1) > W^6 - 1;
M_k6 > 1 iff A (W^2 + 1) > W^4 - W^(-2).
(Each line clears the denominators of the closed form of f at
z = W^(-1); the three right-hand shapes differ because the leading
surviving letters differ.)

**Certification.** At rational theta = p/q, the numbers A and W are
q-th roots of integers. Bracket each to width 2^(-160): compute
n = floor((base^p 2^(q*160))^(1/q)) by integer Newton iteration
with exact floor division (monotone from above, then adjusted so
n^q <= x < (n+1)^q -- the floor is exact by construction), giving
A, W in [n, n + 1] / 2^160. Evaluate both sides of each comparison
as exact rational intervals; an inequality is CERTIFIED only when
the intervals separate (interval overlap returns "undecided", never
a verdict). The certified verdicts: M_ks(407/1024) > 1 and
M_ks(51/128) < 1 -- since M_ks is strictly decreasing (each term
3^theta 2^(-theta e) with e >= 4 > log2(3) is decreasing), the
unique crossing theta* lies in (407/1024, 408/1024), one
1/1024-step wide. Further certified: M_k4(51/128) > 1,
M_k6(51/128) > 1, and both again at theta = 27/64 = 432/1024 --
both alternatives are still supercritical at and above the bracket
top, so the subcritical crossing happens first, and only, for
kill-smallest among the three policies: the binding pessimal
placement, consistent with (and forced by) the termwise minimum of
section 2.

## 4. The wall-program reading (clause 4)

On a realized INTO-1 chain, the face identification of L223 gives
3^m v_t + c rho_t = 2^(S_t) at every step, both signs: c rho is the
signed additive term, and rho itself is the c-free channel object
-- the SAME rho as section 1's recursion, read in the orientation
conventions named on the claim page. The inventory of section 1
grades rho's ladder by (r, E) alone: its weight never takes c as an
argument, and the identification shows there is no hidden read --
every object the inventory touches (letters, placements,
generation terms) is c-free. Hence any arithmetic done wholly
inside the inventory -- in particular the critical-exponent bracket
of section 3 -- is a statement about sign-blind placement data. A
sign-consuming argument must read c rho residues (or another
coupled object) directly, outside this engine. This is a reading of
sections 1-3 through L223, and it consumes exactly L223's clause
(I); nothing here asserts the truth of the faces-only BOUND itself
(the identified target, L150) -- see the forward fence on the claim
page.

## 5. What this claim is not

No realizability: the words of sections 1-3 are formal; whether a
given menu word is the letter pattern of a realized chain is not
asked, and the faces-only inventory is an upper-bound object by
construction. No bracket beyond the step: theta* is located to one
1/1024-step and nothing finer is claimed. No consumption of the
identified target: the identification is between two apparatuses;
it transfers structure (sign-blindness, the pessimal placement, the
bracket), never soundness.
