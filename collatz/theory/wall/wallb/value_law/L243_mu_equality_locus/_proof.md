---
name: theory/wall/wallb/value_law/L243_mu_equality_locus/_proof
title: Proof of L243 (mu-equality locus of the trailing-one ladder)
desc: |
  Proof of L243: LS in three observations (unique loop letter,
  partition by anchor-adjacent value, ladder bijection), LS-REC in
  one line from the suffix decomposition rho(W) = q rho(P) +
  2^{E'-e_u} with the R = 1 boundary witness, EQ-CHAR as a finite
  table comparison, and the (5, +1) period-2 block law.
tags: []
sources: []
created: 2026-07-23T23:15:58Z
updated: 2026-07-23T23:15:58Z
---

# Proof of L243 (mu-equality locus of the trailing-one ladder)

***

Conventions as in the statement; all chain, word, rho, and census
objects as fixed on
[[theory/wall/wallb/value_law/L253_margin_collatz_comparison/_index|L253]].
Fix a loop-admitting (q, c), so q + c = 2^s with s = v_2(q + c).

## Theorem LS (last-step dichotomy)

Three observations.

1. **The loop letter is unique, and it is the only letter returning
   to the anchor.** A backward step from 1 with letter e lands on
   (2^e - c)/q; this equals 1 iff 2^e = q + c iff e = s. So among
   the backward parents of the anchor, exactly one is 1 itself (via
   the letter s), and every other parent is a higher preimage
   u = (2^e - c)/q with e != s.

2. **Partition.** Every realized (r+1, E') INTO-1 chain with
   r + 1 >= 2 has an anchor-adjacent value u = v_r' (one walk step
   from 1). By observation 1, either u = 1 -- the chain's last orbit
   step is the self-loop, its letter is s, and stripping it leaves a
   realized (r, E' - s) chain -- or u != 1, a chain counted by the
   loop-free branch LF_c(r+1, E'). The two cases are disjoint and
   exhaustive, so the census minimum is the minimum of the two
   branch minima, an empty branch reading +infinity.

3. **The u = 1 branch is the ladder image, bijectively.** Stripping
   the trailing self-loop letter and appending it are mutually
   inverse maps between the realized (r, E' - s) chain set and the
   u = 1 chains at (r+1, E'): appending never fails (the loop step
   is realized at the anchor by observation 1), stripping a u = 1
   chain always lands on a realized chain, and both maps fix v_0.
   By the append law of L253, rho transforms by
   rho' = q rho + 2^{E'-s} along this bijection, so the u = 1
   branch minimum is exactly q mu_c(r, E'-s) + 2^{E'-s}.

Together: mu_c(r+1, E') = min(q mu_c(r, E'-s) + 2^{E'-s},
LF_c(r+1, E')). QED

## Theorem LS-REC (anchored-census recursion, R >= 2)

Let W be a realized (R, E') INTO-1 chain whose anchor-adjacent value
is u != 1, entered with letter e_u (so u = (2^{e_u} - c)/q). Its
proper prefix P = (v_0 -> ... -> u) is a realized (R-1, E'-e_u)
INTO-u chain, and W is P followed by the single step u -> 1. The
walk-word suffix decomposition of the affine constant gives, in one
line (the same subtraction as the append law, applied at the u
step):

    rho(W) = q rho(P) + 2^{E' - e_u}.

Minimizing over chains with fixed entry u and then over the
admissible u: the entry letters are exactly those with
u = (2^{e_u} - c)/q an odd positive integer and e_u != s, and a
preimage u divisible by q is a BACKWARD LEAF -- no odd v has
(q v + c) with odd part divisible by q, so u has no backward parents
and carries no chains of length R - 1 >= 1. Hence only the non-leaf
higher preimages contribute:

    LF_c(R, E') = min_u [ q mu^u_c(R-1, E'-e_u) + 2^{E'-e_u} ],

empty minima +infinity. QED

**Boundary.** At R = 1 the display fails: a (1, E') chain is a
single step v_0 -> 1 with empty prefix, so the right side reads
+infinity while LF is finite whenever some higher preimage is
itself the chain's source. Witness: (1, 6) at c = +1, q = 3 --
21 -> 1 with letter 6 is realized (u = v_0 = 21), while no
length-0 INTO-u census exists to recurse on. The recursion's scope
R >= 2 is load-bearing, not cosmetic.

## Corollary EQ-CHAR

EQ(r, E) asks whether mu_c(r+1, E+s) equals the ladder value
q mu_c(r, E) + 2^E. By LS the left side is the minimum of the
ladder branch (exactly that value, by the bijection) and
LF_c(r+1, E+s); so equality holds iff the ladder branch weakly
undercuts the loop-free branch, and by LS-REC the loop-free branch
is a finite minimum of anchored census values -- a finite table
comparison per cell. The exchange mechanism is visible in the
recursion's shape: a beater entering at u pays entry letter
e_u > s (larger than the ladder's letter: u(e) = (2^e - c)/q is
strictly increasing over its integral points with u(s) = 1, so a
beater's u > 1 forces e_u > s) and gains the smaller
additive term 2^{E'-e_u}: 2-adic budget arbitrage, prefix budget
against entry letter. QED

## The r = 1 loci, exactly and for every E

Every realized rank-1 census entry (INTO-1 or INTO-u) has rho = 1
exactly, by the margin identity. So EQ(1, E) reduces to
beater-letter realizability at budget E + s, and the prefix
congruence 2^f u == c (mod 3) pins the killers: u = 85 (e_u = 8)
fires at every even E >= 8 on c = +1, and u = 43 (e_u = 7) at every
odd E >= 7 on c = -1, while the smaller-letter preimages never fire
at the realized parities. The loci are therefore exactly
E in {2, 4, 6} at c = +1 and E in {1, 3, 5} at c = -1, and
EQ(1, .) is eventually constant FALSE for every E, not only in the
visible window. Machine face: direct rank-2 enumeration at every
realized E <= 60 (the filed fence was 30) realizes the loci exactly,
with the killers realizable at every failing E. QED

## The period-2 face, and why the scope is period-1

The loop-admitting hypothesis is used exactly once: to know the
anchor's self-loop EXISTS and is unique. At (5, +1), q + c = 6 is
not a 2-power, so no period-1 self-loop exists -- but 1 lies on the
2-cycle {1, 3} of M_{5,+1} (backward from 1: letter 4 reaches 3,
then letter 1 returns to 1). Extending a realized (r, E) chain
through the full cycle (orbit letters 1 then 4 at the anchor end)
is always realized, keeps v_0, and lands at (r + 2, E + 5);
subtracting 25 times the original margin identity from the extended
one gives the block law directly:

    rho'' = 2^{E+5} - 25 2^E + 25 rho = 25 rho + 7 2^E,

with E-shift 1 + 4 = 5 and v_0 fixed. So anchored censuses at
non-admitting pairs can still carry exact cycle-transport laws;
what fails is the SINGLE-LETTER dichotomy, not transport as such.
The honest general object is "1 on a T-cycle vs not" (2-power =
period-1), and the period-k extension of EQ-CHAR is a door, not a
theorem.

## What the machine checks add

The theorems above are exact and complete as proofs; the machine
leg pins the DATA clauses of the statement (counts, censuses,
loci, agreements), which are finite computations at the stated
fence, and re-verifies the theorems as executable identities: the
partition from disjoint tallies, the bijection by counting, the
recursion against freshly enumerated INTO-u censuses, and the
R = 1 witness. See the claim page and `evidence/main.py`.
