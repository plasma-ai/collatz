---
name: research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/bounded_depth_sat
desc: |
  Editable proof sketch for bounded-depth SAT on global CARRY. L873
  identifies the target; actual pd bases carry a future floor, L876
  adds bounded-shadow bases when growth is linear, and L874 consumes
  positive-density positional returns. Exact overlap and shadow-rounding
  tests retain the missing infinite forcing; no SAT exclusion is proved.
tags: []
sources: []
created: 2026-10-20T23:14:52Z
updated: 2026-10-21T02:13:55Z
---

# research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/bounded_depth_sat

[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/_index|..]]

[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/bounded_depth_sat/actual_configuration|actual_configuration]]: On one hypothetical bounded-depth divergent orbit, future minima give
cofinal odd pd bases with a relative floor on all future values, and
linear growth gives linear-floor bases of positive lower density with
bounded shadow error. F3 has a vanishing boundary at a moving horizon.
The missing positional forcing and DRS obligations remain explicit.

[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/bounded_depth_sat/evidence/_index|evidence/]]: Exact finite controls for the bounded-depth SAT sketch: convergent
completion, capped words, carries and F3, mass tails and floor
windows, parity spacings, leading-prefix overlap, real-shadow
rounding, and capped inverse mass. No finite control proves a
divergent-orbit exclusion.

[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/bounded_depth_sat/failed_constructions|failed_constructions]]: Scoped post-mortems for attempted SAT forcing: the wrong pd statistic,
block forcing, pinning, the bare telescope, two-sided congruences,
real-error confinement, the exact phase/parity overlap boundary,
shadow rounding, a potential neutral on P, repetitions, and the
inverse-mass and large-defect attempts. Each records the scope of
the failure.

[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/bounded_depth_sat/proof_map|proof_map]]: Candidate proof chains for the whole bounded-depth SAT exclusion,
with the critical and positive-growth cases separated, exact held
inputs, deciding steps, failed constructions and remaining arithmetic.
No listed chain proves SAT or claims a universally dead route.

[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/bounded_depth_sat/scalar_inputs|scalar_inputs]]: Re-derivation of the scalar inputs of the bounded-depth sketch by
L785's elementary argument: survivor occupancy, total reciprocal mass,
the Kummer Cesaro bound and NT, with an explicit growth constant, the
moving-base telescope F3 and the exact meaning of the carry-column
defect.

[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/bounded_depth_sat/shadow_lattice_coupling|shadow_lattice_coupling]]: Exact leading-prefix/parity overlap, a shadow-rounding consumer at the
actual value threshold, and the signed rounding-defect telescope.
Finite floored realizations and a periodic rational control locate
the missing infinite integer-orbit forcing; SAT remains open.

***

This is the editable argument for the bounded-depth branch of the
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/_index|global
CARRY interface]]. All new arguments are author-recorded by Plasma AI,
tier 0. The target remains open; the results below are inputs to it.

The [[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/bounded_depth_sat/proof_map|proof
map]] lists the candidate chains, their held steps, the deciding
implications actually attempted, and the separate critical and linear
remainders. It is not a claim that every possible proof has been
excluded.

## Target and clocks

Write `z_t=T^t(n)` for the shortcut map, `d_t=v_2(z_t+1)` for the
depth at every time, and `w_t=z_t mod 2` for the parity word. The
interface page writes `x_t` for this `z_t`. Here `x_i` always denotes
successive **odd points**, with `x_(i+1)=(3x_i+1)/2^(v_i)` and
`v_i=v_2(3x_i+1)`. The odd-point depth is `t_i=v_2(x_i+1)`; it is
not the division exponent `v_i`.

> **SAT.** For every finite integer `B>=2`, no positive integer `n`
> has `z_t->infinity` and `d_t<=B` for every `t>=0`.

Equivalently start at an odd member of
`S_B={m>0 odd: every future odd value x has v_2(x+1)<=B}` and exclude
divergence of that one orbit. An eventual cap reduces to this statement
by shifting the base. The case `B=1` follows from the elementary descent
in [[theory/g2_divergence/L542_bounded_depth_occupancy_split/_index|L542(c)]].

[[theory/g2_divergence/L873_bounded_depth_sat_face_identification/_index|L873]]
shows that a full depth cap makes pd times syndetic and that divergence
then forces global NT. Thus SAT is exactly the bounded-depth branch of
`Div(n) and H2_V(n) and NT(n)`, allowing some finite `V`. A cap only
at the H2 checkpoints is not sufficient for the constructions here.
H2 and NT introduce no additional restriction once full survival and
divergence are imposed.

**Composition.** SAT plus a separate exclusion of the unbounded-depth
branch would remove CARRY. Full L528 would still require CT removal
through L683 (tier 0, export obligations open) with L325(e) (tier 1), or
a separate CT argument. L577(E) supplies the anchor H2 interface only.
This sketch makes none of those other conclusions and consumes no
provisional temporal bridge from another route.

## Argument and held links

1. **Scalar input, complete at author standing.** The
   [[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/bounded_depth_sat/scalar_inputs|scalar-inputs
   page]] re-proves the needed fragments by
   [[theory/g2_divergence/L785_bounded_depth_survivor_bounds/_index|L785's
   elementary argument]]: capped parity cylinders give occupancy
   `F_B(j)` in each dyadic interval, total reciprocal mass at most
   `M_B=2^(B+2)-2`, and the Kummer ledger gives
   `limsup avg(s_i-c_i)<=B-log_2(4/3)`. The latter is an upper Cesaro
   bound, not a lower density or a return theorem. No FLOOR premise is
   used. This is author re-derivation, not independent verification.
2. **Actual configuration, complete with limited output.** The
   [[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/bounded_depth_sat/actual_configuration|configuration
   construction]] chooses cofinal actual odd pd times `u` at bounded
   distance from future minima. With `D_B=floor(3(B-2)/2)`, every
   future value satisfies `z_(u+s)>=2^(-D_B)z_u`. A quantitative
   survivor-mass tail makes the entire future logarithmic correction
   tend to zero at these bases. This is a relative value floor; it is
   not a forced long binary pattern or a constant bound on additive
   shadow error. With `g=liminf (log_2 z_t)/t`,
   [[theory/g2_divergence/L876_linear_floor_bases_bounded_shadow/_index|L876]]
   splits the target into a critical case `g=0`, where no linear floor
   exists, and a linear case `g>0`. In the linear case, for each `c` in
   `(0,g)`, the times whose entire future grows at slope `c` have
   positive lower density, and there the future reciprocal sum is
   `O(1/z_u)` and the shadow error is bounded.
3. **F3, complete as an identity with controlled boundary.** At every
   moving odd base `i`,
   \[
    s_i=\sum_{j<h}2^{-j-1}(t_{i+j}+c_{i+j}-1)+2^{-h}s_{i+h}.
   \]
   For `h(i)=ceil(2 log_2(L_i+2))`, the boundary lies between zero
   and `(L_i+h(i))/(L_i+2)^2`, tending to zero along divergence.
   Define `Z_i=L_i-s_i`, `E_i=L_i-t_i+1-c_i`, and
   `l_i=L_(i+1)-L_i`. Then
   `Z_(i+1)=2Z_i+l_i-E_i`; `E_i` counts carry-free columns above the
   depth column, and `E_i=0` exactly on the 00-free binary language.
   These identities do not force an entry to that language.
4. **Infinite positional consumer, complete at author standing.**
   [[theory/g2_divergence/L874_divergent_orbit_positional_sparsity/_index|L874]]
   proves that on every positive divergent orbit, the phases
   `{log_2 x_i}` are uniformly distributed modulo one, uniformly over
   arbitrary moving odd-point windows whose lengths tend to infinity.
   Therefore, for each fixed `K`, visits to `Z_i<=K` or `E_i<=K` have
   zero upper Banach density. The proof uses the actual recurrence
   `theta_(i+1)=theta_i+log_2 3+epsilon_i (mod 1)`,
   `epsilon_i->0`, and a Fourier telescope. It supplies a direct
   consumer on the correct clock for positive-frequency saturation.
5. **Forcing or DRS, open.** Nothing
   above forces positive upper Banach density of bounded `E` or `Z`.
   If that forcing fails, L874 locates the remaining case: both
   quantities grow without bound in uniform density. The signed ledger
   still allows their cancellation. No DRS inequality charging that
   case against a finite budget has been proved. The
   [[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/bounded_depth_sat/failed_constructions|post-mortems]]
   locate the failures of the supplied constructions. Finite realizers
   with large defects do not disprove an infinite forcing theorem, and
   independence of leading and parity prefixes ends when their total
   precision exceeds the bit length. No reduction has made the hardest
   remaining link more tractable, but no universal obstruction to
   growing-precision coupling is proved either.

Items 2 and 3 give precise pieces of the open F2/F3 request in
[[theory/g2_divergence/L396_carry_deep_sat_reduction/_index|L396]]. They
are not a proof of its unspecified forced-structure package. In
particular the value floor is consumable as an inequality but does
not imply positional entry. The survivor gate's undefined `R_S`,
`Q_S`, and "both fences" are not premises.

## Threshold and positional recurrence

The consumers below have different hypotheses. None supplies its own
recurrence or forcing.

**Parity-cylinder consumer.** On a divergent orbit, two occurrences of
the same `m`-letter parity factor have distinct values congruent
modulo `2^m`. Therefore

\[
 2^m\le |z_t-z_{t'}|<\max(z_t,z_{t'}).
\]

A contradiction requires recurrence with
`m>log_2 max(z_t,z_(t'))`. This threshold moves with the actual values.
The growth ceiling
`log_2 z_N<=log_2 n+gamma_B N+C_B`, where
`gamma_B=B log_2(3)/(B+1)-1`, instead gives distinct factors while
values remain below `2^m`. It gives the
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/escape_time_complexity_floor/_index|linear
escape-time complexity floor]], not the required recurrence. That
floor leaves many zero-entropy words as well as positive-entropy words.

**Positional-language consumer.** L874 requires, for some fixed `K`,
`eta>0` and moving windows `[r_j,r_j+N_j)` with `N_j->infinity`,

\[
 \#\{r_j\le i<r_j+N_j:E_i\le K\}\ge\eta N_j,
\]

or the same inequality with `Z_i`. This alone contradicts divergence;
no additional tripling-DFA transfer is needed. An infinite set of
returns with vanishing density, a small count of zeros at independently
chosen values, or the scalar Cesaro upper bound does not meet this
condition. The cofinal pd bases in item 2 are not known to have such
frequency or such defects.

**Shadow-rounding consumer.** The
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/bounded_depth_sat/shadow_lattice_coupling|shadow-lattice
argument]] proves that if the actual shadow `r_(u+s)` stays within a
fixed distance `delta<1/5` of integers for `0<=s<=m`, then
`2^m<=z_u+r_u+delta`. At an L876 linear-floor base, `r_u<=C_c`, so
a window with `m>log_2(z_u+C_c+delta)` would contradict the orbit.
The same pinning bound holds on a window where the nearest-integer
rounding defect vanishes at every step. A bounded shadow error,
positive frequency of the bases, and isolated visits near integers
do not supply such a window. The attempted weighted defect budget
does not bound its nonzero events.

The stronger form of the remaining ledger problem is therefore to
exclude the simultaneous large-defect regime on the actual capped
orbit. Naming that regime does not solve it. Any proposed DRS estimate
must state its charged events, the count on this same orbit, and its
endpoint terms; the telescope by itself supplies none of these.

## Tests that changed the argument

The [[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/bounded_depth_sat/failed_constructions|post-mortems]]
record the exact failures and reopening conditions. In particular:

- At `B=2`, NT forces arbitrarily late `PPP`, with `P=110`. The
  uniformly supercritical code `{PPPQ,PPPQPPQ}`, `Q=10`, avoids
  `PPPP`. It refutes that next forcing inference from word-level
  growth alone, not every positional approach.
- Depth-preserving convergent completion realizes every finite capped
  word. It bars a consumer of that word alone, not a value-dependent
  or whole-orbit argument.
- The proposed two-sided congruence counts the same spacing twice:
  the central `3^k 2^b` divisibility is the affine transport of a
  length-`a+b` forward cylinder. It gives no additional height gain.
- The real shadow has a sublinear additive error at the cofinal pd
  bases. This does not establish short-interval confinement. A bound
  `r_u>1` cannot decide the missing upper bound.
- Leading length `k` and parity length `m` are independent coordinates
  only when `k+m<=L`. Once they overlap, most pairs are impossible,
  even when `m<L`. The tested phase-interval bound nevertheless leaves
  finite capped floored integer realizers. It has not supplied an
  infinite arithmetic forcing theorem.
- At `B=2`, the potential `log_2(x+5)+v_2(x+5)log_2(9/8)/3` is constant
  on every block `P`. It grows only at two-adic returns to `-7` or
  `-10`, and its balance is the supercritical inequality in other
  coordinates. It neither descends on all survivors nor bounds those
  returns.
- The tested single-repetition argument gives a pinning threshold.
  No extra gain from the subspace theorem is established, and no
  obstruction to every possible Diophantine argument is asserted.
- A bounded shadow error is not confinement of `{r}` to a short
  interval. At `B=2`, the real-tail controls `P^infinity`,
  `PPPQ P^infinity` and `PPPZ P^infinity` give fractional parts
  zero, `0.404...` and `0.511...`. No such arrangement is forced
  on an actual divergent orbit, and convergence along long `P`
  blocks would require control of their terminal shadows.
- Rounding the actual shadow gives a new conditional integer
  comparison. Its exact defect telescope has signed, vanishing
  weights. A periodic rational control has bounded shadow, positive
  product growth, and nonzero rounding defects of density `5/11`;
  it is not a positive integer orbit.
- Capped inverse trees need not amplify reciprocal mass. At a root
  of depth exactly `B` and residue 2 modulo 3, the allowed odd
  predecessors have total mass less than the root's mass. An
  unbounded family in `S_2` realizes this loss. One-generation side
  branches along a divergent orbit are already summable, so they
  cannot contradict L785's finite mass.
- [[theory/g2_divergence/L875_joint_prefix_survivor_completion/_index|L875]]
  realizes any fixed capped parity prefix and any fixed leading prefix
  jointly on infinitely many convergent survivors. Thus `S_B` itself
  is not a thin leading-prefix language. It also rules out universal
  descent of logarithmic height corrected by a bounded continuous
  function of phase and parity state, as proved in the post-mortems.
  Its explicit growing return family also rules out an arbitrary
  correction depending only on total zero count: the same zero count
  occurs before and after a strict three-step height increase.

No finite convergent control or arbitrary parity stream is represented
as a counterexample on one divergent positive orbit. No obstruction
above closes all possible constructions of F2/F3.

## Exact remaining link

The [[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/bounded_depth_sat/failed_constructions|failed
constructions]] do not close the growing-precision route. The
independence proof ends at `k+m=L`, and increasing either precision
can cross that boundary. The tested phase-interval argument loses
the infinite integer condition, while the potential neutral on `P`
does not bound refueling. Shadow rounding gives an exact integer
consumer, but its signed weighted budget does not force the long
defect-free window the consumer needs. The alternative inverse-tree
argument has not converted the future floor into a lower bound on
new disjoint ancestral mass.

The configuration link has advanced through L876 in the linear case.
The hard forcing/DRS link has not been proved or reduced to an easier
one: SAT remains open in both the critical case `g=0` and the linear
case `g>0`. No concrete method supplied here forces a consumable
return on the same orbit. The following possible inputs describe the
unresolved arithmetic, not a replacement sketch claimed to be more
tractable:

- **Real and two-adic values of one series.** At every base the future
  word gives one series `sum 2^(e_j)/3^(j+1)`. It converges in the reals
  to the shadow error `r_u>0`, and in the two-adic integers to `-z_u`.
  For an eventually periodic word the two sums agree. A theorem that they
  agree whenever the two-adic sum is a rational integer would prove SAT
  at once, since `r_u>0>-z_u`. It follows from
  [[../library/lagarias_1985_generalizations/_index|the periodicity
  conjecture posed in Lagarias's 1985 survey]], restricted to capped
  supercritical words; no proof of that restricted agreement is
  established here. The reverse transfer, from the real
  value to the two-adic one, is exactly the step at which
  [[research/spine_potential/g2_prime_top_density_kill_l528/routes/lopez_stoll_criticality_import/_index|the
  López–Stoll import route]] found the manuscript's proof broken, with
  aperiodic supercritical words whose real value is rational.
- **An estimate on overlapping coordinates.** The integer digits of
  `3^k z_u+c` that become low digits after division decide the future
  itinerary. An estimate on these digits would have to imply a stated
  consumer, such as L874's positive-frequency bounded defects, the
  shadow-rounding threshold, or a direct DRS contradiction. An unspecified
  averaged digit law is not yet such an estimate, and overlap alone is
  not a forcing proof.
- **The critical case.** At `g=0` the parity density along a
  subsequence of times tends to `log 2/log 3`, and no linear floor
  exists. A separate argument would remove this case; none is known.

None of these inputs is established here. Fixed capped words and fixed
leading prefixes admit convergent completions, and strongly floored
finite words have integer realizers even with phase precision of order
`1/n` and overlapping coordinates. Those are finite statements. They
do not realize a specified infinite floored word at one fixed positive
integer, or prove that an infinite overlap argument is impossible.
No further enlargement of these finite counts is proposed as a way
to settle the missing link.

The contribution interface to the global CARRY argument is presently
conditional: L873 identifies the whole branch; the configuration and
F3 hold there; L874 consumes a specified positive-frequency positional
return; the return or DRS contradiction remains open. The global
interface carries composition with DEEP and CT. No SAT exclusion is
available for that composition.
