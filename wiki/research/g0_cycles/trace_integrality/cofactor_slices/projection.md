---
name: research/g0_cycles/trace_integrality/cofactor_slices/projection
desc: "A full-residual correction of arithmetic cofactor profiles constructs a multilevel signed descent, while ordinary-source coverage remains open."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T06:26:19Z
---

# research/g0_cycles/trace_integrality/cofactor_slices/projection

***

Start with one actual integer source and a positive dyadic cofactor H
constructed by the
[[research/g0_cycles/trace_integrality/cofactor_slices/envelopes|arithmetic-envelope operations]].
Put q_i=nu_2(H_i), and retain only profiles with strictly positive adjacent
increments, including A+q_0-q_(K-1). The full cyclic operator is
`(LH)_i=H_(i+1)-m*H_i`, with H_K=2^A H_0. The
[[theory/g0_cycles/L2662_cyclic_cofactor_projection/_index|cyclic projection theorem]]
proves that

```text
Q_i=2^q_i,       T(H)=L^(-1)(b Q),       T(T(H))=T(H).
```

It is the unique simultaneous correction to those forcing powers. The
output is a literal rational cycle whose valuations are already fixed.
Iteration cannot clear its odd denominator. For ordinary b=1, D>0 and
positive LH, it is coordinatewise no larger than H, strictly smaller
everywhere unless H was already literal. This bounds a rational target;
it does not provide its integrality or original-rank decrease.

An exact obstruction at ordinary operator parameters is

```text
H=(7,22,68),       m=3, b=1, K=3, A=5,
LH=(1,2,20),      q=(0,1,2),
T(H)=(19/5,62/5,196/5),
target states=(19/5,31/5,49/5).
```

All coordinates decrease, but this is a rational fixed point of the
projection. All six positive words in the cell (3,5) fail admission modulo
five. The input is an integer cofactor, not a nontrivial ordinary source
cycle. Thus the enlarged positive-cofactor-cone assertion is false; a
supplier using the original source's additional structure is not refuted.

## Complete one-phase residual repair

Normalize h_i=q_i-q_0 and form

```text
E=|D|/gcd(|D|,|b|),
R=sum_i m^(K-1-i)*2^h_i,
c_i=m^(K-1-i)*2^h_i.
```

Changing h_i by z is admitted exactly when

```text
2^z = 1-R*c_i^(-1) modulo E.
```

The legal interval is
`h_(i-1)+1-h_i <= z <= h_(i+1)-1-h_i`, with cyclic endpoint heights.
Phase zero is included, followed by a common normalization. The proof in
L2662 retains every prime power, and negative heights use the inverse of
two. Every supplied legal height is reconstructed and checked for positive
integer states, literal closure, primitive period and maximum. Proper-period
exceptions are not replaced by a maximum-only criterion.

This construction starts from H, chooses its valuation profile, computes
that profile's residual, and tests every admissible one-phase correction.
It does not start by assuming the desired target is integral. But a power
need not occur in the legal interval: in the (7,22,68) example the movable
phases require zero modulo five, and the remaining phase has no legal
nonzero move. The unresolved ordinary statement is that some source-derived
profile, phase and height must meet both the full-D congruence and original
rank decrease.

## An explicit multilevel control

The positive changed-forcing source is

```text
m=3, b=2617, e=(1,1,1,1,2,3,1,2,3),
x=(6119,10487,17039,26867,41609,31861,12275,19721,15445),
D=13085, E=5.
```

Use all signed source pairs with exponent
`a=1+max_i(E_k(i)-E_j(i))`, then normalize each to M/2<C(0)<=M. Sort
their distinct vectors lexicographically. Their coordinate order statistic
with zero-based rank 19, followed by whole-vector odd-content removal, is

```text
H=(100577/4,78183,253988,804616,2501856,
   8127616,25747712,80059392,260083712).
```

Its profile is h=(0,2,4,5,7,9,10,12,14), the rational word (2,2,1)
repeated three times. Its carry is R=96829=4 modulo five. At phase i=3,
c_i=3^5*2^5=7776=1 modulo five, so the required power is two. The legal
height z=1 gives

```text
v=(2,2,2,1,2,1,2,2,1),
y=(20921,16345,12913,10339,16817,13267,21209,16561,13075).
```

The target carry is 104605, and D divides b*104605. Its original rank is
(9,21209), below (9,41609). Over all 81 source/target phase alignments,
the minimum number of relative prefix levels is three. Hence no complete
two-level source cut gives this target, even after either rotation.

The forcing matters: 104605 is 13010 modulo D, so this same word is not
ordinary-admitted. In an ordinary proof E=D; the factor 2617 cannot be
carried over from this control.

One full mass-one signed amplitude vector on the original nine shifts is

```text
(8632/13497,4682/40491,6718/40491,-1373/13497,
 2936/40491,521/40491,884/13497,4057/40491,-2852/40491).
```

Its common denominator is 40491=3^2*11*409, retaining the square of the
period prime three. Every signed mass row and actual source-state trace row
holds. The check does not assume individual amplitudes are integral or
replace full prime-power cancellation by a first-order condition.

## Scope of the finite replay and the remaining implication

The thirteen retained sources and the ordinary fixed source generate 2,593
distinct arithmetic cofactors, 1,056 with positive-letter valuation profiles,
and 211 distinct such profiles. All 2,026 nonzero legal one-phase corrections
are checked, giving seventeen distinct descending source-target pairs.

Every same-density result is separately tested against the full signed mass
matrix. All seventeen preserve rational source support, including the
singular inputs. For a proper target period t, averaging the coefficient
vector under its finite shift action preserves the target and gives
invariance on every distinct shift orbit. The replay checks each orbit
separately, every literal closing row and original rank. These finite
successes do not imply that arbitrary nonlinear outputs preserve support.

All proofs and computations are author-recorded. The
[[research/g0_cycles/trace_integrality/cofactor_slices/evidence/_index|evidence entry point]]
regenerates the arithmetic family, projection, modular repairs and full
signed certificates. No claim of independent verification is made.

The least-source sketch now has an explicit multilevel repair alongside
the [[research/g0_cycles/trace_integrality/cofactor_slices/amplitudes|complete cut-amplitude family]].
Its hardest missing implication is unchanged in logical strength: one
positive ordinary source must force a nonfixed lower-original-rank literal
target. The new repair specifies a testable intermediate statement: a
source-derived profile has a full-D modular power in its legal, rank-decreasing
region. The controls show that this operation can succeed beyond pure
selectors and two-level cuts; no theorem yet forces it on arbitrary ordinary
sources. Positivity, separate modes and finite success rates do not fill
that gap.

The [[research/g0_cycles/trace_integrality/cofactor_slices/row_profiles|all-row defect identities]]
make this missing correlation explicit. The
[[research/g0_cycles/trace_integrality/cofactor_slices/coupled_repair|two-height extension]]
constructs forty-nine fully signed pairs on the same fixed sources,
including twenty-nine outside its enlarged one-height family. L2665
proves ordinary one-height uniqueness, while L2663 supplies a conditional
paired-one profile with a single possible missing fifth. These scoped
results do not supply arbitrary ordinary-source existence.
