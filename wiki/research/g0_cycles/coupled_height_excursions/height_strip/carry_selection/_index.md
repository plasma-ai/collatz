---
name: research/g0_cycles/coupled_height_excursions/height_strip/carry_selection
desc: "Full signed cyclic carries preserve the target problem; nonnegative carries, source-flow rounding and separate-prime choices have exact limited obstructions."
tags: []
sources: []
created: 2026-10-27T03:11:31Z
updated: 2026-12-04T02:00:45Z
---

# research/g0_cycles/coupled_height_excursions/height_strip/carry_selection

[[research/g0_cycles/coupled_height_excursions/height_strip/_index|..]]

[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/evidence/_index|evidence/]]: Exact signed-carry and source-graph checks, full-conductor counterexamples, twisted seams and size, parity and conjugation tests.

[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/flow_rounding|flow_rounding]]: The complete integer strip has a fractional extreme source flow; component structure, signed flows and value costs do not provide the missing target.

[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/_index|forcing_rectification/]]: Source-built branch and ordinary-orbit constructions retain the open unit supplier and the exact obstruction to attached literal repairs.

[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/full_m_transfer|full_m_transfer]]: Twisted source signs and periodic target heights isolate the full ordinary-source gap; cofactor, size, parity and negative-multiplier repairs retain exact limits.

[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/_index|integer_transport/]]: Integer carry transport, exact endpoint selection and joint-path rigidity, with source-conditioned unit target acceptance still open.

[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/near_sources|near_sources]]: Nineteen exact ordinary-sum rational controls isolate the missing unit difference coordinate and refute unconstrained primewise gluing.

[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/_index|unit_weighted_counts/]]: Exact interior target weights and complementary integer path counts, with the unit nonzero or reversal-exclusion step still open.

***

## The target and the complete carry equation

For one primitive positive ordinary unit source of length 2t and
total exponent 2a, the open input is a closed integer height choice

$$0\le q_i\le H_i,\qquad q_t=q_0,\qquad
v_i=\alpha_i+q_{i+1}-q_i\ge1$$

such that

$$D\mid N(q),\qquad D=2^a-3^t,\qquad
N(q)=\sum_i c_i2^{q_i},\qquad
c_i=3^{t-1-i}2^{\sum_{j<i}\alpha_j}.$$

The [strip consumer](../../../../../theory/g0_cycles/L2123_dyadic_strip_target_consumer/_index.md)
then gives an ordinary positive literal target. L2111 supplies
changed values, primitive period below 2t and exclusion of 1.
The strip supplier is sufficient for the original selector; a
converse placing some half-cell target in this strip is unproved.

The maximum path supplies a useful reference without imposing an
upper bound on the target. Write P,Q for the two normalized source
coordinates, S=P+Q, U=P-Q and B=max(P,Q). At positive odd forcing d,
let b be the forcing term of the larger coordinate and set

$$C_i=2^{\alpha_i}B_{i+1}-3B_i-b_i\ge0.$$

For the target R_i=2^{q_i}y_i, keep the signed carry k=B-R and the
complete error E_i=b_i+C_i-d2^{q_i}.
[[theory/g0_cycles/L2130_signed_cyclic_carry_identity/_index|L2130]]
proves

$$2^{\alpha_i}k_{i+1}=3k_i+E_i,\qquad
Dk_0=\sum_i c_iE_i=DB_0-dN(q),$$

$$B_i-S_i<k_i<B_i.$$

For an ordinary source, k_0 is integral exactly when the target is
ordinary. At unit forcing the condition is D dividing N(q).
The formula is an exact consumer of a selected q, not a theorem
selecting one. If k is selected independently, the valuation
condition nu_2(B_i-k_i)=q_i must also hold; ordinary carries and a
linear closing equation alone do not supply literal forcing.

## Which sign restrictions fail

Requiring E_i>=0 is stronger than requiring k_i>=0. Requiring
k_i>=0 would restrict all target phases to R_i<=B_i, although the
proved interval is the larger 0<R_i<S_i. Complete enumeration of
the retained examples gives the following counts of height lifts;
different lifts may define the same literal word.

| ordinary forcing | admissible lifts | integral lifts | integral lifts with every E>=0 | integral lifts with every k>=0 |
|---|---:|---:|---:|---:|
| 47, cut 4 | 312 | 7 | 3 | 7 |
| 103427 | 24 | 6 | 0 | 4 |
| 2617 | 132 | 16 | 3 | 12 |
| 5063 | 48 | 1 | 0 | 0 |

The forcing-103427 source in the
[[research/g0_cycles/coupled_height_excursions/height_strip/maximum_selector|maximum-selector analysis]]
has, for q=(0,0,0,0,0,1),

```text
E=(297360,0,0,7670,103427,-86199),
k=(244944,129024,193536,290304,439291,355325),
sum c_i E_i=72258480=295*244944.
```

Thus a negative local error is compatible with positive cyclic
carries. All six integral lifts have a negative local error.

The stronger repair allowing signed errors but nonnegative carries
also fails at general forcing.
[[theory/g0_cycles/L2131_nonnegative_carry_sufficiency/_index|L2131]]
has a primitive ordinary forcing-5063 source with exactly one
integral lift. Its carries are

$$k=(719,-1453,-2304,-1728,-2592,-3888,-1043).$$

All seven target phases remain in the full positive strip. A
4-by-4-by-3 residue table proves uniqueness; there is no other lift
or source cut restoring nonnegative carries. This refutes the
stated general-forcing restriction, while leaving its unit-source
specialization open. It is a reason to retain signed carries, not
a counterexample to the original selector.

Another sufficient restriction is q_i<=H_i-1 whenever H_i>0,
with q_i=0 at H_i=0. The forcing of S/2-R is then nonnegative,
and positive somewhere when H is nonconstant. Its periodic
solution is positive everywhere, so R_i<S_i/2. There are two
such integral lifts at forcing 47 and none in the other three
displayed strips. This sufficient way to put a target below the
source average is not complete at general forcing.

## Two global repairs and their exact limits

The [flow analysis](flow_rounding.md) keeps every ordinary state
in the strip and both complete source paths. Their half-weight
average is an extreme fractional normalized circulation.
[[theory/g0_cycles/L2133_normalized_source_flow_obstruction/_index|L2133]]
proves that a target loop would lie in another component. Signed
path multiplicities lose positivity, and positive linear value
minimization fails on the forcing-5063 example. None constructs
the required target component at unit forcing.

The [near-source analysis](near_sources.md) tests a different
arithmetic repair: solve the target congruence separately at each
prime dividing D, then combine the legal choices. The refutation
of L2132 uses an actual strip with 24 solutions modulo 5 and four
modulo 59, but no common solution. At unit forcing it has ordinary S and
nonordinary U. Multiplying by 1753 makes both coordinates ordinary
at changed forcing and preserves the obstruction. The missing
ordinary unit U remains available to a stronger compatibility
argument; no general CRT impossibility is claimed.

## Remaining proof obligations

The [full-conductor analysis](full_m_transfer.md) distinguishes
antiperiodic source signs from periodic target choices and states
the same-source implication explicitly. L2134 refutes size plus
a proper M-cofactor as its substitute. Exact product, half-swap
parity and odd-period negative-multiplier tests leave the missing
ordinary unit-source supplier open.

The end-to-end sketch retains four separate standings:

1. **Proved:** normalized coordinates and full source closure give
   actual ordinary complementary strip paths, with a source two-cycle.
2. **Proved:** a compatible integral cyclic carry, equivalently a
   legal q with D dividing N(q), gives a positive literal target.
3. **Open:** derive that carry from this particular ordinary unit
   source. The signed-carry identity, flow relaxation and separate
   congruence solutions do not supply it.
4. **Proved conditional consumer:** L2111 turns the supplied target
   into the required primitive-period decrease and excludes 1.

No new unit-specific construction of the carry follows from these
tests. A repair must use full ordinary unit S and U to construct a
target beyond the source component, or establish compatibility of
the constrained choices by another argument. The boundary
orientation problem L2126, especially its zero seam defect, and
the distributed literal-Y edit remain separate open alternatives.
The failures above do not prove this global link unrepairable.

The [evidence](evidence/_index.md) retains every input needed for
these claims. All proofs and refutations here are author-recorded;
no independent strength classification or keystone standing follows.
