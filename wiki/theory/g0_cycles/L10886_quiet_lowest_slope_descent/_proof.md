---
name: theory/g0_cycles/L10886_quiet_lowest_slope_descent/_proof
desc: "Argument and exact qualifications for L10886."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-12-04T04:12:38Z
---

# theory/g0_cycles/L10886_quiet_lowest_slope_descent/_proof

***

The complete author argument with its stated hypotheses follows. Use [[research/g0_cycles/dyadic_hole_lifting/actual_transport/conventions|the actual BOD conventions]].

Sections 1 and 2 below give the whole deterministic deduction. The later sections of [[research/g0_cycles/dyadic_hole_lifting/actual_transport/quiet_clusters|quiet clusters]]
are applications with their own additional hypotheses, not part of this statement.

Verification record: author argument and exact checks only. External premises
retain the qualifications at their consumption sites. No independent review
or promotion is claimed.

## 1. The quiet estimates used here

Write mu_i=3^i/2^S_i, P=3^(K-1)/D, and gamma_i for the difference of the
ACTUAL normalized integer coefficient vectors. Set

    Lambda=sum gamma_i mu_i,
    lambda_j=sum_(i in C_j) gamma_i mu_i,
    w_j=P Lambda+(1/3) sum_(i in clusters after C_j) gamma_i mu_i.

The C_j are consecutive clusters. Each cluster has span at most c Theta;
successive clusters have nonclosing gaps at least Gamma Theta. The first
scale Theta is a sufficiently large fixed multiple of log(K+2). The
standard empty-band selection among all internal and exterior gaps gives
such clusters, with Theta itself bounded by a fixed multiple of log K.
Gamma is selected large after the absolute constants below are fixed.

Use the separately assumed simultaneous global logarithmic content event for
both nonaligned forms. Thus s_max+alpha*t_max<=C log K<=C' Theta. Its
standing is author-recorded, not independently audited here. Also use the
simultaneous type-density event and the quietness definition of L8599:
fewer than T_q=C_q log K usable blocks on each gap. The T_q-th free block
of a long gap lies within O(log K) letters of its lower end b_j. The
exact response identity therefore yields, uniformly on each such gap,

    |w_j| <= B mu_(b_j),              B<=2^(C_q' Theta).       (Q)

Support-block permutations are exposed; proposed heights and normalizers
remain realization events. This is the existing quiet bound, in the
rescaled block-constant convention used by `wiki/research/g0_cycles/dyadic_hole_lifting/actual_transport/evidence/util/affine_responses.py`. It is not a new
independence assertion. None of the following deterministic reductions
unions over possible top completions.

For a nonzero cluster slope referenced at a_j=min C_j, integer primitive
coefficients give the elementary denominator bound

    |lambda_j/mu_(a_j)|
       >= 2^(-s_max-F_j) 3^(-t_max),                        (I)

where F_j is the exponent sum within the cluster. This holds for the
WHOLE slope, including cancellation, and retains the actual coefficients.
It uses no bound on their ordinary sizes and no primitive divisor is
replaced. DENS gives F_j<=3 span(C_j)/2+3. Across a nonclosing gap of
length G, mu increases by at least 2^((alpha-3/2)G-3).

## 2. Bounded lowest slope forces every higher slope to be zero

**Proved elementary implication.** Suppose there are at least two
clusters, and the lowest cluster satisfies

    |lambda_0| <= B_0 mu_(b_0),       B_0<=2^(C_0 Theta).     (BL)

Then (Q) on the first internal gap and

    3 w_0=(3P+1)Lambda-lambda_0

give |P Lambda|<=(B+B_0/3)mu_(b_0). For the highest cluster C_r,

    lambda_r=3(w_(r-1)-P Lambda).

Since mu_(b_0)<=8 mu_(b_(r-1)), (Q) bounds its modulus by
2^(C_1 Theta) mu_(b_(r-1)). If lambda_r is nonzero, (I) and the
incoming gap give the incompatible lower bound

    |lambda_r| >= mu_(b_(r-1))
                 *2^((alpha-3/2)Gamma Theta-C_2 Theta-3).

Choose Gamma so (alpha-3/2)Gamma>C_1+C_2+1. Hence lambda_r=0.
Descend through the remaining clusters: already vanishing higher slopes
drop from the suffix in (Q), so the identical argument proves

    lambda_j=0 for every j>=1.                            (DESC)

No after-support or short terminal arc is required. If Lambda=lambda_0
is also zero, the actual gap lies in 2Z, by the retained alias argument.

This improves the bottom-separated reduction on a specified class; it
does NOT prove (BL) for arbitrary canonical triangles. In particular,
the actual lower coefficient 2^76-1 in the retained long return is a
warning against declaring every bottom coefficient local.

### A second consequence, after higher slopes vanish

If the lowest cluster is in the initial O(Theta) rows, (DESC) holds,
Lambda!=0, and the recipe is quiet, then

    P<=2^(C_3 Theta),  x0<32P<=2^(C_3 Theta+5).             (BOTTOM)

Indeed (I) gives |Lambda|>=2^(-C_4 Theta) and (Q) on the first
gap gives |P Lambda|<=2^(C_5 Theta). This deduction requires no size
bound on the lowest coefficients. It is a statement about a quiet,
nonconstant realized recipe, not a universal upper bound on the
convergent's height h. This avoids assuming h=O(log K).
