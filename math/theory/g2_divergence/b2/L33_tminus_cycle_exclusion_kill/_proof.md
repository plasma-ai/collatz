---
name: theory/g2_divergence/b2/L33_tminus_cycle_exclusion_kill/_proof
title: Proof of L33 (T-minus cycle-exclusion kill)
desc: |
  Proof of L33: Lemma M by finite-level maps (well-definedness,
  per-parity bijectivity via (Nd), the 2^j word-count induction,
  axiom bookkeeping with the tight all-depths Ax3), the 3n-1
  witness by exact orbit arithmetic, and the no-go consequence by
  entailment at the single member T_minus.
tags: []
sources: []
created: 2026-07-23T20:40:00Z
updated: 2026-09-18T13:38:46Z
---

# Proof of L33 (T-minus cycle-exclusion kill)

***

Throughout, "residue" means residue mod a power of 2, V_k is the
k-itinerary (parity word) as on
[[theory/g2_divergence/b2/L32_class_a_statistics/_index|L32]] (whose axiom
statements Ax1-Ax3 are consumed here as definitions), and T_b is a
Level-M system with level j, offsets b, and hypotheses (WD) (and (Nd)
when j >= 2) as in the statement. Note 3n + b(r) is even whenever n is
odd (both summands odd), so the odd branch's division by 2 is exact.

For j = 1, (Nd) holds automatically: the odd residues mod 4 are 1 and
3, carrying the same offset b(1), and (3*3 + b(1))/2 - (3*1 + b(1))/2
= 3 is odd, so the two images differ mod 2.

## Part (a): Lemma M

**Step 1 (level maps).** For m >= j define
tau_m : Z/2^{m+1} -> Z/2^m by

tau_m(r) = r/2 mod 2^m (r even);
tau_m(r) = (3r + b(r mod 2^j))/2 mod 2^m (r odd).

This is well defined: a class r mod 2^{m+1} has a well-defined parity,
and, if odd, a well-defined offset (since m + 1 >= j); 3r + b is
determined mod 2^{m+1} by r mod 2^{m+1}; and exact division by 2 maps
residues mod 2^{m+1} to residues mod 2^m. By construction, for every
n in N: T_b(n) mod 2^m = tau_m(n mod 2^{m+1}).

**Step 2 (each parity branch of tau_m is a bijection).** The even
classes mod 2^{m+1} number 2^m, and r = 2t |-> t is plainly a bijection
onto Z/2^m. For the odd classes (also 2^m of them) it suffices to prove
injectivity of r |-> (3r + b(r mod 2^j))/2 mod 2^m. Suppose two odd
classes r, r' mod 2^{m+1} have equal images mod 2^m; doubling, 3r +
b(r mod 2^j) = 3r' + b(r' mod 2^j) mod 2^{m+1}.

- If r = r' mod 2^j (same offset): 3(r - r') = 0 mod 2^{m+1}, and 3 is
  odd, so r = r' mod 2^{m+1}.
- If r != r' mod 2^j: reduce the equal images mod 2^j (possible since
  m >= j). The reductions of r, r' mod 2^{j+1} are odd classes with
  equal (Nd)-images mod 2^j, so by (Nd) they agree mod 2^{j+1}, hence
  mod 2^j -- contradicting r != r' mod 2^j.

An injective self-map between finite sets of equal size 2^m is a
bijection.

**Step 3 (word counts on residues).** Claim: for every k >= 0 and
w in {0,1}^k,

#{r in Z/2^{k+j} : V_k(r) = w} = 2^j,

where V_k on residue classes is defined by reading the parity and
applying tau_m down through the levels m = k+j-1, ..., j (each step
consumes one power of 2, and the modulus never drops below 2^j, so
parities and offsets stay readable).

Induction on k. Base k = 0: all 2^j classes carry the empty word.
Step k -> k+1: a class r mod 2^{k+1+j} has V_{k+1}(r) = (w0, w) iff
parity(r) = w0 and V_k(tau_{k+j}(r)) = w. By Step 2, tau_{k+j}
restricted to the parity-w0 classes mod 2^{k+1+j} is a bijection onto
Z/2^{k+j}; by induction the target contains exactly 2^j classes with
V_k = w; pulling back gives exactly 2^j classes mod 2^{k+1+j}. QED
claim.

**Step 4 (axioms).** Ax1: s = id on N gives count(N) = N exactly, so
C0 = 1 works. Ax2: even steps are exact; odd steps satisfy
|T_b(n) - 3n/2| = |b(n mod 2^j)|/2 <= (1 + max_r |b(r)|)/2 = C1 (the
generous form keeps C1 >= 1 as the class definition requires). Ax3: by
Step 3,

count(w, N) = sum over the 2^j classes r with V_k(r) = w of
#{1 <= n <= N : n = r mod 2^{k+j}},

and each summand is N/2^{k+j} + eps with |eps| <= 1, so

|count(w, N) - N 2^(-k)| <= 2^j <= C2 = 2^j + 1, for every k and N.

This is stronger than Ax3 as stated on L32 (which allows C2 N^(1/2)
error and restricts the depth to k <= (1/2) log2 N); Level-M members
satisfy the tight all-depths form. (Constant note: Step 3 in fact
yields error <= 2^j -- less than 1 on each of the exactly 2^j residue
classes realizing w. The official constant C2 = 2^j + 1 is kept
deliberately generous; every consumer bound holds a fortiori.)
QED Lemma M.

## Part (b): the 3n-1 witness

**Membership.** T_minus is Level M with j = 1, b = -1. (WD): for odd
n >= 1, (3n - 1)/2 >= 1 with equality iff n = 1; even steps stay in
Z_{>=1} trivially. (Nd) is automatic at j = 1. Lemma M applies:
T_minus is in class A with (C0, C1, C2) = (1, 1, 3).

**Cycles, by exact arithmetic** (each arrow is one application of
T_minus; machine-checked in `evidence/main.py`):

- 1 -> (3*1 - 1)/2 = 1: fixed point.
- 5 -> 7 -> 10 -> 5: (15 - 1)/2 = 7; (21 - 1)/2 = 10; 10/2 = 5.
- 17 -> 25 -> 37 -> 55 -> 82 -> 41 -> 61 -> 91 -> 136 -> 68 -> 34 ->
  17: odd steps (3n - 1)/2 at 17, 25, 37, 55, 41, 61, 91; even
  halvings at 82, 136, 68, 34.

The three cycles are pairwise disjoint (their element lists share no
value).

**Infinite non-reaching-1 set.** The forward orbit of 5 * 2^m is
{5 * 2^i : 0 <= i <= m} followed forever by the cycle {5, 7, 10}, and
no element of that orbit equals 1 (all are >= 5). Hence
{5 * 2^m : m >= 0} is an infinite subset of B(T_minus); the 11-cycle
through 17 is a further subset disjoint from the 5-cycle. QED (b).

## Part (c): the no-go consequence

Let Q be any statement holding in every member of class A; then Q
holds for T_minus. The entailment in question is evaluated at members
where the target statement is concrete: in any member whose point set
lies in Z_{>=1} and contains 1, "the non-reaching-1 set" names
B(M) = {x : no iterate of x equals 1}. If Q entailed "B(M) is empty"
(resp. "M has a unique cycle in Z_{>=1}") over all such members, both
would hold at T_minus -- but by (b), B(T_minus) is infinite and
T_minus has three disjoint cycles. So neither entailment holds, for
any such Q. Since L32's statements (i)-(ii) are themselves
consequences of Ax1-Ax3, adjoining them to Q changes nothing.
Abstract members without a designated 1 never enter the entailment.
QED (c).

**Consistency remark (not needed for the proof).** L32 applies to
T_minus, so the 3n-1 system has density-1 finite stopping time -- the
Terras-type counting never uses the sign of the offset. Every element
of the nontrivial cycles except the cycle minimum has finite stopping
time (e.g. sigma(10) = 1: one step from 10 dips to 5 < 10); the cycle
minima 1, 5 and 17 have sigma = infinity, since a cycle's minimum never
drops below itself, and the infinite family {5 * 2^m : m >= 1} has
sigma = 1. The minima are a finite set, so the density-1 statement is
unaffected. Finite stopping time constrains size dips, not attractor
membership: that is the precise sense in which stopping-time statistics
are blind to the cycle component of B.
