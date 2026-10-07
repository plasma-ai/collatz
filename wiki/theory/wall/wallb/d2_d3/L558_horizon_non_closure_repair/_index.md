---
name: theory/wall/wallb/d2_d3/L558_horizon_non_closure_repair
desc: |
  L558, successor to refuted L301: exact horizon-family
  responses with JUMP_X1 classified on its maximal parameter
  classes; the pure-alpha row is asserted only on one fixed class
  (in particular t == 3 mod 4). The necessary cone is nonempty,
  so the registered class-family closure does not transport to the
  horizon. Parts (i)--(ii) are self-contained; part (iii) consumes
  L198 and L199, both tier 0, and the class-unrealizability it
  cites from L199 is open there, so no tier lift is filed. Map: T,
  q = 3.
tags: []
sources: []
id: L558
statement: |
  q = 3 throughout. T is the shortcut map on positive integers,
  T(x) = (3x+1)/2 for odd x and x/2 for even x. Write
  L3 = log2 3; then 84/53 < L3 < 485/306, certified by
  2^84 < 3^53 and 3^306 < 2^485. For a nonzero integer a, nu2(a)
  is its 2-adic valuation. For j >= 1 put
  Lm(j) = nu2(3^j-1) and Lp(j) = nu2(3^j+1); explicitly,
  Lm(j) = 1 for odd j and 2+nu2(j) for even j, while
  Lp(j) = 2 for odd j and 1 for even j.
  Let U_PRIMARY = (x, x+1, x-1, x+3, 3x+1), let
  m in {0,2,4}, and consider the MARF expression
  R(x) = alpha log2 x + sum_{u in U_PRIMARY} beta_u nu2(u(x))
  + gamma_{x mod 2^m}, with real coefficients and an arbitrary
  real table gamma on Z/2^m. Put B1 = beta_{x+1} and B0 = beta_x.
  Its read domain consists of the positive x for which every
  u(x) is nonzero. The horizon schedule is
  k(x) = floor(log2 x) = bitlen(x)-1. A putative growing-window
  certificate (R, delta>0, n0), where n0 is a positive integer,
  must have both endpoint evaluations defined and satisfy
  R(T^{k(x)}(x))-R(x) <= -delta for every x >= n0. For a defined
  window from x0 to e, write
  D_u = nu2(u(e))-nu2(u(x0)).
  CLAIM, in three parts.
  (i) EXACT HORIZON FAMILY RESPONSES.
  ANCHOR: for every integer t >= 2, x0 = 2^t-1 has
  k0 = t-1, word 1^(t-1), endpoint e = 2*3^(t-1)-1, and
  D = (0, 1-t, Lm(t-1), Lp(t-1), Lm(t)).
  Consequently D_{x-1} = 2+s on t = 1+2^s (s >= 1), and
  D_{3x+1} = 2+s on t = 2^s (s >= 1).
  JUMP_X1: for every integer t >= 2,
  x0 = 2(2^t-1) has k0 = t, word 0 1^(t-1), the same endpoint,
  and
  D(t) = (-1, 1, 1+Lm(t-1), 1+Lp(t-1), 1+Lm(t)).
  Thus D_{x+1}=1 for every t. On the admissible parameter domain
  t >= 2, the fibers (maximal constancy classes) of the full
  vector D(t) are exactly
  C(eps,v) = {t: t == eps+2^v mod 2^(v+1)},
  eps in {0,1}, v >= 1, intersected with t >= 2. More generally
  the C(eps,v) partition Z \ {0,1}, and each has natural density
  2^(-(v+1)). On their admissible intersections no two classes
  carry the same vector: for odd-class parameters the vector is
  (-1,1,3+v,2,2), and for even-class parameters it is
  (-1,1,2,3,3+v). Equivalently, for t >= 2,
  D(t) is determined exactly by
  (t mod 2, nu2(t(t-1))). In particular C(1,1) is
  t == 3 mod 4 and carries D = (-1,1,4,2,2).
  JUMP_X: for every odd integer t >= 3, with
  z = (2^(t+1)-1)/3 and x0 = 2z, one has k0 = t,
  word 01 0^(t-2), endpoint 4, and D = (1,0,0,0,0).
  DESC: x0 = 2^t (t >= 1) reaches 1 in its t-step horizon
  window, where the x-1 read is nu2(0), outside the read domain;
  it supplies no MARF row. DESC_CLIMB: for every t,g >= 1,
  x0 = 2^t(2^(g+1)-1) has k0 = t+g, word 0^t 1^g,
  endpoint 2*3^g-1, and
  D = (-t, 1, 1+Lm(g), 1+Lp(g), 1+Lm(g+1)).
  (ii) QUALIFIED FORCED CONE. Every slope below is a necessary
  condition for any putative certificate because its family has
  arbitrarily large members and the finite gamma table contributes
  only a bounded term. On any ONE fixed infinite class C(eps,v)
  (and in particular on the subsequence t == 3 mod 4), JUMP_X1
  has every read D_u constant, so its slope row is the pure-alpha
  row alpha(L3-1) <= 0. JUMP_X gives -alpha <= 0. Hence alpha=0.
  Then ANCHOR on t == 3 mod 4 gives B1 >= 0 and DESC_CLIMB at
  fixed g gives B0 >= 0. GIVEN B1=0, the two anchor ladders give
  beta_{x-1} <= 0 and beta_{3x+1} <= 0. This conditioning is
  essential: when B1>0, the term B1(1-t) dominates all LTE reads,
  which are O(log t), so those two ladders impose no sign on these
  betas. The resulting necessary-conditions cone is nonempty; for
  example alpha=0, B0=B1=1, beta_{x-1}=beta_{3x+1}=0 (with the
  remaining beta and gamma entries arbitrary) satisfies every
  listed row.
  (iii) SCOPED NON-CLOSURE. Here "the registered fixed-template
  class-family closure" means the particular row mechanism
  (recorded as L167, named for identification only and neither
  consumed nor warranted here) whose two jump recession
  directions require a residue class to guarantee a growing
  endpoint 2-adic depth and whose anchor restriction is tested
  along the coupled per-K sequence. That
  mechanism does not transport to the horizon: L199's depth-budget
  law makes both growing jump directions class-unrealizable when
  k(x)=bitlen(x)-1; L198 says the coupled c=1 per-K anchor sequence
  remains satisfiable inside the alpha=0 necessary cone; and part
  (ii) pays the positive climb slope by zeroing the Archimedean
  atom. Therefore the registered class-family rows do not close
  the nonempty necessary cone at c=1.
  SCOPE: this is only a feasibility/non-closure statement about
  that registered class-realizable row mechanism. It is not a
  validity statement for any concrete R over every x >= n0; it
  does not rule out a different family mechanism; and it says
  nothing either way about sporadic deep-ending horizon windows at
  unbounded scales. The separately recorded validity row L247, at
  its recorded standing, is neither consumed nor warranted here.
status: proved
tier: 0
depends_on: [L198, L199]
created: 2026-07-27T13:05:08Z
updated: 2026-10-07T22:44:06Z
---

# theory/wall/wallb/d2_d3/L558_horizon_non_closure_repair

[[theory/wall/wallb/d2_d3/_index|..]]

[[theory/wall/wallb/d2_d3/L558_horizon_non_closure_repair/_proof|_proof]]: Direct derivation of every horizon-family response, the two
2-adic exponent formulas and the exact JUMP_X1 parameter fibers;
qualified slope extraction forces alpha = 0 and leaves a
nonempty conditional cone. L198 and L199 are then consumed
only for the scoped failure of the registered fixed-template
class-family closure; both are live at tier 0, and the
class-unrealizability cited from L199 is open there.

[[theory/wall/wallb/d2_d3/L558_horizon_non_closure_repair/evidence/_index|evidence/]]: Deterministic exact-arithmetic evidence for L558: the L3
enclosure, LTE formulas, general all-parity JUMP_X1 response on
every t in a contiguous range, bounded constancy-class checks,
all remaining family formulas and boundary cases, strict grid
reach beyond 2^190 in full mode, and the qualified cone data.
Quick and full modes; no L301 evidence import.

***

**Significance.** This claim replaces no part of the immutable, refuted L301
row; it is a successor with its own statement. The repair is load-bearing:
JUMP_X1 is not an unqualified constant-read family. Its full read vector varies
with the 2-adic class of the parameter, but each fiber is infinite. Placing
`t == 3 mod 4` in the proposition—not merely in the proof—retains the
pure-alpha slope that the argument actually establishes while exposing exactly
where it holds. The stronger fiber classification records every admissible
parameter rather than only the one grid used for slope extraction.

The sign-site is the `+1` in the odd branch `3x+1`. It determines the
endpoint \(e=2\cdot3^{t-1}-1\), whose neighbors
\(e-1,e+3,3e+1\) contain \(3^j-1\) or \(3^j+1\). Their 2-adic orders are the
three LTE reads in `D(t)`. Their parameter dependence is precisely why the
unqualified row fails, and freezing those orders on one class is precisely why
the qualified pure-alpha row survives.

**Conventions.** The map is the shortcut map `T`, never the charter map; all
parameters are integers in the ranges stated. `nu2(0)` is undefined. A slope
row is the coefficient of an unbounded family parameter in the response
\[
\Delta R=\alpha(\log_2 e-\log_2 x_0)
 +\sum_u\beta_uD_u+\Delta\gamma .
\]
Since a finite table has bounded oscillation, a response bounded above by a
fixed negative number along all sufficiently large family members must have
nonpositive slope. “Class-realizable” in part (iii) is deliberately limited to
the registered fixed-template mechanism defined there; it is not a claim about
every conceivable family argument.

**Dependency standing.** The non-closure clause consumes
[[theory/wall/wallb/d2_d3/L198_coupled_perk_sweep/_index|L198, for the coupled
per-K satisfiability statement]] and
[[theory/wall/wallb/d2_d3/L199_depth_budget_law/_index|L199, for the horizon
zero-depth budget]]. L199 and L198 are both live at tier 0. L199's
statement proves the zero depth budget only for every-class families: a
single class past the budget boundary forces growing endpoint depth, and
whether L167's jump recession directions are class-realizable at the horizon
is recorded there as open. So the class-unrealizability that part (iii)
cites from L199 is an open clause there, and part (iii) rests on that open clause as well as
on tier-0 L198; it fails the verification contract's dependency reading. The exact response and cone parts are re-derived
here. The unreviewed
[[research/wall/wallb/d2_d3/horizon_non_closure_l301/leads/jumpx1_read_vector_classes/_index|JUMP_X1
read-vector lead]] (no grading record is filed with it) motivated the full
fiber classification; its formulas are
re-derived rather than imported.

**Scope and the separate validity row.** Part (iii) retains all surviving
fences: the conclusion is about failure to transport one registered LP
mechanism through class-realizable recession families; sporadic deep-ending
windows at unbounded scales remain open; and no concrete horizon certificate is
declared valid. L247 records the separate no-valid-member direction, at
whatever standing the ledger row carries. It is orientation only here: it is
absent from `depends_on`, and no sentence of this claim asserts its conclusion.

**Standing and verification (dual; no tier motion).** Status remains `proved`,
tier 0. The commissioning grader graded the contract-complete report of the
isolated fresh-context verifier against the whole displayed statement
frozen for the review of 2026-07-27. That pin is not
in this repository's history; the statement bytes it froze are preserved
as plain files under `evidence/assets/frozen_subject/`. The
verifier was charged to refute and returned **refutation-failed** after
independently re-deriving the family formulas, extracting the JUMP_X1 fibers
without presupposing the classes, and attacking each slope row with hostile
exact-rational candidates. Its adopted keeper legs are in `evidence/verify/`.

The report's clause (e) is deliberately dual. Parts (i)--(ii) are
self-contained; part (iii) consumes L199, then at tier 1, and L198 (tier
0). Under that dependency state the tier-0 L198 edge failed clause (e)
outright, so no tier promotion is warranted. Under the pending reading in
which L198 reached tier 1 with the same statement, clause (e) would pass. The
pending branch is only recorded; it is not asserted to hold. It no longer
applies as recorded: L199 now stands at tier 0, and the clause part (iii)
cites from it is open there (Dependency standing above).

## Roadmap

- [x] Exact horizon responses re-derived on their full true parameter domains.
- [x] JUMP_X1 maximal constancy fibers stated, including the proposition-level
  `t == 3 mod 4` qualifier needed by the pure-alpha slope.
- [x] Conditional necessary cone and the registered-mechanism non-closure
  recorded with every scope fence.
- [x] Whole-statement fresh-context attack filed refutation-failed; clause
  (e)'s current L198 edge fails, its pending reading is recorded, and tier 0
  is retained.

**Next:** No mathematical verification obligation remains on these frozen
bytes. A tier motion would require L198 itself to reach tier 1; that dependency
work is outside this row and no lift is presumed here.
