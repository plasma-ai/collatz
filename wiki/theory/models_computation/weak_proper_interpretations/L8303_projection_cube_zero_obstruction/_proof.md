---
name: theory/models_computation/weak_proper_interpretations/L8303_projection_cube_zero_obstruction/_proof
desc: "Three universal rational covariance identities force each odd binomial coefficient into the PSD readout kernel."
tags: []
sources: []
created: 2026-10-28T03:02:10Z
updated: 2026-10-28T05:20:51Z
---

# theory/models_computation/weak_proper_interpretations/L8303_projection_cube_zero_obstruction/_proof

Standing: author-derived exact finite-certificate theorem, not an independent
review. The source, weights, every native edge, and every integer matrix entry
are replayed without a solver. The whole boundedness target remains open.

## Theorem

Let P,N be real matrices of any finite dimension with P^2=P and N^3=0.
For arbitrary actual initial seed s and translations c0,c1, define

    z(1)=s,
    z(2m)=P z(m)+c0,
    z(2m+1)=(I+N)z(m)+c1.

For any positive semidefinite quadratic form Q, the proper value
W(n)=floor(log2 n)+Q(z(n)) fails some native shortcut 3x+1 edge n>=3.
There is no rank restriction, no condition on PNP, and no upper bound on
the dimension. This includes the square-zero case as a special case.

## Formal states and readout-kernel restrictions

Use formal vectors w s, w c0, w c1 for finite operator words w in P,N.
The only operator reductions are PP=P and NNN=0. In particular arbitrarily
long alternating P,N words are retained. Starting with the actual leading
one s, define the formal states by the displayed digit recursion. Their
integer coordinate vectors are denoted f(n).

If Q(v)=0, positive semidefiniteness implies that v is orthogonal to every
vector for the associated bilinear form. Thus a literal vector relation
v=0 may be imposed when evaluating Q. Its images Pv,Nv need not be in the
readout kernel and are NOT discarded. This is why the identities below
restrict individual readout coordinates, rather than quotienting by an
invariant vector submodule.

Set

    H3=N^2 c1,
    H2=N^2 s+N c1,
    H1=N s+c1.

The three records in `evidence/assets/covariance_weights.json` have these meanings:

| Order | Prior readout relations | Forced target | Native starts |
| --- | --- | --- | --- |
| 3 | None | Q(H3)=0 | 81 |
| 2 | Delete only the literal vector N^2 c1 | Q(H2)=0 | 114 |
| 1 | Also replace only the literal N c1 by -N^2 s | Q(H1)=0 | 107 |

Every list has strictly positive rational weights and exact zero length
balance. The common integer denominators have respectively 9,15,12 decimal
digits. The small denominators are not a premise; the full rational values
are retained and replayed.

For each row, let f_j(n) be the formal coordinate vector after exactly its
prior readout substitutions, and h_j the coordinates of H_j. The checked
identities are

    sum_n lambda_(j,n) [L(Tn)-L(n)] = 0,
    sum_n lambda_(j,n) [f_j(n) f_j(n)^T-f_j(Tn) f_j(Tn)^T]
        = -h_j h_j^T.                                    (1)

All starts are at least three and at most 512. The target is always the
actual native shortcut successor, with its actual leading digit. There
are no sampled or independently chosen prefixes in (1).

Evaluate the formal vectors in the given state space and apply Q. If W
were weak, summing its native comparisons with the positive weights would
make the left side nonnegative. Thus -Q(H_j)>=0. The order-three row first
forces Q(H3)=0; its exact readout substitution then licenses the order-two
row, which forces Q(H2)=0; those two readout substitutions license the last
row, forcing Q(H1)=0. This induction uses positive semidefiniteness, not
positive definiteness and not invariance of the readout kernel.

## The actual all-ones consumer

Nilpotence gives the exact finite binomial identity

    G1^k s=s+k H1+binom(k,2)H2+binom(k,3)H3.

All three H_j lie in the readout kernel, so Q(G1^k s)=Q(s). The first k
shortcut iterates of 2^(k+1)-1 are odd and end at 2*3^k-1. All starts in
that segment exceed two. Weakness and Q>=0 would imply

    k+Q(s) >= floor(log2(2*3^k-1)) = k log2(3)+O(1),

a contradiction. This is a finite-integer fuel contradiction for a proposed
interpretation, not a divergent orbit inferred from a sequence of starts.

## Evidence, scope, and remaining gap

`evidence/main.py` is the solver-free entry point for these identities.
It rebuilds every formal state from the leading one, applies only PP=P and
NNN=0, imposes only the specified literal readout substitutions, and checks
all Gram entries and all length balances as integers. The search script
uses a numerical LP and row selection only to find candidates; no numerical
status or residual is a premise of the theorem.

This closes the idempotent-zero branch for every square-zero or cube-zero
odd increment in every dimension. The
[[theory/models_computation/weak_proper_interpretations/L8308_projection_fourth_power_zero_obstruction/_index|fourth-power-zero theorem]]
uses different identities to handle that next order. Nonidempotent zero
maps, nilpotency orders above four and expanding signed maps still need
separate arguments. The orthogonal format with squared Euclidean readout
has a separate
[[theory/models_computation/weak_proper_interpretations/L8307_orthogonal_carry_martingale_obstruction/_index|all-dimensional exclusion]].
No four comparison invariant sets or actual weak interpretation have
been supplied.

The records are for 3x+1. The 3x-1 and 5x+1 controls change the native targets
and are not inferred to satisfy these identities. Bounded cycles remain
consistent with weak properness; the proof makes no claim of divergence for
either control. The formal-state substitution and finite all-ones consumer are derived here; no external feature-to-state bridge is assumed.
