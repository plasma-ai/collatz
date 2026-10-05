---
name: theory/wall/foundations/L45_depth2_reentry_forcing/_proof
desc: |
  Proof of L45 (depth-2 re-entry forcing): (i) by 2-adic valuation
  arithmetic on 3n + 1 = 3(n + 1) - 2, (ii) by the block
  decomposition of the itinerary, (iii) by combining (ii) with
  L31's density window under full liminf bookkeeping, (iv) by the
  inhabited witness (10100)^inf = itinerary of -5 with its positive
  shadows, (v) by negation conjugacy.
tags: []
sources: []
created: 2026-07-23T22:00:00Z
updated: 2026-07-24T21:55:27Z
---

# theory/wall/foundations/L45_depth2_reentry_forcing/_proof

[[theory/wall/foundations/L45_depth2_reentry_forcing/_index|..]]

***

Notation as in the statement: t(n) = v_2(n + 1) and v(n) = v_2(3n + 1)
for odd n; O_K, O_K^{t>=2}, e_K count odd steps, deep odd steps, and
even steps before the cut K; theta := log2/log6.

**(i) Drop identity.** Write n odd with t(n) = tau >= 1, i.e.
n + 1 = 2^tau m with m odd. Then 3n + 1 = 3(n + 1) - 2 =
3 * 2^tau m - 2. If tau >= 2: the first term has valuation
tau >= 2 and the second has valuation 1, so v(n) = v_2(3n + 1) = 1;
moreover T(n) = (3n + 1)/2 and T(n) + 1 = (3n + 3)/2 =
3(n + 1)/2 = 3 * 2^{tau - 1} m, so t(T(n)) = tau - 1 exactly (3m
odd). If tau = 1: n = 1 mod 4, so n - 1 = 0 mod 4 and
3n + 1 = 3(n - 1) + 4 = 0 mod 4, giving v(n) >= 2. The two classes
are exact and exhaust odd n: t >= 2 iff v = 1, and t = 1 iff
v >= 2. QED (i).

**(ii) Halving budget.** The C-itinerary of a positive orbit
decomposes uniquely as an initial maximal even run, then a sequence
of blocks — one odd step followed by its v_j >= 1 halvings — with
at most one block cut mid-run at K. Read within the length-K
prefix: the initial run contributes I_K (cut-relatively: a cut
inside the initial run makes I_K = K and there are no blocks), each
completed block contributes its full v_j, and the open block
contributes its partial run P_K in [0, v_last). Every even step
before the cut lies in exactly one of these — the identity. The
inequality: by (i) a completed t >= 2 block has v_j = 1 and a
completed t = 1 block has v_j >= 2, so the completed blocks alone
contribute at least 1 * (completed deep blocks) + 2 * (completed
shallow blocks). The open block's odd step is counted by O_K but
its run may be dropped entirely; whichever class it belongs to,
under-counting its weight costs at most 2. Discarding I_K and P_K
only strengthens the left side:
e_K >= O_K^{t>=2} + 2 (O_K - O_K^{t>=2}) - 2 =
2 O_K - O_K^{t>=2} - 2. QED (ii).

**(iii) Depth-2 forcing.** Full liminf bookkeeping, no interchange
elided. Fix eps > 0. By
[[theory/wall/foundations/L31_divergent_boundary_conditions/_index|L31]] (divergence
window), liminf_K a_K/K >= theta, so there is K_0 with
a_K/K >= theta - eps for all K >= K_0; with K = a_K + e_K and
a_K = O_K this reads e_K/O_K <= 1/(theta - eps) - 1 for K >= K_0.
Divergence forces O_K -> infinity (a positive integer cannot halve
forever, so infinitely many odd steps occur outright). By (ii),
O_K^{t>=2}/O_K >= 2 - e_K/O_K - 2/O_K, so for K >= K_0:
O_K^{t>=2}/O_K >= 3 - 1/(theta - eps) - 2/O_K. Taking liminf in K
and then eps -> 0: liminf O_K^{t>=2}/O_K >= 3 - 1/theta =
3 - log2(6) = 2 - log2(3) = log2(4/3), using 1/theta = log2(6) =
1 + log2(3). The limsup form follows from
O_K^{t=1} = O_K - O_K^{t>=2} and (i) (t = 1 iff v >= 2). Rational
comparisons against the constant are exact: p/q <= 2 - log2(3) iff
3^q 2^p <= 4^q. QED (iii).

**(iv) Depth >= 3 is not density-forced.** The word
w = (10100)^inf. (a) Golden-mean: cyclically 1,0,1,0,0 has no 11.
(b) Window membership: every prefix of length 5m + r has odd count
2m + [r >= 1] + [r >= 3], so the prefix density converges to 2/5
with error O(1/length), and log2/log6 < 2/5 < 1/2 exactly
(2/5 > log2/log6 iff 6^2 = 36 > 32 = 2^5; 2/5 < 1/2 iff 4 < 5):
the density sits strictly inside the open window. (c) Depth-2
bound: the odd steps of w alternate between blocks "10" (v = 1,
hence t >= 2 by (i)) and "100" (v = 2, hence t = 1), so the deep
share among odd steps is exactly 1/2 >= log2(4/3) (exact:
1/2 >= 2 - log2(3) iff log2(3) >= 3/2 iff 9 >= 8). Realization: -5
is odd in Z_2 (-5 = 3 mod 4) and the exact C-cycle is
-5 -> -14 -> -7 -> -20 -> -10 -> -5 with parity word 10100; by
[[theory/wall/foundations/L30_golden_mean_conjugacy/_index|L30]]'s conjugacy, -5 is
the UNIQUE point of Z_2 with itinerary w. Its odd values are -5
(t(-5) = v_2(-4) = 2) and -7 (t(-7) = v_2(-6) = 1): every odd step
has t <= 2, so the realized depth-3 share is zero. Prefix
inhabitation in Z+: the depth-d cylinder of w is the residue class
of -5 mod 2^{E+1} (E = zeros among the first d - 1 symbols; the
cylinder is clopen and is exactly one class at the tight modulus),
and every residue class contains positive integers — e.g.
n = 27 = -5 mod 32 follows the first full period:
27 -> 82 -> 41 -> 124 -> 62 -> 31. Since w satisfies (a), (b), (c)
and realizes depth-3 share zero, no consequence of (a)-(c) alone
can force a positive depth-3 share. QED (iv).

**(v) Sign-blindness.** N(x) = -x maps Z_2 to itself, preserves
parities, and conjugates the 3n+1 charter dynamics to the 3n-1
charter dynamics branch-by-branch: N(C(x)) = C^-(N(x)) with
C^-(m) = m/2 on evens and 3m - 1 on odds. The (v,t) data transfer:
v_2((-x) + 1) = v_2(x - 1) and v_2(3(-x) - 1) = v_2(3x + 1), so
the frame carries across with the mirror's conventions. Items
(i)-(iii) use only parity/valuation identities and the density
window, which holds verbatim for 3n-1 on Z+ (L31's cousin display);
the witness maps to the positive cycle 5 -> 14 -> 7 -> 20 -> 10 of
3n-1 — the standard cousin witness. Nothing in this claim
distinguishes +1 from -1: any depth >= 3 forcing must consume
non-density inputs. QED (v).
