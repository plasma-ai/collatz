---
name: research/g2_divergence/zeta/realized_zeta_atomicity_l269/doors/operator_fredholm_promotion
desc: |
  Dormant door on L269: promote the finite exact determinant
  packaging to a genuine operator/Fredholm build with analytic
  truncation control ("floors from zeros alone"). Dormant because
  a build stalls at the landing-equidistribution gap or smuggles
  per-word Diophantine input. Three checkable revival conditions
  are recorded.
tags: []
sources: []
status: dormant
created: 2026-07-23T23:10:00Z
updated: 2026-11-25T08:44:18Z
---

# research/g2_divergence/zeta/realized_zeta_atomicity_l269/doors/operator_fredholm_promotion

[[research/g2_divergence/zeta/realized_zeta_atomicity_l269/doors/_index|..]]

***

**The idea.** L269(d) exhibits the truncated realization zeta as
det(I - B_c) of a finite weighted automaton -- exact, at any depth.
The natural analytic program is to promote this to an actual
transfer operator whose Fredholm determinant *is* the untruncated
zeta, with a truncation-error theorem strong enough that spectral
information ("zeros") yields cycle-exclusion floors. On record is a
serious assessment of this program, not an attempt at the build itself:
the build was deliberately not started, because the assessment shows
where it must stall.

**Why dormant, not open.** The truncation error of the associated
explicit formula reduces *exactly* to a 2-adic window-landing count
of the 2^A branch fixed points x_d(V) mod 2^j (the EF-reduction
claim of this theme,
[[theory/g2_divergence/zeta/L270_ef_reduction_window_landing/_index|L270]]).
Nothing analytic is lost in that reduction, so an operator
build adds no information: whatever the determinant machinery would
need is already visible as one arithmetic quantity, and its control
beyond the proved elementary cutoff is (i) an equidistribution
statement about the fixed-point family at the middle-range 2-power
levels L < j < j*(A, L) (L440's cutoff, j*(A, L) ~ L + 1 + A log2 3),
which contain the measured collapse point j ~ A + L, and (ii) once
A is large relative to L, a bound on landings from the near-critical
cells |2^A - 3^k| < 3^k 2^{A-L-1} -- where that condition binds
(A - L - 1 negative enough) these are continued-fraction convergent
cells of log2 3, i.e. Diophantine (linear-forms/convergent-gap)
territory that this lane deliberately does not import per-word; for
A >= L + 1, the scaling regime A >> L included, the condition admits
every k with 3^k (1 + 2^{A-L-1}) > 2^A and no longer selects
convergent cells. A build would either stall at (i) or
smuggle (ii); both paths are judged dead. The door is dormant
rather than walled because the assessment leaves specific, checkable
revival conditions below -- the program is parked behind them, not
barred; a walling here would be a prose judgment the recorded
assessment supports but does not compel. One adjacent channel IS
closed: the Berg-Meinardus functional-equation route remains closed
as a re-encoding -- it re-expresses the same window-landing
quantity and supplies no new control, so it is not a fourth revival
condition.

**A second closed channel: Landau-type criteria.** The
[[../library/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/_index|Lean
development that proves the Riemann hypothesis for Dirichlet
L-functions contains a windowed criterion of this type, used in its
zero-free-region files]], stated and proved there as
`Deduction.landau_window` at the cleanup commit its card names (the
corpus read its statement, not its proof, and has not built the
development; it lies outside the five theorems the card accepts, and
no record cited there covers it). Its hypotheses, for real theta and
delta > 0: g is measurable with |g(u)| <= C e^{2u} for u >= 0; the Laplace transform
Phi of g is meromorphic on Re s > 0, with isolated simple poles,
nonzero residues, and real positive residues at real poles; and for
every eta > 0 there are arbitrarily large U and a function R >= 0
with g <= R on [U, (1 + delta)U] and the integral of
R(u) e^{-theta u} over that window at most e^{eta U}. Its conclusion:
every pole has real part at most theta. It cannot serve this lane,
for two reasons.

1. It assumes the continuation. Under a specialization
   u = alpha e^{-a s}, z = beta e^{-b s}, the poles it would rule on
   belong to atoms not yet known, so Phi must be meromorphic on a
   half-plane containing their candidate lines. That is the
   untruncated analytic object this door would have to build, and the
   assessment above finds that a build stalls at (i) or smuggles (ii).
   A truncation is a finite product and is meromorphic, but its atoms
   are already exact (L268 (b) and L269(d)), so locating its poles
   adds nothing.
2. Its window input already excludes atoms. For alpha, beta, a, b > 0,
   L269(a) makes -(d/ds) log zeta_c^real the Laplace-Stieltjes
   transform of the nonnegative masses
   N_words(r, E) alpha^r beta^E (a r + b E)/r at the points a r + b E.
   The criterion is applied to the counting function g of these
   masses, whose Laplace transform is (1/s) times this one. An atom
   (r0, E0) puts its poles on the line Re s = sigma with
   sigma = log(alpha^{r0} beta^{E0})/(a r0 + b E0), and its own powers
   alone give mass at least (a r0 + b E0) e^{sigma u} at each point
   u = m (a r0 + b E0). After the common shift of s that puts the
   pole lines in Re s > 0, a window bound at any exponent theta below
   sigma is therefore false whenever that atom exists. The hypothesis
   is a census bound that excludes the atom with no analytic step;
   positive coefficients leave the criterion no cancellation to
   overcome.

So Landau-type criteria are not a fourth revival condition. Nor do
the development's finite power-sum theorems reopen the channel:
`GlobalTheory.CompanionTheory.ExpSums.expSum_holds` (a finite sum
SUM_i c_i lambda_i^k with constant coefficients that is
O(k^N rho^k) has zero total coefficient at every base of modulus
above rho) and
`Formalism.HermitianLattices.Ext.PrimesInProgressions.T2.turan2Main`
(Turán's second main theorem with unit weights), with
`GlobalTheory.NearZeroDeriv.power_sum_mult`, which derives a
positive-integer-weight form from any bound of that type with a
constant C >= 1 in place of 1600, all stated and proved in the
development at the same commit (also outside the five accepted
theorems, statements read only). Each concerns
finitely many exponentials. Applied to the trace side of L269(d), it
speaks about one truncation, which (d) already makes exact, and
Turán's lower bound carries a factor at most 1600^{-N} for N
eigenvalues, so it gives nothing uniform in the depth.

**What the pole lines do record.** The barrier is in the criterion's
hypotheses, not in the form of its conclusion: the real parts of
poles do carry cycle information under scaled specializations. Under
a pure monomial one, u = e^{-a s}, z = e^{-b s}, every atom's poles
lie on Re s = 0, and for each truncation -zeta'/zeta has a simple
pole at s = 0 whose residue is its number of atoms, so the cycle half
is a residue statement there. Under u = 3 e^{-s}, z = e^{-s}/2, an
atom (r0, E0) of zeta_{+1}^real has its poles on the line
Re s = -log(2^{E0}/3^{r0})/(r0 + E0). The trivial atom (1, 2) sits on
Re s = -log(4/3)/3, about -0.0959. The members x_i of a nontrivial
positive cycle are odd and at least 3, so the identity
2^{E0}/3^{r0} = PROD (1 + 1/(3 x_i)) gives
log(2^{E0}/3^{r0}) <= r0/9, and 2^{E0} > 3^{r0} gives
r0/(r0 + E0) < 1/(1 + log2 3). The poles of such an atom therefore
lie in the strip -0.043 < Re s < 0, since 1/(9 (1 + log2 3)) is
about 0.0430. By L269(c), the cycle half of Collatz is the statement
that no truncation of this specialization has a pole in that strip.
Both decimals are evaluated from the closed forms shown. The
deductions in this paragraph and the two above are the corpus's own,
author-recorded and not independently reviewed.

**Revival conditions (specific and checkable).** Any one of:

1. A proved discrepancy/equidistribution theorem with power savings
   for the family {x_d(V) mod 2^j : V in {0, 1}^A} at levels
   L < j < j*(A, L) -- this converts the *measured* sharp collapse
   of window landings at j ~ A + L into a theorem and licenses the
   determinant's truncation control directly.
2. Convergent-gap bounds strong enough to bound the near-critical
   cell inventory where the cell condition binds (the far-support
   cardinality); the EF-reduction claim's support bound states
   exactly which cells qualify, and for A >= L + 1 it admits every
   k with 3^k (1 + 2^{A-L-1}) > 2^A, so there the far term needs a
   bound beyond the cell inventory.
3. A below-radius-one rigidity theorem for integer power series with
   ratio set {1/2} union (3, 4] -- a boundary statement that belongs
   to the generating-function lane (see
   [[theory/g2_divergence/gf/L180_pinning_package/_index|L180]]'s
   below-radius-one door for the adjacent recorded idea), not to
   this one; recorded here because it was the named alternative
   revival channel.

**Interface meanwhile.** No operator machinery is needed to consume
future progress: a Diophantine result on near-critical cells
converts directly into truncation control for the realization zeta
through the EF-reduction claim's window-landing interface.
