---
name: theory/g1_tower/L3282_stable_partial_packet_valuations/_proof
desc: |
  Cyclic products encode the last Fourier packet; a finite dyadic base
  and an explicit separation from other level subsets give exact valuations.
tags: []
sources: []
created: 2026-10-26T12:20:00Z
updated: 2026-10-26T12:20:00Z
---

# theory/g1_tower/L3282_stable_partial_packet_valuations/_proof

***

## The least level subsets

Use the moment nodes and weights in
[[theory/g1_tower/L1464_three_phase_hankel_valuation/_proof|L1464]]
and the lower bound `R_r(a)` of
[[theory/g1_tower/L3281_three_phase_higher_jets/_proof|L3281]].
Write `r=7b+s`, `0<=s<7`. For `s=0,3,6` the first r nodes consist of
complete packets. Since `a>=0`, increasing any sorted level strictly
increases the corresponding summand in the valuation formula. There
is one least subset, giving exactly `R_r(a)`.

The other four residues end with one or two nodes from a triple packet
at level `l=3b+p`, with `p=1` for `s=1,2` and `p=2` for `s=4,5`.
All earlier packets are complete. There are b earlier singleton nodes,
at levels `3,6,...,3b`. Put `B=q^(1/3)` and let zeta be a primitive
cube root of unity. The last three nodes are `q^(-l/3)zeta^t`.

After its common weight is removed, their weights are

    c_t=(1+B zeta^(-t)+B^2 zeta^(-2t))/3             (p=1),
    c_t=(1+B^2 zeta^(-t)+B zeta^(-2t))/3            (p=2).

Their common least weight valuation, after that removal, is `-2/3`.
The product of differences from any earlier triple packet is independent
of the final root of unity: the product over that earlier packet is
the difference of two cubes. After extracting its known valuation it
is a unit. Only the earlier singleton nodes retain phase dependence.
Their ratios to a final node, with its root of unity removed, are

    u_h=B^(-p)q^(-h),             0<=h<b.

All other common factors have the valuation already counted by R.

## One selected node

For one selected node, the remaining phase sum is

    sum_t c_t zeta^(at) product_(h=0)^(b-1)(1-u_h zeta^t)^2.

For the cyclic calculation, write a root of unity as `B^p t`; then
`t^3=q^(-p)`. Work in the three-dimensional algebra
`Q[t]/(t^3-q^(-p))` and define

    E_b(t)=product_(h=0)^(b-1)(1-q^(-h)t)^2,
    F_b(t)=(1+qt+qt^2)E_b(t)                       (p=1),
    F_b(t)=(1+qt+q^2 t^2)E_b(t)                    (p=2).

All products are reduced modulo `t^3-q^(-p)`. If the reduced
coefficients are `f_0,f_1,f_2`, the root-of-unity sum selects
`j=-a mod3`. The factors 3 from summing the roots and from the weight
cancel. Returning from t to the root of unity contributes `B^(-pj)`.
The excess over R is therefore

    v2(f_j)+(pj+2)/3.                             (1)

Here `2/3` restores the least weight valuation removed above.

## Two selected nodes

Let v label the omitted third root. Direct multiplication gives

    c_t c_u=(1-q)(1-B zeta^(2v))/9                 (p=1),
    c_t c_u=(1-q)(1-B zeta^v)/9                    (p=2).

Also `(zeta^t-zeta^u)^2=-3zeta^(-v)`. The product of the two
cross factors for one earlier singleton is

    (1-u_h zeta^t)^2(1-u_h zeta^u)^2
       =(1+u_h zeta^v+u_h^2 zeta^(2v))^2.

Define in the same three-dimensional algebra

    G_b(t)=product_(h=0)^(b-1)(1+q^(-h)t+q^(-2h)t^2)^2,
    F_b(t)=(1-qt^2)G_b(t)                         (p=1),
    F_b(t)=(1-qt)G_b(t)                           (p=2).

The selected coefficient is now `j=a+1 mod3`. Since
`v2(1-q)=-1` for A=3 and A=5, and the least two-weight valuation is
`-4/3`, the excess over R is

    v2(f_j)+(pj+1)/3.                             (2)

These identities retain all three choices of the omitted node. In
particular a zero cyclic coefficient must not be treated as a unique
least term.

## A finite base that stabilizes

The reduced coefficients of E and G lie in `Z_2`: their factors do,
and the reduction rule multiplies by `q^(-p)`, whose valuation is p.
The initial weight has coefficient valuations at least -2. Thus every
reduced coefficient of F has valuation at least -2.

For a new factor indexed by h, its difference from 1 has all reduced
coefficients of valuation at least `h+1` when `h>=1`. For E this
follows from `-2q^(-h)t+q^(-2h)t^2`. For G the reduced factor is

    (1+2q^(-3h-p))+(2q^(-h)+q^(-4h-p))t+3q^(-2h)t^2.

Consequently adding this factor changes any coefficient of F by
valuation at least `h-1`. The reduction rule cannot decrease that
bound. In particular, after b=16 every further change has valuation
at least 15.

Exact arithmetic at b=16 gives the following three coefficient
valuations. The [evidence](evidence/_index.md) recomputes the finite
products both with rational polynomials and with three rational
coordinates and the explicit multiplication rule.

| A | p | selected nodes | v2(f_0), v2(f_1), v2(f_2) |
|---:|---:|---:|---|
| 3 | 1 | 1 | 3, -1, -1 |
| 3 | 1 | 2 | 0, 0, -1 |
| 3 | 2 | 1 | 0, -1, -2 |
| 3 | 2 | 2 | 0, -1, 4 |
| 5 | 1 | 1 | 8, -1, -1 |
| 5 | 1 | 2 | 0, 0, -1 |
| 5 | 2 | 1 | 0, -1, -2 |
| 5 | 2 | 2 | 0, -1, 1 |

Every entry is below 15, so none can change for any b>=16. Substitution
in (1) and (2) gives exactly the table in the statement. This is a
finite base followed by a uniform error bound, not an extrapolation
from observed stability.

## All other level subsets are higher

The least-level subsets use every preceding packet and one or two
nodes of the last triple packet. Any different subset either includes
a higher level or uses one additional node of the last packet and
omits an earlier one. In the former case its last sorted level rises
by at least one. In the latter case the last preceding sorted level
must rise to the final level. All other sorted-level changes are
nonnegative and increase the term valuation.

For p=1, the least possible cost of either change is at least
`b+3+a/3`. For p=2 it is at least `b+11/3+a/3`. These follow directly
by subtracting the adjacent weight expressions
`w(l)=2(l-1)+phi(l)-(2/3)1_(3 does not divide l)` and adding the
coefficient `(2(r-1-i)+a)/3` at the changed position. When an earlier
omission forces more sorted-level changes, their costs only increase
this bound.

For b>=16 these costs exceed every excess in the table, whose largest
is `26/3`. Thus no other subset can cancel the computed least-level
packet sum. The convergent Cauchy--Binet expansion has exactly its
valuation. Since `r>=112` implies `b>=16`, the theorem follows.

## Controls and scope

At the compatible seed the tail sequence v is independent of eta;
changing the offset sign changes the seed and its substitution together.
The proof explicitly retains the multiplier: the exceptional phases
have different valuations for 3 and 5. It claims no archimedean norm
estimate for either multiplier. Integer-orbit restrictions, including
the multiplier-five bank congruence, are not replaced by this formal
tail calculation. No cycle or original-seed-seven root is removed.

If a single integer realizes the entire three-phase tape, it equals
the compatible seed and the computed determinant value is nonzero.
Separate finite prefix realizers do not provide that premise. The
periodic Fourier packets used here are absent from a general H1 tape.
