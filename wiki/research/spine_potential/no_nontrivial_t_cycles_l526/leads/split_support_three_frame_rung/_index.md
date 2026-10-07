---
name: research/spine_potential/no_nontrivial_t_cycles_l526/leads/split_support_three_frame_rung
desc: |
  Lead (tier 0): on the area-3 split-support stratum the defect is
  two carry monomials with coefficients in {1,5,7}; three shift
  frames close all 979,308 interior configurations at j = 7, 8.
  Candidate rung: fixed-cut coverage under the corridor inequality
  and cyclic coverage at constant 20; through j = 20 the corridor
  fails only at the a_j = 1 negative-margin levels. Independent
  adversarial acceptance open. The three-singleton residue is a
  dense-comparability wall, not coefficient growth.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-30T15:39:10Z
updated: 2026-10-07T21:15:44Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/leads/split_support_three_frame_rung

[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/split_support_three_frame_rung/evidence/_index|evidence/]]: Exact-arithmetic evidence for the split-support three-frame lead:
the enumeration/frame-closure engine, horizon and extended-shift
scans, kill tests, the envelope-hardening and cyclic-wrap engines
with their corridor table and full-row audits, and per-level result
tables.

***

**Standing: lead, author-recorded (tier 0). Everything here informs and
supports nothing; the candidate rung below is unproved — its named
obligations carry author-produced candidate discharges, and independent
adversarial acceptance is open.**

Claim-level filing by design: this is rung material for the
area-r depth-collapse door's bar on
[[theory/g0_cycles/L372_area1_shell/_index|L372]] (tier 0, read live), whose
own ladder is maintained on the door itself; the door-resident sibling covering
CONNECTED support is
[[research/g0_cycles/area1_shell_l372/doors/area_r_usable_depth_collapse/leads/adjacent_cluster_transport/_index|adjacent_cluster_transport]]
(tier 0; re-scoped after independent adversarial verification to the
three-consecutive-unit width, with recorded repairs pending). That lead's
honest boundary — no coalescence for
non-adjacent support — is exactly where this entry begins.

## The stratum and the two-monomial form

An area-3 unit-defect configuration with split support consists of an
adjacent unit pair (which coalesces per the sibling lead) and a
separated unit singleton. The defect against the rotated ladder word
is then a genuine two-monomial 2-3 sum

    rho(w') - rho(s_j) = eta_e c_e 2^{V_e} 3^{B_e} +
                         eta_l c_l 2^{V_l} 3^{B_l},
    V_e < V_l,  B_e > B_l,

with exact offsets (pair: V = E_r - 1 + v_2(c_raw), B = q - r - 2,
v_2(c_raw) <= 2; singleton: V = E_t or E_t - 1, B = q - t - 1). After
stripping 2s and 3s the coefficients lie in {1, 5, 7} — measured over
the full enumeration; there is no coefficient growth on this stratum.
The form was verified literally against direct perturbed-word rho on
every enumerated configuration at j = 7, 8 (at j = 5, 6 against the
changed-summand computation from the moved heights), zero mismatches;
the sibling lead's coalescence-identity tables for all 1,960 of its
adjacent triples (zero identity failures) are retained as printed, not
re-run by a script here.

## The three frames and the proved nonzero legs

Multiplying a hypothetical divisibility hit by U = D_{j-1} and applying
the L372 Wronskian gives C = eps 2^A + U(T_e + T_l),
A = p_j + p_{j-1} - 2. Of the nine relative level-j shift vectors in
{-1,0,1}^2, exactly three suffice on the closed range, and each
produces a normalized integer with a PROVED nonzero leg:

1. **N = (0,0)** (shift neither): C_N is nonzero mod 2 — the earlier
   monomial carries the unique least 2-valuation.
2. **H = (1,1)** (shift both): C_H is nonzero mod 3 — the later
   monomial carries the unique least 3-valuation.
3. **X = (1,0)** (shift the earlier only): C_X is nonzero mod 3 — the
   shifted earlier monomial carries the unique least 3-valuation.

The uniqueness of the least valuations follows from the support
separation and the exact offsets above; what remains uniform is SIZE
(each frame needs its normalized integer inside the window its
Wronskian bound affords).

## Exact finite record

Fixed-cut interior convention, exact arbitrary-precision arithmetic,
zero divisibility hits anywhere:

| j | letter-valid rows | closed by the three frames | inside the dominance budget and frame-closed |
| ---: | ---: | ---: | ---: |
| 5 | 2,475 | 2,475 | 1,614 |
| 6 | 4,495 | 674 | 428 |
| 7 | 168,555 | 168,555 | 108,505 |
| 8 | 810,753 | 810,753 | 521,567 |

j = 6 is the known Cond+-failing finite-base level (it fences a false
all-level claim; the intended transport scope is j >= 7). The
pre-registered dominance budget (dominant monomial at least twice the
other, |c_dom D_{j-1}| < 3^{q_{j-1}}) holds on 630,072 of the 979,308
rows at j = 7, 8, every one of them frame-closed (at j = 6, 2,912 rows
are inside the budget and 428 close); the comparable remainder closes
by the same three frames. A deterministic horizon sample closes
3,031/3,031 rows at j = 9..11, then fails SHARPLY at the a_j = 1
levels: 80/406 sampled failures at j = 12 and 37/216 at j = 13, and
widening the shift search to {-2..2}^2 closes 0/80 of the j = 12
failures — a real boundary, not a search-radius artifact.

## The candidate rung and its corridor record

Envelope shapes computed from balanced-word bounds and
|c_i D_{j-1}| < 3^{q'} put N, H, X in overlapping anchor/gap regions
whose joint cover holds when the corridor margin

    q_j - 2 q_{j-1} >= c_1 Q + c_0,      Q = log_3 q_{j+1},

is positive with explicit slack. The hardening record derives the
constants at the algebraic level, not fit to the finite table: on the
fixed-cut interior stratum (c_1, c_0) = (3, 15) suffices. With
(p', q') = (p_{j-1}, q_{j-1}), q+ = q_{j+1}, support sites e < l and
gap g = l - e, the four sufficient regions (worst-case envelopes; H
split at the V_e vs p' - 2 subcase) are

    N:  3^(e-q'+1) > 116 q+   (unique least 2-valuation at T_e)
    H1: 3^(q-q'-g) > 148 q+   (V_e <= p'-2; least 3-valuation at T_l)
    H2: 3^(q-l)    > 596 q+   (V_e >  p'-2; least 3-valuation at T_l)
    X:  3^(g-q')   > 412 q+   (least 3-valuation at T_e)

and coverage closes by two exact witnesses —
3^15 = 14,348,907 > 148·412 = 60,976 and
3^16 = 43,046,721 > 596·116·412 = 28,484,032: under the corridor at
(3, 15), failure of N and the applicable H region forces X. The
corridor table j = 7..20 (every comparison an integer-power
inequality; Q consumed only through exact 3^x vs q_{j+1} bracketing;
the CF prefix certified by an exact rational atanh-series interval)
shows Cond+ holding at every level and the corridor failing exactly at
j in {12, 13, 15, 18, 19} — the a_j = 1 levels, equivalently the
negative raw-margin levels in this range: the finite data's boundary,
characterized through j = 20. The recorded horizon-sample failures
reproduce exactly under their original provenance (j = 12: 80/406 at
200 pairs; j = 13: 37/216 at 156 pairs, the fixed quantile grid
exceeding the 150 requested; wider 500-pair adversarial reruns give 313/1,013 and 141/857) — no sample bears on the algebraic
coverage; samples only probe the boundary where the corridor is false.

## Rotation transport and the wrap normal form

The fixed-cut qualifier is removed at the cost of constant 20. For a
split u v of a q-letter word with |u| = i letters and letter sum h in
u, the concatenation identity gives the rotation-unit transport

    2^h rho(vu) == 3^i rho(uv)   (mod D_j),

both multipliers units since gcd(6, D_j) = 1 — divisibility by D_j is
rotation-invariant, so every cyclic split-support perturbation reduces
to the displayed cut with the seam possibly at position zero. The seam
law E_i' - E_i = -d_0 + d_i collapses the four seam-zero positions
(absent, singleton, pair (0,1), pair (q-1,0)) to one normal form:
after multiplication by a 2-3 unit m in {1, 2, 3, 6, 12} and
denominator clearing,

    m U rho(w') == h (-1)^j 2^A + U (T_e + T_l)   (mod D_j),

with head |h| in {1, 2, 3, 6}, stripped carry coefficients again in
{1, 5, 7}, site offsets -1 <= u_i <= 2, terminal offsets 0 <= d_i <= 2,
ordered valuations V_e < V_l, B_e > B_l, and B_e < q (what the unique
least 3-valuation in X needs). The cyclic envelope constants are

    N:  3^(e-q')   > 228 q+
    H1: 3^(q-q'-g) > 596 q+
    H2: 3^(q-l)    > 8568 q+
    X:  3^(g-q')   > 1412 q+

closed by 3^13 = 1,594,323 > 596·1412 = 841,552 and
3^20 = 3,486,784,401 > 8568·228·1412 = 2,758,347,648 under the cyclic
corridor

    q_j - 2 q_{j-1} >= 3 log_3 q_{j+1} + 20.

Exact finite audit at the bases: the cyclic enumeration holds
171,274 + 814,892 = 986,166 letter-valid rows at j = 7, 8 (5,026 using
seam zero; the fixed-cut counts 168,555 and 810,753 reproduced as
literal subsets), zero divisibility hits; the normal-form congruence,
the coefficient/offset taxonomy, and the selected-frame window
0 < |C'| < |D_j| checked on every row, with 1,200 rows per level
cross-checked against direct word reconstruction, stratified over
every seam-zero case present (all four inhabited at j = 7; the pair
(0,1) case is letter-vacuous at j = 8). The divisibility certificate
is valid on either conductor sign; its plus-cycle consumption selects
Delta > 0.

Standing: the three named obligations of the rung — hardened envelope
constants (the V_e vs p' - 2 subcase included), single-corridor
coverage, and rotation/wrap transport at two-monomial statement
strength — all carry author-produced candidate discharges (tier 0,
this entry's own computation and prose; nothing here supports a claim
of record). The covered ground is exactly the split-support stratum at
corridor levels: the a_j = 1 negative-margin levels and the
three-singleton family remain outside.

## The three-singleton residue, honestly re-posed

On the fully separated stratum every stripped coefficient is exactly
+-1, so "coefficient growth" is NOT the wall. The wall is dense
comparability: of 7,339,554 exact rows at j = 5..7, 5,455,964 carry an
opposite-sign monomial pair within a factor of 2, with broad
near-cancellation gap spectra (not concentrated at one semiconvergent
scale). Zero divisibility hits in all enumerated rows — finite
evidence only. Any transport-shaped attack on this residue must handle
a dense family of comparable +-1 monomial sums; a dominance argument
of the split-support kind does not reach it.

## Lens, twin, fences

Sign-site: Delta > 0 convergent-cell selection plus the explicit eta
signs of the carry monomials. Twin answer, verified by computation:
the twin word (1,1,1,2,1,1,4) with rho = 2363 = 17*139 sits at
(p, q) = (11, 7) — a SEMICONVERGENT (p_3 + p_2), not a convergent —
with Delta = -139 < 0: the mirror case, a true hit outside scope,
not falsely excluded. Fences:
[[theory/g0_cycles/L5_real_relaxation_barrier/_index|L5]] (tier 0) — every
finite exclusion consumes the exact conductor congruence jointly with
the size window, no pure-Archimedean claim;
[[theory/g0_cycles/L118_joint_local_blindness/_index|L118]] (tier 0) — the
frames are word-shape-specific, no sign-blind local predicate;
[[theory/g0_cycles/L167_marf_no_decrease_certificate/_index|L167]] (tier 0) —
no monotone certificate. L575(iii): not applicable (door-adjacent
stratum design, not a corner word family). Cell-occupied ground
honored: this entry touches neither the depth-existence residue nor
the one-defect family.

## What would sharpen this

Independent adversarial acceptance of the four-case wrap normal form
and the envelope inequality chains is the upgrade event (fresh-context
verification; then checking whether this rung satisfies the door bar
beside the connected-support transport). The open ground is unchanged in kind: the a_j = 1
negative-margin levels (the corridor's stated boundary through j = 20)
and the three-singleton residue above.
