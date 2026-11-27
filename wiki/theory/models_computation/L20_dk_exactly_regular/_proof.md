---
name: theory/models_computation/L20_dk_exactly_regular/_proof
title: Proof of L20 (D_k exactly regular)
desc: |
  Proof of L20 (D_k exactly regular): the prefix affine identity
  and Terras bijection, the exact threshold form of one descent
  event (d_p never 0; rho_p >= 0 kills the d_p < 0 branch), the
  exact finite union over dip prefixes, the per-class collapse to
  one threshold N_c, and the trie-plus-shared-comparator complete
  DFA with the exact minimal-size table for even k = 2..18.
tags: []
sources: []
created: 2026-07-23T16:28:46Z
updated: 2026-10-31T21:28:12Z
---

# Proof of L20 (D_k exactly regular)

***

Map convention: the shortcut map T on Z_{>=1}, T(n) = n/2 for even
n, (3n + 1)/2 for odd n; step data (3, +1) throughout. sigma(n) is
the least j >= 1 with T^j(n) < n. Encodings are LSB-first canonical
base-2 words (last letter 1). Every quantity below is an exact
integer.

## Step 0: parity prefixes and the affine identity

For n >= 1 and j >= 0, the length-j parity prefix of n is the word
p = v_0 v_1 ... v_{j-1} with v_i = T^i(n) mod 2. Write a_p for the
number of ones in p. Define rho_p by the recursion rho = 0 on the
empty word and, appending letter v at position i (0-indexed),
rho' = 3^v rho + v 2^i. Induction on j gives the affine identity:
for every n with prefix p, T^j(n) = (3^{a_p} n + rho_p) / 2^j. Base
j = 0 is trivial. Step: if T^j(n) = (3^a n + rho)/2^j and the next
parity is v, then for v = 0 the next value halves — numerator
unchanged, denominator doubles, and rho' = rho = 3^0 rho + 0 —
while for v = 1 the next value is (3 T^j(n) + 1)/2 =
(3^{a+1} n + 3 rho + 2^j) / 2^{j+1}, so rho' = 3 rho + 2^j. In both
cases the identity persists with a' = a + v.

**Terras bijection.** The prefix of length j depends on n only
through n mod 2^j, and the map (residue mod 2^j) -> (length-j
prefix) is a bijection: v_j = T^j(n) mod 2 splits each class mod
2^{j} into its two refinements mod 2^{j+1}, and by the affine
identity the parity of T^j(n) on a fixed class mod 2^j takes both
values on the two sub-classes mod 2^{j+1} (as n moves by 2^j the
numerator 3^a n + rho moves by 3^a 2^j, so T^j(n) moves by the odd
number 3^a). Write s_p for the least
positive representative of the class of p, so n has prefix p iff
n = s_p (mod 2^j).

## Step 1: threshold form of one descent event

Fix a prefix p of length j and let d_p = 2^j - 3^{a_p}. Note
d_p != 0 (unique factorization: 2^j = 3^a forces j = a = 0). For n
in the class of p, multiplying T^j(n) < n by 2^j > 0 gives the
equivalent exact-integer inequality n d_p > rho_p. Since rho_p >= 0
(every recursion step is nonnegative — this is where b = +1
enters):

- if d_p < 0 ("no dip at j"), the left side is nonpositive for
  every n >= 1, so no class member descends at step j;
- if d_p > 0 ("dip at j"), the inequality holds iff
  n >= N_p := floor(rho_p / d_p) + 1, the least strict solution.

## Step 2: the exact union

sigma(n) <= k iff T^j(n) < n for some 1 <= j <= k, so

D_k = union over dip prefixes (p, |p| = j <= k) of
{n : n = s_p (mod 2^j), n >= N_p}.

This is an equality of sets — step 1 is an equivalence, not an
estimate — and the union is finite (at most 2 + 4 + ... + 2^k
prefixes). Each congruence class mod 2^j is regular over LSB-first
encodings (the canonical words of length >= j whose first j letters
are the low j bits of s_p, together with the word of s_p when it is
shorter than j letters); each ray {n >= N_p} is cofinite in Z_{>=1},
hence regular; and regular languages are closed under intersection
and finite union.
So the encoding language of D_k is regular, exactly. QED.

## Step 3: collapsed per-class form (used by the construction)

Group the union by residue class c mod 2^k. All the descent
inequalities point the same way ("n at least a threshold"), so
membership collapses to: n in D_k iff n = c (mod 2^k) and n >= N_c,
where N_c is the minimum of N_p over the dip levels j <= k of c's
prefix — and no dip level means no member of the class qualifies.
Writing n = c + m 2^k with high part m >= 0, the condition on the
high part is m >= M_c := max(0, ceil((N_c - c)/2^k)).

## Construction

The complete DFA over LSB-first canonical encodings:

- a depth-k binary trie identifies the class c (the first k letters
  read are exactly the low k bits);
- classes with no dip level route to the dead state; a class with
  threshold M_c routes into a comparator automaton for
  {m : m >= M_c} on the remaining high-part letters, shared across
  classes with equal M_c. LSB-first comparison against the constant
  M_c: the newest letter read is the most significant so far, so
  the comparator tracks the current relation (less / equal /
  greater) of the high part read so far against the corresponding
  low bits of M_c, with a position counter saturating at M_c's bit
  length; the relation update on letter b against constant bit mu
  is: b > mu forces "greater", b < mu forces "less", b = mu keeps
  the relation. Acceptance requires the running relation to be
  equal-or-greater with all of M_c consumed;
- acceptance everywhere additionally requires the last letter read
  to be 1 (canonical inputs only). Inputs shorter than k end inside
  the trie; a trie state at depth i is accepting iff its partial
  value c is >= 1, has top bit set (canonicity), and sigma(c) <= k
  — finitely many explicit values, each decided by running the
  orbit.

The comparator semantics admit an equivalent formulation worth
recording: the clamped ceil-halving law, carrying the residual threshold
t' = max(0, ceil((t - b)/2)) as letters b are consumed, accepting
when the residual reaches 0. Both formulations recognize
{m >= M_c}; the evidence uses the relation-state form and checks it
semantically against the direct orbit oracle.

## Verification

For each even k in {2, ..., 18} the evidence builds the DFA,
verifies DFA output against the direct orbit oracle in_dk(n, k) —
exhaustively on an initial segment and on a deterministic
adversarial per-class sweep visiting every class c mod 2^k at its
first members m = 0, 1, 2 and at the members straddling its
threshold (where any off-by-one in N_c, any ceil/floor slip, any
comparator drift must show up), and in full mode at the deep
high-part members m in {3, 5, 17, 1000} of every class at k = 16
and 18 (n up to ~2.6e8 — the regime beyond both exhaustion and the
straddling sweep, since every effective threshold M_c is 0 or 1) —
then
Moore-minimizes the reachable complete DFA and compares against the
exact table:

| k | constructed | minimal | distinct M_c | max M_c |
| --- | --- | --- | --- | --- |
| 2 | 14 | 5 | 2 | 1 |
| 4 | 26 | 7 | 2 | 1 |
| 6 | 74 | 10 | 2 | 1 |
| 8 | 266 | 25 | 2 | 1 |
| 10 | 1034 | 38 | 2 | 1 |
| 12 | 4106 | 75 | 2 | 1 |
| 14 | 16394 | 118 | 2 | 1 |
| 16 | 65546 | 352 | 2 | 1 |
| 18 | 262154 | 645 | 2 | 1 |

The "constructed" column counts the trie plus comparator states
before minimization and is implementation-shaped data, not part of
the claim; the minimal column is canonical (the
minimal complete DFA is unique up to isomorphism). One observed
fact is recorded as data, not a claim: minimal sizes grow
exponentially but at a rate far below 2^k (about x1.8 per two levels
across this range). The census clause of the statement is claimed
and checked by the evidence's census leg: every effective threshold
M_c of a class with a dip level is 0 or 1 at every even k <= 18 —
descent thresholds only bite within one period of the class base, in
line with the margins on
[[theory/models_computation/L22_sigma_chi_agreement/_index|L22]].
