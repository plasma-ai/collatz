---
name: theory/g0_cycles/L618_depth_m_collapse_identity
desc: |
  L618 (depth-m collapse identity package, proved): the exact transfer
  determinant identity at every depth m = j - r, with the
  (2,3)-deformed continuant cofactor K_{r,j} — the depth-m
  generalization of the adjacent Wronskian, W2S the m = 2 instance;
  the matching-sum S-unit form; the gcd law (EXACTLY cross-conductor
  coprimality, never new information); the depth-3 closed form. No
  Archimedean bound on K is claimed here; the size-law addendum
  (candidate, tier 0) carries the growth law separately.
tags: []
sources: []
id: L618
statement: |
  Words, rho(w), and D(w) = 2^{E(w)} - 3^{|w|} as on L375; standard
  ladder s_j and convergents p_j/q_j of log2 3 as on L372, with
  rho_j = rho(s_j), D_j = D(s_j), and the continuant
  coefficients A_n = 3^{q_{n-2}} H_n (H_n = sum_{t<a_n}
  3^{(a_n-1-t) q_{n-1}} 2^{t p_{n-1}}), B_n = 2^{a_n p_{n-1}}
  (recorded at L337(N1) as c_n, d_n).
  For 0 <= r < j define the depth continuant K_{r,r} = 0,
  K_{r,r+1} = 1, K_{r,n} = A_n K_{r,n-1} + B_n K_{r,n-2}. Then:
  (i, transfer determinant) rho_j D_r - rho_r D_j =
  (-1)^{r+1} 2^{p_{r+1}+p_r-2} K_{r,j} for all 0 <= r < j — at depth
  m = j - r = 1 this is the adjacent Wronskian (K = 1; also recorded
  at L337(N2)), at
  m = 2 it is the W2S identity of L576's dossier (K_{j-2,j} = A_j),
  and the proof is inverse-free (no division, no modular inverse).
  (ii, S-unit form) K_{r,j} is the matching sum of the path with
  vertex set {r+2, ..., j}: over all matchings by adjacent pairs,
  a matched edge (n-1, n) carries weight B_n and an unmatched vertex
  n carries weight A_n; expanding each H_n writes K_{r,j} as an
  explicit 2-3-monomial sum with all coefficients 1.
  (iii, gcd law) gcd(K_{r,j}, D_j) = gcd(D_r, D_j) for all
  0 <= r < j: the transfer cofactor's gcd with the deep conductor is
  exactly the cross-level conductor gcd — governed by the divisor
  law proved in the dossier and L372(iii) Theorem CG's uniqueness
  (the sole
  nontrivial instance through j = 16 is gcd(D_4, D_11) = 23, hence
  gcd(K_{4,11}, D_11) = 23 at depth m = 7, and any universal
  coprimality reading of a depth-transfer cofactor is false).
  (iv, depth-3 closed form) K_{j-3,j} = 3^{q_{j-2}+q_{j-3}} H_j
  H_{j-1} + 2^{a_j p_{j-1}}, odd and prime to 3 (the first summand
  is odd and divisible by 3, the second an even positive power of
  2). NOT claimed: any Archimedean bound on K_{r,j} — at j = 14,
  r = 11 the cofactor carries 16,609,676 bits against |D_14|'s
  16,785,897, so identity plus coprimality supplies no size
  certificate (the usable-collapse obligation UC_mS on the
  area_r_usable_depth_collapse door is a pose, not part of this
  claim). [map: exact (3x+1)/2^e steps]
status: proved
tier: 0
depends_on: [L372, L375]
created: 2026-07-30T02:15:00Z
updated: 2026-10-07T20:36:59Z
---

# theory/g0_cycles/L618_depth_m_collapse_identity

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L618_depth_m_collapse_identity/_proof|_proof]]: Proof dossier for L618, the depth-m collapse identity package -- imports only L372(iii) Theorem CG and L375(i); the shared (2,3)-deformed continuant recurrence, the adjacent Wronskian, and the cross-conductor divisor law are proved inside the dossier; L337(N1)/(N2)/(N6) are cited as lineage only, never as warrant; every clause is verified by two preserved independent implementations.

[[theory/g0_cycles/L618_depth_m_collapse_identity/evidence/_index|evidence/]]: Exact-integer checks for the L618 depth-m collapse identity package.
main.py certifies the CF digits of log2 3, builds the ladder, and
checks all four clauses: the
determinant at all 91 pairs r < j <= 13 with K recovered
independently by exact rational elimination, the matching-sum form
by explicit matching enumeration at m <= 6, the gcd law with the
(11, 4) = 23 instance and depth-3 coprimality, the closed forms and
the W2S anchor. Deterministic, stdlib only, exit 0 iff all pass.

[[theory/g0_cycles/L618_depth_m_collapse_identity/size_law_addendum|size_law_addendum]]: Candidate addendum to the L618 dossier (tier 0; its non-author audit
returned refuted-as-stated, repairs open): a one-page Dirichlet-only
derivation of the two-sided growth law for the normalized depth-m
cofactor K_{r,j} -- the T-form statement of record (factor-two
bracket, c <= 4), the F-cap ledger form as its equivalent dual, the
exact valuation law (v_2 = 0, v_3 = q_r [m even]), and falsifier
fixtures (the m = 8 j = 11 four-bit margin, the (14,11) wall).
Independent 135-pair exact re-derivation GREEN, zero exceptions.

[[theory/g0_cycles/L618_depth_m_collapse_identity/verification_record|verification_record]]: Non-author adversarial disposition for the repaired L618 size-law
addendum (batch subject 5, frozen on 2026-07-31) — refuted-as-stated
for two independent reasons (the undefined F-cap inventory; the
proof's consumption of the inadmissibly graded L618(ii) row), with
the two-sided size law, all 135 exact rows, and every licensed
numerical repair surviving by name; repair shapes recorded, NOT
executed here. The verdict rides the addendum, never the L618
identity package. No tier is asserted.

***

**Dependency roles.**
[[theory/g0_cycles/L375_c1_kernel/_index|L375(i) supplies
gcd(rho_j, D_j) = 1]] to the proof dossier; apart from that and the
L372(iii) import, everything is proved inside the dossier.

**Roadmap.** The batch fresh-context verification (report of record
at `evidence/verify/report.md`) returned
refuted-as-stated on part (e) alone — L337 (tier 0) was a declared
load-bearing premise (N1/N2/N6) and depends_on omitted L372 while the
statement consumes [[theory/g0_cycles/L372_area1_shell/_index|L372]](iii)'s
uniqueness sentence; all four
mathematical clauses survived a fourth disjoint derivation route.
Repaired by self-containment: the adjacent Wronskian and the
cross-conductor divisor law are proved inside the dossier (proof
sections 1 and 4; N1 was already local), depends_on = [L372, L375],
L337 demoted to prior-occurrence lineage throughout. Keeper harness:
evidence/verify/ (the reviewer's frozen-pin instrument — it grades
the frozen pin and correctly keeps firing there). The later batch
corner re-verification returned: REFUTED-AS-STATED (its L618 section,
`evidence/verify/corner_rescope_report.md`) —
"The self-containment repair is exact ... All four mathematical
clauses and both advertised bit counts survived a fifth exact
route"; the sole verdict-bearing finding was the proof dossier's
"three independent implementations" sentence where the tree
preserves two programs auditing all four clauses (the third is the
unrelated size-law lead). The repaired
sentence names exactly the two preserved implementations plus
the distinct cross-check — a successor tier-0 statement, not an
upgrade; the fifth-route survival is the re-verification's finding,
citable as the report's, never a tier. Open acts: the size-law
addendum is FILED against the repaired statement
(size_law_addendum.md beside the proof, candidate tier 0); its batch
non-author audit returned refuted-as-stated (frozen on 2026-07-31; its
harness is retained at `evidence/verify/size_law_addendum_audit/` and
reruns green — see
[[theory/g0_cycles/L618_depth_m_collapse_identity/verification_record|verification_record]]:
the undefined F-cap inventory and the inadmissible L618(ii) consumption
decide, with the two-sided size law and all 135 exact rows surviving by
name), and the recorded repair shapes are the open act at the owner's
pen — the verdict rides the addendum, never the identity package.
Evidence at evidence/size_law_135/. Consumers: the
[[research/g0_cycles/area1_shell_l372/doors/area_r_usable_depth_collapse/_index|area_r_usable_depth_collapse]]
door (the depth engine of UC_mS); L576's W2S is clause (i) at m = 2.

**Paths the records name.** The batch verification report
(`evidence/verify/report.md`) and the corner re-verification report
(`evidence/verify/corner_rescope_report.md`) list the paths they read at
their pins under the `math/` root that preceded the move of 2026-09-05.
Among them are evidence outputs that this repository treats as
regenerate-on-demand and never commits (`evidence/output/`, under
`docs/anatomy.md`, Claims), removed with no copy kept: L573's
`evidence/output/base_floors.tsv`, `classes.tsv`, `classes.tsv.summary`
and `probe.txt` (removed 2026-07-30), L574's
`evidence/output/depth2_summary.txt` (removed 2026-09-05), L618's
`evidence/output/_index.md` (removed 2026-08-05) and
`evidence/output/report.json` and `python_version.txt` (removed
2026-09-05), and L619's `evidence/output/result.json` (removed
2026-08-05); the records name them, and no retained file answers to
those paths. The re-verification report also names the mixed-rung door's
`evidence/mixed_rung/output_independent/` and `output_kill/` folders:
their `result.json` files are retained under the door's
`evidence/assets/mixed_rung/independent/` and `kill/`, where the report
now points, while each folder's `_index.md` was dropped on 2026-08-05
and its `SHA256SUMS.txt`, renamed into `output/independent/` and
`output/kill/` that day, on 2026-09-05, with no copy. It also names the
L618 size-law addendum's working tree
(`leads/size_law_addendum_package/`, with its `evidence/size_law_135/`),
which was never retained in this repository: the four basenames that
exist under L618's `evidence/size_law_135/` (`_index.md`, `pairs.tsv`,
`probe.py`, `result.json`) belong to the retained evidence and are not
comparable with the files the report read, and no `SHA256SUMS.txt`
exists there. Pages the records name that moved on 2026-09-05 are
re-pointed in the records at their current homes.
