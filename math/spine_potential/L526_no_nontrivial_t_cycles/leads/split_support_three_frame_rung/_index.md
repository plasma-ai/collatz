---
name: spine_potential/L526_no_nontrivial_t_cycles/leads/split_support_three_frame_rung
desc: |
  Lead (tier 0): on the area-3 split-support stratum the defect is two
  carry monomials with stripped coefficients in {1,5,7}; three shift
  frames close all 979,308 interior configurations at j = 7, 8
  exactly, nonzero legs proved by unique least valuation. Candidate
  rung: cover at every Cond+ level with corridor margin
  q_j - 2 q_{j-1} >= c_1 log_3 q_{j+1} + c_0; fails exactly at the
  a_j = 1 levels. The three-singleton residue is a dense-comparability
  wall, not coefficient growth.
tags: []
sources: []
status: open
created: 2026-07-30T15:39:10Z
updated: 2026-07-30T15:41:12Z
---

# spine_potential/L526_no_nontrivial_t_cycles/leads/split_support_three_frame_rung

[[spine_potential/L526_no_nontrivial_t_cycles/leads/_index|..]]

[[spine_potential/L526_no_nontrivial_t_cycles/leads/split_support_three_frame_rung/evidence/_index|evidence/]]: Exact-arithmetic evidence for the split-support three-frame lead:
the enumeration/frame-closure engine, horizon and extended-shift
scans, kill tests, and per-level result tables with SHA256 manifest.

***

**Standing: lead, author-recorded (tier 0). Everything here informs and
supports nothing; the candidate rung below is unproved and its named
obligations are open.**

Claim-level filing by design: this is rung material for the
area-r depth-collapse door's bar on
[[g0_cycles/L372_area1_shell/_index|L372]] (tier 1, read live), whose
own ladder is the door owner's pen; the door-resident sibling covering
CONNECTED support is
[[g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/leads/adjacent_cluster_transport/_index|adjacent_cluster_transport]]
(tier 0). That lead's honest boundary — no coalescence for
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
every enumerated configuration (zero mismatches), with the sibling
lead's coalescence identity re-run as a control on all 1,960 of its
adjacent triples (zero mismatches).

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

| j | letter-valid rows | closed by the three frames | closed by the dominance budget alone |
| ---: | ---: | ---: | ---: |
| 5 | 2,475 | 2,475 | 1,614 |
| 6 | 4,495 | 674 | 428 |
| 7 | 168,555 | 168,555 | 108,505 |
| 8 | 810,753 | 810,753 | 521,567 |

j = 6 is the known Cond+-failing finite-base level (it fences a false
all-level claim; the intended transport scope is j >= 7). The
pre-registered dominance budget |c_dom D_{j-1}| < 3^{q_{j-1}} closes
630,072 of the 979,308 rows at j = 7, 8; the comparable remainder
closes by the same three frames. A deterministic horizon sample closes
3,031/3,031 rows at j = 9..11, then fails SHARPLY at the a_j = 1
levels: 80/406 sampled failures at j = 12 and 37/216 at j = 13, and
widening the shift search to {-2..2}^2 closes 0/80 of the j = 12
failures — a real boundary, not a search-radius artifact.

## The candidate rung (unproved; the posed sub-problem)

Envelope shapes computed from balanced-word bounds and
|c_i D_{j-1}| < 3^{q'} put N, H, X in overlapping anchor/gap regions
whose joint cover holds when the corridor margin

    q_j - 2 q_{j-1} >= c_1 Q + c_0,      Q = log_3 q_{j+1},

is positive with explicit slack — and that margin is positive at
j = 7..11 and negative exactly at the two failing a_j = 1 levels: the
finite data's boundary, explained. Candidate rung: the three frames
exclude every interior split-support configuration at every Cond+
level satisfying the strengthened corridor inequality, exact bases
j = 7, 8. Obligations, named: (i) harden every additive constant in
the three envelopes (including the V_e vs p' - 2 subcase in H);
(ii) prove the three regions cover under one exact corridor
inequality; (iii) write rotation/wrap transport at two-monomial
statement strength (the finite census uses the fixed-cut interior
convention). A landing is the split-support rung of the area-3
non-adjacent stratum — the next rung beyond connected support — and
isolates the genuinely open area-3 ground at the a_j = 1 shadow levels
plus the three-singleton family below.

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
[[g0_cycles/L5_real_relaxation_barrier/_index|L5]] (tier 1) — every
finite exclusion consumes the exact conductor congruence jointly with
the size window, no pure-Archimedean claim;
[[g0_cycles/L118_joint_local_blindness/_index|L118]] (tier 1) — the
frames are word-shape-specific, no sign-blind local predicate;
[[g0_cycles/L167_marf_no_decrease_certificate/_index|L167]] (tier 1) —
no monotone certificate. L575(iii): not applicable (door-adjacent
stratum design, not a corner word family). Cell-occupied ground
honored: this entry touches neither the depth-existence residue nor
the one-defect family.

## What would sharpen this

The envelope-hardening table (the three regions computed exactly per
level through j = 20 against the corridor inequality) is the cheap
next probe; the door owner's adoption decision — whether this rung
joins the door bar beside the connected-support transport — is the
consumption event, flagged by radio.
