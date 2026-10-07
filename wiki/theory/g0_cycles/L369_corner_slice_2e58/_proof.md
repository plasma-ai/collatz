---
name: theory/g0_cycles/L369_corner_slice_2e58/_proof
title: Proof of L369 (corner-cell bottom slice, no cycle minimum)
desc: |
  Proof of L369: the crossing-time expansion of the cycle equation
  at the corner cell, the ones-run lemma, the floor-adic pinch, the
  per-zero-run candidate superset with exact whole-slice accounting,
  the DIP and BUDGET kill certificates and their soundness, the
  certified integer constants, and the census record that closes the
  slice; controls and the 2^60 boundary.
tags: []
sources: []
created: 2026-07-23T18:05:00Z
updated: 2026-10-07T20:21:13Z
---

# Proof of L369 (corner-cell bottom slice, no cycle minimum)

[[theory/g0_cycles/L369_corner_slice_2e58/_index|..]]

***

Throughout, the map is the shortcut map; on odd x one odd step is
x -> (3x+1)/2^{v_2(3x+1)}, and the letter of the step is
a = v_2(3x+1) >= 1. Fix the corner cell K = 205632218873398596256,
A = 325919355854421968365, Delta = 2^A - 3^K > 0 (positivity is
re-certified below), and the cell floor T' = (3^K - 2^K)/Delta.

## 1. The cycle equation at the cell

By the cycle equation (L2), a cycle with exactly K odd steps and A
total halvings, rotated to start at its minimum x (odd, first step
odd), satisfies x Delta = S(w), where w = (a_1, ..., a_K) is its
letter word, c_j = a_1 + ... + a_j (c_0 = 0), and

S(w) = sum_{j=0}^{K-1} 3^{K-1-j} 2^{c_j}.

Since every a_i >= 1, the excess d_j := c_j - j is nonnegative and
non-decreasing. The all-ones word gives the minimum value
S = 3^K - 2^K, so x > T' forces some d_j >= 1 with j <= K - 1, and
the relative height eta := (x - T')/T' = (S(w) - (3^K - 2^K)) /
(3^K - 2^K) is determined by the word alone.

## 2. The crossing-time expansion

For a level t >= 1 let s_t := min { j >= 1 : d_j >= t } (s_t := K
when the level is first reached by the final letter, which
contributes nothing below). Writing 2^{c_j} - 2^j =
2^j (2^{d_j} - 1) and expanding 2^{d_j} - 1 = sum_{t=1}^{d_j}
2^{t-1}, then swapping the j- and t-sums and summing the geometric
j-tail from s_t,

eta (1 - (2/3)^K) = sum_{t : s_t < K} 2^{t-1} [ (2/3)^{s_t} -
(2/3)^K ].

This is pure algebra: it holds for every positive-letter word at
every cell, cycle-realizable or not, and all terms are nonnegative.
(Evidence re-checks it as an exact identity in rational arithmetic
on random words across small cells.)

## 3. The ones-run lemma and the floor-adic pinch

**Ones-run lemma.** For odd x with v_2(x + 1) = r, the orbit letters
satisfy a_1 = ... = a_{r-1} = 1 and a_r >= 2. Induction: x =
2^{r+1} s - 1 gives 3x + 1 = 2 (3 2^r s - 1), so a_1 = 1 and the
next value is 3 2^r s - 1 == -1 mod 2^r; and a_1 = 1 iff x == 3 mod
4. Hence the first crossing of the excess is exactly the zero-run
length: s_1 = v_2(x + 1).

**The pinch.** Keeping only the t = 1 term of the expansion,

(2/3)^{s_1} - (2/3)^K <= eta (1 - (2/3)^K), hence (2/3)^{s_1} <=
eta + (2/3)^K (1 + eta). (*)

Real closeness to the floor (small eta) therefore forces 2-adic
closeness to -1 (large v_2(x+1)): the minimum of a cycle at the cell
lying h above the floor must satisfy v_2(x+1) >= log_{3/2}(T'/h) up
to the (2/3)^K correction. The literature's ceil form of this law
(x == -1 mod 2^{ceil(log_{3/2}(T'/(x - T')))}) can overstate the
forced depth by one bit in a tie window of relative width
2^{-10^19}; the per-integer inequality (*) is the safe form, and it
is what every certificate below implements. For the slice in
question the first integer above the floor already sits in band
r = 126 (certified below), forcing x == -1 mod 2^127 there.

## 4. The candidate superset and whole-slice accounting

Fix the slice (T', T' + H], H = 2^58. Its integers are exactly
floor(T') + 1, ..., floor(T') + H (the fractional part of T' is
certified interior to (0,1)), of which exactly H/2 = 2^57 are odd;
even integers are not shortcut-cycle elements at an odd-step start.

**Per-zero-run superset.** For exact zero-run length z = v_2(x+1),
x lies in the class x == 2^z - 1 mod 2^{z+1}, and by (*) with
s_1 = z, x can be a cycle minimum only if (2/3)^z <= eta (1 +
2^{-90}): the slack 2^{-90} dominates the true correction
(2/3)^K (1 + eta)/eta < 2^{-900} because eta >= (1 - frac(T'))/T' >
2^{-75} for every slice integer. With the certified lower bound
T_LO/2^400 <= T', the keep test

3^z (x 2^400 - T_LO)(2^90 + 1) >= 2^z T_LO 2^90

is a pure integer inequality whose keep region per z is an upper
interval of the class. The candidates of the slice are the kept
class members over all z; every other odd integer of the slice is
excluded as a cycle minimum by (*) directly.

**Band form and accounting.** Equivalently, with band edges
E_r = floor(T (1 + (2/3)^r)) (r = 1..200, each certified farther
than 2^-84 from the nearest integer, so floors are unambiguous and
no congruence faces a tie), band r = (E_{r+1}, E_r] holds the
candidates x == -1 mod 2^{r+1}. The truncated bands tile the slice
exactly: summed over bands, the odd integers of the slice total
2^57 at every rung — nothing in the slice escapes the partition
into candidates and (*)-excluded non-candidates. The two
enumeration geometries are implemented independently in evidence
and agree integer-for-integer, at 2^58 on the census
1,042,488,102, and across the ladder 332 (2^50), 581,384 (2^54),
26,183,104 (2^56), 168,539,064 (2^57), 7,234,909,258 (2^59),
47,934,314,122 (2^60), 85,728,330,448,803 (2^64). The least
candidate of the 2^58 slice sits at height 87,456,263,410,090 above
the floor, with z = 47.

## 5. The kill certificates

Each candidate x is scanned along its exact forward orbit to depth
n <= 3000. Both certificates are one-sided in x over the walked
letter prefix, which is x's forced orbit.

**DIP.** If the orbit reaches x_n < x at some n <= 3000 < K, then x
is not the minimum of any cycle through x. (The depth bound n < K
is load-bearing: a cycle returns to x after exactly K odd steps,
and the certificate must never read the return as a dip. The
positive control below exhibits the false-fire one step past the
legal range at a small cell.)

**BUDGET.** Truncate the crossing-time expansion at depth n and
lower-bound the tail by monotonicity of d: with
P_n = sum_{j=1}^{n} 3^{n-j} (2^{c_j} - 2^j) (the walked prefix's
contribution, P_n <- 3 P_{n-1} + 2^{c_n} - 2^n) and d_n = c_n - n,

eta >= [ P_n + (2^{d_n} - 1) 2^{n+1} (1 - (2/3)^{K-1-n}) ] / 3^{n+1},

using 3^K - 2^K <= 3^{n+1} 3^{K-1-n}. For n <= K - 172 the tail
factor satisfies 1 - (2/3)^{K-1-n} >= 1 - 2^{-100} (since
(2/3)^{171} < 2^{-100}), so with T_LO220 = floor(T' 2^220) <= T'
2^220 the pure integer inequality

( P_n 2^100 + (2^{d_n} - 1)(2^100 - 1) 2^{n+1} ) T_LO220 >
3^{n+1} 2^100 ( x 2^220 - T_LO220 )

certifies that the truncated budget already exceeds a certified
upper bound on eta(x) — no cycle minimum at the cell can carry this
prefix, and the prefix is forced. BUDGET kills x close to the floor,
DIP kills x far from it; a candidate may admit both, so the
DIP/BUDGET split is engine-order dependent while the totals and the
survivor set are invariant.

## 6. The census record and the theorem

Every one of the 1,042,488,102 candidates of the 2^58 slice was
killed by one of the two certificates, with zero survivors and
maximum certificate depth 251; the record was produced by five
independently implemented engines (distinct enumeration geometries
and kill bookkeeping) agreeing on the census integer-for-integer,
and the aggregate 29,488 DIP + 1,042,458,614 BUDGET on one of them.
Re-running a billion-candidate scan is a compiled-engine workload
(order 10^11 big-integer steps); the evidence here instead
re-certifies every consumed constant bit-for-bit, re-derives both
enumeration geometries, and re-kills the full 2^50 and 2^54 slices
(332 and 581,384 candidates, zero survivors, max depths 67 and 138,
matching the record) with the identical certificate discipline.

Combining: every odd integer of (T', T' + 2^58] is either excluded
as a cycle minimum by the pinch (*) or killed by an exact
certificate. QED.

## 7. Certified constants

All consumed constants are rebuilt from scratch in integer
arithmetic with directed rounding (no floats, no remembered
digits): ln 2 = 2 atanh(1/3) and ln 3 = ln 2 + 2 atanh(1/5) by
integer series with explicit tail brackets at 520 fractional bits;
Lambda = A ln 2 - K ln 3 certified positive (equivalently
Delta > 0), with floor(Lambda 10^32) = 8900755224 on both sandwich
sides; e^Lambda - 1 bracketed by its degree-5 Taylor sums with
remainder < Lambda^6; and the resulting dyadic sandwich
T_LO/2^400 <= T' <= T <= T_HI/2^400 tight enough to pin
floor(T') = 11235001691093021257301 and the working constant
floor(T' 2^220) — an 89-digit integer — bit-for-bit. The step from
the analytic T = 1/(e^Lambda - 1) down to T' = T (1 - (2/3)^K) is
certified by (2/3)^3 < 1/2 and K/3 > 999.

## 8. Controls

**Positive control.** At the small cell (K, A) = (2, 4), Delta = 7,
the genuine cycle {1, 2} has minimum x = 1 with exact floor 5/7. The
scan does not kill x = 1 at any legal depth n <= K - 1 = 1, and
false-fires at n = 2 — the depth bound is load-bearing, and a
harness with the bound removed would kill a real cycle.

**Mutation control.** Capping the scan depth below the true kill
depths at 2^50 surfaces survivors (a harness that cannot fail proves
nothing); restoring the cap kills all 332.

## 9. Boundary: the 2^60 rung is not claimable

The 2^60 census (47,934,314,122 candidates) is certified as a count,
but the kill run over it is incomplete: the source reports a
contiguous unscanned subrange of 1,073,741,855 integers (about 2^30,
order 10^-9 of the slice's 2^60 integers), but the retained material
supplies neither its exact endpoints and inclusion convention nor
checked coverage of the remainder. No exclusion is asserted at 2^60.
The census grows roughly as H^{log_{3/2} 3} ~ H^{2.71} in the slice
height H (the ladder above: about 46-fold from 2^58 to 2^60); the
[[research/g0_cycles/corner_slice_2e58_l369/doors/rung_2e60/_index|rung_2e60]]
door records the missing completion inputs.
