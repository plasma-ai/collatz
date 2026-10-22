---
name: theory/g0_cycles/L619_corner_prefix_budget_exclusion
desc: |
  L619 (corner-prefix budget exclusion, proved): at the m = 92 corner
  cell, the prefix carry budget of any orbit closing at the cell from
  the window (T, X*] is capped by (D+1)/t_0, so the strict integer
  predicate b t_0 > (D+1) 3^f kills a shared-prefix class of cycle
  minima whole -- the census route's class-level death certificate,
  unconditional at the cell, consuming only L371(i), the
  L370(3)/L230 constants, and integer arithmetic. The load-bearing
  step is the adjacent-swap exact tail minimum.
tags: []
sources: []
id: L619
statement: |
  Map convention: the shortcut map T(x) = x/2 (x even), (3x+1)/2
  (x odd). Corner cell: K = 205632218873398596256,
  A = 325919355854421968365, Delta = 2^A - 3^K > 0, T = 3^K/Delta,
  t_0 = floor(T) = 11235001691093021257301 (the certified corner floor,
  as on L370(3)), X* = 17233559145553948757361 (L230's closing price),
  D = X* - t_0 = 5998557454460927500060. For a length-k shortcut parity
  prefix, let f_i be the number of odd steps among times 0..i-1, f = f_k,
  and define the positive carry budget B_k = sum_{i<k, T^i(x) even}
  2^i/3^{f_i} = b/3^f, the integer pair maintained exactly by
  (f, b) -> (f+1, 3b) on an odd step and (f, b + 2^k) on an even step at
  time k. THEOREM (unconditional at the cell): (i) for every odd
  x in (T, X*] whose T-orbit closes at the cell -- T^A(x) = x with
  exactly K odd steps among the A -- and every 2 <= k <= 122, the prefix
  budget of x's own parity word obeys
  B_k <= x/T - 1 + 2^{k-f}(2/3)^K < (D+1)/t_0, equivalently
  b t_0 < (D+1) 3^f. Since B_k depends only on the parity word, the
  strict integer predicate b t_0 > (D+1) 3^f on a shared-prefix class
  therefore excludes the whole class: no member of the class intersected
  with (T, X*] is the minimum of a T-cycle at the corner cell --
  moreover, none is an ELEMENT of any T-cycle at the cell at all, since
  the argument consumes only orbit closure, never minimality. Equality
  b t_0 = (D+1) 3^f is deliberately not excluded. Mechanism:
  Y_i = 2^i(x_i+1)/3^{f_i} is invariant on odd steps and gains
  2^i/3^{f_i} on even steps, so 2^k(x_k+1)/3^f = x + 1 + B_k, and at
  closure B_A = (x+1)Delta/3^K = (x+1)/T (L371(i)); the least tail
  budget over completions with K-f odd and A-k-(K-f) even steps
  remaining is R_min = (2^A - 2^{k+K-f})/3^K, by adjacent swaps (an
  even,odd -> odd,even swap multiplies that even step's contribution by
  2/3 and changes no later term, both orders exiting with the same time
  and odd count); hence B_k <= B_A - R_min = x/T - 1 + 2^{k-f}(2/3)^K.
  The cap: T > t_0 STRICTLY, because t_0 <= T is the certified floor and
  T is not an integer (Delta == 2 mod 3 since A is odd, so
  gcd(Delta, 3) = 1; Delta == 7 mod 8 since K is even and A >= 3, so
  Delta > 1; hence Delta does not divide 3^K); x <= X* gives
  x/T - 1 < D/t_0; and 2^{k-f}(2/3)^K < 2^{122 - floor(K/3)} <= 2^{-75}
  < 2^{-74} < 1/t_0 from (2/3)^3 = 8/27 < 1/2, K > 591, t_0 < 2^74.
  (ii, minimality residue) a nontrivial T-cycle minimum x > 1 is odd
  with x == 3 (mod 4): odd x == 1 (mod 4), x > 1 has
  T^2(x) = (3x+1)/4 < x; so the class enumeration over x == 3 (mod 4)
  prefixes loses no corner-cell cycle minimum. NOT claimed: any
  exclusion outside (T, X*] or at any other cell; any k > 122; the
  word-descent branch 2^k > 3^f of the implemented sieve (its
  cycle-minimum soundness at the implemented horizon k <= 25 rests on
  the exhaustive threshold envelope, computational evidence on the
  route's evidence pages, and its k <= 122 extension rides L588's OPEN
  candidate frame -- recorded on the roadmap, not here); and no
  verification tier. [map: shortcut T]
status: proved
tier: 0
lean: Collatz.L619.claim
depends_on: [L2, L230, L370, L371]
created: 2026-07-30T05:41:06Z
updated: 2026-10-19T07:42:38Z
---

# theory/g0_cycles/L619_corner_prefix_budget_exclusion

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L619_corner_prefix_budget_exclusion/_proof|_proof]]: Proof dossier for L619: part I the unconditional corner-prefix
budget theorem (the Y-invariant identity, the adjacent-swap exact
tail minimum, the safe rational cap, the mod-4 minimality residue);
part II the L588-conditional coefficient branch, fenced; part III
the k <= 25 exhaustive threshold envelope at computational-evidence
standing.

[[theory/g0_cycles/L619_corner_prefix_budget_exclusion/evidence/_index|evidence/]]: Exact-integer checks for L619: derived corner-constant facts
(residues of Delta via modular exponentiation -- 3^K is never
formed), the budget and rho identities on all odd starts < 2^13 to
depth 20, the (f,b) maintenance and the adjacent-swap tail minimum
on all 32,764 binary words through length 14 (458,748 prefixes;
130,913 tail equality cases; odds-first attainment witnessed), the
trivial-cycle closure, and the mod-4 minimality residue below 2^20.

***

**Significance.** This is the census route's class-level death
certificate at the corner cell: the first filed instrument that excludes
actual corner-window integers (whole shared-prefix classes of them) with
a proof, rather than excluding pattern families of zero integer measure.
The budget branch converts [[theory/g0_cycles/L371_t_equals_f/_index|L371]](i)'s
archimedean threshold data into a
per-parity-word integer predicate -- the exact transfer is the
adjacent-swap tail minimum R_min. Consumed by the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/return_time_census_path/_index|return_time_census_path]]
map's gap r2 (the class-level instrument of its certified census) and by
the
[[research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/_index|corner_window]]
door's bar accounting through that route's evidence. The novelty scope
is honest: the shared-prefix class recursion and pathmerge sieve are
prior art (V. Angeltveit, arXiv:2602.10466), and the mod-9 sieve is the
3^k sieve of D. Barina (2025, Section 3.2), which Angeltveit cites as an
example (the pathmerge/mod-9 cuts are UNSOUND as cycle-minimum
exclusions, per the route page's binding fence); B_k is the classical cycle-equation
numerator rho_k reparametrized (rho_k = 3^f(1 + B_k) - 2^k); the new
object is R_min and the class predicate it certifies at the named
exponent pair.

**Dependency roles.**
[[theory/g0_cycles/L2_cycle_equation_admissibility/_index|L2 supplies the
exact cycle equation a cycle traversal satisfies and the minimum-element
normalization (a cycle minimum is odd) the minimality residue starts from]];
[[theory/g0_cycles/L230_w92_closing_price/_index|L230]] and
[[theory/g0_cycles/L370_duty_atlas_descent/_index|L370]] carry X* and the
certified corner floor t_0 (with the window's odd count); the dossier never
recomputes floor(3^K/Delta) -- the evidence verifies the derived integer
facts only.

**Paths the record names.** The corner re-verification report
(`evidence/verify/corner_rescope_report.md`) lists the paths it read at its
pin under the `math/` root that preceded the current layout. Among them
are evidence outputs that this repository treats as regenerate-on-demand and
never commits (`evidence/output/`, under `docs/anatomy.md`, Claims), removed
with no copy kept: L573's `evidence/output/base_floors.tsv`,
`classes.tsv.summary` and `probe.txt`, L574's
`evidence/output/depth2_summary.txt`, L618's `evidence/output/_index.md`,
`evidence/output/report.json` and `python_version.txt`, and L619's
`evidence/output/result.json`; the record names them, and no retained file
answers to those paths. It also names the
mixed-rung door's `evidence/mixed_rung/output_independent/` and
`output_kill/` folders: their `result.json` files are retained under the
door's `evidence/assets/mixed_rung/independent/` and `kill/`, where the
report points, while each folder's `_index.md` and `SHA256SUMS.txt` were
removed with no copy kept. It also names the L618 size-law
addendum's working tree (`leads/size_law_addendum_package/`, with its
`evidence/size_law_135/`), which was never retained in this repository: the
four basenames that exist under L618's `evidence/size_law_135/`
(`_index.md`, `pairs.tsv`, `probe.py`, `result.json`) belong to the retained
evidence and are not comparable with the files the report read, and no
`SHA256SUMS.txt` exists there. Pages the record names that have since
moved are re-pointed in it at their current homes.

**Standing.** Since the corner re-verification, the proof's minimality
residue step (section 4) has been corrected from 3x+1 == 4 (mod 8) to
3x+1 == 0 (mod 4) for odd x == 1 (mod 4), as x == 5 (mod 8) gives
3x+1 == 0 (mod 8); the step needs only 4 | 3x+1, and clause (ii) is
unchanged.

## Roadmap

- Independent adversarial audit: FIRST CYCLE SURVIVED
  (refutation-failed; the batch corner re-verification's L619 section,
  `evidence/verify/corner_rescope_report.md` --
  no counterexample, missing hypothesis, scope leak, or dependency
  failure; frozen author evidence reproduced, 16 PASS rows).
  Own-chain composable at tier 0 per the concentration ruling.
  A second independent adversarial audit remains outstanding.
  No label promotion rides this bullet.
- The fixed-conductor fence on any residue extension of this
  instrument: the demand a fixed prime p | Delta forces is x-free
  (b_A - S = Delta identically), so counting against the admissible
  completion set is its only lever and enumerative certificates are
  dominated at every depth
  ([[research/g0_cycles/m92_sparse_comb_conductor_sieve_l573/leads/fixed_conductor_class_demands/_index|the
  fixed_conductor_class_demands lead]]); a residue-grade successor to
  this row's budget predicate must be a structural omission proof.
- The L588-conditional coefficient branch (proof dossier part II) files
  as a conditional extension when L588's verification settles. L588 is
  open: its first verification cycle refuted the unqualified
  first-descent sentence (exact witness x = 1, outside the corner
  window), and its card now states that sentence under the explicit
  x > X_w frame its proof derives, which every corner-window element
  satisfies; the repaired dossier's re-verification refuted it as
  stated on three scope surfaces, with the word-faithfulness
  mathematics surviving. Adjudication and repair ride the L588 row,
  never this one.
- Depth extension k > 122 is soundness-free on the theorem side: the
  row's own error term needs only k - f < A - K - 74 (~1.2e20), and
  k - f <= A - K for any closing word regardless -- k <= 122 is a
  stated scope choice, not a barrier. The binding cost of any deep
  extension is enumeration, not soundness (heuristic search waist
  ~2^68.7 near k ~ 72, an estimate, not a certificate -- the
  ballot-constrained surviving-prefix count grows ~2^0.9499k against
  the ~2^72.3-integer window; see the
  [[research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/padic_depth_wall|padic_depth_wall]]
  page). Any extension pose must beat enumeration.
- The primary-source literature check on the budget cut at a named
  exponent pair (recorded frontier: V. Angeltveit, arXiv:2602.10466;
  also Simons-de Weger / Hercher / Eliahou-style deviation analyses) --
  the one open novelty item. The
  [[../library/angeltveit_2026_improved_collatz_check_algorithm/_index|Angeltveit
  card]] is a primary-source pass on that frontier and finds no budget cut
  of this kind; the other analyses have had no such pass.

## Research

Approaches and exploratory work concerning L619 are collected in
[[research/g0_cycles/corner_prefix_budget_exclusion_l619/_index|its research collection]].
