---
name: theory/g2_divergence/b1/L83_asymptotic_size_floor
desc: |
  L83 (asymptotic size floor at 0.84): a nonempty bad set B forces
  N_B(x) >= x^0.84 for all sufficiently large x -- the refereed
  literature exponent, imported from Krasikov-Lagarias 2003 through
  a three-step bridge to the T-successor target m'' = (3m+1)/2 of
  the S_V witness. Part (b) is unconditional but ineffective; part
  (c) is effective for all real x >= m'' but conditional on B_div
  nonempty, with numeric-LP-grade constants. Proved; maps named
  per part: B is C-defined, cited counts are T-counts.
tags: []
sources: []
id: L83
statement: |
  Maps NAMED per part: B is C-defined, the cited counts are
  T-counts. Charter map C on Z_{>=1}: C(n) = n/2 for even n,
  C(n) = 3n + 1 for odd n; shortcut map T: T(n) = n/2 for even n,
  (3n + 1)/2 for odd n. Let
  B = {n in Z_{>=1} : the C-orbit of n never contains 1},
  N_B(x) = #(B cap [1, x]), V = 2^68 (the verified convergence
  floor of L9(b)), sigma_T(n) the least k >= 1 with T^k(n) < n
  (infinity if none), S_V = {m > V : sigma_T(m) = infinity},
  B_div = {n in B : the C-orbit of n is unbounded}, and for a
  target a in Z_{>=1} let
  pi_a(x) = #{1 <= n <= x : T^j(n) = a for some j >= 0}
  (the Krasikov-Lagarias counting object) and pi*_a(x) the same
  count restricted to n whose intermediate iterates up to a all
  stay <= x (so pi*_a <= pi_a). Suppose B is nonempty. Then there
  is an odd m in S_V (so m > V), and with
  m'' := (3m + 1)/2 = T(m) = C^2(m), all of the following hold:
  (a) Bridge: 3 does not divide m'' (indeed m'' == 2 (mod 3));
  m'' in B; every n in Z_{>=1} whose T-orbit visits m'' lies in B;
  hence N_B(x) >= pi_{m''}(x) for every real x.
  (b) General-B asymptotic floor (ineffective threshold;
  literature: Krasikov-Lagarias 2003 Thm 6.1):
  N_B(x) >= x^{0.84} for all sufficiently large x -- the threshold
  x_0(m'') exists but is ineffective as published; SINGLE-ROOT
  form, no uniformity in m'' is claimed or needed.
  (c) Effective form conditional on divergence (literature:
  Krasikov-Lagarias 2003 Thm 2.2 scale-free form; constants
  numeric-LP grade): if moreover B_div is nonempty, the witness m
  may be chosen as the minimum of a divergent orbit, and then m''
  lies in no T-cycle and, for ALL real x >= m'',
  N_B(x) >= pi*_{m''}(x) >= (1/(4 C_max)) (x/m'')^{gamma_11},
  with gamma_11 = log2(1.7922310) ~ 0.84175 and
  C_max = 98.4009647 (the k = 11 feasible-point values of
  Krasikov-Lagarias 2003, Table 2). PROVENANCE FLAG (load-bearing
  for the constants, not the bridge): the k = 11 LP feasible point
  was computed numerically (D. Applegate) and the paper does not
  state exact-arithmetic verification of feasibility; the exponent
  is cited as literature and the constant pair (C_max, gamma_11)
  is numeric-LP grade, not certified.
  QUANTIFIER NOTE: parts (a) and (b) hold for EVERY odd m in S_V
  (no minimality or divergence is used); part (c) uses the
  specific divergent-minimum choice of m. The single existential
  in the opening line is the weakest common form.
status: proved
tier: 0
depends_on:
  - L9
created: 2026-07-23T21:12:00Z
updated: 2026-12-06T04:34:47Z
---

# theory/g2_divergence/b1/L83_asymptotic_size_floor

[[theory/g2_divergence/b1/_index|..]]

[[theory/g2_divergence/b1/L83_asymptotic_size_floor/_proof|_proof]]: Proof of L83 (asymptotic size floor at 0.84): witness arithmetic
(the S_V witness is odd, m'' = (3m+1)/2 = T(m) = C^2(m) == 2 mod
3), the two-case predecessor bridge at the T-target m'', then two
literature consumptions from Krasikov-Lagarias 2003: Thm 6.1 for
the ineffective unconditional leg (b), Thm 2.2's scale-free form
for the effective B_div-conditional leg (c).

[[theory/g2_divergence/b1/L83_asymptotic_size_floor/evidence/_index|evidence/]]: Machine evidence for L83: exhaustive witness arithmetic (oddness
forcing, m'' == 2 mod 3, m'' = T(m) = C^2(m), parity coverage),
the T-in-C bridge law, the trivial cycle, exact-integer brackets
for gamma_11 and the display constant, and the exponent-ladder
ordering. Documents the not-machine-checkable legs (ineffective
Thm 6.1 threshold, numeric-LP feasible point, conditional B-side).

***

**Significance.** This is the strongest exponent among this corpus's claim cards
for the "nonempty B is large" shape: 0.84, against the fully in-corpus,
exact-certified 9/40 of [[theory/g2_divergence/b1/L81_power_law_size_floor/_index|L81]],
27/64 of [[theory/g2_divergence/b1/L104_sharpened_power_floor/_index|L104]], 149/256
of [[theory/g2_divergence/b1/L190_b_floor_theta3/_index|L190]] and 41/64 of
[[theory/g2_divergence/b1/L191_b_floor_theta4/_index|L191]]. The two families are
complementary, not competing: the in-corpus rungs buy certified constants,
C-native counting, cycle-root inclusiveness, and all-real-x effectivity at a
modest exponent; L83 buys the refereed literature exponent at the honest price
named in the statement -- T-count bridging, an ineffective threshold in general,
a cycle-exclusion split on the effective branch, and numeric-LP-grade constants
there. The proof re-runs the same two-case predecessor bridge as L81, anchored
at the T-successor target m'' = (3m+1)/2 rather than the C-successor m' = 3m+1,
and then consumes two theorems of
Krasikov-Lagarias
2003 (the literature source for both floor legs) at that target. The witness
and all B-structure come from
[[theory/g2_divergence/b1/L9_bad_set_structure/_index|L9]] (forward closure, the Barina
floor V = 2^68 via L9(b), and the orbit-minimum witness of L9(d)); L81 itself is
NOT consumed (see _proof.md Remark 2).

**The honesty split, loud.** The two floor legs have genuinely
different grades, and neither subsumes the other:

- **(b) is unconditional on the shape of B but ineffective.** K-L
  2003 Thm 6.1 grants, for each positive target a not divisible by 3,
  pi_a(x) >= x^{0.84} for all sufficiently large x -- with the
  threshold x_0(a) unspecified (ineffective as published). Part (b)
  consumes exactly one root a = m'' and inherits that ineffectivity:
  it asserts an eventual floor with no computable onset. Single-root
  by design; nothing claims uniformity of x_0 over roots, and none is
  needed for a "nonempty B forces growth" conclusion.
- **(c) is effective (all real x >= m'', explicit constants) but doubly
  qualified.** First, it is conditional on B_div nonempty: the effective input
  (Thm 2.2) defines its infimum phi over targets NOT in any T-cycle, so the
  divergent-minimum witness choice is what discharges the target hypothesis. If
  B consists of nontrivial cycles only (B = B_cyc), the S_V witness may be a
  T-cycle minimum, m'' then lies IN a T-cycle, and (c)'s route is honestly
  closed there -- general B keeps only (b). This caveat is NOT vacuous: the
  verified cycle-exclusion state does not exclude nontrivial cycles above V, so
  the B_cyc branch is live until no-cycles is a theorem (the
  [[research/g2_divergence/b1/asymptotic_size_floor_l83/doors/cycle_root_effective_branch/_index|cycle_root_effective_branch
  door]] records what closing it would take). Second, the constants (gamma_11,
  C_max) are numeric-LP grade: the k = 11 feasible point of the K-L linear
  program was computed numerically and the paper does not state exact-arithmetic
  feasibility verification -- the provenance flag rides the statement itself,
  and the
  [[research/g2_divergence/b1/asymptotic_size_floor_l83/doors/exact_lp_certification/_index|exact_lp_certification
  door]] records the certification route.

**The literature interface (primary-source anchors).** All citations are to the
map T and the counting objects pi_a, pi*_a as defined in the statement; the
source is the [[../library/krasikov_lagarias_2003_bounds_difference_inequalities/_index|Krasikov-Lagarias
preprint, arXiv:math/0205002v1, dated April 30, 2002]] (journal publication:
Acta Arith. 109 (2003), 237-258). Locations below refer to that preprint;
the journal edition has not been compared. Theorem 6.1 and the specified
Table 2 data are claims checked, not proof or feasibility verified. The
Theorem 2.2 extraction is partially covered: the preprint's phi/LP definitions
contain conflicting indices, with literal and contextual readings
separated on its canonical page. Those qualifications remain part of
this literature interface. The older claim audit retains its original
subject; no independent coverage of the new extraction or resolution
of those conflicts is claimed here.

- [[../library/krasikov_lagarias_2003_bounds_difference_inequalities/theorem_6_1|Theorem 6.1]]
  (printed/file page 16, general-target form): for EACH positive a with
  3 not dividing a, pi_a(x) >= x^{0.84} for all sufficiently large
  x >= x_0(a). The hypothesis is exactly "positive a ≢ 0 (mod 3)" --
  no parity, size, or cycle condition. This matters: the bridge
  target m'' takes BOTH parities as the witness varies (m'' is even
  exactly when m == 1 (mod 4)), so even-target coverage of the
  literature input is load-bearing, not incidental.
- [[../library/krasikov_lagarias_2003_bounds_difference_inequalities/theorem_2_2|Theorem 2.2]]
  (printed/file page 5, definitions on pages 3-5): the system has k >= 2,
  1 <= lambda <= 2, and m in [3^k], where [3^k] means m == 2 (mod 3).
  The canonical page records the phi definition, feasible-solution
  hypothesis and normalized exponential bound, together with the
  unresolved printed index conflicts. Using its explicitly contextual
  phi/LP reading, the scale-free consequence used here is: for a
  non-cycle target a == 2 (mod 3) and every real x >= a,
  pi*_a(x) >= (1/(4 C_k^max)) (x/a)^{log2 lambda}, conditional on
  the required feasible solution. This substitution uses c_k^m >= 1
  from (L0), without needing a class-specific coefficient value. The
  chosen target must meet the residue condition as well as cycle
  exclusion. Extending this same formula to every non-cycle target
  with 3 not dividing a requires a separate residue-class bridge;
  it is not a clause of the printed theorem.
- [[../library/krasikov_lagarias_2003_bounds_difference_inequalities/table_2|Table 2, k = 11 row]]
  (printed/file page 16): the reported entries are lambda = 1.7922310,
  gamma = 0.8417560 and C_max = 98.4009647, attributed to D. Applegate.
  This consumer defines its exponent using log2 of the reported lambda;
  the printed gamma entry is not an exact logarithm identity or error
  certificate. Feasibility remains numeric-LP grade; the table does not
  supply exact feasible-point coordinates or certify optimality.
  The paper's ladder for
  context: gamma_2 ~ 0.4365880, gamma_3 ~ 0.6112620,
  gamma_9 ~ 0.8168300 (the Applegate-Lagarias 1995 values); the
  k = 2 system is printed in full in the paper's appendix. Method
  ceiling: lambda_k -> 2 iff the method gives x^{1-eps} bounds, open.
- **Record status**: the 0.84 exponent stands as the refereed record
  for this counting shape (independent restatements in later arXiv
  literature concur). An unrefereed linear count is claimed:
  [[../library/mazur_2026_positive_lower_density_predecessors/corollary_1_2|Mazur's
  predecessor-density note, Corollary 1.2]], gives positive lower
  natural density of B when B is nonempty, so N_B(x) >= c x for all
  large x, with c and the threshold ineffective as in (b) and with no
  T-count bridge. The source is claims checked only and its Lean
  development is not built here, so (b) keeps the refereed import;
  (c)'s effective form is untouched.
- **A formalized count, recorded and not consumed**: a scan of an outside
  Lean library, made on 2026-12-06, found, by one reading that was not
  checked against the Lean text, that its definitions of the map agree
  with T and C on the positive integers, and found on them no tool for
  the map of the linear floor and the kills; the nearest statement read
  is a count pi_a(x) >= c_a x^(81/100) for every x >= |a| and every a not
  divisible by 3, with no value for c_a, an exponent between the 41/64
  of L191 and the 0.84 cited above, of which only the exponent, the
  hypothesis and the range were checked against the Lean statement, and
  whose standing was not walked
  ([[../library/paperlib_2026_formalized_papers_lean_library/_index|the
  library's card says what was read]]).

**Map hygiene.** B is C-defined; the imported counts are T-counts.
The bridge works at orbit-VALUE level: every T-iterate of n is also a
C-iterate of n (T fuses the odd C-step with the following halving),
so a T-orbit visit to m'' is a C-orbit visit, and B's C-closure
applies. The anchor m'' = T(m) is a design choice, not forced: m''
lies ON the witness's own T-orbit (T skips 3m+1 for odd m), which
keeps the membership step a one-liner; anchoring at m' = 3m+1 would
also work. This is also exactly why L81 is not consumed: L81's floor
is anchored at the C-target m' = 3m+1, which T can skip, while K-L's
count is a T-count -- re-running the three-step bridge at m'' = T(m)
is shorter and keeps the dependency list minimal (L9 plus
literature).

**Sign ledger.** The BRIDGE (Steps 1-3 of the proof) is sign-blind:
the 3n-1 twin of the arithmetic works, with m'' = (3m-1)/2 == 1
(mod 3), fertile. The K-L INPUT is 3x+1-specific (difference
inequalities on the +1 tree). So the claim inherits its
+1-specificity entirely from the cited theorems: the bridge is
covariant counting, the literature bound rides on genuine +1
structure.

**Stakes.** The gap between the in-corpus certified 41/64 of
[[theory/g2_divergence/b1/L191_b_floor_theta4/_index|L191]] and the refereed
literature 0.84 here is the concrete measure of what exact certification
forgoes (the ineffective linear count under Record status gives no certified
exponent and does not shorten it); the
exponent-raising route (K-L's own k-ladder: gamma_4 ~ 0.689 at k = 4) is
recorded on
[[research/g2_divergence/b1/power_law_size_floor_l81/doors/theta_ladder/_index|L81's
theta_ladder door]], which this claim's ladder table makes concrete.

**How to verify.** [_proof.md](_proof.md) is the complete argument:
witness arithmetic, the two-case bridge at the T-target, and the two
literature consumptions with their hypotheses discharged line by
line. `evidence/main.py` machine-checks everything on this side of
the literature interface: the witness arithmetic (oddness forcing,
m'' == 2 (mod 3), m'' = T(m) = C^2(m), both parities of m''
realized), the T-orbit-subsequence law on exhaustive boxes, the
trivial-cycle computation, exact-integer brackets for gamma_11
= log2(1.7922310) around 0.84175, the ladder comparison
gamma_11 > 0.84 > 27/64 > 9/40, and the scale-free display's
substitution arithmetic. The literature theorems themselves (Thm 6.1
and Thm 2.2 + the k = 11 LP feasibility) are NOT re-proved or
re-solved here -- (b)'s floor is ineffective and not
machine-checkable even in principle at finite x, and the k = 11
feasible point is consumed at numeric-LP grade as flagged; the
evidence documents both exclusions.

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter frames
L83 as the ladder's literature-grade endpoint: the refereed 0.84
exponent held at its honest price beside the certified in-corpus
rungs]].

**Standing.** Proved by the self-contained argument in
[_proof.md](_proof.md) modulo the two named literature imports. The
statement is faithful to what
the argument proves: the honesty split ((b) ineffective
unconditional / (c) effective conditional with numeric-LP constants)
and the quantifier note are stated in the claim itself, not
discovered in the proof. Dependency L9 is filed in this corpus; the
Krasikov-Lagarias 2003 source is in the corpus library.

The claim is recorded by its author (tier 0). This card describes a
fresh-context refutation review -- the statement matched verbatim to the
row of record on all three parts (per-part map naming, the in-statement
numeric-LP provenance flag, the single-root/ineffective honesty on (b),
the B_div conditionality and cycle exclusion on (c), and the quantifier
note verified as honest clarification), with the [L9]-only dependency
discipline confirmed (L81 not consumed, the bridge re-run at the
T-target per Remark 2); every proof step re-derived (the oddness
forcing, the residue-2 bridge with its parity split making even-target
literature coverage load-bearing, the two-case bridge with the {1, 4, 2}
cycle, sigma_T = infinity from orbit-minimality, and both literature
consumptions' hypothesis discharge, with the twin-sign remark
hand-checked); both evidence modes green with three mutation probes
convicting red and the not-machine-checkable legs honestly scoped; both
doors mapped one-to-one onto the statement's two honesty qualifications;
and an original literature-interface audit against the primary source in
the corpus library -- the sharpest threat for a literature-import claim
-- verifying Theorem 6.1 verbatim (no parity condition, threshold
unspecified), Theorem 2.2's exact conclusion with Delta_1 = 1/(4 max c),
the inf-over-non-cycle-targets definition, the LP normalization
constraint, the Table 2 k = 11 digits, and the Applegate
numeric-computation attribution supporting the provenance flag -- that
failed to refute the claim. No harness keeper was flagged: the audit is
process, and the filed evidence already covers the arithmetic side
exhaustively. No record of that review (paths, date, scope, verdict, grade)
is retained under `evidence/verify/`, so it confers no tier.

## Roadmap

The delivered bridge, both literature consumptions, and the described
scrutiny (including the primary-source interface audit) are folded
into the standing prose. The verification record and the doors:

- [ ] Tier 1 needs a retained record under `evidence/verify/`: a report
  of an independent fresh-context refutation review naming its subject
  paths, date and verdict, graded by a separate grader. The review
  described in Standing has none.
- [ ] Discharge the constants' provenance flag: exact-arithmetic certification
  of a K-L LP feasible point --
  [[research/g2_divergence/b1/asymptotic_size_floor_l83/doors/exact_lp_certification/_index|exact_lp_certification]].
- [ ] Extend the effective leg (c) to the B = B_cyc-only world that Thm 2.2's
  cycle exclusion walls off --
  [[research/g2_divergence/b1/asymptotic_size_floor_l83/doors/cycle_root_effective_branch/_index|cycle_root_effective_branch]]
  (dormant).

**Next:**

1. Certify a low LP rung first: k = 2 or 3 is far smaller than
   k = 11 but its exponent (gamma_3 ~ 0.6113) falls below L191's
   certified 41/64, which needs no divergence hypothesis, so it
   tests the method only; the least rung beating 41/64 is k = 4
   (gamma_4 ~ 0.6891) (exact_lp_certification).
2. Re-certify k = 11 by finding and verifying an exact rational
   feasible point at a lambda' slightly below 1.7922310 (the paper
   prints no feasible vector), keeping the exponent arbitrarily
   close to 0.84175 (exact_lp_certification).
3. If an effective cycle-root-inclusive floor is raised toward 0.84
   on L81's theta_ladder, substitute it into Step 5 to close the
   B_cyc branch (cycle_root_effective_branch).

## Research

Approaches and exploratory work concerning L83 are collected in
[[research/g2_divergence/b1/asymptotic_size_floor_l83/_index|its research collection]].
