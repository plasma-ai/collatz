---
name: theory/g2_divergence/div/L329_inblock_dwell_rigidity/_proof
title: Proof of L329 (in-block dwell rigidity)
desc: |
  Proof of L329: exact integer bracketing for the letter dichotomy
  (both parities of j), the no-11/no-222 cross-multiplications, Lemma
  T by induction, the three-state transfer count W with its Padovan
  recurrence, the geometric suppression with Abel summation, the
  hover cap via 2^79 < 3^50, and the greedy real-interval fence.
tags: []
sources: []
created: 2026-07-23T23:41:07Z
updated: 2026-11-11T02:55:00Z
---

# Proof of L329 (in-block dwell rigidity)

***

Throughout, T(x) = (3x+1)/2 for odd x and x/2 for even x; for odd x
the Syracuse step is x -> (3x+1)/2^v with v = v_2(3x+1) >= 1, and
one Syracuse step is exactly v T-steps (one odd step, then v-1
halvings). Fix j >= 2 and B_j = [2^j, 2^{j+1}). Orbits are positive
T-orbits with pairwise distinct values
([[theory/g2_divergence/div/L325_divclose_equivalence_package/_index|L325]]
supplies the ambient setup: divergent orbits qualify, as do pre-1
segments of convergent ones). All inequalities below are exact
integer statements; no logarithms enter any verdict.

## (a) Letter dichotomy at b_j

Let b_j = floor((2^{j+2} - 2)/3) and let x in B_j be odd.

**The v=1 map.** y = (3x+1)/2. Lower bound automatic:
3x + 1 >= 3 2^j + 1 > 2^{j+1}, so y > 2^j. Hence y in B_j iff
y < 2^{j+1} iff 3x + 1 < 2^{j+2} iff 3x <= 2^{j+2} - 2 iff
x <= b_j. If instead x > b_j then y >= 2^{j+1}, and
y = (3x+1)/2 < (3 2^{j+1} + 1)/2 < 2^{j+2}: y in B_{j+1}.

**The v=2 map.** y = (3x+1)/4. Upper bound automatic:
3x + 1 <= 3(2^{j+1} - 1) + 1 < 2^{j+3}, so y < 2^{j+1}. Hence y in
B_j iff 3x + 1 >= 2^{j+2}. If instead 3x + 1 < 2^{j+2} then
y < 2^j, and y >= (3 2^j + 1)/4 > 2^{j-1} (since 3 2^j > 2^{j+1}):
y in B_{j-1}.

**v >= 3.** y = (3x+1)/2^v <= (3x+1)/8 < (3 2^{j+1} + 1)/8
< 2^j (since 6 2^j + 1 < 8 2^j): y exits below the block.

**Exact complement.** The two in-block conditions are "x <= b_j"
and "3x + 1 >= 2^{j+2}"; we check "3x + 1 >= 2^{j+2}" is
"x >= b_j + 1" for both residues of 2^{j+2} mod 3. Since
3x + 1 >= 2^{j+2} iff x >= ceil((2^{j+2} - 1)/3):

- j even: 2^{j+2} == 1 (mod 3), so (2^{j+2}-1)/3 is an integer and
  the ceiling equals it; b_j = floor((2^{j+2}-2)/3) = (2^{j+2}-4)/3,
  and b_j + 1 = (2^{j+2}-1)/3. Equal.
- j odd: 2^{j+2} == 2 (mod 3), so ceil((2^{j+2}-1)/3)
  = (2^{j+2}+1)/3; b_j = (2^{j+2}-2)/3 exactly, and
  b_j + 1 = (2^{j+2}+1)/3. Equal.

So for a point of a j-run that continues in-block, the internal
letter is FORCED by position: 1 on the low region x <= b_j, 2 on
the high region x > b_j (v >= 3 always ends the run downward).
Whether the run continues is decided by whether the intrinsic
v = v_2(3x+1) matches the forced letter. QED (a)

## (b) Subword exclusions and the v-sum bracket

**No 11.** Suppose x in B_j takes an in-block v=1 step to
y = (3x+1)/2. Then y >= (3 2^j + 1)/2, and
(3 2^j + 1)/2 > b_j: cross-multiplying against
b_j <= (2^{j+2} - 2)/3, it suffices that
3(3 2^j + 1) > 2(2^{j+2} - 2), i.e. 9 2^j + 3 > 8 2^j - 4, true.
So y lies in the high region, where the in-block letter is 2: a
second consecutive 1-letter is impossible.

**No 222.** Three consecutive in-block 2-letters means four odd
points x, (3x+1)/4, (9x+7)/16, (27x+37)/64 all in B_j (composition:
(3((3x+1)/4)+1)/4 = (9x+7)/16 and (3((9x+7)/16)+1)/4
= (27x+37)/64). The fourth needs 27x + 37 >= 2^{j+6}; but x odd in
B_j gives x <= 2^{j+1} - 1, so
27x + 37 <= 54 2^j + 10 < 64 2^j = 2^{j+6} for j >= 1. Impossible.

**Counts.** Let the internal word have length m = L - 1, with a
1-letters and b 2-letters, a + b = m. No 11 forces the 1s to be
non-adjacent, so a <= ceil(m/2), hence b >= floor(m/2). No 222
forces at most two 2s per three consecutive letters, so
b <= ceil(2m/3). The v-sum is E = a + 2b = m + b, so

    E_min(L) := m + floor(m/2)  <=  E  <=  m + ceil(2m/3).

Each odd step with letter v is v T-steps, so the run's internal
T-length is exactly N = E. QED (b)

## (c) Residue pinning and the run-count law

**Lemma T (Terras bijection).** For every N >= 1 the map
P_N : x mod 2^N -> (parity of T^i(x), 0 <= i < N) is a bijection of
Z/2^N onto {0,1}^N.

*Proof.* N = 1: parity itself. Well-definedness and the step: if
x == x' (mod 2^{N+1}) then x, x' share parity, and
T(x) - T(x') = 3(x - x')/2 or (x - x')/2 -- in both cases divisible
by 2^N -- so T(x) == T(x') (mod 2^N) and P_{N+1} is well defined by
induction. Injectivity: the two lifts x and x + 2^N of a class mod
2^N share their first parity, and their T-images differ by exactly
3 2^{N-1} (odd case) or 2^{N-1} (even case), hence are DISTINCT mod
2^N; by the induction hypothesis their parity tails differ. Two
classes mod 2^{N+1} that already differ mod 2^N have different
length-N parity vectors by the induction hypothesis, and P_{N+1}
extends P_N (its first N entries are P_N), so their vectors differ
too. So P_{N+1} is injective, hence bijective by counting. QED

**Word determines parity vector.** An internal letter v contributes
the parity string 1 0^{v-1} (the odd point, then v-1 even points).
So a run's length-m internal-word prefix determines the parity
vector of its first E(prefix) = m + b(prefix) T-steps. By Lemma T,
two run entries in B_j realizing the same length-m prefix agree mod
2^{E(prefix)}, and E(prefix) >= E_min(m+1) by (b).

**The word count W.** Let W(m) count words over {1,2} of length m
with no 11 and no 222 (W(0) = 1). Decompose by suffix state: A(m)
ending in 1, B(m) ending in exactly one 2, C(m) ending in 22. A 1
may follow only a 2-suffix, a 2 may follow anything not already
ending 22, so A(m) = B(m-1) + C(m-1), B(m) = A(m-1),
C(m) = B(m-1). Eliminating: W = A + B + C satisfies
W(m) = W(m-2) + W(m-3) for m >= 4, with
W(0..7) = 1, 2, 3, 4, 5, 7, 9, 12 (direct enumeration for m <= 3;
the evidence checks the DP against brute enumeration). Induction
bound: W(m) <= 2 (4/3)^m -- true at m <= 3; for m >= 4,
W(m) = W(m-2) + W(m-3) <= 2 (4/3)^{m-3} (4/3 + 1)
= 2 (4/3)^{m-3} (7/3) < 2 (4/3)^m since 7/3 < (4/3)^3 = 64/27.

**The run-count law.** Fix L >= 2. Distinct j-runs have distinct
entry values (all orbit values are pairwise distinct). Each j-run
with dwell >= L has at least L - 1 internal letters; its length-
(L-1) prefix is one of the W(L-1) admissible words, and entries
sharing that prefix agree mod 2^{E(prefix)} with
E(prefix) >= E_min(L). A residue class mod 2^E meets B_j (an
interval of 2^j integers) in at most max(1, 2^{j+1-E}) points (the
sharp count is max(1, ceil(2^j/2^E)); the stated constant is kept
from the claim of record and is safe). Hence

    R_j(L) <= W(L-1) max(1, 2^{j+1-E_min(L)}).    QED (c)

## (d) Per-block long-dwell suppression

In the sub-modulus regime E_min(L) <= j + 1, write m = L - 1. Using
W(m) <= 2 (4/3)^m and floor(m/2) >= (m-1)/2:

    R_j(L) <= 2 (4/3)^m 2^{j+1-m-floor(m/2)}
           <= 2^{j+2} (4/3)^m 2^{-(3m-1)/2}
           = 2^{j+5/2} ((4/3) 2^{-3/2})^m
           = 2^{j+5/2} q^{L-1},   q = sqrt2/3,

with the exactness certificate q^2 = (16/9)(1/8) = 2/9 < 1/4.

**Abel summation.** Let L*(j) = min{L : E_min(L) >= j+1}; for
L < L*(j) the geometric form above applies. For runs with
L_0 <= dwell < L*(j), writing R'(k) for the number of such runs
with dwell >= k,

    sum_{such runs} dwell = L_0 R'(L_0) + sum_{k > L_0} R'(k)
      <= 2^{j+5/2} ( L_0 q^{L_0-1} + sum_{k>L_0} q^{k-1} )
      =  2^{j+5/2} q^{L_0-1} ( L_0 + q/(1-q) )
      <= 2^{j+5/2} q^{L_0-1} (L_0 + 1),

the last step because q/(1-q) < 1 iff q < 1/2, certified by
q^2 = 2/9 < 1/4. Dividing by 2^j:

    2^{-j} sum_{L_0 <= dwell < L*(j)} dwell
        <= delta(L_0) := 2^{5/2} (L_0+1) (sqrt2/3)^{L_0-1},

uniformly in j. Here L_0 is a positive integer; for L_0 = 1 the first
term uses R'(1) <= 2^{j-1} (B_j holds 2^{j-1} odd integers and runs
have distinct entries) in place of (c), which is stated for L >= 2.
Exact rational instances (evidence check 7):
delta(10) = 1408/3^9 < 8/100; delta(15)^2 = 2048^2 32/3^{28}
< (1/400)^2; delta(20) = 86016/3^{19} < 1/10000. LOUD FENCE: this
is a per-block density statement; sum_j delta(L_0) over all j
diverges for every fixed L_0, and nothing here is a summable tail.
QED (d)

## (e) Hover count cap

L*(j) grows linearly: E_min(L) = m + floor(m/2) >= (3m-1)/2, so
E_min(L) >= j+1 once m >= (2(j+1)+1)/3, giving
L*(j) - 1 <= (2/3)(j+1) + 2.

A hover run has dwell >= L*(j), so its length-(L*(j)-1) prefix pins
its entry mod 2^E with E >= E_min(L*(j)) >= j+1: the class meets
B_j in at most one point -- the entry is the unique representative
of its word class. Hence H_j <= W(L*(j) - 1). Then

    W(L*(j)-1) <= 2 (4/3)^{(2/3)(j+1)+2} = (32/9) (4/3)^{(2/3)(j+1)}
               < 6 2^{(7/25)(j+1)},

where (4/3)^{2/3} < 2^{7/25} is equivalent (raise to the 75th
power) to (4/3)^{50} < 2^{21}, i.e. 2^{100} < 2^{21} 3^{50}, i.e.
the integer certificate 2^79 < 3^50 (evidence check 8). Against
block capacity ~2^j/3 this is rarity of order
2^{(7/25) j - j} = 2^{-(18/25) j}. What is NOT bounded: an
individual hover run's dwell -- see (f). QED (e)

## (f) Word-level fence: no dwell cap from combinatorics

Claim: for every j and every M there is an in-block letter word of
length >= M whose REAL-interval realizer set is nonempty.

*Greedy induction.* Let c_j = (2^{j+2} - 1)/3, the real threshold
at which (3x+1)/4 = 2^j and (3x+1)/2 = 2^{j+1} (c_j = b_j + 1 for
even j and c_j = b_j + 1/3 for odd j). Let I be any nondegenerate
subinterval of (2^j, 2^{j+1}) (real endpoints). At least one of
I cap (2^j, c_j) and I cap (c_j, 2^{j+1}) contains a nondegenerate
subinterval I'. The corresponding region-forced letter map (the
affine f_1(x) = (3x+1)/2 on the low region, f_2(x) = (3x+1)/4 on
the high region) is affine increasing and maps I' into
(2^j, 2^{j+1}) as a nondegenerate interval, by the explicit real
inequalities: f_1 maps [2^j, c_j) into [(3 2^j + 1)/2, 2^{j+1})
and f_2 maps [c_j, 2^{j+1}) into [2^j, 3 2^{j-1} + 1/4), both
inside [2^j, 2^{j+1}) for j >= 1. Iterating from
I = (2^j, 2^{j+1}) produces, for every M, a forced word of length M
with a nonempty realizer interval. In log2 coordinates t = log2 x - j,
since (3x+1)/2^v = (3x/2^v)(1 + 1/(3x)), both maps are
t -> t + (log2 3 - 1) + log2(1 + 1/(3x)), wrapping by -1 on the high
region; since x >= 2^j, the correction satisfies
0 < log2(1 + 1/(3x)) <= log2(1 + 2^{-j}/3). The letter sequence is the
width-1 corridor coding of this perturbed rotation. It is not a coding
of the rotation by log2 3 - 1: since x < 2^{j+1}, each correction
exceeds e_j = log2(1 + 2^{-j-1}/3) > 0, so n in-block steps with b
wraps satisfy b > n(log2 3 - 1) + n e_j - 1, while a coding of that
rotation has at most n(log2 3 - 1) + 1 wraps in n steps; the two
conflict once n e_j > 2. (Explanation, not
a step of the proof: the underlying rotation by log2 3 - 1 is
irrational, which is the structural reason no finite obstruction
appears.) Hence NO absolute dwell cap holds at word level; any
dwell theorem must price INTEGER realizability -- one integer per
word class per block at hover scale, which is exactly what (c)
does. QED (f)

**Remark (the guard, part of the claim of record).** Strip-language results for
full T-orbits in the style of the L320 lane classify strips of log2-width w by
the representative-choice window w - (log2 3 - 1); "sub-L3" means window
length < 1.
The odd-only dyadic-block corridor above has window length exactly 1 -- the
width-L3 Sturmian BOUNDARY stratum, where infinite words exist for every phase.
So such results, at any verification tier, neither cap odd-point block dwells
nor are refuted by the greedy corridor; L329 consumes nothing from that lane.
(Door
[[research/g2_divergence/div/inblock_dwell_rigidity_l329/doors/r2_via_l320_strip_languages/_index|r2_via_l320_strip_languages]]
records the killed route.)

## Consumption ledger

- [[theory/g2_divergence/div/L325_divclose_equivalence_package/_index|L325]]:
  context only -- its clause (a) says which orbits (divergent ones,
  pre-1 segments of convergent ones) meet the distinct-values
  hypothesis the statement carries; no step consumes it, and the
  mod-3 lemma and the equivalence package are not used.
- Lemma T is proved self-contained above (its content matches the
  classical Terras parity-vector bijection); nothing external is
  consumed for it.
- The L320 lane: explicitly consumed NOWHERE (guard above).
