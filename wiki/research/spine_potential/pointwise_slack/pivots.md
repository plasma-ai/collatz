---
name: research/spine_potential/pointwise_slack/pivots
desc: |
  Original-toll compression retains exact source forms and accumulated coefficients, whose full prices defeat the tested pivot rules.
tags: []
sources: []
created: 2026-10-28T19:44:41Z
updated: 2026-12-24T10:51:36Z
---

# research/spine_potential/pointwise_slack/pivots

***

## Proposed repair and complete identities

The [[research/spine_potential/pointwise_slack/history|joint-history price]]
leaves the original toll product unpaid. To retain each C_i directly,
use the local pairs w_i=(R_i,C_i), R_i=3^D_i-2^K_i. Their adjacent
determinant is the numerator, up to sign, of the difference between
the two orders of the affine maps, over 2^(K_i+K_(i+1)). Discarding
it would assume commutation and may also destroy integrality.

Choose independent w_0,w_l and let
Delta=R_0 C_l-R_l C_0, A_i=R_i C_l-R_l C_i,
Z_i=R_0 C_i-R_i C_0. Then every original edge satisfies
Delta(R_i,C_i)=A_i(R_0,C_0)+Z_i(R_l,C_l).
With the actual weights W_i=2^B_i 3^(E_t-E_(i+1)), put
A=sum W_i A_i and Z=sum W_i Z_i. For q=3^E_t-2^N and the
actual total toll T, one has Delta(q,T)=A(R_0,C_0)+Z(R_l,C_l).

[[theory/g1_tower/pointwise_slack/L8869_two_pivot_source_cost/_index|L8869]]
proves that the complete rational coefficient height
max(|A|,|Z|,|Delta|)/gcd(A,Z,Delta) is at least
T/(C_0+C_l)>=3^(E_t-D_0)C_0/(C_0+C_l). A cheap local coefficient
table does not control these accumulated coefficients. The height
bound alone still does not refute payment at fixed slack .01.

For F_j(x)=R_j x+C_j the exact source relation is

```text
A F_0(M)+Z F_l(M)-Delta 2^N(m_t-M)=0,
A=3^E_t F_l(M)-2^N F_l(m_t),
Z=2^N F_0(m_t)-3^E_t F_0(M).
```

The proposed certificate prices this actual primitive triple, including
the outside parts of its two coefficients and both source forms. No
joining coefficient is declared to be a unit outside two and three.

## Complete finite price

On the source-one 256-edge path, the first two independent pairs give:

| Quantity | Approximate base-two logarithm |
| --- | ---: |
| Height of the complete local coefficient table | 164.799 |
| Height of accumulated (A,Z,Delta) | 17014.490 |
| Product of their primitive outside parts | 34047.265 |
| Original product of C_i | 8130.439 |
| Primitive source-triple height | 17020.914 |
| Product of its three outside parts | 40304.931 |

The full-place gain is about -23454.226 bits; the dyadic gain is
about -23454.271. Their signs are checked by integer comparisons.
All 255 adjacent commutator triples also have nonpositive tested
gains. Their raw outside costs sum to about 30811.272 bits, a
diagnostic rather than a theorem about their aggregate independence.

For an adaptive test, start at the terminal cut t and choose the
largest s<t with R B_s<=B_t, then recurse backwards. At scale 60
the cuts are (0,6,256); full-place block gains are about -345.971
and -23355.400. The retained historical-bank charge is
sum_(s in starting cuts)(B_s+log m_s)=204.460 bits. At scale 4,
cuts are (0,1,6,21,73,256), this boundary sum is 5344.494 bits,
the first block is rank one, and the four nondegenerate gains are
about -345.788, -1229.132, -5141.165 and -20854.176.
The rank-one block is not assigned a successful zero cost. No minimality
claim about this boundary charge is needed: the scores already fail
before any nonnegative additional boundary charge is added.

The C=1 word [12,13] has pure two-three accumulated coefficients but
its evaluated source gain is about -56.445. The word [40,41,42,43]
has accumulated outside cost about 523.038 and source gain -754.602.
The word [40]^4 is rank one. A different finite source at each word
is not a counterexample to an inequality with a source-dependent constant.

## All-length failure and its limits

L8869 supplies an actual all-length failure of this particular
certificate. Repeat the retained positive seven-edge floor cycle,
then stop at its first nonreturn phase. The source, endpoint, pivots
and envelope c=10 are fixed. The cycle has (N_*,E_*)=(1539,971)
and minimum (D,K)=(99,183). Positivity gives 3^E_*<2^N_*.

All four relevant source/endpoint forms are nonzero. Their dyadic
and ternary valuations stabilize; the primitive gcd divides one
fixed integer. The two retained outside parts therefore cost
2N+O(1) bits, their height costs N+O(1), and their dyadic credit
is N+O(1). Both full diagnostics equal -1.01N+O(1).
The exact guards pass at 1,2,4,8,16 repetitions; at the last
nonreturn prefix N=24807 and the full-place gain is about -25700.231.

These clocks are bounded, so the logarithmic clock allowance is
linear in N. This does not refute the source-specific target
inequality, FSS with arbitrary clock coefficient, or L3797. It also
does not bound the minimum clocks of cycles through a fixed bank.
The [[theory/g1_tower/pointwise_slack/L8851_fixed_bank_cycle_ladder/_index|fixed-bank
cycle-ladder obligation]] remains open.

## Zero branches and the remaining input

An exact return m_t=M gives a zero source term. An independent pair
of pivots may also have a zero source form at a nonreturn: the actual
source-one floor edges (65,2,1),(3,5,5) have F_1(1)=0. Both
branches are retained without division or logarithms of zero.

If every local determinant vanishes on a tail, write C_i/R_i=P/Q.
The [[theory/g1_tower/pointwise_slack/L8872_commuting_tail_obstruction/_index|commuting-tail
theorem]] gives 2^B(Qm+P)=3^E(Qb+P). A nonzero ordinary Qb+P
allows only B<=v2(Qb+P)-1; its zero branch has constant banks.
L8872 excludes that branch under growing clocks by the one-edge case
of L8863, conditional on its explicit published premise.
[[theory/g1_tower/pointwise_slack/L15004_commuting_tails_without_subspace_premise/_index|L15004]]
(tier 0) excludes it without that premise, by the effective measure
L328: every edge there has K_i<=73 and bank at most 13. Thus eventual
commutation is unavailable in the target, but no bound on the
cost or frequency of noncommuting joins follows. For [40]^4 the
source valuation is 163 and N=160, consistent with the finite bound.

**[GAP source payment]** Pay the accumulated outside parts and
changing source forms from the original toll product, with a uniform
sublinear remaining clock price and every bank retained. The fixed
basis, adaptive basis and local commutator first tests do not provide
that input. No explicit alternative payment construction is obtained.

All results remain at author standing. The
[[theory/g1_tower/pointwise_slack/evidence/_index|portable checks]]
also retain both polynomial families, paid source-one entry/return
controls, all three fixed-bank cycles and native minus/five zero
branches. The positive-three sum and its floor margin are never
transported to a different sign or multiplier unchanged.
