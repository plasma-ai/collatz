---
name: theory/g2_divergence/L804_first_failure_modular_selector
desc: |
  L804: a first failure of a minimal difference recurrence gives an
  integral modular escape at its actual jump. A weight-sixteen bound
  or a weighted triangular-discrepancy certificate gives rate c=9/2.
tags: []
sources: []
id: L804
statement: |
  Let a_n be signs for n>=0 and F=sum a_n X^n. Write g_n=a_n-a_(n-1)
  for n>=2, and let L_g(m) be the linear complexity over F_23 of
  g_2,...,g_(m+1). Let G in Z[X] have degree e>=2, G(0) a unit
  modulo23, G(1)=0 and W=||G||_1. Suppose m>=2(e-1), L_g(m)=e-1,
  and [GF]_n=0 for e+1<=n<=m+1. If N>=m+2 is the first subsequent
  index with [GF]_N nonzero, put r=floor(N/2), s=2r+1-N,
  d_j=[GF]_(N+j)/2, d=d_0 and D_0=|d|. Suppose either (A) W<=16,
  or (B) r>=4, 1<=D_0<=16, W^2<=2^r, and, for every 1<=i<r,
  sum_(j=1)^i |d_j|D_0^(j-1)16^(i-j)<=16^i-D_0^i.
  Put M_r[i,k]=a_(2r+1+i-k), 0<=i<r, 0<=k<=2r.
  Then N-2 is an actual difference-complexity jump index over23,
  with its prescribed level ceil((N-1)/2)=r. Both M_r and its
  appended all-ones row have ranks r and r+1 over23. There is an
  explicit integral Q in ker M_r with deg Q<=2r, Q(1)=2d^r nonzero
  modulo23, and ||Q||_infinity<=2^((9/2)r). In case (A) its height
  is at most2W^r<=2^(4r+1). In case (B) it is at most
  2D_0^r+W16^(r-1).
  Its formula is Q=2d^r-X^s G sum_(j=0)^(r-1) v_j X^j,
  where D[i,j]=[GF]_(N+i-j)/2 is lower triangular with diagonal d,
  h_i=a_(2r+1+i), and v=adj(D)h. For a source that is not eventually
  periodic, N always exists. If the stated input prefixes and one of
  their first-failure budgets (A) or (B) occur at unbounded lengths m
  in one such source, the constructed actual levels are unbounded and
  give the fixed rate c=9/2. If its signed-agreement
  scores E_r<r/10 eventually, these selected levels also satisfy that
  condition. In case (A), replacing23 by5 is valid when W<=8 and the same input
  complexity hypothesis holds over5.
status: proved
tier: 0
lean: Collatz.L804.claim
depends_on: [L805]
created: 2026-10-20T23:49:06Z
updated: 2026-11-27T16:49:02Z
---

# theory/g2_divergence/L804_first_failure_modular_selector

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L804_first_failure_modular_selector/_proof|_proof]]: An elementary uniqueness argument certifies the actual jump.
The first nonzero convolution makes a triangular pivot. An integer
recurrence bounds the adjugate coefficients and the escaping polynomial.

***

The construction changes the selected level. A large primitive quotient
at a recurrent prefix need not be made short there: the recurrence's
first failure supplies a triangular pivot at a later actual jump.
The displayed polynomial is integral before its height is estimated.
No small real inverse, lattice basis, or coefficient-height theorem is
assumed.

**Standing.** Elementary author proof by Plasma AI, tier 0, in
[_proof.md](_proof.md). No independent verification is recorded. The
declaration named in the `lean:` field, `Collatz.L804.claim`, exists in
the Lean corpus and passes the axiom audit (propext, Classical.choice,
Quot.sound; no sorry, no native_decide). No `Fidelity.lean` pins and no
independent whole-statement fidelity audit are retained, so the tier stays
as recorded. The Lean proof uses
[[theory/g2_divergence/L805_long_prefix_first_failure_selector/_index|L805]]
for the jump, the ranks, the integral selector and its `2^((9/2)r)` bound,
and proves the explicit height bounds of cases (A) and (B), the existence
of the first failure and the unbounded-level consequence itself.
The general argument uses only finite recurrence algebra, integer
convolution and a triangular recurrence bound. In particular it does
not invoke a linear-complexity update theorem from an external source.

**Convention.** For a finite sequence of length m, complexity L means
that a normalized recurrence of order at most L holds at indices
L,...,m-1 in zero-based coordinates. As on the sum-modulus lead,
the difference sequence starts at g_2, not g_1. The signed score is
the maximum of 7R-log_2(243/128)(i+k) over sigma in {-1,1} and
a_(i+k+j)=sigma a_(i+j) for 0<=j<R, where i,k,R>=1 and
i+k+R-1<=3r. Here k is the positive separation of the intervals.

Case (B) allows the recurrence weight to grow with the level. Its
ordered inequalities control every coefficient of the triangular
inverse; an average discrepancy or a determinant bound does not imply
them. With T_0=0 they can be checked by the integer recurrence
T_i=16T_(i-1)+|d_i|D_0^(i-1), requiring T_i<=16^i-D_0^i.
No unbounded source is asserted to satisfy this predicate.

This formulation retains minimality of the supplied recurrence. The
[[theory/g2_divergence/L805_long_prefix_first_failure_selector/_index|L805
long-prefix selector]] removes that premise: exact integer contact through
a sufficiently long prefix and the two modular unit conditions already
force the actual jump. A modular recurrence alone does not supply that
exact contact. The triangular construction also retains its degree room
and complete first-failure height budget.

The [[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/minor_content_selection/first_failure_selection|first-failure
investigation]] states the same-level SM(a) composition and the remaining
universal alternative. The occurrence of the stated minimal recurrences
and first-failure budgets at unbounded prefixes is an explicit premise,
not a consequence of low signed collision. This result does not establish the
universal selector or a new exclusion of every pair-balanced source.
In fact [[theory/g2_divergence/L797_sign_run_rational_bound/_index|L797's
weighted relation-run bound]] already excludes a fixed
rational value when these first-failure inputs occur unboundedly:
their first discrepancy has valuation at most5 and their relation
score after subtracting log_2 W grows linearly in r. The additional
conclusion here is the integral selector with its explicit height and
actual-level interface, including when W grows with r.

## Roadmap

The conditional construction and its unbounded-level consequence are
complete at author tier 0. The linked investigation still needs a
source-arithmetic argument covering the sources for which neither short
anchor completion nor the stated first-failure certificates occur unboundedly.
