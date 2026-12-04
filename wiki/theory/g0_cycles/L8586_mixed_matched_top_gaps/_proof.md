---
name: theory/g0_cycles/L8586_mixed_matched_top_gaps/_proof
desc: "All branches of genuine matched-top gaps on the mixed law."
tags: []
sources: []
created: "2026-10-28T04:30:00Z"
updated: 2026-10-28T04:37:06Z
---

# theory/g0_cycles/L8586_mixed_matched_top_gaps/_proof

***

Use [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/conventions|the original family, actual normalizers and fixed-recipe event conventions]] and [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/mixed_drop/conventions|the mixed source law]]. All deductions below have author standing. No external theorem is imported.

This argument is useful independently of the source change. It identifies
the extra input that a high-carrier aligned form really needs.

For a genuine three-height canonical triangle, let J be its top height and
m=J-middle_height. The top coefficient before its actual unit has binary
valuation exactly m: it is 2^m times an odd repunit quotient. Therefore
equality of the actual normalized top coefficients of two triangles gives

    m1-s1 = m2-s2.                                    (2)

This uses actual primitive vectors and their actual signed units. No
equality of the units or uniqueness of the lower heights is assumed.

On the simultaneous good events of [[theory/g0_cycles/L8585_mixed_canonical_carriers/_index|the mixed carrier theorem]], use a=1/64 for binary tails
and a=1/(64 log2(3)) for ternary tails. Every nonaligned triangle then has
V=s+log2(3)t<=J/32. Suppose exactly one matched-top triangle A is aligned
and has V_A>J/16. Its ternary part is at most J/64, so s_A>3J/64. The
long-support binary bound forces L_A<(J/64)/C_B. Since nonclosing row
height changes have magnitude less than two once all states exceed one,

    m_A <= width_A <= 2L_A+1 < J/64

for large J. Equation (2) then implies

    s_B = s_A-m_A+m_B > 2J/64,

contradicting the nonaligned partner's s_B<=J/64. If both triangles are
aligned, their distinct norms differ by at least 2x0 and cannot be close.
If both are nonaligned, the same carrier good event already puts them in
the low-branch range. Thus high-carrier genuine matched-top close pairs
have probability o(1) on BOD, including the one-aligned case. This implication also holds conditionally on the analogous carrier
events on UOD; those events have not all been proved on UOD.

## Low branches

The probability of the intersection of

* absence of every strict ORIGINAL member, including the bounded family; and
* a distinct close pair of genuine three-height canonical triangles sharing
  their unique highest actual label, with their actual normalized top
  coefficients cancelling,

tends to zero. Both high and low branches, unequal units, and a single
aligned carrier are included. This bounds an intersection, not a probability
conditioned on absence of strict members. Absence of the larger original
strict family is not proved by this result.

The preceding argument pays the high branches. Here are the complete changes to
the low-branch L8577 proof, rather than an inference from similar samples.
Keep its notation J, B, m, d, e, delta, Q_d, Q_e, W_d, F, G. Its algebraic
identities and primitive repunit classification are independent of the
source law. In particular close low-branch pairs have |delta|<=2, and the
actual unit ratios lie in a fixed finite set. A further shared label is
handled by L8570 on the no-strict event; otherwise four lower labels remain.

Every fixed height band still has a uniformly bounded nonclosing temporal
span on BOD. Allowing 1111 adds finitely many words to each bounded local
family. Each nonempty local slope remains 3^n/2^S != 1. Hence the middle-label
spacing is at least c*2^B after the minimum height is large. This excludes
both lower widths large. If just one lower width is large, L8571 forces its
top repunit to be one, with the divisor exception retained. For nonconstant
F_d the same spacing dominates. For F_d=C constant the exact expression is

    W_e-W_d = C-(1-2^-m')Q_e-2^-m Q_d.

Both nonconstant terms displayed after C are positive, and the wide lower
state has height at least the growing global minimum. The inequality
J-e >= (J+H_min)/2 from the divisor condition excludes closeness. The
constant is not set to zero. Only a fixed finite set of (d,e) remains.

In that set W_e-W_d=F+2^-m G. A nonconstant F gives a fixed local real lower
bound except when m is bounded, which is itself a finite local family. Any
formal constant WHOLE normalized gap is an even integer: it is in
Z[1/6] and also has an even numerator over D, with gcd(D,6)=1. Thus it is
zero or has absolute value at least two, irrespective of how large its
actual normalizing valuations are. No constant is deleted.

If F=C!=0 is constant and G is nonconstant, closeness forces m=B+O(1).
The complete expression is

    Z=eta [2^m C+G],
    eta=sign*2^-s1*3^-t1*Q(d,gcd(m,d)),

where the repunit lies in a fixed finite set. Conditional on all type bits,
changing a free block's affine offset by Delta changes the gap by

    Delta*R_*/((1-rho)*P_end)                 before the lower arc,
    Delta*rho*R_*/((1-rho)*P_end)             after the lower arc.

This includes the full cyclic denominator and uses rho>1/2. The finite local
nonzero slope of G, B=J/2+O(1), V_1<=J/16 and x0(1-rho)<=64 imply a lower
response amplitude eight on the first cJ physical block positions, for a
sufficiently small absolute c. Use P_end<=(81/16)^(number of blocks) to
choose those positions BEFORE exposing their types. There are enough such
positions since J=O(K). Remove the bounded lower interval and top-label
block, take one consecutive side, and then every tenth physical block.
There are still n>=c'J chosen positions, determined by the proposed recipe.

Condition each selected tau=0 block on its fair pair of offsets
(65,89)/64 or (125,179)/64. The nonzero amplitudes have separation ratio
at least (81/64)^10*(24/54)>3, including fixed blocks in between. Thus the
interval |Z|<2 contains at most one assignment of its surviving fair bits.
If U selected types are zero, its conditional mass is at most 2^-U.
Averaging the independent type bits gives

    E(2^-U)=(3/4)^n <= exp(-c''J).

This rate differs from UOD's rate. Fixed proposed branch/height recipes are
counted polynomially in J, with realization left as an event. This makes the
class summable over J>=b0. The selected set is not chosen after conditioning
on the realized heights or after looking for favorable types.

When F=0, retain L8577's saturated zero-pencil reduction exactly where a
primitive entry is a unit in Z[1/6]. In every remaining case use its actual
identity Z=eta G with N(eta)>=1. A close distinct gap has N(Z)<1 and thus
N(G)<1. Clear the finite denominator M to get the local integer form MG
with N(MG)<N(M). [[theory/g0_cycles/L8585_mixed_canonical_carriers/_index|The BOD local-tail transport]] pays nonconstant
nonaligned MG; aligned MG has norm at least x0. Formal constants use the
even-integer whole-gap rule. G depends only on the bounded lower recipe,
not on the top label, m or its branch, so this event is counted ONCE per
lower recipe and summed at height B. No factor for top completions is added.
These cases exhaust L8577's low-branch argument on the new source.

The exact replay `mixed_forms.py` checks 8111 canonical forms and 4327
matched-top comparisons, including 683 equal-width four-label comparisons
with unequal units, 529 separated-middle tests and 51781 lower pencils.
It checks both full cyclic response factors on each of three BOD sources
and ten-spaced amplitude separation. It also checks 9835 local remainders,
39340 factor norm identities and 4035 nonunit-entry templates. There are
25 small local norms in these finite remainder samples; they are retained,
not treated as failed identities or suppressed. The proof pays their
probability as the minimum grows. This is not a finite avoiding-word claim.
