---
name: research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/wall_states
desc: |
  Exact first-pair separation by reciprocal carries, with growing strip
  and finite-halo coordinates. The period constraint survives, and the
  source-sensitive short-window floor still needs a uniform event supplier.
tags: []
sources: []
created: 2026-10-20T19:53:00Z
updated: 2026-10-20T19:53:00Z
---

# research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/wall_states

**Standing and purpose.** Author arguments at tier 0. The period and
collision tests below are elementary; the source-window floor uses the
stated imported estimates in L884. This page relates coding mechanisms for the
[[research/g2_divergence/coset_minimum_reduction_l568/leads/number_wall_certificates/_index|number-wall
lead]] to their exact arithmetic and event-supply obligations. It asserts
no general impossibility claim or full CARRY exclusion.

The [[research/g2_divergence/coset_minimum_reduction_l568/leads/number_wall_certificates/first_pair|first-pair
diagnostic]] has a period-12 source wall at `D=13`. Its entire exact
arrays at source columns `83,95` coincide, while target columns
`64,76` at `D=7153` differ. At row zero the target bits are `0,1`
for the plus anchor and `1,0` for the minus anchor. Increasing patch
radius cannot distinguish identical periodic input arrays.

A replacement state or coordinate must actually separate these two
inputs. Having a period that does not divide 12 is insufficient: the
period-24 indicator of multiples of 24 is zero at both 64 and 76.
A growing table indexed by the target's period is not a uniform finite
coding rule. These are first tests of a proposed extra state, not a
claim that no such state exists.

## A global finite-state consequence

Consider a deterministic transducer with `S` states, reading a
one-sided periodic input of period `P` and emitting one symbol per
input symbol. At boundaries of blocks of length `P`, its state evolves
by one fixed map on a set of size `S`. This state sequence eventually
cycles with period `c<=S`. Both the state and the input phase then
repeat after `cP` steps, so the output's minimal eventual period divides
`cP`. The argument also applies to an eventually periodic input after
discarding its initial segment.

If `D>1` is odd and `b` is coprime to `D`, the least-significant-first
2-adic digits of `-b/D` have minimal eventual period `ord_D(2)`.
Indeed, an eventual digit period `T` makes the reduced odd denominator
divide `2^T-1`, giving the lower bound. Conversely the finite remainder
recurrence for `-b/D` returns after `ord_D(2)` steps and gives a
periodic expansion, up to any integral initial part. For the pinned
anchors `0<b<D` the remainder starts on the periodic orbit.

The exact orders `ord_13(2)=12`, `ord_139(2)=138` and
`ord_7153(2)=1705=5*11*31` are checked by modular powers and all
proper prime-factor divisors of these proposed orders. Hence a global
unit-slope digit-output transducer from the `D=13` input to the
`D=7153` target needs a cycle multiplier divisible by 1705 and in
particular at least 1705 states. Adding a periodic register of period
138 makes the input period at most `lcm(12,138)=276`; this remains
coprime to 1705, so the same lower bound holds. This is a concrete
cost for those inputs, not proof that later required state counts grow
without bound.

The conclusion is scoped to a deterministic **global unit-slope**
output rule. A finite rectangular certificate needs a theorem extending
it before this period argument applies. An affine reindexing also needs
its own direction and sampling proof: sampling `1000` at positions
`2n+1` gives a constant sequence, so subsampling can destroy minimal
period. A two-dimensional wall substitution is not automatically this
transducer. Field recurrences are not automatically valid division rules
over `Z/2^q`; valuations and exact-zero information remain separate
obligations. The route's
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/evidence/_index|finite
controls]] recompute the row-zero collision and order tests without
assuming the earlier table's period claims.

## Reciprocal carries and finite-halo completion

The author-tier-0 construction in
[[theory/g2_divergence/L789_reciprocal_carry_strip/_index|L789]]
separates the prescribed pair. For plus, the correction-digit/addition-carry
states at target columns 64 and 76 are `(1,1),(1,0)`; for minus they
are `(0,0),(0,1)`. The same source bits consequently produce the required
different target bits. The transition uses binary addition carries,
division-by-three carries and delay cells. Each cell has a fixed alphabet;
the strip width and its total state space grow with the exponent data.
The four displayed states are a projection, not a closed four-state
transducer. Thus this construction does not contradict the period bound.

The signed reciprocal identity uses compatible anchors satisfying
`bP-gQ=sigma`. The strip supplies the correction `-sigma/(PQ)` in
the identity `-g/P-sigma/(PQ)=-b/Q`. This is an exact arithmetic
interface, with its compatibility hypothesis retained. It does not
identify arbitrary three-shifted event anchors or prove that an actual
orbit supplies these data.

[[theory/g2_divergence/L790_unit_skip_wall_identity/_index|L790]]
provides a polynomial skip identity whose divisions are allowed only
at tested units. The full finite-halo construction uses the rank profile,
unit-frame completion and inverse carriers of L791--L793, reciprocal
word gluing in L794 and unit connectivity in L795, as composed in
[[theory/g2_divergence/L796_periodized_halo_wall_code/_index|L796]].
Its finite coordinate graph, precision, vector lengths and input halo
grow. The auxiliary periodic extension preserves one specified target
Toeplitz matrix; it does not relocate a physical exponent. This is
author-tier-0 arithmetic completion, not a fixed-radius ordinary-wall
substitution or an unqualified NW-CARRY-FRAME theorem. In particular,
field division at an even determinant is never a valid ring update.

## Physical covers and a source-sensitive floor

The
[[research/g2_divergence/coset_minimum_reduction_l568/leads/number_wall_certificates/state_reopen/window_interface|physical-cover
interface]] fixes `b_n=[b*2^(-n)]_D` and `theta_n=b_n mod 2`. For
integer addresses and `L>=1`,

\[
 b_n<D/2^L\quad\Longleftrightarrow\quad
 \theta_{n-L}=\cdots=\theta_{n-1}=0.
\]

A nonzero determinant at wall coordinates `(m,k)` therefore covers
the inverse addresses `[k+m+1,k-m+L]`. If such intervals cover the
exact set `J=-I` for a physical doubling window `I`, the minimum is
at least `ceil(D/2^L)`. A nonzero residue modulo `2^q` certifies a
valid witness; a zero residue does not certify an exact zero. Negative
digit addresses require their own extension or boundary state: the
forward reciprocal strip alone supplies nonnegative addresses.

Every nonzero higher-row witness contains a one at some halo position
`h`, and its covered interval lies inside the row-zero interval
`[h+1,h+L]`. Unrestricted determinant-cover existence is consequently
equivalent to row-zero-cover existence. General determinant evaluation
does not by itself strengthen the needed zero-run exclusion. A
source-specific propagation theorem could still force useful witnesses.

The retained first-pair cover of `J={64,...,95}` gives floor 448
with `L=4`, for both signs. This finite interval is not identified with
an L568 consumer window. The compatible unimodular long-zero family
in the same interface also rules out a constant zero-run cap from
strip equations and unimodularity alone; its slopes tend to `8/5`,
so it does not refute the actual near-critical or fixed-orbit demand.

[[theory/g2_divergence/L884_source_sensitive_inverse_window_floor/_index|L884,
tier 0]], supplies a source-sensitive floor on an explicit growing
family. For unimodular parents with
`1<=A_u/K_u<log_2 3<A_v/K_v<=2`, set `(A,K)=u+v`,
`p=2^(A_u)-3^(K_u)` and `D=|2^A-3^K|`, with `|p|>1`,
`D>1`. At the signed anchor
`b=[s3^(K_u-1+kappa)p^(-1)]_D`, its floor `F` on
`J=[0,A+2]` tends to infinity with `K`, uniformly in both signs
and `0<=kappa<=floor(K_v/2)`. The proof uses a source-sensitive
3-adic quotient, the published Bugeaud--Laurent estimate and L328;
the exact hypotheses and source reading boundary stay attached to L884.

The accompanying fixed-alphabet, radius-one cell rules construct either
signed parent anchor, arbitrary integer three-shifts and bilateral
finite digit ranges from the two source words. The graph and latency
grow; no target-order table or bounded-total-state rule is asserted.
This supplies the boundary digits needed above. For the floor family,
choosing the least `L>=1` with `D/2^L<=F` gives a row-zero cover
of `J` whose floor is at least `F/2`. Arbitrary shifts have this
cell construction but no asserted growing floor.

For an actual canonical `w^r` with nonzero lift `y` and `|y|<D`,
the `kappa=0`, `s=sign(y)` anchor represents `|y|` at the
unreduced inverse address `(r-1)A+1`. This lies strictly inside `J`
for `r=1,2`; the right-parent anchor and window translate together
by `A_u`. Long powers `r>=3` are outside these short windows.

To close the DEEP branch through this floor, a supplier must produce
actual eligible events with their same signed anchor, three-shift and unreduced strict
window, together with covers whose `ceil(D_e/2^(L_e))` eventually
exceeds the one orbit-dependent lift bound `C(n,V)`. Covers and lift
bounds must hold on a common cofinal event set. L884 supplies the floor
and covers for its exact arithmetic family, but not that event supply
or lift ceiling. L789--L796 and the finite first-pair controls alone
supply neither. The alternative adjacent-parent criteria in
[[theory/g2_divergence/L885_signed_lift_parent_continuation/_index|L885,
tier 0]], give a growing pointwise lift bound at every repetition count
when the required parent context occurs. They supply no recurrence of
that context. The complete event and renewal obligations remain in the
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/_index|global
CARRY sketch]].
