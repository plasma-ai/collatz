---
name: theory/g2_divergence/b2/L433_tao_grade_axioms
desc: |
  L433 (Tao-grade axioms): the Tao-grade extension A+ of the class-A
  interface -- Ax4 (exact 3-adic phase theta : X -> Z_3, unit offset
  beta) and Ax5 (joint itinerary x 3-adic-residue equidistribution at
  N^(1/2) slack) -- with the derived structure: the composition and
  stabilization algebra, universal offset functionals F_m^beta with
  beta-scaling and non-unit collapse, Syracuse-gap totality,
  log-density well-definedness, and unit support mod 3. Proved; map:
  abstract (shortcut normalization).
tags: []
sources:
  - https://arxiv.org/abs/1909.03562
id: L433
statement: |
  Let S = (X, T, s, pi) be a (2,3) parity system with constants
  (C0, C1, C2) per L32, and let Z_3 denote the 3-adic integers (2 is
  a unit of Z_3, so division by 2 is exact). Define two further
  axioms. (Ax4, 3-adic phase) There exist theta : X -> Z_3 and a
  UNIT beta in Z_3^x such that for all x in X, exactly (no slack):
  theta(Tx) = theta(x)/2 when pi(x) = 0, and
  theta(Tx) = (3 theta(x) + beta)/2 when pi(x) = 1; write
  theta_m := theta mod 3^m. (Ax5, joint (2,3) equidistribution)
  There is C4 >= 1 such that for all N >= 4, all 1 <= k <=
  (1/2) log2 N and 0 <= m <= (1/10) log2 N, every w in {0,1}^k and
  c in Z/3^m: |count(w, c, N) - N 2^(-k) 3^(-m)| <= C4 N^(1/2),
  where count(w, c, N) := #{x : s(x) <= N, V_k(x) = w,
  theta_m(x) = c}. Class A+ is the class of tuples
  (X, T, s, pi, theta) satisfying Ax1-Ax5; Ax5 at m = 0 is exactly
  Ax3 (with C2 = C4), so A+ membership implies A membership on the
  same interface. Then, for every member of A+: (L1) for every x and
  k >= 1, writing w = V_k(x) with a ones at 0-indexed positions
  i_1 < ... < i_a: theta(T^k x) = (3^a theta(x) + R_w(beta))/2^k
  with R_w(beta) = beta sum_{t=1..a} 3^(a-t) 2^(i_t); and mod 3^m
  with a >= m the value stabilizes:
  theta_m(T^k x) = beta sum_{u=0..m-1} 3^u 2^(i_{a-u} - k) mod 3^m,
  a function of the positions of the last m ones relative to the end
  of the word only, independent of theta(x). (L1b) The offset
  functionals F_m^beta(g_1..g_m) := theta_m after the word
  1 0^(g_1 - 1) ... 1 0^(g_m - 1) from theta = 0, on gap tuples in
  Z_{>=1}^m, are system-independent and satisfy
  F_m^beta = beta F_m^1 pointwise. (L1c) If 3 | beta then F_m^beta
  takes all its values in 3 Z/3^m, and its total-variation distance to
  uniform on Z/3^m is >= 1/3 for every m >= 1. (L2) If the orbit of x
  visits {pi = 1} only finitely often then inf_n s(T^n x) <=
  2 C1 + 1; hence every x with inf_n s(T^n x) > 2 C1 + 1 has a
  well-defined infinite Syracuse gap sequence. (L3) With
  logcount(N) := sum_{x : s(x) <= N} 1/s(x):
  |logcount(N) - ln N| <= 4 C0 + 1 for all N >= 1; consequently the
  upper log density ldbar(A) := limsup_N (1/ln N)
  sum_{x in A, s(x) <= N} 1/s(x) satisfies ldbar(X) = 1 (the limit
  exists), and any A with sum_{x in A} 1/s(x) finite has log
  density 0. (L5) For unit beta: if V_k(x) contains at least one 1
  then theta(T^k x) is a unit of Z_3; immediately after an odd step
  the phase is beta 2^(-1) mod 3, deterministically. [map: abstract
  class-A systems in shortcut normalization per L32; nothing here
  asserts anything about the charter map C]
status: proved
tier: 0
depends_on:
  - L32
created: 2026-07-23T22:14:27Z
updated: 2026-10-07T20:11:06Z
---

# theory/g2_divergence/b2/L433_tao_grade_axioms

[[theory/g2_divergence/b2/_index|..]]

[[theory/g2_divergence/b2/L433_tao_grade_axioms/_proof|_proof]]: Proof of L433 (Tao-grade axioms): induction on the word for the
composition algebra, reduction mod 3^m for stabilization, linearity
of the fold for beta-scaling and non-unit collapse, one-step drift
descent for gap totality, Abel summation against Ax1 for the
log-density bracket, and a mod-3 evaluation of the fold for unit
support.

[[theory/g2_divergence/b2/L433_tao_grade_axioms/evidence/_index|evidence/]]: Machine evidence for L433: exact-arithmetic certification of the
composition algebra (fold vs closed form), stabilization to the
last-m-blocks value, pointwise beta-scaling of the offset
functionals and the beta = 3 collapse, unit support with the
deterministic post-odd-step value, the Abel-summation identity
behind the log-density bracket, and the descent threshold algebra
behind Syracuse-gap totality.

***

**Significance.** This claim is the root of the Tao-grade layer of the b2
constraint atlas. The statistics-only interface of
[[theory/g2_divergence/b2/L32_class_a_statistics/_index|L32]] (Ax1 counting, Ax2
branch geometry, Ax3 itinerary equidistribution) carries no 3-adic
structure, and Tao's almost-bounded-values mechanism (arXiv 1909.03562;
[[../library/tao_2019_almost_all_orbits/_index|the analytic shelf's held Tao card
grounds the mechanism this layer axiomatizes -- the method modeled,
not a proof dependency]])
consumes exactly such structure: Syracuse random variables are residues
mod 3^m driven by the itinerary. Ax4 adds the minimal structure map that
makes those objects exist -- an exact 3-adic phase equivariant under the
two branches -- and Ax5 adds the joint counting that makes starting
residues statistically independent of itinerary words. Everything else
the mechanism names at class level is DERIVED here: the composition
algebra (L1), the universal offset functionals and their beta-scaling
(L1b), the degeneration when beta is not a unit (L1c), totality of the
Syracuse gap decomposition above the drift floor (L2), well-definedness
of logarithmic density (L3), and permanent unit support of the phase
(L5). The consumption map onto Tao's argument, the per-member compliance
verdicts, and the boundary consequences are the downstream claims of the
cluster (filed beside this one in b2/).

**Source-use scope.** The [[../library/tao_2019_almost_all_orbits/character_sum_scope|Tao character-sum scope map]]
pins the held arXiv:1909.03562v7 statements and source-object definitions.
Ax4/Ax5 remain this corpus's interface; they are not axioms stated by Tao.
The source clauses are author claims checked, with proofs unverified. That
reading does not verify the class consequences or the mechanism transfer.

**Design notes (each choice is load-bearing).** The extension is
conservative: Ax5 at m = 0 is Ax3 verbatim, so A+ refines A and every
[[theory/g2_divergence/b2/L32_class_a_statistics/_index|L32]] statistic holds
in A+ unchanged. The phase equation is EXACT --
a phase with slack has no metric meaning in Z_3 and the stabilization
algebra (S) would die with it; exactness mirrors, on the 3-adic side,
the 2-adic affine integrality that
[[theory/g2_divergence/b2/L35_periodic_itinerary_rigidity/_index|L35]] isolates
as the arithmetic members' rigidity package. The unit condition on beta
is exactly right: L1c shows 3 | beta collapses the offset functionals
into 3 Z/3^m (no equidistribution mod 3 is possible), and the compliance
claim exhibits T_3 (offset 3) as provably admitting NO unit phase -- the
condition cuts precisely where the real degeneration sits. Ax4 is an
existence axiom: compliance verdicts exhibit canonical phases or prove
none exists.

**Content range of the Ax5 boxes.** The m-range (1/10) log2 N keeps
3^m <= N^(0.159), well under the N^(1/2) slack scale. Where boxes carry
content: the main term N 2^(-k) 3^(-m) clears the slack C4 N^(1/2) iff
k + m log2 3 <= (1/2) log2 N - log2 C4. So for N large relative to C4
(specifically (1/2) log2 N >= 1 + m log2 3 + log2 C4 -- NOT for every
triple: C4 = 2^10, N = 2^30, m = 3 has no content-carrying depth) every
m in range has a nonempty range of content-carrying depths; content
thins as k grows and is GONE at the deep corner -- an m >= 1 box at k
near (1/2) log2 N sits below the slack. Genuine arithmetic members
satisfy a far stronger form (O(1) slack, no range restriction), exactly
as they do for Ax3.

**How to verify.** [_proof.md](_proof.md) proves L1/L1b/L1c/L2/L3/L5 from
the axioms, self-contained. `evidence/main.py` machine-checks every
load-bearing computation by exact integer/rational arithmetic: the fold
against the closed form R_w(beta) (random words, several betas),
stabilization (last-m-blocks value, independence of theta_0), pointwise
beta-scaling of F_m^beta and the beta = 3 collapse, unit support after
any word with a one, and the L3 bracket on a genuine class member.

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter frames
L433 as the root of its Tao-grade axiom layer: the 3-adic phase and
joint-box axioms lifting the statistics no-go to logarithmic-density
grade]].

**Standing.** Proved by the self-contained arguments in
[_proof.md](_proof.md). The axioms
themselves are definitions (a class is being carved); the proved content
is the derived structure L1-L5 and the conservativity of the extension.
The dependency graph records L32 alone: the rigidity-mirror analogy to
L35 in the design notes above is motivational, and no proof step
consumes L35 content. The claim is recorded by its author (tier 0). This
card describes a fresh-context refutation review -- the filed statement
matched clause-for-clause to the declared provenance (Ax4 and Ax5
verbatim, all derived lemmas with identical constants, the
audit-repaired content-range honesty carried, the lemma numbering gap
faithful), every derivation re-verified hostilely (conservativity exact
at m = 0, the (C)/(R) induction in both branches, the (S) survivor
analysis mod 3^m, L1c's support argument actually yielding 2/3 with the
page's honest remark on the quoted 1/3 floor, L2's descent pivot, L3's
Abel bracket recomputed end-to-end with the N = 1 edge, L5's mod-3
survivor argument, and Ax5's non-consumption stated honestly), both
evidence modes green with all five mutation probes convicting fast, and
an original attack (exhaustive verification over all 2^14 words of
length 14 across three betas and two theta_0 values with zero
exceptions; deep-tail stress at k = 250 under extreme one-placements far
beyond the evidence's random words; a two-route recomputation of
F_m^beta with beta-scaling; and an L3 sharpness probe with maximal
counting error landing comfortably inside the claimed bracket) -- that
failed to refute the claim. No record of that review (revision, scope,
verdict, grade) is retained under `evidence/verify/`, so it confers no
tier. On 2026-10-07 the statement's (L1c) value clause was corrected from
"takes all values in 3 Z/3^m" to "takes all its values in 3 Z/3^m": the
proof's (L1c) and the evidence show only that every value lies there, and the
values miss 9 Z/3^m for m >= 2. On 2026-10-07 the statement's (L1c) range was
corrected from "for every m" to "for every m >= 1", and the proof's (L1c)
support step restricted to m >= 1 with it: at m = 0 the group Z/3^0 is trivial
and the distance is 0.

## Roadmap

Nothing mathematical is open: the axioms are definitions, the derived
structure L1-L5 and the described scrutiny are folded into the
standing prose, and the downstream Tao-grade cluster claims consume
the layer. Open:

- [ ] Tier 1 needs a retained record under `evidence/verify/`: a report
  of an independent fresh-context refutation review naming its subject
  revision, paths and verdict, graded by a separate grader. The review
  described in Standing has none.
