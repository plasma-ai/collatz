---
name: research/spine_potential/paid_excursion/paid_ancestry/asymptotic/source_bounds
desc: "The ladder deficit, normalized potential, and binary-precision cut retain their exact original-source obligations."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# research/spine_potential/paid_excursion/paid_ancestry/asymptotic/source_bounds

***

Fix the same positive original m throughout a live prefix and use
the notation of the
[[research/spine_potential/paid_excursion/paid_ancestry/asymptotic/_index|arithmetic sketch]].
The following identities delimit candidate source prices. They do
not supply an asymptotic upper estimate.

## The ladder deficit is the unpaid price

If alpha_i are the coefficients of its N primitive factors, then

    sum_(i=1)^N log(q/alpha_i)=log(q^N/lambda_u).

Bounding this sum by log(C_m Gamma_u), with
Gamma_u=(x_u+1)/lambda_u, is exactly q^N<=C_m(x_u+1).
Treating that bound as an independent estimate only renames GAP S.

For1<q<=2 and u<=floor(log2 m), one does have the elementary
paid bound

    q^N<=q^u<=m^(log2 q)<=m<x_u+1.

Here N<=u, and positivity of the affine carry with lambda_u>=1
gives x_u>=m. This uses the same actual m; it controls only the
time before its available binary precision.

Cutting there does not necessarily produce another live prefix.
At m=27, the precision cut t=4 has state47. At u=58 the state is46
and the original coefficient is

    lambda_58=450283905890997363/288230376151711744>1,
    lambda_58/lambda_4=16677181699666569/18014398509481984<1.

The entire original path is live through this point, but the suffix
from the cut is not. Its primitive live-prefix count is therefore
unavailable. A valid selection can move to an actual future
coefficient minimum only by paying the skipped portion. Its price
is still open. This is distinct from, and consistent with, the
first-selected-endpoint failure in
[[research/spine_potential/paid_excursion/paid_ancestry/integer_tail|the native cover analysis]].

## A normalized potential is equivalent to the uniform rank price

Let the vertices be positive integer states and the edges be actual
primitive words. Suppose a potential Psi satisfies Psi>=0, increases
by at least log q along each edge, and obeys
Psi(z)<=log(C(z+1)). Telescoping along any length-N path gives
N log q<=Psi(z), and hence q^D(z)<=C(z+1).

Conversely, if that rank price holds, Psi(z)=D(z)log q works:
appending an edge to a longest path proves D(z)>=D(n)+1 for every
edge n->z. Finiteness and strict increase of positive primitive
vertices are supplied by
[[theory/spine_potential/paid_excursion/L9003_primitive_predecessor_rank/_index|L9003]].
Thus the potential formulation needs a new arithmetic upper bound,
not just its triangular recurrence. Without a uniform lower bound
on Psi, telescoping keeps -Psi(m) and gives only a source-dependent
constant. That original evaluation may not be discarded.

## Adaptive word centres keep the same payment problem

For a word with complete affine map F(x)=lambda x+b and
lambda!=1, the dual satisfies theta_end=lambda theta_start-b.
Its centre s=b/(lambda-1) obeys

    theta_end-s=lambda(theta_start-s).

This permits a word-dependent centre but does not pay its value at
the original. Repetitions with their complete period and suffix
costs are covered by
[[theory/spine_potential/paid_excursion/L9019_complete_repetition_and_source_payments/_index|L9019]].
[[theory/spine_potential/paid_excursion/L9025_complete_payment_avoidance/_index|L9025's complete-payment counterconstruction]]
prevents those two payments alone from supplying a uniform price.
Different adaptive forms are not ruled out by that obstruction;
no additional form with a proved original evaluation bound is
constructed here.

The complete height products of
[[theory/spine_potential/paid_excursion/L9027_native_dual_height_product/_index|L9027]]
keep all coordinate factors at2 and3. Dropping one would lose a
denominator charge rather than establish a smaller native product.
The positive native3x-1 cycle5,7,10 has the opposite dual sign;
native five has a different coefficient and shadow floor. These
controls are retained wherever the corresponding formula is tested.
