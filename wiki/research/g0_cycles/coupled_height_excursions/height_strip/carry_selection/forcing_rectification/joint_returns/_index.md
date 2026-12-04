---
name: research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/joint_returns
desc: "Both exact source returns remain necessary after quotient, conservative-sum and midpoint repairs."
tags: []
sources: []
created: 2026-10-28T16:58:29Z
updated: 2026-10-28T16:59:30Z
---

# research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/joint_returns

[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/_index|..]]

[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/joint_returns/evidence/_index|evidence/]]: Reconstruct all finite quotient, seam, correction and signed controls from exact inputs.

[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/joint_returns/sum_repairs|sum_repairs]]: Exact cyclic seams and global correction minima distinguish native repairs from a unit supplier.

***

The target is an ordinary positive literal 3x+1 cycle represented by a
positive t-word of total a, constructed from one primitive positive unit
source of period 2t, with t odd, total 2a, nonconstant absolute half-height
and no visit to 1. The source implies D=2^a-3^t>0 and a<2t. The
[[theory/g0_cycles/L7900_cyclic_unit_rectification_identity/_index|cyclic consumer]]
then supplies full closure and strictly smaller original primitive ranks.
The source-to-target implication remains open.

## Complete source and target interfaces

Put h_i=sum_(j<t)e_(i+j)-a, ell_i=max(-h_i,0), r_i=max(h_i,0),
H_i=abs(h_i), P_i=2^ell_i x_i, Q_i=2^r_i x_(i+t), S=P+Q,
U=P-Q and alpha_i=e_i+ell_i-ell_next. P,Q exchange after t,
S returns, and U is antiperiodic. For odd t, V_i=(-1)^i U_i is
periodic with multiplier -3 and signed variable forcing. It retains
M=2^a+3^t. With A_j=sum_(i<j)alpha_i and
N(q)=sum_(j<t)3^(t-1-j)2^(A_j+q_j), both exact source modes obey

    D S_0=d(N(ell)+N(r)), M U_0=d(N(r)-N(ell)).

Canonical legal q has min q=0, v_i=alpha_i+q_next-q_i>=1 and
max q<=a-t. It parametrizes every positive t-word of total a. Its
unique periodic root is R_0=dN(q)/D. Native ordinarity is D|dN(q);
literal unit ordinarity is D|N(q). These are different conditions.

An accepted unit target cannot visit 1 because that would force all
physical exponents to be 2, contrary to a<2t. Its primitive odd
period p divides t, and its primitive shortcut period is ap/t.
Both are strictly smaller than the original (2t,2a). No residual
rank or rational-reconstruction gap remains after unit acceptance.

## What the repairs establish

- [[theory/g0_cycles/L7940_signed_quotient_decoder_failure/_index|L7940]]
  disproves signed quotient completeness on inhabited native cells.
  Dyadic scaling repairs both witnesses, but at a true unit source
  unrestricted translation reduces to the original D-divisibility search.
- [[theory/g0_cycles/L7936_finite_ordinary_difference_return/_index|L7936]]
  gives arbitrarily long actual ordinary unit paths with exact integer
  U return and no sum return. Increasing finite horizon cannot replace
  either same-source endpoint equality. Contraction fails at zero drift,
  which is the actual closed unit-source case.
- [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/joint_returns/sum_repairs|Returned-sum repairs]] retain exact S return.
  Conservative orientations and all constant shifts fail the tested
  controls; arbitrary phase corrections produce the native targets of
  [[theory/g0_cycles/L7939_returned_sum_correction_minima/_index|L7939]].
- [[theory/g0_cycles/L7937_two_power_scalar_rigidity/_index|L7937]]
  completely classifies the scalar dilation repair. Its exceptional
  height set is retained rather than discarded.
- [[theory/g0_cycles/L7938_unit_midpoint_drift/_index|L7938]]
  blocks a local midpoint route to bounded correction, with an exact
  larger local repair. The family is not a closed-source counterexample.

All these results are author-recorded, tier 0. They decide specific
links and repairs; none proves or refutes the scoped supplier. Both
unit source modes must still supply a compatible detached target or a
selection of q with D|N(q). Unrestricted phase-correction feasibility
is equivalent to that supplier, not a strictly weaker keystone.

## Controls and logical limits

Forcing 59 and 2741 have respectively 6 and 12870 positive half words;
all their exact cyclic roots have nontrivial unit denominators, and the
native cells are empty as well. These fixtures have ordinary S but
nonordinary U at unit scale. They require no false target construction.
The complementary full-M native sources 125 and 251 also have empty
native half cells. Exact cycle-minimum bounds are m<6221 and m<7986;
all 3110 and 3993 positive odd starts below those bounds are checked.
They have ordinary U but nonordinary S at unit scale.

The negative 3x+1 cycles through -1,-5,-17 have original primitive
counts (1,1),(2,3),(7,11); the 3x-1 cycles through 5,17 have
(2,3),(7,11), and the 5x+1 cycles through 13,17 have (3,7).
None has the primitive even-even counts required by this odd-half
domain. That is a scope check, not evidence for a unit distinction.
The variable-multiplier unit control retains both integral modes and
the numerical conductors but fails the conservative construction;
its coefficients must not be silently replaced by constant 3.

The identity rho(vv)=M*rho(v), or the fact that formal sign conjugation
leaves M unchanged, does not forbid a new operation conditioned on
both ordinary source modes. The controls refute only their stated
relaxations. A full-M compatibility invariant for detached cyclic
selection remains the exact missing input.

The [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/joint_returns/evidence/_index|exact executable evidence]] recomputes all finite assertions from retained words.
Infinite assertions have their displayed proofs. No cached success
record or disposable search output is required.
