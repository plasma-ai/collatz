---
name: g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse
desc: |
  Open door (bar fixed before pricing): extend the convergent-cell
  shell mechanism to r distinct signed unit seams through the r-free
  staircase cover (Cond_r) plus, at Cond_r-failing levels, a usable
  depth collapse UC_mS -- the depth-m determinant identity is exact
  and its gcd clause is EXACTLY cross-conductor coprimality (no new
  information), so the whole open content is Archimedean: a proved
  size bound on the normalized collapse. First rung r = 3. The
  depth-free frame rule is proved at the whole close-or-kill horizon
  (candidate, tier 0): the exact rule at j = 8, the shared-threshold
  rule at j = 10..13, and bar item 4's conditional uniform selector
  (hypotheses (W)/(G)/coprimality; H4 deleted) with its proved size
  package, the finite range decided to j = 117, the fixed-horizon and
  low-run renewal theorems, and the L328-route wall isolating the
  residue -- restated 2.10 as the exact demand set HR ∧ WR ∧ CP
  (demand_set.md) with HR a ladder-growth/geometric-gap demand
  (hr_geometric_gap.md; the average form refuted by exact witness);
  the exact base tables close
  j = 3,4,5,6 in both census conventions. The mixed 2+1 partition is a separate
  named rung, met at candidate by Theorem M21-X (mixed_rung.md: the
  adjacent carries coalesce to one binomial defect before the Wronskian;
  bar 7's audit outstanding); the magnitude-3
  partition is cycle-vacuous. Promoted from
  L576's area_r_staircase_cover lead; its research record is kept
  whole below.
tags: []
sources: []
statement: |
  Extend the area-1 shell theorem to the three-distinct-unit-seam
  component of the metric area-3 shell at convergent levels, by the
  reduction U_3(j) <== Cond_3(j) OR UC_mS(j,3) OR B_3(j): the r-free
  staircase cover at Cond_3 levels, the usable depth collapse at
  Cond_3-failing levels above the exact base, the definition-first
  base tables at j = 3,4,5,6. UC_mS(j,R) demands, per configuration
  not otherwise closed: a depth m >= 2 with r = j - m,
  gcd(D_r, D_j) = 1, every coefficient of the inverse-free collapsed
  integer (the continuant K_{r,j} included) under a proved
  Archimedean bound after normalization, and 0 < |C'| < |D_j| with
  nonzero certified by an explicit valuation witness. Identity plus
  coprimality is NOT a substitute: gcd(K_{r,j}, D_j) = gcd(D_r, D_j)
  exactly, and no current result bounds the normalized collapse.
status: open
created: 2026-07-29T21:45:00Z
updated: 2026-07-30T21:15:53Z
---

# g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse

[[g0_cycles/L372_area1_shell/doors/_index|..]]

[[g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/delta_adjacent_window|delta_adjacent_window]]: Candidate proof (tier 0): consuming L328 at its live tier and
candidate Corollary D of s1_size_lemma at its recorded author
standing, for every j >= 28 the adjacent depth r = j−2 has
Delta(j−2, j) > 20000, with explicit integer seam thresholds
2 <= A < C <= q_j − 3 for which both raw F_0 and F_3 base
inequalities hold and C − A > 9996 — DE(a) closes conditionally with
j_0 = 28, c_sel = 20000, w_min = 9996, r(j) = j − 2. Carries the
self-contained (S2) conductor-size leg with exact constants
(p_j − log2(q_j + q_{j+1}) − 103/100 < log2|D_j| <
p_j − log2 q_{j+1} − 3/100, four-line proof from the classical CF
bracket), so the window conditions only on (S1) + L328 + the
displayed (S2) proof. Archimedean size leg only, sign-blind by
itself. Checkers: evidence/depth_free/delta_bound_check.py,
evidence/depth_free/s2_exact_check.py.

[[g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/demand_set|demand_set]]: Candidate proof awaiting adversarial audit (tier 0). The full
selector-availability question has an exact three-clause demand set:
HR (a dyadically normalized continuant condition -- NOT an
arithmetic-average condition: the exact periodic word (2,2,1,2,1,2,1)
averages 11/7 > 3/2 and still fails (G)), WR (active depths renew
before their exact (W) windows expire), and CP (a surviving depth is
cross-conductor coprime, decidable from the small determinant
d = |p_r q_j - p_j q_r| via H_d = gcd(2^d-1, 3^d-1) without ever
constructing a conductor). Together: DE_sel(J) iff the conjunction at
every Cond_3-failing level (an iff with no O(1)); the finite engine
certifies all three clauses at every 8 <= j <= 117 (110 levels, max
chosen determinant 667). The reconciliation with the 2-bar wall is
exact: an all-2 tail self-repairs (G) forever and dies through (W)
expiration. Checker: evidence/depth_free/demand_set_check.py.

[[g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/depth_reach|depth_reach]]: Candidate claims R1–R5: the selector window's first leg collapses to
the level-free invariant N_r = p_{r+1} - 3p_r - 21; admissibility
forces a partial quotient a_{r+1} >= 3 (so depth 3 is inadmissible at
every level, a theorem); a reach bound through small-quotient
stretches; and the direction correction — the obstruction to an
all-levels selector is an exponentially long run of SMALL partial
quotients, while a giant quotient is self-repairing for existence.
Checker: evidence/depth_free/depth_reach_check.py.

[[g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/evidence/_index|evidence/]]: Exact-integer checks for the area-r usable-depth-collapse door.
main.py runs the balanced-word fact, Cond_r at r = 2..5, the
exhaustive r = 3 cover at j = 7, the r = 3
certificate/witness/collapse/unit-chain checks at j = 7 and 9, and
the exhaustive r = 3 hit search at j = 4,5,6. r3_direct_j7.py is
the definition-first exhaustive rho-divisibility scan of all
37,458,880 three-defect configurations at j = 7 (no cover, no
certificate). r4_wall_test.py is the falsification attempt at
r = 4,5. depth_free/ is the depth-free frame's certificate search:
the exact base table at j <= 6 and the deterministic horizon
samples at j = 8 and j = 10..13.

[[g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/fixed_horizon_selector|fixed_horizon_selector]]: Candidate proofs (tier 0), one dossier: (adjacent, m = 2) for every
j >= 28 with a_{j-1} >= 3 the depth r = j−2 satisfies (W) and (G)
regardless of a_j, and with a_j in {1,2,3} the whole repaired package
fires including gcd(D_{j-2}, D_j) = 1; (two-step, m = 3) for every
j >= 36 with a_{j-2} >= 3 and a_{j-1}, a_j in {1,2} the depth
r = j−3 supplies the full repaired selector; (fixed horizon, any
m >= 2) effective k_m <= 4m+10 and J_m <= 7m+15 such that for
j >= J_m a digit a_{j-m+1} >= 3 makes r = j−m satisfy (W), (G) and
the repaired valuation conclusion, with conductor coprimality under
the explicit tail-continuant gcd test. No fixed length of low digits
obstructs the selector; no bound on actual run lengths is proved,
and the tail-gcd condition is not automatic (41 of 62 short {1,2}
tails pass). Checkers: evidence/depth_free/adjacent_selector_check.py,
two_step_selector_check.py, fixed_horizon_selector_check.py.

[[g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/h4_level_free|h4_level_free]]: Candidate proof (tier 0): the selector's valuation obligation is
level-free — if m >= 3, or m = 2 with a_j >= 2, TieOK(r,j,A) holds
for every threshold A >= 2 with the two block valuations exactly p_r
and 2p_r and the last-term floor strictly larger; in the one
uncovered pattern (m = 2, a_j = 1) the printed (H4) is proved FALSE
whenever the size leg gives 3A <= q_j − 2, and the selector's
conclusion survives anyway (E_tau < b makes the u_1 = b branch
vacuous; the u_1 = u_2 tie is letter-invalid), so the selector
theorem is valid with (H4) deleted, its hypotheses reduced to
(W)/(G)/coprimality. Never asserts H4 holds. Checker:
evidence/depth_free/h4_level_free_check.py.

[[g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/horizon_frame_rule|horizon_frame_rule]]: Candidate theorem H: the four-case frame rule at depth index 8 with
the one shared threshold triple (683, 8132, 15581) certifies every
letter-valid interior three-unit configuration at j = 10, 11, 12, 13
— Lemma E (corner reduction), Lemma R (exact O(1) staircase
comparison), Lemma V (valuation witness). Discharges bar item 3's
four remaining horizon levels. Checker:
evidence/depth_free/horizon_rule_prove.py.

[[g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/hr_geometric_gap|hr_geometric_gap]]: Bar item 4's heavy-run clause, reduced twice. Depth-free: (G) is monotone in
the depth, so q_j > 2^(j-2) alone gives HR(j) for ANY position of the large
digits, and the exact form is the deficit inequality r_j > j + 1 - log_2 q_j
-- so the residue is a ladder-GROWTH demand (above one bit per index; the
all-1 floor is 0.6942, the measured value 1.60-1.68, Levy's a.e. value
1.7118), not a run-length demand, and the corpus's run-length sentence states
one horn of a disjunction. Ladder-free: because q_j >= F_(j+1) for every continued
fraction, HR(j) holds whenever F_(j+1) > 2^(t+2), so HR can fail only if the
continued fraction of log_2 3 has no digit >= 3 in the window
(j/c_phi + 2.694, j-1] -- equivalently only if the positions n_k of the
digits >= 3 violate n_(k+1) < c_phi*n_k - c_phi(2+log2 phi) (the constant
= 8.8117, certified bracket (8.8116, 8.8119)), with the exact constant
c_phi = 1/log_2(2/phi) = 3.27055945... The constant is SHARP: the completion
1^(h-1) 3 1^inf kills HR at j/h -> c_phi. The companion facts: the exact
dyadic threshold for {1,2}-runs is strictly above average digit 3/2 (at
average exactly 3/2 no arrangement survives), and the (W) allowance at a
depth is EXPONENTIAL in the index while the (G) allowance is LINEAR -- which
is why the 2-bar wall family dies through (W) and never through (G).
Checker: evidence/depth_free/hr_geometric_gap.py.

[[g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/j8_frame_rule|j8_frame_rule]]: Candidate theorem R_8: at level j = 8 (depth 6, m = 2), the four-case
frame rule F_0/F_3/F_2/F_1 with thresholds (64, 229, 293) certifies
every letter-valid interior three-unit configuration — all normalized
magnitudes below |D_8|/4, C' nonzero by explicit valuation witnesses,
inverse-free unit chain. Discharges bar item 3's j = 8 leg. Checker:
evidence/depth_free/rule_certify_j8.py.

[[g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/leads/_index|leads/]]: Leads attached to the area_r_usable_depth_collapse door — one
directory per idea, filed at the rung its artifacts support.

[[g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/mixed_rung|mixed_rung]]: Candidate Theorem M21-X: at every level j >= 3, every rotation of the
standard word, and every letter-valid mixed magnitude-2 + magnitude-1
configuration on its cyclic necklace, D_j does not divide rho(w') --
uniform over every letter-valid site for j >= 7 (the adjacent carries
coalesce to one binomial defect before the Wronskian is applied;
frames T/H close it), definition-first exact finite checks at
j = 3,4,5,6 in both census conventions. Discharges bar item 6 at
candidate; bar 7's non-author audit outstanding. Checkers:
evidence/mixed_rung/.

[[g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/renewal_reach|renewal_reach]]: Candidate proof (tier 0): on a low-digit run (a_i <= 2 for
r+2 <= i <= j) following a renewal digit a_{r+1} >= 3, (W2) holds as
soon as N > 4(gamma log2 q_{r+1} + (8/5)(1+gamma)(m-1) + 4m + 2) with
gamma = 133/10 — one application of L328 instead of m, so the reach
is linear in N (exponential in r) instead of the fixed-horizon
dossier's J_m <= 7m+15. Measured on the live ladder the reach
improves 65-130x and (W2) is nowhere near binding: (G)'s
m <~ log2 q_j ceiling is intrinsic to the selector's gap argument
(relaxable by at most about 0.83 in the exponent) and Theorem R
essentially saturates it — the next push targets the gap argument,
not the Diophantine input. Proves nothing about actual run lengths.
Checker: evidence/depth_free/renewal_reach.py.

[[g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/s1_size_lemma|s1_size_lemma]]: Candidate Lemmas S1/S2 and Corollary D: the explicit two-sided
Archimedean window for L618's depth continuant K_{r,j} (all constants
explicit, two-line induction on the recurrence), the classical
conductor size, and the proved lower bound on the feasibility window
Delta — the size leg the selector theorem's (Gaps)/(D) chain
consumes. Checker: evidence/depth_free/s1_size_lemma_check.py.

[[g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/selector_l328_obstruction|selector_l328_obstruction]]: Candidate theorem (tier 0): no argument whose Diophantine input is the
L328 measure together with a finite prefix of the continued fraction
of log2 3 can prove that every sufficiently large Cond_3-failing level
admits a depth satisfying (W). Walling brick: the 2-tail countermodel
beta_n (any given certified prefix followed by the periodic tail
2-bar) satisfies L328's inequality strictly more strongly than log2 3
does, has all its W1-admissible depths inside the prefix, and fails
(W) at every depth from an explicit level j*(n) on while Cond_3 also
fails there — L328 cannot distinguish beta_n from log2 3. Exact data
at prefixes n = 10..120; explicit killing level j*(10) = 950. The
missing input is new continued-fraction arithmetic special to log2 3:
a bound on the low-digit run following the last W1-admissible depth.
Checker: evidence/depth_free/de_b_certificate.py.

[[g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/selector_reduction|selector_reduction]]: Reduction note: bar item 4's residue is threshold feasibility, the
criterion is the window Delta(r,j) = log2|D_j| - log2 K_{r,j} - b/2 >
O(1) with window width C - A = 2 Delta/alpha + O(1), and the whole
obligation reduces through (S1)/(S2) to a geometric-vs-logarithmic
race in the ladder data. (S1) is proved on s1_size_lemma; the
selector built on this reduction is selector_theorem. Driver:
evidence/depth_free/selector_reduction.py.

[[g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/selector_theorem|selector_theorem]]: Bar item 4's selector theorem at candidate rung: one exact integer A
(thresholds (A,2A,3A)) makes the four-case frame rule satisfy all
three UC_mS(j,3) clauses at every depth passing the exact ladder
window (W), the coefficient gap (G), and cross-conductor coprimality
— (H4), the finite tie datum, is DELETED: h4_level_free (candidate)
proves its inequalities automatic at every W1-admissible depth except
the single adjacent pattern m = 2, a_j = 1, where the datum is false
on the live ladder and the conclusion survives regardless — uniform
as an implication over convergent levels j >= 8; existence of such a
depth at every level is not claimed. Checker:
evidence/depth_free/selector_certify.py.

***

**Status: open — bar fixed below BEFORE any cell pricing (the door
law's order). Bar item 3's close-or-kill probe cell
(`wms_depth_collapse`) has returned: the frame rule is proved at the
whole horizon (j8_frame_rule, horizon_frame_rule — candidate, tier 0).
Bar item 6 is met at candidate (mixed_rung). Bar item 4's residue has
moved (the 2.9 wave, all candidate tier 0): the selector's hypotheses
are reduced to (W)/(G)/coprimality (H4 deleted — proved false in its
one exceptional pattern with the conclusion automatic there:
h4_level_free), the analytic window is closed at the adjacent depth
conditionally on the S1/S2 package (delta_adjacent_window,
Δ(j−2,j) > 20000 for j ≥ 28, window ≥ 9996 seams), depth existence is
DECIDED on 8 ≤ j ≤ 117 by exact certificate (all 68 Cond₃-failing
levels included), renewal reaches every fixed horizon
(fixed_horizon_selector) and, on low-digit runs, linearly in
N_r ≈ p_{r+1} (renewal_reach — the binding ceiling is (G), intrinsic
to the gap argument), and the L328 route to the asymptotic residue is
WALLED (selector_l328_obstruction; obituary below). The open acts are
bar 7's non-author audits and the residue in its sharp form: a
1-heavy-run bound on the CF of log₂3 against the (G) ceiling, plus
the tail-continuant gcd leg (bar 5 binds: no universal gcd claim).**

**Frontier (kept current per the door law).** Ground held: the exact
depth-m determinant identity and its gcd law
([[g0_cycles/L618_depth_m_collapse_identity/_index|L618]], candidate
proof, tier 0, audit open — verified by three independent
implementations plus a rational-elimination check), the
definition-first base tables at j = 3,4,5,6 (zero letter-valid hits
in BOTH census conventions), the r = 3 staircase cover at Cond_3
levels (candidate), and — all candidate, tier 0, audit open — the
frame rule proved at the whole horizon
([[g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/j8_frame_rule|j8_frame_rule]]
at j = 8,
[[g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/horizon_frame_rule|horizon_frame_rule]]
at j = 10..13), the proved size package
([[g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/s1_size_lemma|s1_size_lemma]]:
(S1)/(S2)/Corollary D — the Archimedean bound on the normalized
collapse that was this door's standing obstruction), and bar item
4's conditional uniform selector
([[g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/selector_theorem|selector_theorem]],
one exact integer A with (A, 2A, 3A), hypotheses imply the three
UC_mS clauses at every convergent level j >= 8; the
[[g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/selector_reduction|selector_reduction]]
note is the map between them and the bar). Standing obstruction:
depth EXISTENCE at every level — the selector is uniform as an
implication, its hypotheses now (W)/(G)/coprimality alone (H4 deleted:
[[g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/h4_level_free|h4_level_free]]),
and no theorem yet proves every Cond_3-failing level admits a depth
passing them with coprime conductor.
[[g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/depth_reach|depth_reach]]
reduces the residue exactly (level-free invariant
N_r = p_{r+1} − 3p_r − 21, admissibility ⟺ a_{r+1} >= 3) and the 2.9
wave prices it sharply: existence is DECIDED at 8 <= j <= 117
(evidence/depth_free/de_b_certificate.py — exact brackets both
directions, all 68 Cond_3-failing levels certified, 120 certified
digits), renewal behind a digit a_{r+1} >= 3 reaches every fixed
horizon
([[g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/fixed_horizon_selector|fixed_horizon_selector]],
J_m <= 7m+15) and, along {1,2}-runs, to m ≈ 3.27·log_2 q_{r+1} — the
(G) ceiling, which is intrinsic to the gap argument
([[g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/renewal_reach|renewal_reach]]);
the enemy is exactly the 1-heavy runs (a run whose digits average AT
MOST 3/2 falls behind (G) — now a theorem, the norm bound
λ(M(w)) <= (1+√2)^a φ^(t−a) with φ(1+√2) < 4, every word length; the
average CHARACTERIZATION is refuted — the exact periodic word
(2,2,1,2,1,2,1) averages 11/7 > 3/2 and still fails (G) — and the
true crossover 2-density lies in (σ*, 7/13], σ* = 0.5296…; runs of 2s
are self-repairing on (G) — rate 1+√2 > 2 — but expire every (W)
window), and the L328-plus-any-finite-prefix avenue is proved
insufficient in principle
([[g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/selector_l328_obstruction|selector_l328_obstruction]]).
Where the next push enters: the residue is a ladder-GROWTH demand —
HR(j) ⟺ q_j·2^(r_j−1) > 2^j, so run position is one horn of a
disjunction and the target object is liminf_j (log_2 q_j − j),
Lévy-type denominator growth for log_2 3
([[g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/hr_geometric_gap|hr_geometric_gap]]),
with the exact three-clause demand set HR ∧ WR ∧ CP
([[g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/demand_set|demand_set]])
replacing the run-length statement; CP's asymptotic form collides
with the effective gcd(2^d−1,3^d−1) frontier (BCZ-class bounds are
ineffective) — an input strictly beyond
effective-measure-plus-finite-prefix either way. The separate mixed 2+1 rung (bar
item 6) is met at candidate
([[g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/mixed_rung|mixed_rung]]:
Theorem M21-X — the adjacent carries coalesce to one binomial defect
before the Wronskian is applied, then a two-frame T/H normalization
closes every letter-valid site uniformly at j >= 7, exact tables at
j = 3..6, per-site certificate at all 146,008 letter-valid sites
through j = 13; bar 7's non-author audit outstanding), and its
coalescence mechanism generalizes to any CONSECUTIVE-support defect
cluster (the adjacent_cluster_transport lead) — the three-unit
component's genuinely open part is now its NON-adjacent support.

## Program

Extend the convergent-cell shell mechanism from the two-distinct-unit
case to r distinct signed unit seams. At a level satisfying

    Cond_r(j):  3^{q_j - r q_{j-1}} >= 49^{r+1} q_{j+1}^{r+1}

the T_r/X_{r,k}/H_{r,a}/H_{r,b} staircase frames fire (branch
completeness at r = 3 is an exact-integer proof, below). At a failing
level, replace the base contribution by the deeper exact determinant

    rho_j D_{j-m} - rho_{j-m} D_j
      = (-1)^{j-m+1} 2^{p_{j-m+1}+p_{j-m}-2} K_{j-m,j},

K the (2,3)-deformed continuant on L337(N1)'s shared recurrence
(K_{r,r} = 0, K_{r,r+1} = 1, K_{r,n} = A_n K_{r,n-1} + B_n K_{r,n-2});
the identity package is
[[g0_cycles/L618_depth_m_collapse_identity/_index|L618]].
The determinant alone is not the program: the depth is usable only
when the cofactor K_{j-m,j} and every defect term remain under a
proved Archimedean bound and a valuation witness after normalization
— the package UC_mS(j,r) in the door statement. The first rung is
r = 3. The metric area-3 shell's other two partitions are named
separately and never silently absorbed: the mixed 2+1 component is
exactly the two families

    D_j !| rho_j + 13 * 2^{E_s} 3^{q_j-s-2}     (M+)
    D_j !| rho_j - 2^{E_s-1} 3^{q_j-s}          (M-)

at the cyclic (2,2)-letter sites — each family is letter-valid exactly
where an adjacent letter pair of s_j is (2,2); formally two families at
each of the q_j cyclic seam pairs (Lemma M21's exact classification:
only two cyclically adjacent seams, only these two sign patterns; the
letter-valid subset is counted per level under bar item 2's convention
law), and the
single-seam magnitude-3 component is letter-invalid whole, hence
cycle-vacuous (the letters of s_j are 1 and 2).

The door's collapse template has a bottom-band sibling outside the
convergent lattice:
[[spine_potential/L526_no_nontrivial_t_cycles/routes/one_defect_uck_rung/_index|one_defect_uck_rung]]
reads as this door's one-defect instance in cell coordinates — the same
template (multiply by an auxiliary conductor, regime-split the defect
position, aim the large-parameter closure at L328 — prospective, not
yet a proved closure on either home), instantiated against the
circuit conductor D(C) on periodic-comb words (six-monomial collapse,
m-free at fixed cell) where this door instantiates it against D_{j−1}
on Christoffel words. Neither statement subsumes the other (the route's
own distinctness argument); the cross-reading is navigation, not a
claim, and any uck-side mint waits on the door's audit debt (pool #6
horizon).

## The bar (fixed; stated before any pricing)

The first rung passes only when all of the following hold
mechanically.

1. **Exact statement and anchor.** The depth-m determinant is derived
   from the shared recurrence with all quantifiers and signs explicit.
   At m = 2 its predicate matches W2S exactly (K_{j-2,j} = A_j), not
   merely after renaming. At m = 3,
   K_{j-3,j} = 3^{q_{j-2}+q_{j-3}} H_j H_{j-1} + 2^{a_j p_{j-1}},
   odd and prime to 3. (Met at candidate: the L618 dossier; kept in
   the bar so any re-derivation is held to it.)
2. **Definition-first base, both census conventions stated.** The
   cycle-relevant statement is letter-valid. Exact direct tables close
   j = 3,4,5,6: cyclic censuses 80 / 1,760 / 85,280 / 187,408
   configurations, ZERO letter-valid hits at every level (the
   interior-only censuses 32 / 1,320 / 79,040 / 176,800 agree). The
   j = 3 formal-defect hits must remain visible under BOTH
   conventions: interior-seam count 2 (quotients 23, 53), all-cyclic
   count 7 (quotients 23, 20, 53, 65, 85, 16, 61); the two interior
   hits are two of L576's four recorded j = 3 hits, relabeled across
   the wrap cut (a wrap-seam move shifts the whole interior height
   vector, so stratum labels are cut-dependent at the boundary). A
   bar demanding formal exclusion at j = 3 is false; a census count
   stated without its convention is a bar defect (this clause was
   repaired from exactly that defect before filing).
3. **Close-or-kill horizon j <= 13, depth-free, rule first.** For
   every remaining Cond_3-failing convergent level
   j in {8, 10, 11, 12, 13}, either:
   - an exact, finite frame rule — depth free over m >= 2 with
     gcd(D_{j-m}, D_j) = 1, base term kept whole as K_{j-m,j},
     one-step lattice trades 2^{p_j} <-> 3^{q_j} admitted per term —
     produces a normalization satisfying UC_mS(j,3), with
     0 < |C'| < |D_j| checked by exact arithmetic and every endpoint
     inequality proved; or
   - one exact configuration at one of those levels is filed for
     which every depth and normalization allowed by the stated rule
     fails, identifying whether the first failure is gcd, coefficient
     size, or valuation.
   Prior, from the recorded evidence (never a substitute for the
   rule): the depth-free frame certifies 797/797 sampled letter-valid
   configurations at j = 8 (full rebuild self-check) and 120/120 at
   each of j = 10,11,12,13 (cross-depth self-check) — the horizon
   looks closable by rule; the only known residuals live at the BASE
   levels j = 4,5,6 (249 / 4,686 / 324 of them at the k <= 1 trade
   radius), where |D_j| is small and the exact tables already close
   the cycle statement. A fixed-depth (m = 3 only) or trade-free
   (k = 0) search inherits a pessimistic table and is not this bar:
   at j = 4 the m = 3 slice certifies 0/283 while depth-free reaches
   34/283, and at j = 8 switching trades off manufactures 70
   pseudo-residuals in 600 that the trades close.
4. **Uniform theorem skeleton.** A horizon pass is not promoted as a
   uniform result. Hardening for a claim additionally requires a
   symbolic selector whose hypotheses imply the same three UC_mS
   clauses for every Cond_3-failing convergent level above the exact
   base. A selector that assumes the desired coefficient bound is a
   failed bar; the 2.9 wave's packages derive from ladder data only
   (checked at CONVERGE against this tripwire, explicitly).
5. **Cross-conductor honesty.** Gcd is tested only after a depth
   survives the size rule, using gcd(K_{j-m,j}, D_j) = gcd(D_{j-m},
   D_j) — the clause is conductor coprimality and carries no other
   information. Universal gcd claims are forbidden: (j, m) = (11, 7)
   has gcd 23, and L372(iii) Theorem CG (tier 1) already states it is
   the unique nontrivial cross-level gcd through j = 16; the divisor
   law is L337(N6): gcd(D_i, D_j) | gcd(2^d - 1, 3^d - 1) at
   d = |p_i q_j - p_j q_i|. The independently computed coprimality
   chart (87 pairs, j <= 20, m = 3..8: (11,7) the only resonance;
   at j = 11 depths 3,4,5,6,8 all coprime) is recorded scout evidence
   (tier 0) for the depth selector's feasibility. For honesty
   everywhere: the level-restricted depth-3 clause of the ORIGINAL
   W_mS pose was never falsified — gcd(K_{j-3,j}, D_j) = 1 at every
   3 <= j <= 14 — the pose died on the missing size leg, not on gcd.
6. **Separate mixed rung.** The coefficient-13 and negative shifted
   families (M+)/(M-) receive their own exact size/valuation proof or
   exact counterexample. L576's proved size table does NOT cover
   them (the positive branch carries an extra log_3 13 and both
   branches shift the seam exponents); its normalization lemma and
   valuation witnesses tolerate the odd coefficient 13. Zero hits
   through j = 13 (146,008 letter-valid configurations, exhaustive)
   are evidence, not the proof. (Met at candidate:
   [[g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/mixed_rung|mixed_rung]]
   — proof uniform at j >= 7 from the binomial coalescence, exact
   tables at j = 3..6, per-site size/witness certificate at all
   146,008 sites, all five kill tests run; kept in the bar so any
   re-derivation is held to it. Bar 7's non-author audit is the open
   act before tier motion.)
7. **Audit and fences.** The five kill tests (twin; m = 2
   predicate-vs-predicate; c-scaling covariance; L5/L118/L167 fences
   in the statement; census conventions declared) are RUN from
   scratch on any pass claim; the twin remains admitted outside the
   convergent scope; a non-author audit is required before any tier
   motion.

## Obituaries and fences

- **Identity plus gcd(K, D_j) = 1 supplies no Archimedean bound on
  K** — walling brick: prose judgment on the size ledger. Coprimality
  licenses inversion mod D_j, which destroys coefficient height; the
  inverse-free form keeps K inside the very inequality Lemma N must
  prove. At j = 14, r = 11 the base term 2^{p_12+p_11-2} K_{11,14}
  has ~16.91 M bits against |D_14|'s 16,785,897. Reopen condition:
  any proved Archimedean bound on the normalized cofactor.
- **The universal all-depth gcd clause is dead** — walling brick: a
  theorem (L372(iii) Theorem CG, tier 1; exact instance
  gcd(K_{4,11}, D_11) = 23 at m = 7). Any depth selector must dodge
  cross-conductor common factors explicitly.
- **Cut selection / wrap transport is dead as a source of size
  margin** — walling brick: prose judgment on the exact transport
  identity 2^{E_t} rho(sigma_t w) ≡ 3^t rho_j (mod D_j): clearing
  2^{E_t} credits every defect monomial but charges 3^t on the base,
  and E_t ~ t log_2 3, so the trade is size-neutral; where the
  3-minimum switches sides the charge lands exactly where it hurts.
  Finite confirmation: all 12 cuts x all depths at j = 4 certify the
  same 160 configurations as the standard cut alone; no wrap-seam
  configuration was certified at any cut. Reopen condition: a
  normalization in which the base and defect 3-exponents can be
  aligned independently of t.
- **Any DE(b)/depth-existence proof whose Diophantine input is L328's
  measure plus a finite certified CF prefix is dead** — walling brick:
  a theorem (the 2-tail countermodel beta_n of
  [[g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/selector_l328_obstruction|selector_l328_obstruction]]:
  beta_n shares any given certified prefix, satisfies L328's
  inequality strictly more strongly — every partial quotient <= 57
  against the 358 the measure tolerates — and has all its
  W1-admissible depths inside the prefix, so (W) fails at every depth
  from an explicit level on, while Cond_3 also fails there). L328
  cannot distinguish beta_n from log_2 3. Reopen condition: a proved
  digit-recurrence/run-length statement for log_2 3 itself, or any
  Diophantine input strictly stronger than
  measure-plus-finite-prefix.
- The moving-quotient form C = tD_j supplies no bound on t.
- The literal 2-adic mirror and the joint-3-adic one-frame shortcut
  remain dead for the reasons filed on
  [[g0_cycles/L372_area1_shell/doors/two_defect_frontier/_index|two_defect_frontier]].
- Bajpai–Bennett cannot be invoked merely from an S-unit term count;
  the moving quotient and coefficient height remain (the repaired
  reason of record).
- L5 is answered only when integrality and seam position are used
  jointly; L118 only when closure is coupled to the conductor-size
  window; L167 forbids presenting a size/valuation exclusion as a
  descent certificate.
- Scope is standard convergent cells. No semiconvergent claim, no
  area-4 claim (L372's Theorem S sign wall), and the twin-area
  convention (fixed-representative 4 vs rotation-minimized 3 for the
  3n-1 twin at (7,11)) remains unpinned — pinning it is this door's
  recorded open question, prerequisite to any r >= 4 formulation.
- No r >= 4 theorem is asserted by the first rung. Cond_4 holds at
  j = 7, 9, 14 and the cover formally applies there, but the fence
  sits at exactly that radius until the convention is pinned.

## Pose docket

1. **The frame rule at j = 8 (cell A's charge).** Derive the exact
   finite frame rule behind the depth-free certificates — depth
   selection m >= 2, base-term normalization governed by
   min(b_r, E_{S_1} - 1) (b_r = p_{r+1}+p_r-2), gap frames
   implemented by the one-step trades — prove its endpoint
   inequalities at j = 8, then extend across {10,11,12,13}. The
   E_{S_1} count separates certified from residual at j = 4 and
   fails at j = 5, 6 — it is the right coordinate for the base term
   only, NOT a characterization (retraction of record); certification
   at the horizon is governed by seam spread through the gap frames.
   Start from the rule, not the falsifier: the recorded j = 4
   bounded-box falsifier (|C'| >= 76,369 > 7,153 = |D_4| through
   [-8,8]^4, always at shift (0,-1,0,0,0)) lives at a base level the
   exact tables close, and characterizes the m = 3 slice, not the
   method.
2. **Cross-conductor depth selector.** Given a size-surviving set of
   depths, select one avoiding gcd(D_{j-m}, D_j) > 1, or file the
   first level where every survivor has a common factor. The scout's
   coprimality chart (bar item 5) says the selection problem is easy
   through j = 20; the lemma should be cheap and general (adaptive
   depth: every Cond_r-failing level admits a bounded nearby depth
   with conductor gcd 1).
3. **Mixed 13-coefficient rung.** ANSWERED at candidate by
   [[g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/mixed_rung|mixed_rung]]
   (uniform normalization for both families; no hit). Remaining on
   this item: bar 7's audit, and the coefficient-budget
   generalization recorded as the adjacent_cluster_transport lead.
4. **General r.** Only after the r = 3 bar passes: the
   matching-continuant coefficient and the corresponding UC_mS
   selector for arbitrary r — under the unpinned twin-area convention
   this stays a formulation task, not a theorem task.

## Research record (the promoted lead, kept whole)

**Standing: candidate derivation awaiting adversarial audit;
author-recorded, tier 0.** Imports: L372 (tier 1) for (S), (V), θ and
the rotation transport; L337(N2) (tier 0; the closed form also appears
as identity (4) inside L372's tier-1 proof dossier) for the adjacent
Wronskian; L375(i) (tier 2) for gcd(rho, D) = 1; L576's Lemmas C1/N/AC
for the collapse and normalization; nothing else. Not a proof of any
shell theorem, of L526, or of the conjecture.

### The three structural facts

1. **The size side does not see r.** With r defects at seams s_1 < … < s_r the
   collapsed integer has r+1 monomials — the Wronskian monomial plus one per
   seam, forming a staircase (2-exponents V_m non-decreasing, 3-exponents
   q−s_m strictly decreasing). Under Lemma N's shift u^{(k)} = (0, 1^k, 0^{r−k})
   each frame's worst excess over its common base is one of
   `1 + (4/15)ℓ`, `1 + (11/60)ℓ`, `1`, and every remaining excess is dominated
   by the same (R) as at r = 2, because each bound consumes only
   `V_m − V_{k+1} ≤ (s_m − s_{k+1})α + 3.2` and one θ — never the seam count.
   So the binding requirement is still (K1) `40^15 · 2^4 < 49^15`: **raising r
   needs no new Diophantine input.**

2. **The witness side does not see r either.** Frames k ≥ 1 have exactly one
   f-zero, so W3 fires unconditionally. Frame k = 0 uses W2 when the V-tie count
   is odd and W4 when it is 2 — and V-ties are **at most 2-fold at every r**
   (a 3-fold tie would need d₂ = +1 and d₂ = −1). The generalized W4 needs
   `#{m ≥ 3 : V_m = V₁+1}` even, and that count is **always 0**: it would force
   two consecutive letters equal to 1, which a balanced necklace cannot have
   (the 1s have frequency (2q_j − p_j)/q_j → 2 − α = 0.4150 < 1/2).

3. **All the r-dependence is one linear level condition.**

       Cond_r(j)  [a_j >= 2] :  q_j - r q_{j-1} >= (r+1) log3 q_{j+1} + (r+1) log3 49

   exact integer form `3^{q_j - r q_{j-1}} >= 49^{r+1} q_{j+1}^{r+1}`. Every
   configuration fires a frame under Cond_r: if all inner gaps
   g_k = s_{k+1} − s_k are below q′ + Q + C then the spread s_r − s_1 is below
   (r−1)(q′+Q+C) ≤ q − q′ − Q − C, so the k = r frame fires; the V₁ ≥ p′−1
   branch and the large-gap branches close the rest.

### The r = 2 consistency check that makes this credible

At r = 2, Cond_r reads `q − 2q′ ≥ 3Q + 3log₃49 = 3Q + 10.63`, which is exactly
what L576's own `Cond2 = 3Q + 11` delivers, and the four frames are exactly
T2 / X2 / H2a / H2b. The generalization reproduces the incumbent machinery at
every point rather than replacing it.

### Verified surface (exact integers, re-runnable)

| check | result |
|---|---|
| no doubled 1 in any standard word, j = 2..13 (cyclically either) | holds; frequency 0.4150 |
| Cond_r exactly, r = 2..5, j ≤ 14 | r=2: {7,8,9,10,11,14}; r=3: {7,9,14}; r=4: {7,9,14}; r=5: {9,14} |
| r = 3 cover, exhaustive over interior seam triples at j = 7, both d₁ branches | 4,682,360 triples, **0 uncovered** |
| r = 3 certificate + witness + collapse identity + unit chain, j = 7 and j = 9 | 208 configs each, all legs pass; witnesses W3 183/184, W2 21/20, W4 4 |
| r = 3 direct exhaustive ρ-divisibility scan at j = 7 | 37,458,880 configurations, **0 hits** |
| r = 3 exhaustive hit search at j = 4,5,6 (Cond₃ false) | 1,760 / 85,280 / 187,408 configs, 0 hits, 0 letter-valid hits |
| falsification attempt at r = 4, 5 (j = 7, 9), sampled + structured | 1,763,888 configs, 0 hits |
| depth-free frame, exact base table, j = 3,4,5,6 (interior, letter-valid) | certified 0/8, 34/283, 10,738/15,424, 35,820/36,144; zero self-check failures |
| depth-free frame, horizon samples with one-step trades | j = 8: 797/797 certified (full rebuild self-check); j = 10,11,12,13: 120/120 each (cross-depth self-check) |

### Candidate consequence at r = 3

**Candidate (awaiting adversarial audit):** at every convergent level j
satisfying Cond₃(j), no word obtained from a rotation of s_j by three signed
unit height defects at three distinct cyclic seams has D_j | ρ(w′). This is the
three-distinct-unit-seam component of metric area 3 only — the mixed
(magnitude 2 + unit) and single-seam magnitude-3 components are separate legs,
the latter being L587's ground.

### Barrier fences, answered

- **Theorem S (L372 clause (iii)) — the area-4 sign wall.** The fence says the
  3n−1 twin is realized at area 4 (area 3 minimized over rotations), so a
  sign-uniform push past area 4 is false as stated. The predicate here IS
  sign-uniform, so the fence is answered **by cell**: the twin's realization
  sits at (q,p) = (7,11), which is not a convergent cell — verified directly
  (D = 2¹¹ − 3⁷ = −139, ρ = 2363 = 17·139, so the twin hit is real and the
  statement above cannot reach it). The statement is fenced to convergent cells.
  **No area-4 claim is made**: Cond₄ holds at j = 7,9,14 and this derivation
  formally applies there, but the door's fence sits at exactly that radius with
  an unpinned area convention, so r ≥ 4 is a question for the door (pose
  docket item 4).
- **Bajpai–Bennett obituary.** Untouched: the moving quotient C = tD is never
  bounded or factored: the argument constructs a congruent nonzero
  representative in (−|D|, |D|). This is why r ≥ 3 is not a four-term S-unit
  problem.
- **L5 / L118 / L167 / Theorem M.** As at r = 2: integrality and positional seam
  data are consumed jointly, every exclusion couples the closure congruence to
  the global conductor window, no decrease certificate occurs, and the statement
  stays inside the top m-band shell.

### Corrected the straddle lead

`spine_potential/L526_no_nontrivial_t_cycles/leads/straddle_class_frontier`
already records the two facts that r moved seams give r+1 collapse monomials and
that r is the difficulty ladder. But it classified r ≥ 3 as "the four-term
S-unit frontier". That classification is wrong: the staircase cover reaches it
with unchanged constants — the r ≥ 3 family is priced against Cond_r and the
usable depth collapse, never against S-unit theory. The amendment the lead
demanded was executed; this door is the re-priced program.

## The reduction of record (replaces the lead's "one named obligation")

The area-3 three-unit component reduces exactly, at every convergent
level:

    U_3(j)  <==  Cond_3(j)  OR  UC_mS(j,3)  OR  B_3(j)

with Cond_3's truth set {7, 9, 14} through level 14 (exact integer
comparisons), B_3 the definition-first base j in {3,4,5,6}, and
UC_mS the door statement's obligation. The frame-firing branch
completeness at r = 3 is an exact-integer proof: with all of
T_3/X_{3,1}/X_{3,2} failing, the high-V_1 branch multiplies the three
failures to 3^{s_3 - 3q'} < R^3 and divides Cond_3 to fire H_{3,b};
the low-V_1 branch multiplies the two gap failures to
3^{s_3-s_1-2q'} < R^2 and divides Cond_3 to fire H_{3,a}; the V_1
split at p'-1 is exhaustive. The conversion of a fired frame into
0 < |C'| < |D_j| rests on the generalized L576 size/witness lemma
(W3 for the three noninitial shifts, W2/W4 for T_3) — tier 0,
unverified, in the verify pool's dependency chain — so U_3 under
Cond_3 is a candidate, and the whole area-3 remaining list is exactly
two items: UC_mS(j,3) at the Cond_3-failing levels above the base
(the depth-existence residue — the selector is conditional), and the
mixed rung (bar item 6), the latter met at candidate by
[[g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/mixed_rung|mixed_rung]]
with bar 7's audit outstanding. Within the three-unit item the
adjacent-support part additionally falls to the coalescence mechanism
(the adjacent_cluster_transport lead, candidate), so the genuinely
open shape there is non-adjacent support. There is no third item: the
magnitude-3 partition is cycle-vacuous.
