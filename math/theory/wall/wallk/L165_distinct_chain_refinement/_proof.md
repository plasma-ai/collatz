---
name: theory/wall/wallk/L165_distinct_chain_refinement/_proof
title: Proof of L165 (distinct-chain window refinement)
desc: |
  Proof of L165: the root-choice asymmetry, the one-step
  plain-reading refutation (q - 1, 1) at every odd q, the odd-root
  witness family (oddpart(q - 1), 1) with its exact degeneracy
  locus q = 2^m + 1, the telescoped structural identity with
  strictness by coprimality, the resulting bound, and the exact
  depth-<=2 exclusion at q = 9.
tags: []
sources: []
created: 2026-07-23T22:27:09Z
updated: 2026-07-23T22:27:09Z
---

# Proof of L165 (distinct-chain window refinement)

***

Throughout, q is odd, q >= 3, and the map is the charter family
M_{q,-1} in Syracuse block form: S(v) = (qv - 1)/2^(v_2(qv - 1)) on
odd v. A backward chain of depth r is (v_0, ..., v_r), positive
integers, v_1, ..., v_r odd, with q v_(j+1) - 1 = 2^(sigma_j) v_j
and sigma_j >= 0 for j = 0..r-1; E = sum_j sigma_j; the window is
2^E v_0 > q^r. Write oddpart(n) for the largest odd divisor of n.

## 0. The root is the only place with a choice

For j >= 1 the value v_j is odd, so 2^(sigma_j) is the full 2-power
of q v_(j+1) - 1 and sigma_j = v_2(q v_(j+1) - 1) is forced; the
interior of a chain is rigid. At the root, v_0 is only required to
be a positive integer, so any sigma_0 with
0 <= sigma_0 <= v_2(q v_1 - 1) is legal and v_0 carries the
unextracted even part. This asymmetry is the whole content of the
root-parity split below: the plain reading admits a root-side
degree of freedom that the odd-root reading closes.

## 1. The plain reading fails at every odd q >= 3

Take the depth-1 chain (v_0, v_1) = (q - 1, 1) with sigma_0 = 0.
It is a chain: q * 1 - 1 = q - 1 = 2^0 (q - 1), and
sigma_0 = 0 <= v_2(q - 1). Its budget is E = 0. The values are
distinct: q - 1 >= 2 > 1. The window fails:
2^E v_0 = q - 1 < q = q^1. At q = 3 this is the chain (2, 1); at
q = 5 it is (4, 1). (Partial extraction need not stop at
sigma_0 = 0: at q = 5 the chain (2, 1) with sigma_0 = 1 is another
instance, 2^1 * 2 = 4 < 5.) Since q was arbitrary, no odd q admits
the plain distinct-chain window. QED (1).

## 2. The odd-root reading fails wherever q - 1 keeps an odd part

Now require v_0 odd. Then sigma_0 is forced to full extraction and
the chain reversed is a genuine forward orbit segment:
v_j = S(v_(j+1)) for every j, so (v_r, ..., v_0) is an r-step
S-orbit with pairwise-distinct values.

Take the depth-1 chain (v_0, v_1) = (oddpart(q - 1), 1) with
sigma_0 = v_2(q - 1). It is an odd-root chain:
q * 1 - 1 = q - 1 = 2^(v_2(q - 1)) oddpart(q - 1), and the root is
odd by construction. Budget E = v_2(q - 1); the window fails:
2^E v_0 = q - 1 < q. The values are distinct iff
oddpart(q - 1) != 1. Hence at every odd q with oddpart(q - 1) > 1
-- equivalently, every odd q whose q - 1 is not a power of 2, and
all such odd q are >= 7 -- the odd-root reading is refuted. QED (2).

**Degeneracy locus, exactly.** The family produces no witness
precisely when oddpart(q - 1) = 1, i.e. when q - 1 is a power of 2,
i.e. q = 2^m + 1: there the candidate chain is (1, 1), which
repeats a value. The set of odd q >= 3 with q - 1 a 2-power is
{3, 5, 9, 17, 33, 65, ...}; on [3, 31] it is exactly {3, 5, 9, 17}.
This is why the open set of clause (3) has that form: it is the
degenerate locus of the one-step family, not a search horizon. The
refutation instrument is uniform in construction but not uniform in
effect -- a proof or refutation on the degenerate locus needs a
genuinely different mechanism, and none is known (see the door
consolidated_open_set; the search fences and their honesty
asymmetry are stated in clause (3) of the statement and re-executed
in evidence/).

## 3. The structural identity and the bound

**Identity.** For any odd-root chain, multiply the step relations
q v_(j+1) - 1 = 2^(sigma_j) v_j over j = 0..r-1:

2^E v_0 * PROD_(j=1..r-1) v_j = PROD_(j=1..r) (q v_j - 1).

Each right-hand factor rewrites as q v_j (1 - 1/(q v_j)), so the
right side is q^r * PROD_(j=1..r) v_j * PROD_(j=1..r)
(1 - 1/(q v_j)). Canceling PROD_(j=1..r-1) v_j (all nonzero)
leaves the exact identity

2^E v_0 = q^r v_r PROD_(j=1..r) (1 - 1/(q v_j)).

**Strictness.** Equality 2^E v_0 = q^r is impossible for r >= 1:
from q v_1 - 1 = 2^(sigma_0) v_0 we get q v_1 = 1 mod v_0, so
gcd(q, v_0) divides 1; with v_0 odd and gcd(2, q) = 1, the equation
2^E v_0 = q^r forces v_0 = q^r and 2^E = 1 -- but gcd(q, v_0) = 1
then forces q^r = 1, contradicting q >= 3.

**Bound.** If an odd-root chain with pairwise-distinct values
violates the window, then 2^E v_0 <= q^r, and by strictness
2^E v_0 < q^r; dividing the identity by q^r gives

v_r PROD_(j=1..r) (1 - 1/(q v_j)) < 1.

QED (4). The force of the bound comes from distinctness: each
factor 1 - 1/(q v_j) is smallest at small odd v_j, and a
distinct-valued chain can spend each small odd value at most once
-- the product over any set of DISTINCT odd values v with more than
one element stays well above the product with values repeated at 1.

## 4. Depth <= 2 exclusion at q = 9

Let q = 9 and let (v_0, ..., v_r) be an odd-root chain with
pairwise-distinct values violating the window, r <= 2. By the bound,
v_r PROD_(j=1..r) (1 - 1/(9 v_j)) < 1.

**Depth 1.** v_1 (1 - 1/(9 v_1)) = v_1 - 1/9 < 1 forces v_1 = 1
(odd positive). But the chain from v_1 = 1 is
9 * 1 - 1 = 8 = 2^3 * 1, so v_0 = 1 = v_1: values repeat.
Contradiction.

**Depth 2.** If v_2 >= 3 then, using 1 - 1/(9 v_1) >= 8/9 (from
v_1 >= 1) and 1 - 1/(9 v_2) >= 26/27 (from v_2 >= 3),

v_2 (1 - 1/(9 v_1)) (1 - 1/(9 v_2)) >= 3 * (8/9) * (26/27)
= 624/243 > 1,

contradicting the bound. So v_2 = 1; then v_1 = S(1) = 1 = v_2:
values repeat. Contradiction. QED (5).

(The same two moves do not close depth 3 at q = 9: the bound forces
v_3 = 1 or v_3 = 3 with tightly constrained interiors, but v_3 = 3
survives the counting -- S(3) = 13, S(13) = 29, ... -- and the
window there holds by computation, not by this argument. Depth >= 3
at q = 9 is covered only by the searches at their fences.)

## 5. Why this cannot be pushed further as stated

The one-step family is the complete refutation mechanism available
at this level of generality, and section 2 shows exactly where it
dies. On the degenerate locus q = 2^m + 1, every depth-1 odd-root
chain from v_1 = 1 collapses to (1, 1), and deeper witnesses would
need the structural bound's product to dip below 1 using distinct
odd values -- at q = 3 the searched segments (exhaustive per seed
range) never do, and at q = 5, 9, 17 none is found within the
stated fences. Whether the bound can be beaten on the degenerate
locus is precisely the open door; nothing in this page's mechanism
decides it.
