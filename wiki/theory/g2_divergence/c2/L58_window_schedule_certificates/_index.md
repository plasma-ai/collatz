---
name: theory/g2_divergence/c2/L58_window_schedule_certificates
desc: |
  L58 (window-schedule certificates): the Krasikov-Lagarias window
  schema formalized inside L15's certificate class -- variable-depth
  words with size windows as coefficient-flow retirement schedules,
  the flow soundness theorem (#tree >= C x^gamma, gamma =
  log r / log Bhi, sign-uniform), trivial windows = L15 certificates
  exactly, and the k = 1 emptiness persists. Certified windowed
  exponents reach 917/2500 at k = 2 and 6887/10000 at k = 9 (partial
  caps). Proved; map: T_eps (3n+-1) shortcut.
tags: []
sources: []
id: L58
statement: |
  Work with the shortcut maps T_eps (eps in {+1, -1}) on positive
  integers, T_eps(n) = n/2 for n even, (3n + eps)/2 for n odd, and
  the level-k congruence-counting class of L15 (axioms (i)-(vii)).
  Window-schedule certificates (Definition G1: variable-depth words
  with size windows as coefficient-flow retirement schedules; L15's
  3-lift adversary unchanged) are sound: for every base b whose tree
  contains an element of a unit class mod 3^k (any b with 3 not
  dividing b qualifies via b itself; if 3 divides b the tree is a
  doubling ray and nothing is claimed), a generalized certificate
  yields #tree_eps(b)(x) >= C x^gamma with gamma = log r / log Bhi,
  sign-uniformly (certificates transport between the signs by the
  negation isomorphism of L16 with identical rate). Strict
  extension: trivial windows are exactly L15's certificates (the
  coefficient flow equals the game DP index-by-index); the k = 1
  emptiness theorem gamma*_1 = 0 persists under windows. The
  certified windowed-exponent table attaches to this claim as
  verified data -- every entry an exact lower bound on the
  certifiable exponent at its stated search caps, never an
  estimate -- reaching gamma >= 917/2500 at k = 2 (both signs
  independently searched) and 6887/10000 at k = 9 (partial caps;
  eps = +1 searched, eps = -1 transport-witnessed). [map: T_eps
  shortcut, both signs]
status: proved
tier: 0
depends_on: [L15, L16]
created: 2026-07-23T21:00:00Z
updated: 2026-10-07T19:38:34Z
---

# theory/g2_divergence/c2/L58_window_schedule_certificates

[[theory/g2_divergence/c2/_index|..]]

[[theory/g2_divergence/c2/L58_window_schedule_certificates/_proof|_proof]]: Proof of L58: window schedules and generalized certificates
(Definition G1), the one-step difference inequalities (Lemma A),
windowed size bookkeeping (Lemma B), the coefficient-flow round
inequality (Lemma C), the three-step soundness theorem, the
trivial-window identification (P1), persistence of the level-1
emptiness (P2), sign transport (Corollary S), and the consumption
audit.

[[theory/g2_divergence/c2/L58_window_schedule_certificates/evidence/_index|evidence/]]: Machine evidence for L58: Lemma A on true trees (both signs),
Lemma B's exact residues, the trivial-window regression against
the L15 table, the windowed k = 2 row certified fresh (917/2500),
Lemma C on true data, the k = 1 emptiness sweeps, sign transport,
the retire-XOR-continue cheat, and the stored witness assets
behind the k = 2..9 table (assets/*.json), each re-verified from
scratch with its gamma pinned digit-exact. Exact arithmetic;
~4 s quick, ~90 s full.

***

## What the schema is

[[../library/krasikov_lagarias_2003_bounds_difference_inequalities/theorem_6_1|Krasikov
and Lagarias (2003), Theorem 6.1]] prove #tree(x) >= x^0.84 for all
sufficiently large x from functional difference inequalities on predecessor
counts over residue classes mod 3^k, through a computer-found feasible solution
of their linear-program family at k = 11 (the search for the largest feasible
parameter being a nonlinear programming problem; held preprint, printed pages 2
and 16). This claim reads that schema as variable-depth words with size windows
and formalizes it inside the certificate class of
[[theory/g2_divergence/c2/L15_congruence_counting_class/_index|L15]] (the parent class
whose axioms, adversary, and soundness frame this claim extends): the difference
inequalities become Lemma A of _proof.md, the variable-depth window words become
Definition G1's retirement schedules, and the nonlinear programming's role is
played by weight iteration and policy search over schedules. The correspondence
is at mechanism level; no claim is made that Definition G1 reproduces the
Krasikov-Lagarias inequality system exactly, and their 0.84 is a literature
reference point, never re-derived here.

A window schedule lets coefficient mass retire at MANY scales below
the window top Bhi instead of at exactly one composition, and only
the top enters the certified exponent (gamma divides by log Bhi; the
lower window edge is search-space shape -- width-2 windows
[Bhi/2, Bhi] cannot be jumped over by an ascending path, since an
even step doubles the scale). Where the power lives: only the
odd-merge term of the flow recursion can amplify total coefficient
mass (the mass argument inside Proposition P2 of _proof.md), and
windows let the schedule harvest that amplification wherever it
peaks. The adversary is unchanged from L15 -- the extension is
class-conservative, so every barrier stated over the class covers
windowed derivations too.

## The certified windowed ladder

Exact certificates, both signs; every number is a LOWER bound on the
best certifiable exponent at its stated caps -- never an estimate,
and no extrapolation in k is claimed. Windowed rows use width-2
windows [Bhi/2, Bhi] and binary per-cell retirement schedules.

| level k | trivial baseline | windowed certified gamma >= | window gain |
| --- | --- | --- | --- |
| 1 | 0 (provably none) | 0 (provably none; _proof.md Proposition P2) | -- |
| 2 | 283/1000 = 0.2830 | 917/2500 = 0.3668 | +0.084 |
| 3 | 3881/10000 (L15 row) | not searched | -- |
| 4 | 1093/2500 (L15 row) | not searched here -- the level-4 windowed floor 321/500 = 0.6420 (staged window search, D = 78) is certified and filed with [[theory/g2_divergence/c2/L164_level4_barrier_bracket/_index|L164]] | -- |
| 5 | 4641/10000 = 0.4641 | 3077/5000 = 0.6154 | +0.151 |
| 6 | 99/200 = 0.4950 | 6317/10000 = 0.6317 | +0.137 |
| 7 | 2561/5000 = 0.5122 | 82/125 = 0.6560 | +0.144 |
| 8 | 661/1250 = 0.5288 (eps = +1 only) | 84/125 = 0.6720 | +0.143 |
| 9 | not run | 6887/10000 = 0.6887 (partial sweep) | -- |

Caps honesty, per row. The k = 2 windowed value (window top Bhi = 2^19/3^4,
depth cap D = 18, 5 retire cells) comes from a COMPLETE sweep of its stated
grid, both signs independently searched, bit-identical results, weight vectors
exactly related by the negation map. The k = 5 value (top scale 2^31/3^11,
D = 30) is the optimum of its grid, pinned by a complete eps = -1 sweep plus
sign transport. The k = 6 and k = 7 values (top scale 2^30/3^12, D = 26) are
complete sweeps both signs, but the winning window top sits AT the searched
o-cap, so wider odd ranges remain unexplored. The k = 8 value (top scale
2^23/3^9, D = 24) is a complete sweep at eps = +1 with the winner again at the
o-cap; its eps = -1 exponent rests on a machine-checked transport witness, not
an independent search. The k = 9 value (top scale 2^21/3^8, D = 24) is a PARTIAL
sweep -- both grid edges bind the winner, the deeper-D probe never ran, and the
trivial baseline was never run at k = 9 -- and its eps = -1 exponent likewise
rests on the transport witness. A killed sweep's witness is still a complete,
independently re-checkable certificate; only the SEARCH coverage is partial, so
each number is a lower bound under caps at most the stated grid. None of these
values is claimed saturated; completing and widening the sweeps is the
[[research/g2_divergence/c2/window_schedule_certificates_l58/doors/o_cap_sweep_completion/_index|o_cap_sweep_completion
door]] (the recorded completion program). The witnesses themselves -- every win,
trivial-baseline, and transport certificate behind the table -- are filed under
[evidence/](evidence/) `assets/` and re-verified from scratch by `main.py` (one
flow pass plus exact integer comparisons per witness, gammas pinned digit-exact
to the rows above), so every number in this table is in-tree re-certifiable.

The trajectory 0.3668, 0.6154, 0.6317, 0.6560, 0.6720, 0.6887 at k = 2, 5, 6, 7,
8, 9 is strictly increasing at these caps and reaches at k = 9 about 82 percent
of the Krasikov-Lagarias 0.84 reference (their k = 11 bound), with only binary
width-2 schedules and partial sweeps. The remaining gap is plausibly policy
richness (Definition G1 allows per-class partial retirement; the recorded
searches exercise only the binary per-cell family -- the
[[research/g2_divergence/c2/window_schedule_certificates_l58/doors/partial_retirement_policies/_index|partial_retirement_policies
door]], the recorded policy extension) and sweep completion. No for-all-k
statement is asserted anywhere in this claim: each row is a finite computation
at stated caps.

## Two design obstructions

The definition's shape is forced by two failure modes, recorded
because any windowed-schema redesign hits them again.

**Bottom-up counting is unsound at variable depth.** L15's soundness
proof counts (source, word) endpoint pairs and consumes
fixed-composition injectivity. For variable-depth stop sets that map
double-counts: from source 2 at eps = +1, the words [E] (2 -> 4) and
[O, E, E] (2 -> 1 -> 2 -> 4) both end at 4, and any window of
multiplicative width at least 4/3 admits both as stopped leaves;
prefix-freeness does not exclude them (they diverge at their first
letter), and across distinct sources the same collision shape occurs
with scale ratio arbitrarily close to 1, so no usable window width
restores injectivity. A sound windowed schema therefore cannot count
endpoint pairs; it must compose counting-function inequalities
(_proof.md Lemma A), where each substitution consumes disjointness once,
at its own level. This is why the soundness proof routes through a
coefficient flow.

**The retire-XOR-continue split is load-bearing.** Retiring AND
continuing the same coefficient would use a counting-function term
twice -- the classical double count. Concretely, at k = 1 with
retire-and-continue permitted, retiring at scales 2 and 4 inside the
window [2, 4] would fake a doubled retired total, certifying
gamma >= 1/2 at level 1, where gamma*_1 = 0 is a theorem
([[theory/g2_divergence/c2/L15_congruence_counting_class/_index|L15]], the
emptiness theorem this claim inherits and preserves). With the split
constraint the same policy yields ratio 1 and no certificate. The
split is enforced structurally: retired cells forward zero flow.

## Scrutiny the soundness lemma has survived

The load-bearing steps have been adversarially re-derived and
machine-attacked with exact arithmetic, without a defect found:

- The difference inequalities (Lemma A) were hostilely re-derived --
  hunting for a counted element outside the target set or a double
  count -- and machine-checked over exhaustively enumerated true
  trees (forward-orbit membership with no convergence assumption)
  for three bases, including a proper subtree, at every class for
  k in {2, 5, 6, 7, 8, 9} over hundreds of thousands of (class,
  argument) pairs: zero violations, and the partition identity holds
  as an exact equality everywhere.
- The round inequality (Lemma C) was checked on true counting data
  for every committed certificate witness against all three
  enumerated bases at two scales (up to twelve million), by integer
  cross-multiplication on argument grids off any power lattice: zero
  violations across all combinations. The eps = -1 windowed
  instances at deep D are vacuous at enumerable scale (the shift
  blanks the right side); their content is carried by the
  sign-transport proof plus the eps = +1 evidence.
- The k = 1 emptiness (Proposition P2) was attacked exhaustively:
  every nonempty binary retirement subset at depth cap 4, both
  signs, exact final ratios -- the best ratio over all 32766 runs is
  exactly 1, no certificate; both structural facts of the proof were
  checked independently.
- Both directions of the trivial-window identification (Proposition
  P1) were re-derived, and both engines re-run bit-identically on
  the L15 table.

The three tersest load-bearing moves, named for any future
re-verification: the odd-merge step in Lemma C (coefficient minimum
times the partition identity at one shared argument), the
retire-XOR-continue accounting in the master induction, and Lemma
A's membership inclusions.

## Interface notes

- **The falsifier strengthens with every row.** The completeness
  barrier of
  [[theory/g2_divergence/c2/L16_negation_transfer_isomorphism/_index|L16]] (the
  negation-transfer machinery this claim's sign transport and
  falsifier interface rest on) quantifies over any exponent
  certified at any level, and windowed certificates transport to the
  eps = -1 system with identical rate (_proof.md Corollary S), so each
  certified windowed exponent raises the barrier's threshold: with
  this table the barrier reads gamma-hat = 6887/10000 at the k = 9
  caps.
- **Realization bounds cap windowed derivations.** The soundness
  proof consumes no datum beyond L15's class axioms (i)-(vii) --
  window membership is rational arithmetic on a cell, never a count
  of elements by size (_proof.md, consumption audit) -- so synthetic
  models of the class bound windowed derivations exactly as they
  bound fixed-composition ones, with the level exponent replaced by
  the windowed value. The realization program that consumes this
  interface lives with the realization-barrier claims (L88, L89,
  L113, siblings of this area).

## Honest limits

- Every windowed exponent is a lower bound at stated caps; the
  suprema of the windowed and fixed-composition classes are NOT
  claimed separated (the k = 2 gap 917/2500 versus 283/1000
  separates the searched families at comparable caps -- whether
  fixed composition reaches 917/2500 at some larger uncapped
  composition is not settled).
- The engine family searched is binary per-cell retirement;
  Definition G1's per-class rho is strictly broader than anything
  yet exercised.
- Lemma A's PROOF consumes integer-level parity disjointness, which
  is not among the class axioms: this claim is a true-tree soundness
  theorem proved directly, not an in-class derivation. L15's soundness
  Step 2 likewise uses integer-level word distinctness (its Lemma 3),
  although L15's proof page describes Steps 2-3 as derivations within
  (i)-(vii).

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter frames
L58 as the counting lane's windowed ladder: the Krasikov-Lagarias
schema formalized class-conservatively, so its certified exponents
raise the falsifier barrier without escaping any level-k theorem]].

## Standing

**Standing.** Proved by the self-contained argument in [_proof.md](_proof.md);
the windowed-exponent table attaches as verified data per the row's history
ruling, with per-row caps honesty above. The claim is recorded by its author
(tier 0). On 2026-10-07 the Krasikov-Lagarias attribution was corrected (the
x^0.84 bound is their Theorem 6.1 at k = 11, not at level 3^9), and the
honest-limits note no longer says that L15 flags the parity-disjointness
reliance, which L15's pages do not do. This card describes a fresh-context
refutation review -- the statement
tracked clause-for-clause to the verbatim row of record, all nine table rows'
constants, window tops, depth caps, completeness qualifiers and sign-provenance
notes matched row-for-row, the statement refresh and the honest L16 dependency
verified; every load-bearing proof step re-derived hostilely (Lemma A's two
injections with parity disjointness and the a'(d) congruence/availability, all
three parts of Lemma B with the eps = -1 exact equality, Lemma C's master
induction with per-target-cell flow bookkeeping, P1's lowest-terms point-window
uniqueness, P2's two-stage mass argument, and Corollary S componentwise), with
the honest-limits scope note (integer parity disjointness, not in-class)
carried; both evidence modes green with four mutation probes convicting red and
fast (adversary min-to-max, retire-AND-continue, constant drift, window
geometry); the doors carrying the record's exact open items; and an original
independent flow engine written from Definition G1's specification rather than
the evidence code -- reproducing the k = 2 windowed row from scratch (identical
exact r both signs, r^2500 >= Bhi^917, truncation exactly 3668/10000, N-related
weight vectors), finding zero Lemma C violations on the fresh bases tree_+1(7)
and tree_+1(11) to 2e5, and extending the k = 1 emptiness frontier to an
exhaustive D = 5 sweep (1,048,575 subsets x both signs, 64x the filed frontier,
best ratio exactly 1) -- that failed to refute the claim. The review's one
prominent finding (the k = 5..9 table rows had no in-tree verification path --
the old witness certificates were not carried over, so the headline 6887/10000
rested on out-of-tree warrant) is folded in [evidence/](evidence/) as it stands:
the full witness set is filed under `assets/` and re-verified from scratch by
leg 9. The review's harness is retained under
[[theory/g2_divergence/c2/L58_window_schedule_certificates/evidence/verify/_index|evidence/verify/]]
as a reviewer leg (verbatim except two declared committer edits: the path shim
dropped and a documented quick gate); no report, grade or other record of the
review (revision, scope, verdict) is retained there, so it confers no tier.

## Roadmap

- [ ]
  [[research/g2_divergence/c2/window_schedule_certificates_l58/doors/o_cap_sweep_completion/_index|o_cap_sweep_completion]]
  -- odd-cap and grid edges bind the winners at k >= 6; baselines and
  independent eps = -1 searches missing.
- [ ]
  [[research/g2_divergence/c2/window_schedule_certificates_l58/doors/partial_retirement_policies/_index|partial_retirement_policies]]
  -- Definition G1's per-class rho, strictly broader than anything yet
  exercised.
- [ ] Tier 1 needs a retained record under `evidence/verify/`: a report of an
  independent fresh-context refutation review naming its subject revision, paths
  and verdict, graded by a separate grader. The review described in Standing
  left only its harness there.

**Next:**
1. Complete the sweeps where the caps bind: wider odd ranges at
   k = 6..9, the deeper-D probe at k = 9, the missing trivial
   baselines (k = 9; k = 8 at eps = -1), and independent eps = -1
   searches at k = 8, 9.
2. Exercise the per-class partial-retirement policy family -- the
   plausible carrier of the remaining gap to the Krasikov-Lagarias
   0.84 reference.
3. Run the unsearched windowed row at k = 3 (the k = 4 windowed
   floor lives with L164).

## Research

Approaches and exploratory work concerning L58 are collected in
[[research/g2_divergence/c2/window_schedule_certificates_l58/_index|its research collection]].
