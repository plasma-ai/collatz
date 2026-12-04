---
name: theory/g1_tower/L13502_depth_change_deviation_count
desc: |
  At most 2^(160(k+2)) depths d >= max(1024, k) admit two windows of L
  choices within k deviations of constant words and an integer of the
  boundary interval that violate the boundary inequality at a change of
  depth. So a logarithmic-depth word followed by a positive integer meets
  each budget k at no more than that many late depths. The proof applies
  Evertse and Ferretti's Theorem 3.1 in every dimension up to k + 2.
tags: []
sources: []
id: L13502
statement: |
  Write log2 for the base-2 logarithm, alpha = log2 3, and v_p(x) for the
  exponent of a prime p in a nonzero integer x, with v_p(0) = +infinity.
  For integers f >= 1 put D_f = 3^f, C_f = 3^f - 2^f and
  a_f = floor(alpha f) - 2; for a word w = (w_0, ..., w_(n-1)) in {0,1}^n
  at depth f put s_i(w) = i a_f + w_0 + ... + w_(i-1) for 0 <= i <= n,
  s(w) = s_n(w) and the integer
  A_f(w) = C_f sum_(0<=i<n) D_f^(n-1-i) 2^(s_i(w)). For an integer depth
  d >= 1024 put e = d + 1, M = 2^(d-6) and L = ceil(2M/d). For two windows
  u, v in {0,1}^L, with s and A taken at depth d for u and at depth e for
  v, and a positive integer Z, put
  V_- = alpha min{dL, v_3(2^(s(u)) Z - A_d(u))} and
  V_+ = min{s(v), v_2(3^(eL) Z + A_e(v))}, and let h(u, v) be the least
  value, over c and c' in {0,1} chosen independently, of the Hamming
  distance from u to the constant word c^L plus the Hamming distance from
  v to c'^L. For an integer k >= 0 call d bad for k when some u, v with
  h(u, v) <= k and some integer Z with 2^(2M-1) <= Z <= M 2^(6M) satisfy
  V_- + V_+ > log2 Z + M/4.
  (i) For every integer k >= 0, at most 2^(160(k+2)) integers
  d >= max(1024, k) are bad for k.
  (ii) For the shortcut map T(x) = x/2 (x even), (3x+1)/2 (x odd), a
  choice word of the logarithmic-depth family is a sequence
  (epsilon_j)_(j>=0) with every epsilon_j in {1, 2}; with
  d_j = floor(log2(j+1)) + 6 and g_j = floor((alpha - 1) d_j) - epsilon_j
  it defines the word w = 1^(d_0) 0^(g_0) 1^(d_1) 0^(g_1) ..., and a
  positive integer N follows it when T^t(N) is congruent to w_t modulo 2
  for every t >= 0. Put b_j = 2 - epsilon_j and, at a depth d >= 1024,
  u_d = (b_(2M-1-L), ..., b_(2M-2)) and v_d = (b_(2M-1), ..., b_(2M-2+L)),
  the last L choices of depth d and the first L choices of depth d + 1.
  If a positive integer N follows a choice word, then for every integer
  k >= 0 at most 2^(160(k+2)) depths d >= max(1024, k, 6 + ceil(log2(N+2)))
  have h(u_d, v_d) <= k. Hence no positive integer follows a choice word
  if for every integer d_0 there is an integer k >= 0 such that
  h(u_d, v_d) <= k at more than 2^(160(k+2)) depths d >= max(d_0, 1024, k).
  The proof uses Evertse and Ferretti (2013), Theorem 3.1, as published.
  [map: T]
status: proved
tier: 0
depends_on: []
created: 2026-11-29T13:46:00Z
updated: 2026-12-04T03:27:45Z
---

# theory/g1_tower/L13502_depth_change_deviation_count

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L13502_depth_change_deviation_count/_proof|_proof]]: Proof of the count of depths with few deviations: hop arithmetic and
fixed points, the truncation of a witness, the transfer identity, the
grouping of the corrections, the vector with its product and height,
bounded variation of the local exponents, a grid of fixed systems for
Evertse and Ferretti's Theorem 3.1 with its hypotheses checked,
independence across separated depths, the words of the family, the
block form, the reach of the count, an example, and a fallback with the
2002 count.

[[theory/g1_tower/L13502_depth_change_deviation_count/evidence/_index|evidence/]]: Exact and certified checks of the steps in the proof of the count of
depths with few deviations: the elementary facts, the truncation and
the transfer identity on rows with fitted partial matches, the
grouping at the true scale of the exponents, the determinant on chains
of scaled-down levels, the constants, the example and words followed
by an integer, with two controls.

***

## Statement

Throughout, `log2` is the base-2 logarithm, `alpha = log2 3`, and
`v_p(x)` is the exponent of a prime p in a nonzero integer x, with
`v_p(0) = +infinity`. For integers `f >= 1` put

    D_f = 3^f,    C_f = 3^f - 2^f,    a_f = floor(alpha f) - 2,

and for a word `w = (w_0, ..., w_(n-1))` in `{0,1}^n` at depth f

    s_i(w) = i a_f + w_0 + ... + w_(i-1)  (0 <= i <= n),    s(w) = s_n(w),
    A_f(w) = C_f sum_(0<=i<n) D_f^(n-1-i) 2^(s_i(w)).

**The boundary at depth d.** For an integer depth `d >= 1024` put

    e = d + 1,    M = 2^(d-6),    L = ceil(2M/d).

For two **windows** u, v in `{0,1}^L` and a positive integer Z, with s
and A taken at depth d for u and at depth e for v, put

    V_- = alpha min{ dL, v_3(2^(s(u)) Z - A_d(u)) },
    V_+ = min{ s(v), v_2(3^(eL) Z + A_e(v)) }.

They measure, in bits, how far Z agrees with the two windows at 3 and
at 2, capped at what the windows can carry. Let `h(u, v)` be the least
total Hamming distance of u and v to two constant words `c^L` and
`c'^L`, with c and c' in `{0,1}` chosen independently: the number of
**deviations**. For an integer `k >= 0` the depth d is **bad for k**
when some windows u, v with `h(u, v) <= k` and some integer Z with

    2^(2M-1) <= Z <= M 2^(6M)

satisfy

    V_- + V_+ > log2 Z + M/4.

**Claim, part (i): the count.** For every integer `k >= 0`, at most
`2^(160(k+2))` depths `d >= max(1024, k)` are bad for k.

Part (i) speaks of integers and words only, not of orbits.

**The words of the family.** Use the shortcut map `T(x) = x/2` for even
x and `T(x) = (3x+1)/2` for odd x. A **choice word** of the
logarithmic-depth family is a sequence `(epsilon_j)_(j>=0)` with every
`epsilon_j` in `{1, 2}`. With

    d_j = floor(log2(j+1)) + 6,    g_j = floor((alpha - 1) d_j) - epsilon_j,

it defines the parity word `w = 1^(d_0) 0^(g_0) 1^(d_1) 0^(g_1) ...`,
and a positive integer N **follows** it when `T^t(N)` is congruent to
`w_t` modulo 2 for every `t >= 0`. The runs j of depth `d_j = d` are
`M - 1 <= j <= 2M - 2`. Put `b_j = 2 - epsilon_j` and, at a depth
`d >= 1024`,

    u_d = (b_(2M-1-L), ..., b_(2M-2)),    v_d = (b_(2M-1), ..., b_(2M-2+L)),

the last L choices of depth d and the first L choices of depth `d + 1`.

**Claim, part (ii): the words.** If a positive integer N follows a
choice word, then for every integer `k >= 0` at most `2^(160(k+2))`
depths `d >= max(1024, k, 6 + ceil(log2(N+2)))` have
`h(u_d, v_d) <= k`. Hence no positive integer follows a choice word if,
for every integer `d_0`, there is an integer `k >= 0` such that
`h(u_d, v_d) <= k` at more than `2^(160(k+2))` depths
`d >= max(d_0, 1024, k)`.

The proof page derives the block form as a corollary (its section 12).
For `0 < c < 1/160`, no positive integer follows a word that, for
infinitely many t, has more than `2^(160(2+c)) 2^(160 c t)` depths d
with `2^t <= d < 2^(t+1)` and `h(u_d, v_d) <= floor(c log2 d)`; in
particular none follows a word that meets the budget `floor(c log2 d)`
at every late depth, or on a set of depths of positive upper density.
For `c = 1/640` the budget on the block is `floor(t/640)`, and the
smaller number `2^(160 (floor(t/640) + 2))`, at most `2^320 2^(t/4)`,
serves in place of `2^(160(2+c)) 2^(160 c t)`.

The proof uses Evertse and Ferretti (2013), Theorem 3.1, as published.
The claim is a theorem conditional on that theorem, whose own proof the
library has not verified.

**Standing and dependencies.** Proved, tier 0 (author-recorded), as a
theorem conditional on one published theorem whose own proof the
library has not verified. No independent review is on file, and no Lean
declaration covers the claim. The proof uses no claim of the corpus:
every identity it needs is proved on the [proof page](_proof.md). It
rests on
[[../library/evertse_ferretti_2013_quantitative_subspace/theorem_3_1|Evertse and Ferretti's Theorem 3.1, which supplies in each dimension the number of subspaces that cover the vectors of the bad depths]].
It is used over `Q` with the places `{inf, 2, 3}` in every dimension m
from 2 to `k + 2`: the m coordinate forms at inf and at 3 and, at 2, the
coordinate sum in place of the first coordinate (all three determinants
1), `R = m + 1` distinct forms, coefficient height `H* = 1`, degree
`D = 1`, `eps = 1/400` and the height cutoff `m^(400 m)`; the proof page
checks each hypothesis in its section 8. The library holds the statement
at read status *claims checked*: hypotheses, count and cutoff compared
clause by clause with the journal's page images, proof not verified.
Its proof is not verified here.

**The method.** The method is L13493's.
[[theory/g1_tower/L13493_increasing_hop_window_count/_index|L13493 (tier 1, conditional on the same published theorem) counts exponent profiles of bounded variation and proves independence through the 2-adic valuation of a determinant with a unique least permutation]];
this claim uses the same two devices and does not use L13493 as a
premise. Four things differ. *The vectors*: a vector here is a source
coordinate and the grouped correction terms of one partial match at a
change of depth, where L13493 takes the prefix sums of a window of hops.
*The grouping*: consecutive correction terms whose 2-adic valuations
differ by at most `M/(1024(k+1))` are added into one coordinate, and the
price is paid by the sum of the spans of the groups, so deviations at
arbitrary positions cost a bounded number of bits. *The dimension*: it
is not fixed but ranges from 2 to `k + 2` with the spacing of the
deviations, so the count runs over every dimension in that range, each
with its own covering. *The separation of levels*: independence comes
from taking depths in one residue class modulo
`g_k = 15 + ceil(log2(k+1))`, so that every gap between valuations at a
later depth exceeds every difference at an earlier one, where L13493
uses hops that increase.
[[theory/g0_cycles/L13500_fast_height_crossing_count/_index|L13500 (tier 0) applies the same theorem and the same two devices to fast crossings of height on cycles]].

**Relation to the corpus.**
[[theory/g1_tower/L824_normalized_cluster_seed_irrationality/_index|L824 (tier 1) defines the logarithmic-depth family]]
in the notation that part (ii) uses, `d_j`, `g_j`, `epsilon_j` and w, and
asserts no seed conclusion for it; the
[[research/frontiers|frontiers page]] records the family as untouched by
the rate of L13494.
[[theory/g1_tower/L3205_logarithmic_plateau_exclusion/_index|L3205 (tier 0) excludes two single words of logarithmic depth with other gap rules]],
not this family.
[[theory/g1_tower/L1452_fixed_term_run_concentration/_index|L1452 (tier 0) applies a Subspace Theorem with a fixed number of terms to the runs of one orbit]]
and asserts no bound uniform as the number of terms grows.
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/dimension_loss|The dimension-loss analysis records that no estimate on the number of exceptional solutions supplies the bound, uniform in the number of terms, that the fixed-term argument needs]],
and
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/growing_clusters|the growing-cluster argument]]
infers no theorem from the number of exceptional subspaces alone. This
claim asserts no such uniform bound: it proves no finiteness in growing
dimension, only a count of exceptional depths in each dimension up to
`k + 2` at each fixed budget. The proof uses none of these pages as
premises. No other claim of the corpus treats the two windows at a
change of depth of this family.

**What was not found elsewhere.** A literature search on 2026-11-29
found precedents for the method, in the use of the Subspace Theorem on
digit problems, and did not find these statements. That is a statement
about the search, not a claim that no one has them. Not found: an
explicit rate, in frequency, at which the two windows of a followed
word must leave the constant words: each budget k is met at no more
than `2^(160(k+2))` late depths, so the budget `floor(c log2 d)` with
`c < 1/160` fails at all but a vanishing fraction of the depths of each
late dyadic block. And not found: an exclusion on this family with a
number of correction terms that grows with the depth (the example
below). At a fixed budget k, the same proof with the qualitative
Subspace Theorem in place of the count would give only that finitely
many depths are bad; what the count adds at a fixed budget is the
explicit number `2^(160(k+2))`.

**It excludes in frequency only.** Part (ii) bounds how many late depths
meet each budget, not where they lie. A word that meets each budget k at
no more than `2^(160(k+2))` late depths is not excluded. For any
function phi tending to infinity there is a word with
`h(u_d, v_d) <= phi(d)` at infinitely many depths about which the claim
says nothing: exactly j deviations at one depth `q_j` with
`phi(q_j) >= j`, and alternating windows everywhere else (proof page,
section 13). So the count does not imply, for any function phi that
tends to infinity, that a followed word has more than `phi(d)`
deviations at every late depth. A followed word must have
`h(u_d, v_d)` tending to infinity, but at no rate the claim makes
explicit.

**Reports beside this claim.**
[[research/spine_potential/g1_tower_kill_l527/log_depth_case/change_of_depth|The page on the change of depth has reported exclusions of single words of some classes, from an unknown depth, and reported effective statements at one depth]].
[[research/spine_potential/g1_tower_kill_l527/log_depth_case/excluded_word_classes|A page of reports has nine excluded classes of words, each set beside this claim or beside clause (c) of L13513: at a change of depth, windows made of few periodic pieces and this count with switches in place of deviations; on one plateau, few changes of letter, few periodic factors, at most `floor(d/4)` deviations, few minority letters and balanced plateaus]].
They are reports, and neither page derives them. Of the nine, second
readers judged that the two on few changes of letter and on few
periodic factors stand, and that the two main results of the one on
balanced plateaus are correct as written; the other six have no second
reader's judgment on file. The page on the change of depth says what
stands behind each of its reports.

**Where it starts to say anything.** For constant windows (`k = 0`) the
count is `2^320`: the claim is consistent with every depth from 1024 to
`2^320 + 1023` being bad for 0. In the block form with `c = 1/640`, the
count `2^(160(floor(t/640)+2))` is below the number `2^t` of depths of
the block `2^t <= d < 2^(t+1)` exactly from `t = 321` on, that is from
depth `2^321`, where `M = 2^(2^321 - 6)`. The budget `floor(t/640)` is
positive only from `t = 640` on, from depth `2^640`, where
`M = 2^(2^640 - 6)` and `L = 2^(2^640 - 645)`. As c approaches 1/160
the start moves out: for `c = 1/161` the count is below the block size
only from `t = 51681` on (proof page, section 13).

**What it does not touch.** Every word whose windows have more than
`(log2 d)/160` deviations at every late depth: for such a word the
depths with at most k deviations lie below `2^(160 k)`, fewer than
`2^(160(k+2))` of them, so part (ii) says nothing. That is every word
that matters for the whole family: windows that each hold at least
`L/3` zeros and `L/3` ones have at least `2L/3` deviations. The two
windows that touch a plateau also hold only about `3/d` of its choices,
and nothing is said about the others. A remark on the proof page
(section 14), not a claim, derives why the count cannot reach such
words. In this proof each deviation costs a coordinate and about `7d`
bits, and the count is exponential in the number of coordinates. The
natural vector that charges nothing per deviation, with one signed
power of 2 times a power of 3 for each of the `4L` terms of the two
windows, meets two obstructions. Its dimension `4L + 1` takes a new
value at every depth, so each dimension holds the vector of one depth
only, and one vector always lies in a proper subspace: no positive
count of subspaces, however small, contradicts that. And the height
cutoff of Theorem 3.1 fails: on a followed word the normalized product
of that vector x is exactly `Z / (3^(dL) 2^(s(v)))` divided by
`H(x)^m`, so the
theorem would need `m log2 m`, above `7.89 M` for `d >= 1024`, to be at
most the gain `alpha dL + s(v) - log2 Z`, below `4.41 M`.

**An example.** At every depth `d >= 2^640` put
`k = floor(log2(d)/640)` and `g = floor(L/(k+2))`, let `u_d` have ones
exactly at the positions `i g + i^2` (`1 <= i <= k`) and zeros
elsewhere, and let `v_d = 0^L`; every other choice is free. Then
`h(u_d, v_d) = k`, so every depth of every block `t >= 640` meets the
budget `floor(t/640)`, and such a block holds
`2^t > 2^(160(floor(t/640)+2))` depths: the claim excludes every such
word. For each fixed K, its windows have more than K deviations at every
depth `d >= 2^(640(K+1))`, so no statement with a bounded number of
deviations says anything about its late changes of depth. The proof page
proves both in its section 15.

**A fallback.**
[[../library/evertse_schlickewei_2002_quantitative_absolute_subspace/theorem_20_1|Evertse and Schlickewei's Theorem 20.1 (2002)]]
has a count of the shape `exp(C n^2)` in the dimension n. The library
page states what the fallback needs, and the proof page derives it in
its section 16: with that theorem in place of the 2013 one, the same
proof gives at most `2^(3(k+30)^2)` depths bad for k. So, for
`0 < c < 1/sqrt(3)`, a followed word exceeds the budget
`floor(c sqrt(log2 d))` at all but at most
`2^(3(c sqrt(t+1) + 30)^2)` depths of a late block `2^t <= d < 2^(t+1)`,
a vanishing fraction: a budget of order `sqrt(log2 d)`. This is a remark
outside the claim, conditional on the 2002 theorem, which the library
holds at read status *claims checked* in the author preprint, proof not
verified, not compared with the journal edition.

**The other construction.** A variant of the construction gives the
count `2^(256(k+2))` on the larger range `d >= max(64, k)`; it is not
proved here.

**How to verify.** Read [_proof.md](_proof.md). Then rerun the evidence
from the repository root:

    uv run --no-sync python \
        wiki/theory/g1_tower/L13502_depth_change_deviation_count/evidence/main.py

The run takes about half a minute; `--quick` takes about five seconds.
Its docstring lists the checks. In exact or certified arithmetic it
checks the elementary facts of section 1; the truncation, the transfer
identity, the valuations, the comparability, the grouping, the group
cofactors, the exact three-place product against its bound, the sizes,
the height bound and the variation sums on 34168 rows built from words
with fitted partial matches, 32768 of them exhaustive at depths 8 and
11; the order of the valuations, the comparability and the grouping
bounds on 4500 rows at the true scale of the exponents (depths from
1024 to 1122, budgets up to 64), and the strict order that the
determinant needs on 1097 pairs of depths in one residue class modulo
`g_k`; the determinant and its 2-adic valuation on 100 chains of
scaled-down levels in dimensions 2, 3 and 4; the profile count below
`2^(30 m)` and the count of Theorem 3.1 below `2^(50 m)` for
`m = 2..6000`, the total against `2^(160(k+2))`, the margins, the
thresholds of section 13, the numbers of the remark of section 14 and
those of the fallback; the example; and, on five words followed by an
integer for 36 hops, the hop law, the boundary identities at depths 8,
9 and 10 with exact valuations, and the exact identity of the remark of
section 14. Two controls fail as they should: of 828 pairs of depths
closer than `g_k`, 218 break the order, and on 45 chains whose threshold
is not tied to the earlier level the reverse diagonal stops being the
least term in 22.

The run does not check everything. No triple that violates the boundary
inequality is produced at any depth; none is expected, since the claim
is an upper bound and its proof needs no example. The determinants are
computed at scaled-down levels with dimension at most 4, and at the true
scale only the exponents are checked. The published theorem is not
rerun. The finite checks accompany the proof; they do not replace it.

## Roadmap

No mathematical gap remains in this claim on its published input.
Limits on record:

- [ ] The input is held at *claims checked*. The single-exponential
  dependence on the dimension rests on the factor `2^(2n)` in the count
  (3.10) of a long published proof that is not verified here; the
  fallback of the proof page's section 16 shows that a budget tending to
  infinity at almost every late depth does not depend on it.
- [ ] The claim bounds the number of exceptional depths, not where they
  lie: it gives no lower bound on the number of deviations that holds
  at every late depth and tends to infinity.
- [ ] Words whose windows have more than `(log2 d)/160` deviations at the
  late depths, which include every word with balanced windows, are
  untouched; the remark of section 14 of the proof page records two
  obstructions for the natural vector of such words.
- [ ] No independent review of the claim is on file.
