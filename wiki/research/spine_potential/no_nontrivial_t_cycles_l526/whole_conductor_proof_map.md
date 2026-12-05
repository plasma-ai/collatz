---
name: research/spine_potential/no_nontrivial_t_cycles_l526/whole_conductor_proof_map
title: Candidate proofs of unrestricted cycle exclusion
desc: |
  Maps the full denominator-one extraction target through joint support,
  dual rounding, positive block cones, exact integer returns and original
  relations or traces. Binary coarsening preserves the original gcd but
  terminates at zero on integral inputs. Integer-tail extraction gives a
  least-basin consumer; fixed periodic templates have an exact ternary
  boundary limit. Adaptive run joins have exact gain families, but their
  normalized permutation retains the original conductor. These consumers
  do not supply the uniform exclusion.
tags: []
sources: []
created: 2026-10-21T00:00:00Z
updated: 2026-12-05T09:35:23Z
---

# Candidate proofs of unrestricted cycle exclusion

**Whole target.** For every word in the exact integral complement
\(\Omega\setminus(\mathcal E\cup\mathcal F)\) of the
[combined sketch](whole_conductor_sketch.md), derive \(g<\Delta\),
an omitted original prime power, or membership in a sufficient excluded
class. Here \(g=\gcd(\Delta,\rho)\) and \(q=\Delta/g=1\)
on the proposed domain. A certificate at a different modulus, a
rational control or an unproved parsing does not establish the target.
The union \(\mathcal F\) has twelve explicitly sufficient classes;
their overlap is allowed and no converse classification is asserted.
A direct contradiction on the whole basin of any remaining cycle also
suffices. A minimum over periodic points alone does not justify the
smaller-origin argument below.

All new mathematics below is author-recorded work by Plasma AI.
L2 and L328 retain tier 1, including L328's qualification about Rhin's
published proof and computation. L368, L372, L717 and L725 retain tier 0.
L526, L576 and L587 remain open; neither of the last two is an exclusion.
The Hercher premises retain their precise claims-checked and unverified
proof/computation qualifications from the combined sketch. None of the
new positive-cone or dual-rounding arguments consumes that period floor.

## Common held consumers

There are several sufficient outputs, with distinct directions.

| Supplied output on the original word | Consequence and remaining qualifications |
| --- | --- |
| An integer \(N\) with \(g\mid N\), \(0<|N|<\Delta\) | Directly gives \(g<\Delta\), without a period floor. |
| For the actual cyclic word, \(p=p_w(n)<K\) and closed rational spread \(S<2\,3^n(\lceil K/p\rceil-1)\) | Sorting endpoints of a largest repeated-factor class supplies a nonzero integer \(T\), with \(g\mid T\) and \(|T|<\Delta\). This strengthens a sufficient condition inside class 10 and uses no source floor; the uniform joint complexity/spread estimate remains open. |
| A nonzero canonical integer half-return defect \(B_{\rm ret}\) | Its unit multiplier gives \(\gcd(\Delta,B_{\rm ret})=g\), and qualified L328 plus a complete finite remainder gives \(|B_{\rm ret}|<\Delta\). Nonvanishing is exactly the missing original integral-cycle exclusion. |
| \(N\equiv\mu\rho\pmod\Delta\) and \(v_p(N)<v_p(\Delta)\) | Gives \(v_p(\rho)=v_p(N)-v_p(\mu)\); the nonunit multiplier and every complementary component remain in the exact whole-gcd identity. |
| \(2^u3^v=\pm1\pmod g\), \(0<|Av+Ku|\le3AK/4\) | A test for a single word, not an output on the integral complement. The fixed-margin argument gives \(\log_2g<7A/8+1\), so a word with this relation is not integral wherever \(\Delta\ge2^{7A/8+1}\): at every positive cell with \(47\le A<2048\) by exact arithmetic, and for \(A\ge2048\) on qualified L328. At \(g=\Delta\) the relation involves only the cell. On the same inputs it exists modulo \(\Delta\) at exactly four positive cells with \(\Delta>1\), \((K,A)=(1,3),(2,4),(3,5),(5,8)\), which hold no primitive integral word. No primitive integral word can supply it, and the [route's post-mortem](routes/order_carrier_omission_path/post_mortem.md) retires it as a link. |
| An integer polynomial \(F\) in the marked integral coordinates, of degree at most \(d\) and absolute coefficient sum \(B_F\), with \(g^M\mid F\ne0\) | The qualified coordinate bound below \(g^{7/16}\) for \(K\ge32768\) forces \(M\le7d/16+\log B_F/\log g\). A violation would exclude that case, but construction, divisibility and a nonzero evaluation or useful vanishing alternative remain open. No finite remainder is excluded by this bound. |
| Actual membership in one of the twelve classes | Its own stated size, primitivity, literal order, coefficient and source conditions give the corresponding exclusion. |
| \(g\mid 2^A-3^{A-K}\), with the original \(g\) | The paired-conductor comparison gives \(g\le3^{2K-A}-1<\Delta\), using qualified L328 and a complete exact finite remainder, with no Hercher floor. This output is the relation \(3^{2K-A}\equiv1\pmod g\), of determinant \(A(2K-A)<3AK/4\), an instance of the relation row above. At \(g=\Delta\) it involves only the cell, and the comparison \(3^{2K-A}-1<\Delta\) above makes it false there, including at \((3,5)\) and \((5,8)\), where other margin relations exist. |
| An integral complementary fixed point at the complete complementary conductor | Its full endpoint equation gives an actual positive integer complementary cycle. The paired product then forces the trivial cycle, without an external bound. |
| A same-time word with two extra ones and integral nonnegative surplus \((C_v-C_w)/3^O\), from the least member of a nontrivial cycle basin | Deleting a two-one head gives a smaller positive integer joining the same future. The complete earlier prefix is retained; no period floor is needed. |

The source for the relation consumer and all its thresholds is the
[arithmetic acceptance section](whole_conductor_sketch.md#arithmetic-acceptance-direction-and-what-is-still-missing).
The exact valuation consumer is the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/mixed_exponent_prime_frontier/word_sensitive_selection/bounded_digit_carries|bounded-combination
transfer]]. Neither supplies the missing output uniformly.
The polynomial consumer is the
[global integral height and division interface](whole_conductor_sketch.md#global-integral-height-and-the-division-boundary);
its height estimate retains the same qualified L328 input.

## A. Joint span and collision fibers

**Held links.** For the actual rotations, let \(M\) be the binary
subset-sum count, \(W=\sum_i r_i\), and \(B\) the largest
fiber. Then \(g(M-1)\le W\) and \(2^K\le MB\).
Therefore \(B<2^K\Delta/(W+\Delta)\) would suffice.
This is a sufficient estimate, not asserted equivalent to the target
or more tractable by itself. The checked bounded-digit construction
uses the same \(M\), and keeps the exact branch lattice.

**Deciding attempted step.** Given many bounded collision vectors,
solve \(\lambda=L^{-\mathsf T}c\), use exact \(q=1\)
to retain the ambient integer-sum condition, and round the carries
to a positive representative. The proposed gain was a small integer
height or a strict decrease producing the required \(N\).

**Exact outcome.** The full dual quotient has order \(\Delta\)
and its sum functional has image order \(q\). Yet every zero
collision is already in its sum kernel for any \(q\). For
every integer rounding vector \(b\),
\[
       (c-L^{\mathsf T}b)\cdot r=-\Delta\sum_i b_i.
\]
The new pairing is zero or a whole-conductor multiple. The floor
representative has height between 1 and \(K-1\), but that height
appears multiplied by \(\Delta\). These facts are proved in the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/additive_rotation_support/dual_rounding|dual-rounding
account]], with a retained control giving \(885=3\cdot295\)
although its original gcd is 5.

**Post-mortem and retry condition.** This nonlinear operation fails
as a small-certificate supplier for every rounding, not just one
implementation. Integer sums on the collision fiber do not distinguish
\(q=1\). A retry must constrain the *ambient* heights and actual
integer recovery quantitatively, or extract a literal sufficient
structure. Increasing the number of sampled collisions or taking
Euclidean combinations of the rounded outputs cannot repair the factor.
The uniform fiber or inverse-structure step remains open.

The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/additive_rotation_support/joint_binary_fibers/_index|joint
binary-fiber attempt]] keeps one subset through every actual integer
digit level and sums all profiles producing the original integer sum.
It also constructs exact conditional marginal kernels
\(\pi_h=Q_h\pi_{h+1}\), starting from the terminal point mass.
This identity does not assert a Markov law for fixed-subset histories.
The denominator-59 control has a triple with actual conditional
probability \(1/2\) and resampled probability \(1/6\).
Complete profile injectivity likewise need not give ordinary-sum
injectivity, even on a positive integer path with only one altered row.

The valid norm estimate is
\(B/2^K\le\prod_h\kappa_h\), with
\(\kappa_h=\max_s\sum_tQ_h(s,t)\). Its factors can exceed
one, and the empty subset forces \(\kappa_h\ge1\) whenever
all next quotients are positive. For normalized integer states
\(p_i=r_i/g\), stochasticity gives
\(\prod_h\kappa_h\ge1/C\ge1/(1+\sum_i p_i)\).
Thus this generic estimate does not cross the required strict threshold
on \(q=1\). Grouping all levels recovers the unknown original
fiber itself. The construction accounts for the previously missing
profile projection, but supplies no quantitative consequence of
\(c^0=\mathbf1\). No hardest link or excluded integral class
moves. A retry needs a cycle-specific inequality for the complete
profile weight, not independent digit estimates or more markers.

The checked
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/mixed_exponent_prime_frontier/word_sensitive_selection/integer_phase_potentials|integer-path
alternative]] already rules out its stated logarithmic, finite-window,
neighboring-valuation potential class as a pointwise supplier above
every cutoff. That result uses actual integer rows but not endpoint
closure. Increasing the window or cutoff in the same class is not a
replacement for the open cycle-specific step here.

## B. A positive vector in the full dual lattice

**Held implication.** A nonnegative
\(\lambda\in L^{-\mathsf T}\mathbb Z^K\) with
\(0<\sum_i\lambda_i<1\) contradicts \(q=1\), by the
sum functional before restricting to a fiber.

**Deciding attempted steps.** Use the positive inverse, primitivity,
and the large original determinant to find such a vector; alternatively
use a volume or symmetric short-vector argument.

**Exact outcome.** The six-letter positive primitive rational control
has no such vector: every nonzero fractional class has height at least
\(66/59>1\), despite distinct rational states above one and
\(q=59\). The candidate certificate is therefore stronger than
nonintegrality. The positive simplex has volume \(1/K!\), while
the lattice covolume is \(1/\Delta\); in the relevant range
\(\Delta<4^K<K!\) for \(K\ge9\). Even the favorable
volume comparison would yield a signed difference rather than the
required positive point. Repeated trivial words show compatibility
of exact integer heights with an exponentially large determinant.

**On words of 1s and 2s.**
[[theory/g0_cycles/L13570_step_b_criterion_on_one_two_words/_index|L13570 (tier 0) is the exact criterion for such a vector on words of 1s and 2s: one for each position with the letters (1, 2) and state below 3, and so none on an integral word of 1s and 2s other than (2, ..., 2)]].

**Post-mortem and retry condition.** These attempts provide neither
the size nor positivity needed. They do not prove that every special
use of the lattice fails. A new positivity or covering theorem would
need an actual additional hypothesis from primitive integer closure
and a quantitative bound below one; none is supplied. Merely naming
the simplex is not a replacement sketch with an easier hardest link.

## C. Positive integral block cones

**Held links.** At an actual binary block partition, the original
column \((D,S)\) is a positive integral weighted sum of the block
columns. If these have nonnegative integral refinement over two
prototypes with same-sign conductors and mismatch \(X\ne0\),
then
\[
 \frac g{|D|}\le
 \frac{\operatorname{sf}_6(|X|)}{|D_u|+|D_v|}.
\]
The strict ratio condition is class 12. Adjacent lower Christoffel
prototypes have a smooth mismatch by the prefix-floor proof, so their
arbitrary switching obeys \(2g\le|D|\). Two runs have the
stronger \(3g\le|D|\), which implies the gcd inequality posed in L411;
an independent review and grade of 2026-10-21 accepted that argument,
and L411 is proved at reviewed tier 1.

**Deciding attempted extraction.** Extend the coefficient divisibility
to many prototype types from smooth pairwise minors, or replace the
actual word by positive coordinates in their real cone.

**Exact outcome.** The actual three-type word \(0000101\) has
all pairwise minors smooth but \(g=7\) and coefficient gcd 1.
The kernel term cannot be discarded. An explicit positive integral
refinement gives coefficient gcd 7 and restores the consumer there;
the real-cone condition alone supplies no integral coefficients. The
attained word \(10\) directly refutes dropping that requirement:
its column is a positive half-integral combination over \(0,01\),
and clearing the denominator loses the strict bound.
The [complete cone proof and certificates](routes/positive_block_cones/_index.md)
give the precise sufficient extension. They do not construct it for
every survivor. Positive original conductor and the same-sign cone
would also force every participating block to contract, so this
extension does not bypass the existing proper-partition obstruction.

**Post-mortem and retry condition.** The local consumer succeeds;
the attempted automatic multi-column supplier fails. Retain the actual
positive integral refinement, or the entire pivot residual
\(N=\sum_jc_jX_j/H\), whose small nonzero size must be proved.
Neither smooth minors, a count of prototypes nor an abstract real cone
is a substitute. No uniform rank/run/height export is established.

## D. Mixed-sign Cramer descent and exact returns

**Held construction.** For an actual mixed-sign two-prototype word
with smooth \(X>0\), the coordinate
\(y=(D_un-S_u)/X=C_v/D\) is positive integral at \(q=1\).
Its denominator is \(q/\gcd(q,D_u)\), and the inverse condition
\(D_u\mid Xy+S_u\) is retained. Its maps are homogeneous on
one prototype and have numerator offset one on the other.

**Deciding attempted steps.** Iterate the smaller coordinate on a
closed class, or induce past homogeneous runs and use fewer rows as
the strictly decreasing complexity.

**Exact outcome.** Repeating the Cramer normalization is the identity.
The enlarged transformed class actually has the positive integer
cycle \((8,3,5)\), from the rational original word \(00111\);
it fails the essential inverse congruence modulo 5. Induction gives
\[
 2^{N_v+N_ur_{j+1}}z_{j+1}
       =3^{k_v+k_ur_j}z_j+1,
\]
preserving the original \(A,K,D\) and increasing the exponent
costs. Its elementary specialization is the original odd-cycle
equation. The
[extraction boundary](routes/positive_block_cones/extraction_boundary.md)
proves each formula and retains the negative attained control too.

**Post-mortem and retry condition.** A one-time height decrease is
not an induction on an invariant class; row count alone does not
price the new exponents or recovery. A retry needs a closed class
and an explicit well-founded complexity that decreases while keeping
the inverse congruences. No such complexity is constructed, and the
rejected circular first-return order is not used.

The separate
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/mixed_exponent_prime_frontier/word_sensitive_selection/integer_return_lifts|canonical
integer return]] closes the size part of another proposed certificate.
With \(M_{\rm ret}=2^{A+1}\), its least entrance \(r\) and actual
last state \(n_K\) give \(B_{\rm ret}=(r-n_K)/2\), with
\[
 M_{\rm ret}B_{\rm ret}=\Delta r-\rho,\qquad
 \gcd(\Delta,B_{\rm ret})=g.
\]
The multiplier modulo \(\Delta\) is a unit. Qualified L328 and the
complete finite cell remainder prove \(|B_{\rm ret}|<\Delta\)
throughout the positive corridor, without a Hercher floor. Yet
\(B_{\rm ret}=0\) is exactly \(\Delta\mid\rho\).
Thus nonvanishing is the original target, not a supplied easier step.

The proposed positive sign fails on actual integer paths. Restricting to
first coefficient dips still owes the known least-class margin; L22
covers only shortcut level 30. Lifting gives
\(B_{\rm ret}(t)=B_{\rm ret}+\Delta t\), so endpoint matching
modulo \(2m\) is feasible exactly when \(\gcd(m,\Delta)\mid g\).
Every truncated conductor valuation is invariant. The fixed-modulus
counterfamily consists of nonclosing paths, never integral survivors.
A retry needs new arithmetic selecting a deficient component or proving
a uniform least-class inequality; changing the lift or the representation
of the zero case does not supply it. These failures add no structural class.

The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/binary_carry_extinction/_index|simultaneous
binary-division test]] retains global integer recovery by a different
nonlinear operation. With \((Lz)_i=2^{e_i}z_{i+1}-3z_i\),
\(\epsilon_i=c_i\bmod2\), it sends
\(c\) to \((c-L\epsilon)/2\). Starting at \(\mathbf1\),
the complete digit identity and Cramer numerator satisfy
\[
 \mathbf1=La^{(h)}+2^h c^{(h)},\qquad
 \gcd(\Delta,R_w(c^{(h)}))=g.
\]
On an actual integral cycle the recovered state is
\(\lfloor x/2^h\rfloor\). Its maximum strictly decreases to
zero, while the forcing changes, quotient states merge and
\(R_w(c^{(h)})=\Delta\lfloor x_0/2^h\rfloor\).
Thus a small numerator is zero, and zero still has gcd \(\Delta\).
The complete operation has not produced a smaller admissible
unit-forcing cycle or a nonzero certificate.

A lower bound \(H\ge3K/5\) for the first total extinction time
would conflict with qualified L328's state-height upper bound at
\(K\ge32768\); the separately qualified smaller range would remain.
The attempted propagation proof does not supply that lower bound.
On the primitive two-period family, integer cycles with common odd
forcing \(q>1\) have \(K=6r(r+1)\) but
\(H_q\le20r+6\), with \(\log_2q<20r+10\).
Even a fixed additional charge for forcing height leaves a sublinear
extinction time. An actual forty-state integer path with one changed
closing row also leaves only three nonzero unit-start carries after
twelve divisions. Neither control is an integral unit-forcing cycle.

**Post-mortem.** Strict height decrease leaves the class the induction
would need, and causality does not provide the missing quantitative
unit-forcing estimate. Extinction itself is original integrality.
No easier hard link is supplied by naming its time, so this test is not
adopted as a replacement sketch. A retry needs an actual estimate using
1 in every original row, or an itinerary-changing operation preserving
a nonzero admissible class and its full recovery data.

### Structured windows and closed integer geometry

The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/structured_window_transfer/_index|structured-window
argument]] strengthens the repeated-factor consumer while retaining its
original divisor, nonvanishing and strict size direction. If \(B_e\)
is the set of exponent-label changes along cyclic ranks and \(B_\pi\)
the breaks of the actual temporal permutation, then
\[
 p_w(n)\le\min\{K,\max(1,n|B_e|+(n-1)|B_\pi|)\}.
\]
Put \(R=|B_e|+|B_\pi|\). The conditions \(Rn<K\) and
\(S<2\,3^n\), with \(1\le n<K\), supply the common
ceiling-multiplicity consumer. On an actual integral cycle, qualified
L328 permits \(n=H+10+15\lceil\log_2K\rceil\), provided
\(Rn<K\); \(H\) is maximum actual dyadic height. This conditional
corollary needs no period floor and leaves every label, permutation and
height cost explicit. It does not supply their required uniform bound.

**Deciding tests.** The exact 128-word decoration cell has no integral
sample. Its ceiling multiplicity repairs the failed continuous bound,
but another closed rational three-band word, of denominator \(71515\),
defeats every exact literal-factor pair despite actual rank rotation,
full affine carries and numerical endpoint bounds. A separate rational
control defeats complete smooth stripping of every individual pair.
These controls omit integrality. An analytic family of actual integer
paths instead has exponentially many distinct factors in a single word
and unbounded rank-label fragmentation, even in two dyadic bands. It
omits closure on the same set. Neither failure refutes the exact
integral-cycle supplier. Their spreads cannot be interchanged.

**Interface and post-mortem.** Complete unequal-height aligned-gap
integrality is equivalent to \(q=1\) under the stated normalized
multiband hypotheses. Sparse positive gaps are insufficient. Outside
the local bands, the complete return object retains \((k,a,\rho)\),
its entrance congruence, every proper-prefix first-return guard, the
actual permutation and normalized denominator exponent \(a+b'-b\).
A bounded induced window does not control an original-letter factor
without paying all return lengths and height costs. The fixed integer
return example has output ranks \((1,0,2)\); no circular-order
induction is restored. A retry must use exact integer forcing and the
cyclic seam simultaneously, or supply a different certificate that
depends on the word. Repeating the decoration census or imposing all
aligned gaps does not bridge this failure. The twelve-class complement
is unchanged.

## E. Original-modulus relations and direct traces

The algebraic branch retains the full torsion algebra,
the word-specific integral lift, and the original modulus. Its
relation consumer, the fixed-margin implication above, is held but
has no supplier on the integral complement: there the relation
involves only the cell and is absent, on qualified L328 for
\(A\ge2048\), so the
[route's post-mortem](routes/order_carrier_omission_path/post_mortem.md)
retires the branch's relation target.
The alternative trace consumer excludes a tail if a sufficiently
small *direct* trace bound at \(\Delta\) is proved. The existing
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/ideal_relation/affine_trace|affine-trace
argument]] proves the lower bound and the failure of the proposed
norm majorant; it supplies no direct upper bound. The original q=1
supplier remains open on that branch too. Its proof does not compose
with a coefficient gcd computed on a proper conductor factor.

The checked
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/ideal_relation/integral_splitting|integral-splitting
attempt]] detects \(q=1\) exactly. The polynomial order sits in the
integral centralizer with additive index \(g\); for \(g>1\) this
proper subring is not an ideal. No carrier binomial is supplied, and
on the integral complement none with the determinant margin exists,
on qualified L328 for \(A\ge2048\). The formal split counterfamily
has no marked word factorization and forbids that determinant
margin; so does every modulus of its full size in those cells, an
integral word's included. Ordinary actual cut-projector products
remain affine-linear. Unmarked splitting or more such products supply
no certificate that depends on the word.

The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/ideal_relation/selected_tensor_minors|selected
tensor repair]] is nonlinear and nonzero on distinct integer states, but
its proposed original-gcd divisibility fails at the attained minus cycle.
That control rejects the sign-blind transfer, not a positive-sign-specific
theorem. Full-numerator scaling inserts its entire conductor power into
the height as well. A retry needs both arithmetic transfer and a saving.

The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/ideal_relation/conductor_trace_cancellation|signed
trace repair]] keeps all conductor blocks, with
\(T_d=\sum_{e\mid d}e\mu(d/e)I_e\) and
\(\sum_{d\mid\Delta}T_d=\Delta I_\Delta\), where \(I_e\)
counts zero translations at fixed binary bidegree and \(\mu\) is the
Mobius function. Literal positive cells refute both proposed block-sign
bounds, even for the full-conductor block. Proper-divisor counts lose
the joint event, which still enters \(T_\Delta\) with coefficient
\(\Delta\). The new obligation is a quantitative joint signed
estimate using the actual integer itinerary, not componentwise
negativity or a sharper absolute-norm bound. No such estimate is held.

These are separate mathematical operations sharing the same integral
premise, not mutually independent exclusions. The new block and dual
constructions do not fill their open quantitative steps.

The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/ideal_relation/integer_valued_carrier|division
test]] does close a height-side link: the balanced spread obeys
\(W\le A-K\), and actual positive odd integer states give
\(A<7K/4\). With qualified L328, every marked integer coordinate
and every embedding has absolute value below \(g^{7/16}\) for
\(K\ge32768\). No new period floor or finite exclusion is used.
This gives the polynomial consumer above, while leaving its arithmetic
supplier open.

Uniform division on the complete order first has odd denominator at
degree \(eQ>K\); preserving all ideal quotients through divided
differences first costs degree \((e+1)Q\), with the prime and
ramification parameters defined in the linked proof. Marked-witness
division lowers degree but loses a conductor layer on equal quotient
lifts. A global characteristic-polynomial certificate repairs that
transfer, yet its exact norm is \(g^K\) times an integer square,
with coefficient height already as large as \(g/2\) and no useful
zero-norm alternative. None satisfies the required joint degree,
multiplicity, coefficient and nonvanishing test.

The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/ideal_relation/coordinate_polynomial_saturation|affine-coordinate
calculation]] improves exact clearing to
\(g\mathfrak I^{\rm sat}\subseteq\mathfrak I\) in every degree,
where \(B=3I-C\) is the balanced carrier matrix,
\(\mathfrak I=(BX-\beta_*)\), and saturation means vanishing
at the marked point. Its coordinate ring is
\(\mathbb Z[T]/(g(qT-a))\), with \(\gcd(q,a)=1\).
At \(q=1\) it translates integrally to \(\mathbb Z[T]/(gT)\).
All the torsion values are zero; this affine ideal is distinct from
the carrier ideal \(J\). Short linear coordinate zeros already exist
in the qualified tail, but they give no nonzero certificate, and a
torus relation with the determinant margin does not exist on the
integral complement, on qualified L328 for \(A\ge2048\).

The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/ideal_relation/ideal_interpolation_grids|complete-carrier
grid]] supplies a different, nonzero output. For
\(\alpha_i=\gamma_*+i(3-\eta)\), normalized Newton determinant
and full norm are \(h^M\) and \((-\Delta)^M\), respectively,
where \(h=3-\eta\) and \(M=m(m+1)/2\). Thus its exact size
is \(g^M\) on the integral target. The marked point cancels.
The word-retaining power grid fails ordinary factorial division at an
attained integral minus control, so that sign-neutral repair is invalid.
Keeping it undivided retains the rank and cubic degree costs, with
possible zero components on noncoprime cells.
An integer-scalar grid repairs division and nonvanishing, but gives
\((-\Delta)^M R_m^K\) with \(R_m\) a positive integer.
Taking a trace can lose conductor divisibility entirely.

**Post-mortem and retry condition.** The affine and scalar grids retain
the original gcd, global integrality and nonvanishing, but their
quantitative saving is absent. Saturation requires a useful
word-dependent consequence of zero. A new determinant or scalar
operation must retain all components and prove its size saving after
every division and norm cost. Increasing these grids or counting more
coordinate zeros does not supply that missing implication.

The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/ideal_relation/ramified_substitution|ramified-substitution
test]] keeps the actual integral power-basis lift. In
\(R=\mathbb Z[\eta]\), let \(S=T^K-2^A\), \(h=3-\eta\),
\(a_i=\rho_i/\Delta\), and
\(B_i=(3-T)\Gamma_i-a_iS\) for consecutive ordered cuts.
Put \(\beta_i=B_i(\eta)\). On \(q=1\), every \(\Gamma_i\)
has integer coefficients.
For \(p=2,3\), substitution by \(F_p=3-(3-T)^p\) defines
\(\delta_p(P)=(P(\eta)^p-P(F_p(\eta)))/p\) on canonical
representatives. This is an integral operation, not a ring endomorphism.
Its reduction error gives
\[
 \delta_p(\beta_i)\in(h^2)
       \quad\Longleftrightarrow\quad g\mid a_iK
       \qquad(q=1).
\]
At the positive minimum the qualified tail bound gives \(0<a_0K<g\).
Thus the hoped-for extra conductor layer fails on that tail.
A unital endomorphism sending \(h\) into \(h^2\mathcal O\)
would itself require \(|\Delta|\mid K\).

Two consecutive cuts cancel the error exactly:
\[
 X_p=a_1\delta_p(\beta_0)-a_0\delta_p(\beta_1)=h^pZ_p,
 \qquad N(X_p)=(-\Delta)^pN(Z_p),\quad Z_p\in R.
\]
The quadratic residual is negative at the positive real embedding.
This gives a nonzero full norm when \(\gcd(K,A)=1\);
other cells retain a zero-component obligation. The proved quadratic
height bound pays \(2\log g\) plus an order-\(K^2\) term.
These power-basis lifts do not inherit the balanced-coordinate
height bound without a separately charged conversion.

**Post-mortem.** The ordered-cut repair preserves unit forcing and
restores multiplicity, but its complete norm still lacks a size saving.
A retry needs simultaneous cancellation over all embeddings, a useful
consequence of the remaining zeros, or a different scalar transfer with
proved original-modulus divisibility. Neither formal ramification nor
one nonzero real component supplies that quantitative link.

The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/ideal_relation/contracting_substitution/_index|contracting
rational substitution]] tests the specific repair
\(F=(\eta^2+9)/(2\eta)\). It satisfies
\(3-F=-h^2/(2\eta)\) and contracts every complex root radius
when \(\Delta>0\). Consecutive cuts again give
\(X=h^2Z\), now with \(Z\in R[1/2]\), retaining the
original conductor. Exact valuations yield
\(v_2N(Y_i)=-(K-1)(K+A)\) for the unpaired residual.
On the coprime integral tail \(K\ge32768\), qualified L328
gives \(v_2N(X)<-K^2\). This also proves nonvanishing there;
noncoprime cells retain their separate obligation.
If the reduced norm denominator is \(2^d\), its numerator is
divisible by \(\Delta^2\), so the needed comparison is
\(0<|N(X)|<\Delta^2/2^d\), with \(d>K^2\) on that tail.
The complex contraction alone does not supply this joint saving.
The repair moves the cost to 2 rather than eliminating it; a retry
must price both kinds of absolute value or cancel denominators first.

The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/ideal_relation/all_cut_cancellation/_index|all-cut
repair]] performs that cancellation. An integer relation
\(\sum_i\lambda_iB_i=c(T-3)\) gives
\(X=\sum_i\lambda_i\beta_i^2+ch^2=h^2Z\) in the integral
order on \(q=1\). Its primitive coefficient direction is unique
on full cut rank; the global integral lift supplies a common factor
\(\Delta\) in its maximal minors, with the remaining coefficient
quotient explicit. But \(2^{K(K-1)}\mid N(X)\), so a nonzero
raw norm is already larger than \(\Delta^2\) for \(K\ge5\)
and \(A<2K\). Dividing out powers of 2 is legal and retains
\(\Delta^2\)-divisibility. This failure of the raw comparison
does not refute that normalized estimate.

Rank loss forces \(c=0\) and a zero full norm in the degree-one
construction. A common-factor replacement
\(\sum_i\lambda_iB_i=c(T-3)f(T)\), where
\(f=\gcd(B_0,S)\), together with an explicitly charged quadratic
scale, constructs a nonzero full norm for every nonconstant word.
It selects no conductor component. Writing \(v=v_2(c)\), its
normalized integer is \(J_L=N(X_L)/2^{Kv}\), divisible by
\(\Delta^2\) on \(q=1\). Its separated absolute-value majorant
\(U_L\) satisfies
\(U_L/2^{Kv}\ge\operatorname{odd}(|c|)^K|N(Q_f)|\ge1\),
where \(N(Q_f)\) is a nonzero odd integer. It therefore cannot
prove the required \(|N(Z_L)|/2^{Kv}<1\).
The repair closes its own zero-component obligation but not its size
estimate. A useful retry must exploit cancellation between the actual
summands or change the scalar operation; no such quantitative supplier
is established. The exact integral complement is unchanged.

The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/ideal_relation/scalar_shift_moments/_index|scalar-shift
test]] varies the constant before taking that norm:
\(X_b=\sum_i\lambda_i\beta_i^2+bh^2=h^2(\Upsilon+b)\).
Its complete norm is an integer polynomial in \(b\), of degree
\(K\) and leading coefficient \(\Delta^2\). On \(q=1\),
every coefficient retains \(\Delta^2\), and dyadic normalization
preserves that divisibility. A unit shift makes every component nonzero
at every rank. On coprime \((K,A)\) cells the nonconstant coefficient
valuations give an exact ceiling and an integer carry polynomial.
They supply no signed norm estimate. For the positive denominator-5
word \((1,2,2)\), the exact minimum over all integer shifts is
\(33/25\) after division by \(\Delta^2\), attained at zero;
the centered shift of maximal valuation gives \(127/25\).
Maximizing the dyadic valuation need not optimize the norm. This control
is not a denominator-one survivor, and noncoprime cells are retained.

The same account tests a different scalar transfer:
\(N_\lambda=\sum_i\lambda_iB_i(3)^2
=\Delta^2\sum_i\lambda_i a_i^2\), which takes no full norm.
The fixed all-cut direction's proposed normalized bound below one
fails at the positive primitive word \((3,1,1)\), whose normalized
moment is \(27/5\). Enlarging to every integer relation
\(\lambda\cdot a=0\) has an exact image. For
\(a_i=p_i/q\), \(\gcd_i p_i=1\), and
\(d=\gcd_{i<j}|p_ip_j(p_j-p_i)|>0\), the minimum nonzero
absolute normalized moment is \(\operatorname{odd}(d)/q^2\).
For odd \(K\), \(d=\gcd_i|p_i-p_0|\); if the exponent
differences have gcd one, this minimum is exactly \(1/q^2\).
Thus the optimized strict inequality on that class is the original
denominator test, with value one on \(q=1\), rather than an easier
supplier. Constant states and even-period exceptions are explicit.

**Post-mortem.** The scalar shift repairs its own rank interface but
does not turn integer carries into a quantitative saving. Direct moments
remove the norm rank cost, but their fixed-direction bound fails and
complete relation optimization gives no new positive-integral estimate.
A retry needs a signed bound from the actual unit-forcing rows or another
operation; a larger scalar search or unrestricted lattice optimization
is not a new sketch with an easier hardest link. No new class is excluded.

The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/ideal_relation/conductor_local_integrality|coprime-denominator
control]] has \(q>1\), \(\gcd(g,q)=1\), and
\(\log_2g=A-O(A^{\log9/\log72})\). Its primitive positive
rational words are integral at every original-conductor prime, at every
precision, but not globally integral. They are outside \(\Omega\).
A retry must therefore exploit the actual global integral lift before
localizing, construct a polynomial meeting the displayed consumer, or
prove another quantitative supplier. Neither better positive height
alone nor replacing global integrality by this localization repairs the
tested constructions. These controls add no structural exclusion.

## F. Integer tails and periodic carry matching

The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/periodic_integer_tail/_index|integer-tail
construction]] changes the operation to a smaller origin in the entire
cycle basin. Its least member need not be periodic. Write its actual
word as \(Pu^\infty\), and retain \(w=Pu^r\), including every
odd step in \(P\). If a length-\(N\), count-\(O+2\) word
has \(t=(C_v-C_w)/3^O\in\mathbb Z_{\ge0}\), deleting a
head \(h\) with two ones gives
\[
 y=(n-t+C_h)/2^{|h|}\in\mathbb Z,\qquad
 0<y\le n/4+5/4<n.
\]
The complete endpoint equation forces every parity of the shorter
word. The positive endpoint forces positivity. This is a held consumer,
not a source-dependent existence theorem for \(v\).

**Deciding attempted supplier.** Use the contracting cycle multiplier
\(3^K/2^A<1\) to stabilize the signed carry during repeated
retiming templates, then match its insertion phases. The complete
backward guard actually gives
\(2^{\min(a_j,b_j)}\mid R_j\), using order and every inserted
charge. It repairs the missing normalized lattice, with an explicit
dyadic scale for negative shifts.

**Exact outcome.** For a repeated literal same-cell template, the
scaled integer carry satisfies
\(2^A Z_{s+1}=3^K Z_s-B'\). With
\(X_s=\Delta Z_s+B'\),
\[
 2^{rA}X_r=3^{rK}X_0,
 \qquad X_r\ne0\Longrightarrow rK\le v_3(|X_r|).
\]
A fixed finite suffix fixes \(X_r\), so lengthening the repeated
block eventually makes its nonzero boundary impossible. If the defect
vanishes, the block was stationary already. The source's integral
fixed point makes the candidate fixed point integral exactly when
\(\Delta\mid C_V\), at the full original conductor. Such
candidate periods are actual cycles; paired periods after the deleted
head can be removed without changing either initial seed or the gain.
An unbounded moving boundary can escape the finite bound, but its
height and valuation are then unpaid.

There is a separate actual-source restriction. Any equal-count joining
tail that is shorter by \(\ell\) changes the convergent clock
\(\delta=s-2o\) by \(-\ell\). The full trajectory of 27
has \(\delta=-12\), while every smaller positive seed has
\(\delta\ge0\). Thus 27 has no smaller equal-count shorter
join at any horizon, although it does have the ordinary join to 23.
This control has a trivial eventual cycle; it is not an inhabitant
of the nontrivial least-basin domain. It prevents substituting generic
eventual periodicity or arbitrary descent for the restricted supplier.

**Post-mortem and next discrimination.** The lattice interface is
proved, but periodic contraction does not supply a phase match.
Unbounded repetition of fixed templates gives either the finite ternary
test or removable stationary loops. An adaptive signed return still
needs a bound on its real boundary defect and its sign; a count-changing
joining tail must retain its own complete denominator \(3^{|v|_1}\).
The latter remains a possible relaxation of the construction, not an
established easier theorem. No new integral class is excluded.

The whole least-basin supplier has no logical slack: its universal
exclusion is equivalent to L526, vacuously true when there are no
nontrivial basins. The specific two-insertion construction has
operational restrictions that can be changed; they do not make the
unrestricted supplier a weaker mathematical target. This attack moves
the lattice interface, not that hardest exclusion link.

### Adaptive count-changing joins

The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/adaptive_run_joins/_index|adaptive
run construction]] supplies actual unequal-count words. For an odd run
start, write \(x+1=2^d3^q m\), \(h=d+q\), and
\(J(x)+1=2^{h-1}m\). The next odd start is
\(x'=(3^h m-1)/2^e\). At \(e\ge2\), \(J(x)<x\)
is an actual joining seed with word \(1^{h-1}01\,0^{e-2}\).
At \(e=1\), however, \(J(x')=3T^{h+1}(J(x))\).
The normalized edge is not a shortcut trajectory.

**Deciding adaptive supplier.** Choose successive actual events and
measured valuations so that one joining seed is below the original basin
minimum, after paying every earlier affine block. On the prefix
\(1^a0\,1^b00\,1^c00\), the supplied seed is
\[
 y=\frac{3^{a+b-1}n+3^{a+b-1}+2^a3^{b-1}-3\,2^{a+b+1}}
          {2^{a+b+3}}.
\]
The complete denominator and word are proved. Its gain holds for
\(a+b\le7\) and reverses for \(a+b\ge8\); the final run \(c\)
cannot change it. Appending a third event gives a different actual seed
with multiplier \(3^{a+b+c-1}/2^{a+b+c+5}\). Its gain holds through
\(a+b+c=11\), with a complete 81-residue check for the last two
counts, and reverses at 12. The actual source 61167 has the failed
candidate 65319 and then the successful third-event candidate 55113,
before its displayed source prefix itself descends.

**Threading test.** Every single-zero normalized endpoint \(J(x')\)
is a positive multiple of three. Its only ancestors are successive
doublings. The exact formula shows that \(J(x)\) is none of them,
so \(T^s(J(x))\ne J(x')\) for every \(s\ge0\).
This is an exact failure of the proposed threading, not a search limit.
Actual prefixes \(n_r=6\,8^r-5\) have \(r\) expanding single-zero
blocks. Thus the local laws alone give no uniform bound on the unpaid
prefix. Separately, every endpoint before the first descent of 27 to
23 is disjoint from all smaller positive trajectories; generic eventual
periodicity supplies no earlier join there.

**Whole-conductor test.** The normalized affine permutation retains
all carries, but has arbitrarily negative adjusted counts and clocks:
\(x=16\,3^{Q-1}-3\) gives \((1-Q,3-Q)\) for every \(Q\ge2\).
On a closed source word, put \(s_0=2^{q_0-1}/3^{q_0}\). The full map
has multiplier \(3^K/2^A\) and additive term
\(s_0(C+\Delta)/2^A\), so
\[
 \gcd\bigl(\Delta,2^{q_0}(C+\Delta)\bigr)
                      =\gcd(\Delta,C).
\]
This clears the complete carry and preserves exactly the original
conductor condition. No smaller arithmetic complexity follows. The
positive forcing-five cycle with basin minimum 23 also has only
single-zero returns and multiplier \(27/32\); it refutes a
forcing-uniform gain theorem from these laws alone, while remaining
outside the unit-forcing integral domain.

**Post-mortem and gap.** Later events can repair particular failed
gains, but terminal-run extension cannot. Actual words cannot thread
the normalized single-zero edges, and closing the affine permutation
provides no independent conductor relation. The missing step is a
unit-forcing, complete-prefix estimate or a changed endpoint construction
on every remaining least basin. All single-zero cyclic tails and all
prefixes whose available joins stay above the original seed remain
unresolved; the normalized permutation is not a new integer cycle.
No hardest exclusion link or integral complement has moved.

## G. Paired parity conductors

**Attempted whole link.** On the hypothetical nontrivial positive
integral source domain, transport the original complete content
\(g=D=2^A-3^K\) to \(E=2^A-3^{A-K}\), or make the
complementary fixed point integral. The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/paired_parity_conductors/_index|paired
account]] constructs every rotated carry and the two consumers.
The universal transfer has no logical slack: it is equivalent to
L526 on the held exclusions, not an easier replacement target.

**Held consumer.** With \(t=2K-A>0\),
\(\gcd(D,E)=\gcd(D,3^t-1)\). The qualified L328 input
gives \(D>3^t-1\) for \(A\ge512\). The complete smaller
remainder reduces by monotonicity to 320 exact comparisons at
\(A=\operatorname{bitlength}(3^K)\), \(3\le K\le322\),
all strict. Thus \(g\mid E\) contradicts \(g=D\) without
a Hercher floor. The stronger proposed \(g\mid h\), with
\(h\) the complementary all-cut carry content, would suffice.
Independently, an integral complement gives paired product
multiplier \((3+1/u)/4\le1\) and forces the trivial cycle.
Both implications are author-recorded; neither supplies its premise.

**Deciding attempts.** Close the paired product; expose integer
membership by shifted rows with constant forcing; then use a
complementary value below 1 to descend its denominator.

**Exact outcomes.** The cleared product's second-conductor residue
vanishes identically, and its original-\(g\) residue is already
zero termwise. The shifted identity \(L+M=4(P-I)\) does not
transport the positive integer solution of \(Lu=\mathbf1\).
The small positive rational control has \(g=5,E=943,h=1\),
including correct-parity positive integer representatives modulo 5
whose unit-forcing row errors do not vanish. A local positive-integer
lift fails already at \(4\mapsto2\), and a sign-free periodic
lift fails on the negative integer 3-cycle.

Reciprocal normalization changes the affine rows to fractional
linear maps and charges the lcm of all complementary numerators.
The control's local denominator decreases from 943 to 65, while
the global denominator exceeds 4160. The closed monodromy keeps
\(E\). Preserving every complementary affine row instead fixes
its unique periodic values. The two-period rational controls retain
almost full contents on both sides but lose more than \(2^{A/2}\)
of the original gcd; small denominators are no substitute for 1.

**Post-mortem and remaining gap.** The paired objects and consumer
are complete. The attempted arithmetic operations do not use exact
positive integer closure in a way that produces another conductor
condition or a smaller admissible cycle. An itinerary-changing
descent would need its invariant class and complete denominator
cost; no such construction is supplied. Reweighting product closure,
reducing one coordinate, or allowing a small untracked cofactor
cannot repair the demonstrated failures. The hardest link and
integral complement remain unchanged.

## Combined conclusion and next discrimination

The positive integral block-cone class is a fully proved author-level
consumer with no source floor. The bounded-digit intake composes with
the existing support bound, preserving its saturation direction and
all complementary factors. The canonical integer return removes nonunit
loss and closes its qualified size bound, but leaves zero exactly at
integrality. Integral splitting, selected minors and signed conductor
blocks locate their marked-membership, divisibility and joint-estimate
gaps. The qualified integral height bound supplies a polynomial consumer;
uniform, marked and global division still do not construct the certificate
it needs. Degree-independent original-gcd saturation clears only zero
values, while the nonzero integral grids pay the whole conductor size.
Ordered cuts cancel the ramified-substitution error, but the complete
norm retains its conductor power and insufficient simultaneous height.
The rational contracting repair retains a quadratic dyadic denominator
cost. All-cut cancellation removes that denominator and has a repair
for every rank, but its raw norm has quadratic dyadic content and its
normalized separated majorant cannot cross one. The shifted pencil
has an exact integer carry but no signed size bound. Direct quadratic
moments remove the norm rank cost; their complete optimization returns
the denominator test on the stated cells. Joint binary fibers
have an exact marginal transfer, but their
generic scalar norms supply no unit-forcing contraction.
Dual rounding,
the positive-simplex
supplier, automatic three-column extraction and mixed-sign descent
have the precise failures above. Binary coarsening preserves the whole
gcd but permits terminal zero, and its proposed linear extinction-time
bound is still unsupported. None supplies the unrestricted
exact-unit estimate. No strict enlargement of the excluded integral
set is inferred merely by adding another overlapping sufficient class.

The integer-tail transfer in F provides another full-target consumer
and earns its normalized carry lattice. Its periodic fixed-template
supplier fails at the terminal mismatch; stationarity requires another
whole-conductor integral cycle and gives removable loops. Its shorter
equal-count tails are a genuine restriction, as the all-horizon control
at 27 shows. The hardest whole-domain link has not been proved or
reduced to a known easier estimate. Adaptive count-changing joins
supply complete local words and two- and three-event gain families,
but no uniform whole-prefix supplier. Their single-zero threading is
impossible, their adjusted exponents can be arbitrarily negative, and
their full monodromy retains exactly the original gcd. A new unit-forcing
boundary estimate or actual endpoint construction remains necessary.
Merely changing coordinates or increasing a repetition length does
not fill that gap. The alternatives A--E retain their
precise consumers and failures, with every rank, run, height and
conductor component still charged. L526 remains open.

The paired alternative G closes its exact common-conductor consumer,
including the finite remainder without a period floor. Its supplier
remains an equivalent whole-target assertion. The rational controls
and failed local, product and reciprocal lifts locate the missing
positive-integer operation; they do not exclude a new integral case
or make that operation more tractable by themselves.

The structured-window interface strengthens the already held repeated-factor
consumer and makes the rank-partition costs explicit. Its rational closed
controls and nonclosing integer counterfamily rule out different relaxed
suppliers; their composition supplies no exclusion on the remaining integral
domain. A proposed next test is a finite binary carry-strip boundary
invariant retaining both the integer upper zero boundary and the periodic
time seam. It must recover exact unit rows and produce arithmetic beyond
the ordinary conductor. No such extra invariant is supplied here, and
neither L526 nor its exact surviving complement is resolved by naming it.
