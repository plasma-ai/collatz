---
name: theory/g2_divergence/b1/L40_root_uniform_predecessor_pressure
desc: |
  L40 (root-uniform predecessor pressure): on the charter map C,
  every root m not divisible by 3 has P_m(x) >= (1/4)(x/m)^(9/40)
  for all real x >= m -- absolute constants, no exceptional roots,
  no convergence input. Mod-9 fertility window + embedded binary
  subtree; the whole proof reduces to 2^14 <= 3^9 and
  22^9 <= 2^80. Sterile roots (3 | m) genuinely fail (logarithmic
  count). Base rung of the predecessor-floor ladder. Proved;
  map: C.
tags: []
sources: []
id: L40
statement: |
  Charter map C on the positive integers: C(n) = n/2 for even n,
  C(n) = 3n + 1 for odd n. For m in Z+ let
  Pred(m) = {n in Z+ : C^k(n) = m for some k >= 0} and
  P_m(x) = #(Pred(m) cap [1, x]). Then for EVERY m in Z+ with 3 not
  dividing m and every real x >= m:
  P_m(x) >= (1/4) (x/m)^(9/40). In normal form: theta = 9/40 =
  0.225, c = 1/4, K = 1 (threshold x >= m, linear), all constants
  absolute (independent of m). No exceptional roots, no averaging,
  no convergence input. [map: C]
status: proved
tier: 0
lean: Collatz.L40.claim
depends_on: []
created: 2026-07-23T20:05:00Z
updated: 2026-11-11T20:14:31Z
---

# theory/g2_divergence/b1/L40_root_uniform_predecessor_pressure

[[theory/g2_divergence/b1/_index|..]]

[[theory/g2_divergence/b1/L40_root_uniform_predecessor_pressure/_proof|_proof]]: Proof of L40 (root-uniform predecessor pressure): inverse-step
algebra, ray/branch-node structure, odd-parent uniqueness, the
mod-9 fertility window, and an embedded binary subtree with
fixed-depth injectivity; the theorem follows in three steps from
the two integer certificates 2^14 <= 3^9 and 22^9 <= 2^80.

[[theory/g2_divergence/b1/L40_root_uniform_predecessor_pressure/evidence/_index|evidence/]]: Machine evidence for L40: the two integer certificates and the
29/128 certificate-frontier failure, exhaustive inverse-step /
ray / mod-9 window lemma checks with the 3n-1 mirror control,
the embedded binary subtree to depth 12, the end-to-end floor at
real-x resolution on odd/even/trivial-cycle fertile roots, and
the sterile-root failure control. Exact integers only.

***

**Significance.** The base rung of the C-native predecessor-pressure
ladder: a counting floor on the backward tree of the charter map,
uniform in the root. Every root m with 3 nmid m -- odd or even, cycle
member or not -- sees at least (1/4)(x/m)^(9/40) predecessors up to x,
for every real x from m on. The two features that make the claim
infrastructure rather than curiosity are UNIFORMITY (one exponent, one
constant, threshold linear in m -- no exceptional roots, no
"sufficiently large x") and MAP NATIVENESS (proved directly on C, with
no bridge from the shortcut map T and no convergence assumption
anywhere). The sharpened rungs of the ladder -- theta = 27/64
([[theory/g2_divergence/b1/L52_predecessor_floor_sharpened/_index|L52]]),
149/256 ([[theory/g2_divergence/b1/L148_kl_ladder_rung3/_index|L148]]),
41/64 ([[theory/g2_divergence/b1/L149_kl_ladder_rung4/_index|L149]]) --
replace this page's worst-case window
accounting with class-tracked systems and exact-rational Perron
certificates, but they stand on the same elementary substrate proved
here: the inverse-step algebra, the ray/branch-node structure, the
odd-parent uniqueness, and the mod-9 fertility window (Lemmas A-D of
[_proof.md](_proof.md)).

**The dichotomy is exact.** The hypothesis 3 nmid m is not a
convenience: for sterile roots (3 | m) the conclusion genuinely fails.
The backward tree of such a root is a single ray {2^k m}, so
P_m(x) = floor(log2(x/m)) + 1 exactly -- logarithmic, not a power
(Lemma B(ii) of [_proof.md](_proof.md)). Divisibility by 3 of the root is
precisely the branching dichotomy of the backward tree.

**Honesty: what is NOT claimed.** theta = 9/40 is far below the truth:
empirically the density P_m(x)/x converges to positive root-dependent
constants for small fertile roots (e.g. about 93.8 percent of all
n <= 2^30 pass through 5), so the honest expectation for each fixed
root is positive density, exponent 1. Nor is exponent-uniformity in
the root novel. Krasikov 1989 (How many numbers satisfy the 3x+1
conjecture?, Internat. J. Math. Math. Sci. 12;
[[../library/krasikov_1989_how_many_numbers/_index|the analytic shelf's Krasikov 1989 card grounds this comparison
citation -- not a proof dependency; claims checked, proofs unread]]) states in
its introduction (printed page 792) that its proof gives the following.
For the shortcut map T, every target v == 1 or 2 (mod 3) on no T-cycle
and every x >= 1, at least c_0 x^{3/7} predecessors n <= vx reach v,
with c_0 > 0 unnamed and independent of v. This comes from the mod-9
difference system the paper solves by hand. Since T-orbit values are a
subsequence of C-orbit values, Pred_T(m) subset Pred_C(m). Read with v
itself counted, as the paper's counts |G(v, x)| count it, the floor
transfers to P_m(x) >= c_0 (x/m)^{3/7} for every real x >= m and every
root m with 3 nmid m on no T-cycle, with the same unnamed c_0,
independent of m. The printed form counts only steps k >= 1, and it
fails just above x = 1: no n < 9 reaches 7 at a step k >= 1. This is an earlier
floor that is root-uniform at every scale, with a larger exponent than
9/40. Krasikov-Lagarias 2003 (Bounds for the 3x+1 problem
using difference inequalities, Acta Arith. 109; arXiv math/0205002;
[[../library/krasikov_lagarias_2003_bounds_difference_inequalities/_index|the analytic shelf's Krasikov-Lagarias 2003 card grounds this comparison-and-transfer
citation -- not a proof dependency, the proof here is self-contained]])
prove, for the shortcut map T(n) = n/2 (n even), (3n+1)/2 (n odd) and
EVERY positive target a not == 0 (mod 3), that
pi_a(x) = #{n <= x : T^j(n) = a, some j} satisfies pi_a(x) >= x^0.84
for all sufficiently large x >= x_0(a) (their Theorem 6.1; the
threshold is unspecified in a, hence ineffective as stated, and the
k = 11 feasible point behind it was computed numerically), and their
bound transfers the same way to this page's P_m in the >= direction.
What L40 adds against both is the explicit absolute pair c = 1/4,
K = 1 at every real x >= m (Krasikov's c_0 is unnamed and
Krasikov-Lagarias's x_0(a) unspecified), the charter-map-native
statement, and no cycle exclusion anywhere. Krasikov's floor and the
internal Theorem 2.2 machinery of Krasikov-Lagarias exclude targets
lying in T-cycles, and a corpus that must not assume "no nontrivial
cycles" cares. The proof's only load-bearing arithmetic is
2^14 <= 3^9 and 22^9 <= 2^80.

**No root-specific anchoring, and no obstruction.** The proof consumes
no root-specific input: no anchoring at small explicit predecessors,
no residue seeding mod 3^k. The mod-9 window regenerates at every
fertile node of every backward tree -- that self-similarity is what
makes the theorem root-uniform. The same is true of the 0.84-strength
literature machinery: the Krasikov-Lagarias functions phi_k^m(y) are
defined as infima over ALL targets a == m (mod 3^k) not in a cycle (the
printed display has 3^j, the surrounding sentences 3^k; printed page 3),
so root-uniformity is built into the construction, and their Theorem
2.2 bound phi_k^m(y) >= Delta_1 c_k^m lambda^y holds scale-free for all
y >= 0, on the classes m == 2 (mod 3), given a feasible solution of
their linear program at 1 <= lambda <= 2 (printed page 5). There is
no obstruction at the difference-inequality level to root-uniform
floors; the open direction is only the SIZE of theta.

**Cousin scope.** The argument uses only the backward-tree algebra of
C and assumes nothing about forward convergence. Its analogs for
3n - 1 (branch nodes z == 2 mod 6) and 5n + 1 (branch nodes
z == 6 mod 10, mod-25 windows) are equally provable and equally true.
No contradiction: predecessor pressure is not a convergence statement
-- a map with divergent orbits still has large backward trees. The
uniformity barrier for convergence proofs does not bite here; L40 is
infrastructure about tree geometry, usable inside convergence
arguments but not itself one. The evidence keeps the 3n - 1 mirror of
the window algebra green as a control.

**How to verify.** [_proof.md](_proof.md) is the complete self-contained
argument -- five elementary lemmas and a three-step theorem, every
congruence a one-line check, the two certificates pure integer
comparisons. `evidence/main.py` re-verifies the certificates, the
frontier at which the certificate route caps out (an exponent just
above 9/40 must and does fail the tree-rate certificate), the
inverse-step algebra and window lemmas exhaustively in ranges, the
embedded binary subtree structure, the end-to-end floor at real-x
resolution on a battery of fertile roots (including even roots and
trivial-cycle members), the sterile-root failure, and the 3n - 1
mirror of the window algebra.

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter frames
L40 as the base rung of its predecessor-pressure ladder -- the
root-uniform backward-tree floor the sharpened rungs and the bad-set
size floors stand on]].

**Standing.** Proved by the self-contained argument in
[_proof.md](_proof.md); machine evidence green in quick and full modes.
Recorded by its author (tier 0). The declaration named in the `lean:`
field, `Collatz.L40.claim`, exists in the Lean corpus and passes the
axiom audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide). No `Fidelity.lean` pins and no independent
whole-statement fidelity audit of that declaration are retained, so the
tier stays as recorded. This card describes a fresh-context
refutation review -- the filed statement matched to the registry row
exactly (theta = 9/40, c = 1/4, K = 1 absolute, no exceptional roots),
Lemmas A-E and the 3-step theorem re-derived by hand (the inverse-step
mod-6 classification, the k0 table, the mod-9 window 3-cycle {1, 4, 7}
under x4, odd-parent uniqueness via v_2, fixed-depth injectivity forced
by (parent, exponent) uniqueness, and the certificates 2^14 <= 3^9 and
22^9 <= 2^80), the empty depends_on confirmed honest, both evidence
modes green with the arrival-point integer reduction checked correct for
the real-x quantifier and the three negative controls confirmed real
(the 29/128 frontier must-fail, the sterile-root analytic violation, the
3n - 1 mirror), teeth confirmed by mutation (c = 1 goes red on root 7),
and four original attacks (adversarial worst-exponent-chain roots m = 7,
13, 19, 25 with min real-x margin ~3.76 against the analytic floor
~3.43; fresh-region sweeps at roots never probed to 2^24; Lemma E
injectivity stress to depth 14, beyond the harness's 12; an independent
frontier sweep q <= 200 confirming the best certifiable exponent 12/53
sits under the cap, so 9/40 is engineered honestly against the
certificate) -- that failed to refute the claim. No precision findings.
The refinement program that this page's slack inventory calls for --
class-tracked states, min-over-lifts, exact-rational Perron certificates
-- is exactly the ladder whose first rung is
[[theory/g2_divergence/b1/L52_predecessor_floor_sharpened/_index|L52]]
(the 27/64 lift, consuming this page's Lemmas A, B, D as substrate),
with L148 and L149 above it in this area. No record of that review
(revision, scope, verdict, grade) is retained under `evidence/verify/`,
so it confers no tier; the retained second-route check under
[[theory/g2_divergence/b1/L81_power_law_size_floor/evidence/verify/_index|L81's
evidence/verify/]] re-checks only this page's two certificates 2^14 <=
3^9 and 22^9 <= 2^80 and the exponent encoding of the floor as its L40
interface echo, a fragment that warrants
no tier for the whole row.

## Roadmap

The delivered floor, the described scrutiny, and the ladder graduation
(L52, L148, L149) are folded into the standing prose. The verification
record and two dormant doors remain:

- [ ] Tier 1 needs a retained record under `evidence/verify/`: a report
  of an independent fresh-context refutation review naming its subject
  revision, paths and verdict, graded by a separate grader. The review
  described in Standing has none.
- [ ]
  [[research/g2_divergence/b1/root_uniform_predecessor_pressure_l40/doors/count_more_of_the_tree/_index|count_more_of_the_tree]]
  dormant: uncounted ray mass, even nodes, and union-over-levels slack remain
  unexploited.
- [ ]
  [[research/g2_divergence/b1/root_uniform_predecessor_pressure_l40/doors/literature_transfer/_index|literature_transfer]]
  dormant: the Krasikov-Lagarias 0.84 transfer stands available for any consumer
  needing only an ineffective high-exponent floor.

**Next:**

1. Fold ray mass into the growth states (a genuinely two-dimensional
   odd-depth/ray-height count) -- the one direction in
   count_more_of_the_tree that could move theta itself.
2. Bank the cheap multiplicative-constant gains at fixed theta
   (sterile rays, even nodes, union over levels).
3. Open literature_transfer only when a consumer can afford an
   ineffective threshold (Theorem 6.1) or, at the effective internal
   level (Theorem 2.2), a T-cycle target exclusion.

## Research

Approaches and exploratory work concerning L40 are collected in
[[research/g2_divergence/b1/root_uniform_predecessor_pressure_l40/_index|its research collection]].
