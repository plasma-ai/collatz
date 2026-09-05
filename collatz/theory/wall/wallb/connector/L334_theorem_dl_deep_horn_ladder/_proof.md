---
name: theory/wall/wallb/connector/L334_theorem_dl_deep_horn_ladder/_proof
desc: |
  Proof of L334 (THEOREM DL): DL-2 by four one-line identities on
  y = x + 1; DL-0 by parity of the cash step; DL-1/DL-3/DL-4/DL-5 by
  combining L332's repay inequality with the DL-2 segment bound, all
  constants reduced to four integer certificates; the all-ones
  corollary with its exact d = 17 threshold; DL-6 by summing the two
  per-hop laws against a geometric escalation; DL-7 by an exact term
  census on the tower word, plus the counterexample analysis showing
  its hypothesis is not removable.
tags: []
sources: []
created: 2026-07-23T23:05:00Z
updated: 2026-07-24T21:55:27Z
---

# theory/wall/wallb/connector/L334_theorem_dl_deep_horn_ladder/_proof

[[theory/wall/wallb/connector/L334_theorem_dl_deep_horn_ladder/_index|..]]

***

Notation as on the claim page and on
[[theory/wall/wallb/connector/L332_theorem_aw_anchored_depth_law/_index|L332]]:
T(x) = (3x + 1)/2 at odd x, x/2 at even x; v(x) = v_2(x + 1);
D3(x) = max_{k>=0}(3 v(T^k x) - 2k); pd iff D3 = 3v;
Phi = x^24 2^{5 D3}, Phi_v = x^24 2^{15 v}, equal at pd points;
C_p = sup{3 v(x_k) - 2(k - p) : k >= p + d, x_k odd}, attained, k*
its first attainment, L = k* - p, O + E = L the hop's odd/even step
counts. y = x + 1 = 2^v m with m odd; H = log2 m; L3 = log2 3. The
sups are attained by the affine-majorant argument on L332's proof
page (certificate 3^3 < 2^5); even points never bind.

Throughout, an inequality between logs of positive integers is
carried by its integer power form: a <= b log2 n + c with a, b, c
integers reads 2^a <= n^b 2^c, exactly equivalent since log2 is
strictly monotone. All certificate arithmetic is integer
cross-multiplication; the four certificates used are 3^3 < 2^5,
3^8 < 2^13 (i.e. L3 < 13/8), 2^84 < 3^53 (i.e. L3 > 84/53), and
3^41 < 2^65 (i.e. L3 < 65/41).

**Lemma DL-2 (y-dynamics, both signs off-pole).** At odd x,
T(x) + 1 = (3x + 1)/2 + 1 = 3(x + 1)/2: the odd step multiplies y
by exactly 3/2 (and the mantissa by exactly 3 when v >= 2, since the
depth decrements by one — L332's AW-1). At even x >= 2,
y' = x/2 + 1 = (y + 1)/2, and (y + 1)/2 <= (2/3)y iff
3(y + 1) <= 4y iff y >= 3, which holds with equality only at x = 2.
Twin side on y_- = x - 1: at odd x, T_-(x) - 1 = (3x - 1)/2 - 1 =
3(x - 1)/2, exactly 3/2; at even x, y'_- = x/2 - 1 = (y_- - 1)/2 <=
(1/2) y_-. For the segment bound: each odd step adds exactly
L3 - 1 to log2 y, each even step adds at most
log2(2/3) = -(L3 - 1), so log2 y_end <= log2 y_start +
(O - E)(L3 - 1). Finally 2^v divides y, so v <= log2 y. QED.

**THEOREM DL.** Let p be a K-local anchor with d = v(x_p) >= 2,
x_p >= 13, K >= p + d - 1. L332's theorem gives the repay
inequality (AW-iii)

    3 v(x_{k*}) >= 3d - 4 + 2L,    x_{k*} pd,    k* >= p + d.

*(DL-0).* The climb's cash step lands even at p + d (AW-1), and
C_p's index set consists of odd points with k >= p + d. So
k* >= p + d + 1, i.e. L >= d + 1. QED.

*(DL-1).* Substituting L >= d + 1 into the repay inequality:
3 v(x_{k*}) >= 3d - 4 + 2(d + 1) = 5d - 2, so
v(x_{k*}) >= ceil((5d - 2)/3), and ceil((5d - 2)/3) > d amounts to
5d - 2 > 3d, true for every d >= 2. At d = 2 this reads
v(x_{k*}) >= ceil(8/3) = 3, so every repay is itself deep. The
asymptotic per-hop rate is 5/3. (Under the loose reading k* >= p + d
— forgetting that the cash point is even — d = 2 would only force
3v >= 5d - 4 = 6, i.e. v >= 2, a fixed point of the escalation map;
DL-0's parity observation kills it.) QED.

*(DL-3).* Bound v(x_{k*}) from above by DL-2:
v(x_{k*}) <= log2 y_{k*} <= log2 y_p + (O - E)(L3 - 1) =
(H_p + d) + (O - E)(L3 - 1). Multiplying by 3 and pairing with the
repay inequality:

    3d - 4 + 2L <= 3 H_p + 3d + 3(O - E)(L3 - 1),

i.e. 2(O + E) - 3(O - E)(L3 - 1) <= 3 H_p + 4, which regroups as

    O(5 - 3 L3) + E(3 L3 - 1) <= 3 H_p + 4.

Both coefficients are positive, with certified rational lower
bounds: 5 - 3 L3 > 5 - 39/8 = 1/8 (from L3 < 13/8) and
3 L3 - 1 > 3(84/53) - 1 = 199/53 > 1/8 (from L3 > 84/53; the
ordering 199/53 > 1/8 is 8 * 199 > 53). So the left side is at
least (1/8)(O + E) = L/8, giving L <= 24 H_p + 32; the integer form
is m_p^24 2^32 >= 2^L. With the sharper certificate L3 < 65/41:
5 - 3 L3 > 5 - 195/41 = 10/41, and 199/53 > 10/41 (199 * 41 >
10 * 53), so (10/41) L <= 3 H_p + 4, i.e. 10 L <= 123 H_p + 164,
integer form m_p^123 2^164 >= 2^{10 L}. QED.

*(DL-4).* H(x_{k*}) = log2 y_{k*} - v(x_{k*}). Bound the first term
above by DL-2 and the second below by the repay inequality
(v(x_{k*}) >= d - 4/3 + (2/3)L):

    H(x_{k*}) <= (H_p + d) + (O - E)(L3 - 1) - d + 4/3 - (2/3) L
              = H_p + 4/3 - [ O(5/3 - L3) + E(L3 - 1/3) ].

Both bracketed coefficients are positive with certified bounds:
5/3 - L3 > 5/3 - 13/8 = 1/24 exactly, and L3 - 1/3 > 84/53 - 1/3 =
199/159 > 1/24. So H(x_{k*}) <= H_p + 4/3 - L/24, i.e.
24 H(x_{k*}) <= 24 H_p + 32 - L, integer form
m_{k*}^24 2^L <= m_p^24 2^32. Sharpened: 5/3 - 65/41 = 10/123
exactly, and 199/159 > 10/123, so
123 H(x_{k*}) <= 123 H_p + 164 - 10 L, integer form
m_{k*}^123 2^{10 L} <= m_p^123 2^164. With DL-0 (L >= d + 1) the
committed form becomes 24 H(x_{k*}) <= 24 H_p + 31 - d. Long repays
burn mantissa: the deep horn pushes toward the all-ones face —
which, by DL-5, cannot anchor deep. That tension is the ladder's
engine. QED.

*(DL-5).* In DL-3's inequality every step carries a coefficient of
at least 5 - 3 L3 (the smaller of the two, since L3 > 1 makes
3 L3 - 1 > 5 - 3 L3 equivalent to L3 > 1), and L >= d, so

    d(5 - 3 L3) <= O(5 - 3 L3) + E(3 L3 - 1) <= 3 H_p + 4.

Committed: d/8 <= 3 H_p + 4, i.e. 24 H_p >= d - 32. Sharpened:
(10/41) d <= 3 H_p + 4, i.e. 123 H_p >= 10 d - 164. QED.

*Corollary (all-ones repulsion).* x_p = 2^d - 1 has m_p = 1, so
H_p = 0, and the sharpened floor 0 >= 10 d - 164 fails for d >= 17
(the committed floor 0 >= d - 32 fails for d >= 33): for d >= 17 the
all-ones point of depth d is never a K-local anchor with
K >= p + d - 1, for any such K. Threshold exactness: the true-L3
repulsion condition d(5 - 3 L3) > 4 is, after multiplying by the
positive log and exponentiating, the integer inequality
2^{5d - 4} > 3^{3d}; direct comparison shows it fails at d = 16 and
holds at d = 17 (and, being equivalent to (5 - 3 L3) d > 4 with a
positive coefficient, persists for all larger d). The display
arithmetic 4/(5 - 3 L3) = 16.32... and the certified coefficient's
4 * 41/10 = 16.4 have the same first integer above, so no sharper
rational certificate for L3 can lower the threshold below 17: with
DL-5's L >= d choice, 17 is the true first repelled depth under
this proof route. (The choice matters: substituting DL-0's sharper
L >= d + 1 into DL-5 lowers the repulsion threshold to d >= 16 —
depth 16 is realized-repelled, C_p(2^16 - 1) = -41 <= 43 = 3d - 5 —
so the exactness of 17 names the L >= d route, not repulsion
itself.) Mechanism of
the repulsion, concretely: since the anchor property fails, L332's
clause (ii) cannot hold, and indeed C_p <= 3d - 5 at these points
(realized at every swept depth), so the mid-climb criterion AW-3
places a pd point at p + 1 whose Phi undercuts Phi(x_p) by the
descent lemma AW-2 (2^d - 1 >= 13 for d >= 4). The admission bar's
binding anchor family — the all-ones climb face, whose increment
vector is constant — is thereby expelled from the value-reading
anchor structure at depth >= 17: Phi-anchors demand exactly the
mantissa data that family cannot supply. QED.

*(DL-6).* Let p_0, p_1 = k*_0, p_2 = k*_1, ... be a repay-anchor
cascade: each repay is again a K-local anchor with x >= 13 and
adequate K (for free anchors the hypotheses are automatic). Write
d_i, H_i for depth and headroom at p_i. DL-1 gives
d_{i+1} >= ceil((5 d_i - 2)/3) >= (5 d_i - 2)/3, so
d_{i+1} - 1 >= (5 d_i - 5)/3 = (5/3)(d_i - 1), and by induction
d_i - 1 >= (5/3)^i (d_0 - 1). DL-4 with DL-0 gives
24 H_{i+1} <= 24 H_i + 31 - d_i. Summing the latter over
i = 0, ..., m - 1 and using H_m >= 0:

    sum_i d_i <= 24 H_0 + 31 m.

The escalation lower-bounds the sum geometrically:
sum_i d_i >= sum_i [(5/3)^i (d_0 - 1) + 1] =
(3/2)((5/3)^m - 1)(d_0 - 1) + m, so

    (3/2)((5/3)^m - 1)(d_0 - 1) <= 24 H_0 + 30 m <= 24 H_0 + 31 m

(the derivation yields the 30 m form; the 31 m form is the
conservative check carried by the machine leg). Multiplying by
2 * 3^m turns the display into the exact integer guard
3(5^m - 3^m)(d_0 - 1) <= 2 * 3^m (24 H_0 + 31 m). The left side
grows geometrically in m while the right grows linearly (times the
fixed 3^m factor on both sides after division: (5/3)^m vs
24 H_0 + 31 m), so every budget is exhausted at some finite m: a
cascade from (d_0, H_0) has length O(log H_0). QED.

*Consequence (forced undercuts).* Along a divergent orbit whose late
anchors are deep — in particular when all late pd points are deep,
the hypothesis shape of the tower kill
[[theory/spine_potential/L527_g1_tower_kill/_index|L527]] — every maximal
repay-anchor cascade is finite, so infinitely often the successor
anchor of a deep anchor p is NOT its repay k*. In that event, by
suffix-minimality of anchors, the next anchor p' carries
Phi(x_{p'}) <= Phi(x_{k*}) and p' != k*: a pd point with Phi
at-or-below the repay's appears off the repay chain. What one such
undercut event costs the Phi/headroom bookkeeping — mantissa rebuild
along climbs (each climb step multiplies m by exactly 3, DL-2)
against the floor (DL-5) and burn (DL-4) requirements — is open;
the exact constants are 1/24 and 10/123 for the burn rates, 31 for
the per-hop slack, 5/3 for the escalation. The undercut ledger
[[theory/wall/wallb/connector/L336_theorem_uc_undercut_ledger/_index|L336]]
sharpens this gap to a pre-repay recurrence question.

*(DL-7).* Family (A) with entry depths v_j = v0 + j: at entry j
(time p, depth d = v_j, mantissa m_j, y_p = 2^d m_j), the word
1^d 0 walks d odd steps (each multiplying y by 3/2) to the even
point with y = 3^d m_j, then one even step to the next entry, whose
y is (3^d m_j + 1)/2. Writing it as 2^{v_{j+1}} m_{j+1} gives the
hop recursion m_{j+1} 2^{v_{j+1} + 1} = 3^{v_j} m_j + 1.

Term census at entry j under the tower-word hypothesis. C_p ranges
over odd k >= p + d. On the tower word: the next entry sits at
offset d + 1 with depth d + 1, contributing
3(d + 1) - 2(d + 1) = d + 1. Its climb points at offsets d + 1 + i
(1 <= i <= d) have depth d + 1 - i, contributing
3(d + 1 - i) - 2(d + 1 + i) = (d + 1) - 5i, strictly smaller. The
entry after that sits at offset (d + 1) + (d + 2) = 2d + 3 with
depth d + 2, contributing 3(d + 2) - 2(2d + 3) = -d < d + 1, and
each later entry drops further (depth grows by 1 per hop, offset by
at least d + 2). So the supremum over the tower word is d + 1,
attained first at the next entry; by the hypothesis — the
beyond-climb supremum is attained on the continuing tower word —
this is C_p. For d >= 3, d + 1 <= 3d - 5, so by the mid-climb
criterion AW-3 the point p + 1 is pd, and by the descent lemma AW-2
its Phi undercuts Phi(x_p) (the exception values 3, 7, 11 never
occur as depth->=3 entries with realized successor: only 7 = 2^3 - 1
is one, and 3^3 * 1 + 1 = 28 = 2^2 * 7 forces the successor depth to
1, breaking the tower). Since p + 1 <= K for K >= p + d - 1 with
d >= 2, the entry is not a K-local anchor. At d = 2 the census gives
C_p = 3 > 3d - 5 = 1, so two-entry hops are anchor-eligible — the
realized shallow battery hops are exactly these plus deeper
non-tower shapes. QED.

**Why the DL-7 hypothesis cannot be dropped.** The census above
controls tower terms only; nothing in the family's congruence data
constrains the orbit after the tower breaks, and a deep germ just
past a short realized prefix raises the beyond-climb supremum above
d + 1 without disturbing the prefix. Realized: x_0 = 3175
(y = 3176 = 2^3 * 397) carries the family-(A) prefix v0 = 3 —
entries at indices 0 (depth 3) and 4 (depth 4) — and the tower then
breaks at index 9, where the word demands an entry of depth 5 but
the orbit delivers v(13567) = 8. The deep germ contributes
3 * 8 - 2 * 9 = 6, so C_0 = 6 != d + 1 = 4, the supremum is attained
at the break — off the tower word, so the repaired hypothesis
excludes this member — and entry 0 IS a K-local anchor at K = 9:
the census argument's conclusion fails, not just its bound. The
members 265319, 396391, 527463 realize the same prefix-plus-break
shape, and infinitely many more follow by 2-adic lifting: the
finite orbit prefix through the break is determined by a congruence
class of x_0, so every sufficiently deep lift of a witness
reproduces both the family-(A) prefix and the deep germ. A dead-end
reading of the unrepaired clause, loud: germ-entry towers cannot be
excluded from the anchor structure by their own congruence data
alone, because anchor-hood reads the post-tower continuation that
the tower data do not see. Nothing downstream consumes DL-7: the
undercut ledger
[[theory/wall/wallb/connector/L336_theorem_uc_undercut_ledger/_index|L336]]
consumes DL-0 through DL-5 and L332 only.

**Twin transport.** DL-2's twin identities are proved above;
L332's theorem transports off-pole with threshold x >= 3, and every
step of DL-0 through DL-6 uses only the repay inequality, DL-2, and
integer certificates, none sign-sensitive — so the ladder law holds
verbatim on twin orbits off-pole (on pole-bound twin orbits the
hypothesis set is empty: no pre-pole point is pd, by L332's pole
sharpening). The twin even step contracts y_- at least as fast
(factor 1/2 <= 2/3), so every headroom bound only improves.
