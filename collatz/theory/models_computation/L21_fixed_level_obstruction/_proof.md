---
name: theory/models_computation/L21_fixed_level_obstruction/_proof
desc: |
  Proof of L21 (fixed-level obstruction, exact): the all-ones
  witness and the survivor DP with its prefix-monotone invariant
  for the exact counts, the two-line exact-integer dip law forcing
  first descents onto the Beatty levels (with the j = 1 equality
  case handled), and the threshold form N_p = floor(rho_p/d_p) + 1
  with n = 1 as the realized obstruction.
tags: []
sources: []
created: 2026-07-23T16:45:00Z
updated: 2026-09-18T13:45:00Z
---

# theory/models_computation/L21_fixed_level_obstruction/_proof

[[theory/models_computation/L21_fixed_level_obstruction/_index|..]]

***

Throughout, T is the shortcut map at (3, +1) and (a_j, rho_j) is
the prefix data of a class (or member) after j steps:
T^j(n) = (3^{a_j} n + rho_j)/2^j with a_j the number of odd steps
and rho_j >= 0. The parity word of a residue class s mod 2^k is
well defined and classes correspond bijectively to length-k parity
words (the Terras bijection; both facts are proved and
machine-verified on
[[theory/models_computation/L20_dk_exactly_regular/_proof|L20's proof
page]], step 0). A class is never-dipped at level k when
3^{a_j} > 2^j for every j <= k.

## Step 1: nonemptiness at every level (i)

The all-ones class s = 2^k - 1 has parity word 1^k, so a_j = j for
every j <= k, and 3^j > 2^j for all j >= 1 (induction: true at
j = 1, and the ratio (3/2)^j is increasing). Hence
S_k != {} for every k, and no fixed level k certifies descent for
all classes.

For the exact counts, define f_j(a) = the number of length-j parity
words with exactly a ones all of whose prefixes survive (satisfy
the level-i test 3^{a_i} > 2^i for every i <= j). The survival
condition is prefix-monotone: a length-(j + 1) word survives iff
its length-j prefix survives and the level-(j + 1) test passes.
Both transitions (append 0: a' = a; append 1: a' = a + 1) preserve
this invariant, so the recurrence

f_{j+1}(a') = sum of f_j(a) over the a with a' in {a, a + 1} and
3^{a'} > 2^{j+1}

counts survivors exactly, by induction on word length, and
N3(k) = sum_a f_k(a). The DP uses exact integer powers only. The
computed anchors: N3(20) = 27,328, with
27328/2^20 = 0.02606201171875 so the 8-digit truncation 0.02606201
is exact; N3(40) = 6,402,835,000 (the three trailing zeros are
genuine), truncating to 0.00582334. The same DP with the test
5^a > 2^j gives the multiplier-5 cousin counts N5(k); survival
depends only on the multiplier, never on the additive constant b,
so the (3, +1) and (3, -1) counts are identical by construction.

## Step 2: the dip law (ii)

Suppose a class survives through level j - 1 and its word is
extended by one parity bit b, giving a ones so far before the
extension. A first dip at level j means 3^{a+b} < 2^j.

If b = 1: at j = 1 the test compares 3^1 = 3 > 2 — no dip; for
j >= 2, survival through j - 1 gives 3^a > 2^{j-1} strictly, so
3^{a+1} > 3 * 2^{j-1} > 2^j — never a dip. So first dips append
b = 0, and the dip condition is 3^a < 2^j.

Lower bound on 3^a: for j >= 2, survival through j - 1 gives
3^a > 2^{j-1} strictly. At j = 1 the appended-0 word is the even
class, a = 0, and 3^0 = 1 = 2^0 — the equality case. Unique
factorization shows 2^{j-1} = 3^a has no solution with j - 1 >= 1,
so the equality case is exactly (a, j) = (0, 1). Together:
2^{j-1} <= 3^a < 2^j, i.e. j = floor(a log2 3) + 1 (in integer
form, j = bit_length(3^a)), and the a is unique per j because
consecutive powers of 3 cannot share a dyadic octave (ratio
3 > 2). Hence first descents occur exactly at the Beatty levels
{floor(a log2 3) + 1 : a >= 0} = {1, 2, 4, 5, 7, 8, 10, 12, 13,
15, 16, 18, 20, 21, 23, 24, 26, 27, 29, ...}, and every such level
is realized, for every a >= 0: put j = bit_length(3^a), so
2^{j-1} <= 3^a < 2^j and j - 1 >= a, and take the word
1^a 0^{j-1-a}. Its prefix of length i has a_i = min(i, a) ones;
for i <= a the level-i test reads 3^i > 2^i, and for
a < i <= j - 1 it reads 3^a >= 2^{j-1} >= 2^i, strict because
3^a = 2^i has no solution with i >= 1. So the word survives every
level 1..j-1, and appending 0 gives 3^a < 2^j at level j: a first
dip at j.

## Step 3: thresholds (iii)

On a class first-dipping at level j with data (a_p, rho_p), the
descent event T^j(n) < n is exactly the integer inequality
n d_p > rho_p with d_p = 2^j - 3^{a_p} > 0 — the threshold form
proved and machine-verified on
[[theory/models_computation/L20_dk_exactly_regular/_proof|L20's proof
page]], steps 1-2 (d_p > 0 at a dip since 3^{a_p} < 2^j). The left
side is strictly increasing in n, so the class certifies descent
at j exactly for members n >= N_p = floor(rho_p / d_p) + 1.

n = 1 realizes the obstruction: its parity word starts (1, 0)
(T(1) = 2, T^2(1) = 1), so its class is 1 mod 4 with first dip at
j = 2, a = 1, rho = 1, d = 2^2 - 3 = 1, and n d_p = rho_p exactly
at n = 1 — the descent inequality fails at n = 1 and at no larger
member of the class. (That n = 1 is the unique such tight point
across all first-dip classes at levels <= 30 is
[[theory/models_computation/L22_sigma_chi_agreement/_index|L22]]'s
audit.)

Together, at any fixed level k the level-<=k per-class descent
certificates leave the nonempty S_k entirely uncovered and cover
dipped classes only above the explicit thresholds N_p. QED.

## Machine evidence

`evidence/main.py` recomputes the DP from scratch and checks the
anchors and exact truncations of Step 1, verifies the Step 2
mechanism structurally across every survivor state in range
(appending 1 never dips, zero exceptions; realized first-dip
levels exactly equal {bit_length(3^a)}; the dipping a unique per
level), audits the Step 3 threshold on every first-dip class in
range against exact orbit values on both sides of N_p, checks the
n = 1 class data by direct computation, and carries mutation
probes falsifying a parent-level survival test and a shifted dip
law. Quick about 0.07 s, full about 0.1 s; exact integers only.
