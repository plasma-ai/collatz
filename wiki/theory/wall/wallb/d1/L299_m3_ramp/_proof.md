---
name: theory/wall/wallb/d1/L299_m3_ramp/_proof
title: Proof of L299 (the M = 3 re-certification ramp)
desc: |
  Proof of L299 (the M = 3 ramp): the head-ledger identity by
  block bookkeeping; the bound 4O <= 3N - 6 by the two-case
  payment argument (3U + S >= 3 except at the N = 3 cell); the
  two equality mechanisms; the no-constant finding by witness;
  and the extremal word's optimality at every truncation by
  exact pattern arithmetic.
tags: []
sources: []
created: 2026-07-24T02:00:00Z
updated: 2026-10-07T19:52:54Z
---

# Proof of L299 (the M = 3 re-certification ramp)

***

Notation as in the statement: interior offsets 1..m, m = N - 1; a
legal word has offset 1 even, maximal 1-runs r_1, ..., r_t at entry
offsets k_1 < ... < k_t with lengths L_i <= 3 and 3 L_i <= 2 k_i.
The entry cone at L = 1 already forces every k_i >= 2, so each run's
immediately preceding offset k_i - 1 >= 1 is interior and even.

**Blocks and the conservation identity.** Set block_i =
{k_i - 1, ..., k_i + L_i - 1} -- the run plus its preceding even
offset, L_i + 1 offsets. Blocks are pairwise disjoint inside 1..m:
consecutive maximal runs are separated by at least one even offset,
so block_{i+1} begins at k_{i+1} - 1 >= k_i + L_i, one past the end
of block_i. With U = m - Sum_i (L_i + 1) >= 0 the count of offsets
outside all blocks and S = Sum_i (3 - L_i) >= 0 the total shortfall
below run length 3, the identity is pure algebra: O = Sum_i L_i and
Sum_i (L_i + 1) = O + t give

3m - 3U - S = 3(O + t) - (3t - O) = 4O.

**The bound (3U + S >= 3 away from N = 3).** The theorem 4O <=
3m - 3 = 3N - 6 is exactly the claim 3U + S >= 3.

*Case U >= 1:* 3U >= 3 outright.

*Case U = 0:* the blocks tile 1..m as consecutive intervals starting
at offset 1, so the first run enters at k_1 = 2, where 3 L_1 <= 4
forces L_1 = 1 -- contributing 3 - 1 = 2 to S. If a second run
exists, its block starts at offset 3, so k_2 = 4, where 3 L_2 <= 8
forces L_2 <= 2 -- contributing at least 1 more: S >= 3. If t = 1,
then m = L_1 + 1 = 2: this is exactly the exceptional cell N = 3,
word 0 1, O = 1, where the identity reads 4 = 6 - 0 - 2
(consistent) and the general bound 4O <= 3N - 6 = 3 genuinely fails
(4 > 3). If t = 0, then m = 0 -- excluded by N >= 2 having m >= 1
with U = m >= 1.

Hence for every N >= 2 except N = 3: 4O <= 3N - 6, and integrality
of O gives O_max(N) <= floor((3N - 6)/4). At N = 3 the only legal
words are 0 0 and 0 1, so O_max(3) = 1. QED (bound).

**Equality mechanisms.** 3U + S = 3 requires (U, S) = (1, 0) or
(0, 3). The first forces t = 0: S = 0 makes every run length 3,
whose entry gate 9 <= 2k forces k >= 5, so the first block starts
no earlier than offset 4 and offsets 1, 2, 3 are all uncovered --
U >= 3 unless there is no run at all. So t = 0 and m = U = 1: the
all-even N = 2 word, O = 0, equality 0 = 4*0 = 3*1 - 3 = 0 -- the
DEGENERATE mechanism. The second is the RAMP HEAD: U = 0 with
shortfall exactly 3; t = 1 is impossible (a lone run pays
S = 3 - L_1 <= 2), so by the case analysis above L_1 = 1 at
k_1 = 2 (paying 2) and L_2 = 2 at k_2 = 4 (paying 1), leaving
zero shortfall for every later run: all length 3. Either
way 4O = 3m - 3 forces m == 1 mod 4 (as 3m - 3 == 0 mod 4 iff
m == 1 mod 4), i.e. N == 2 mod 4. Both mechanisms are realized (the
N = 2 word; the extremal word below at every N == 2 mod 4), so the
bound is tight -- deficit exactly 6 -- precisely at N == 2 mod 4.
The per-residue deficit table is then arithmetic: d(N) =
3N - 4 floor((3N - 6)/4) = 6 + ((3N - 6) mod 4), giving 6/7/8/9 at
N == 2/1/0/3 mod 4, and d(3) = 9 - 4 = 5 at the exceptional cell.

**The extremal word.** W = 0 1 0 1 1 0 (1110)^omega has entries
L = 1 at k = 2 (3 <= 4), L = 2 at k = 4 (6 <= 8), and L = 3 at
k = 7, 11, 15, ... (9 <= 14, ...): legal, and truncation to any
m offsets only shortens the final run and never moves an entry, so
every truncation is legal. Its odd count is exact pattern
arithmetic: for m >= 6 write m = 6 + 4q + r with r in {0, 1, 2, 3};
the head carries 3 odd offsets, each full (1110) period adds 3, and
the partial period adds r more (its first min(r, 3) = r letters are
ones for r <= 3), so O = 3 + 3q + r. Meanwhile floor((3m - 3)/4) =
3 + 3q + floor((3 + 3r)/4) = 3 + 3q + r for each r in {0, 1, 2, 3}
-- and floor((3m - 3)/4) = floor((3N - 6)/4). The
small truncations m = 1..5 (words 0, 0 1, 0 1 0, 0 1 0 1,
0 1 0 1 1) carry O = 0, 1, 1, 2, 3 = O_max(N) at N = 2..6, the
m = 2 case being the exceptional cell's word. So ONE word attains
O_max(N) at every N >= 4 (and at N = 2), witnessing sharpness of
the floor form everywhere at once. QED (sharpness).

**The no-constant finding.** At N == 2 mod 4 the sharp value is
O_max = (3N - 6)/4 exactly, so 3 O_max = (9N - 18)/4 > 2N iff
N > 18: from N = 22 on, every N == 2 mod 4 carries a legal word
with 3O > 2N. The least such witness is the extremal word's N = 22
truncation, O = 15 (3*15 = 45 > 44); the witness the statement
files is the N = 26 truncation, O = 18 (3*18 = 54 > 52). Hence no
inequality of the shape 3O <= 2N - c with c >= 0 holds over the
M = 3 constraint set: the M = 2 ledger's shape does not survive the
depth-cap increase, and the sharp form genuinely lives on the
4O-vs-3N ledger. QED.

**What the proof does not do.** It prices no M >= 4 ramp (the
generalized identity (M+1)O = Mm - MU - S_M holds by the same
algebra, but the two-case payment argument above breaks at M >= 4,
where a single uncovered offset pays M, strictly less than the
sharp deficit -- the general-M study, cited by alias on the claim
page, proves those cases by a different engine). It makes no
realization claim: W and every word here are engineered exhibits
over the constraint set, and whether any integral orbit walks them
is not touched. The funded intersection -- which cells (O, N)
survive both this ramp and the funding ledger -- is L300's
corollary.
