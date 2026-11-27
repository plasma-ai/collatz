---
name: research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/scalar_kernels/reset_fibers/value_classes/odd_dual
desc: "A full binary value layer is one affine lattice coset; its complete odd dual controls the selected Euclidean price with an explicit dimension loss."
tags: []
sources: []
created: 2026-10-29T21:15:00Z
updated: 2026-10-29T21:57:21Z
---

# research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/scalar_kernels/reset_fibers/value_classes/odd_dual

***

The target remains L527: one positive integer source, with checkpoint depths
tending to infinity at all sufficiently late present-dominated times. The
finite-window operation is continued without assuming that a prescribed value
or polynomial is the cheapest way to obtain a nonzero value. The results are
author-derived; no cofinal H1 estimate or independent tier is supplied.

## One complete coset optimizes the raw window gain

Let K be the complete integral contact lattice, V=span_R K, and f:K to Z
the actual original evaluation. Suppose f(K)=delta Z, delta>0, nu=v2(delta).
For h>=0 put

    A_h={S in K : f(S)=2^(nu+h) mod 2^(nu+h+1)},
    lambda_h=min_(S in A_h) ||S||.

Each A_h is nonempty. It is one affine coset of the FULL rank-k lattice
Gamma_h={S in K : f(S)=0 mod 2^(nu+h+1)}, whose index in K is 2^(h+1).
This reduction works for any norm. The exact computations use the ordinary
Euclidean coefficient norm; no odd saturation changes K.

If the old value order is nu+r, r>0, precisely A_0 through A_(r-1) retain
a nonzero binary boundary character. Doubling maps A_h into A_(h+1), so

    lambda_(h+1)<=2 lambda_h,
    max_(0<=h<r)(nu+h-log2 lambda_h)
       =nu+r-1-log2 lambda_(r-1).                      (1)

Thus the best RAW coefficient gain over the whole surviving window is one
closest-vector problem, including all odd value multiples, actual-root
corrections and original polynomials. The preceding finite odd-part cutoff
need not be searched fiber by fiber.

For an ABSOLUTE coefficient allowance A, earlier layers cannot be discarded:
feasibility requires lambda_h<=A separately, and doubling doubles cost.
Nor does the raw coefficient optimum optimize the primitive original-image
price, which uses a different norm and full image content.

For any occupied layer write b=nu+h+1, Gamma=Gamma_h and choose t in A_h.
Then A_h=t+Gamma, 2t belongs to Gamma and t does not. The coset has order
two automatically. This does not make it cheap.

## The full odd dual controls the selected cost

Use the Euclidean metric on V. With Gamma* its intrinsic dual, set

    O={w in Gamma* : <w,t> belongs to Z+1/2},
    mu=min_(w in O)||w||, lambda=dist(t,Gamma), k=rank K.

The full dual splits into an even sublattice and this odd coset. Both minima
exist and are positive. The useful exact inequalities are

    1/(2 mu)<=lambda<=(k+2)/mu.                        (2)

The lower bound is Cauchy: any primal representative paired with any odd dual
has a nonzero half-integer pairing. The upper bound specializes pointwise
transference to two-torsion. Here is its full Gaussian argument.

Define theta_a(L+v)=sum_(x in L+v)exp(-pi a||x||^2). Poisson summation
and the Gaussian Fourier transform give theta_a(L+v)<=theta_a(L) and
theta_(a/2)(L)<=2^(k/2)theta_a(L). If every coset point has norm at least q,
splitting each exponential in half yields

    theta_a(L+v)/theta_a(L)
        <=2^(k/2)exp(-pi a q^2/2).                    (3)

Let E be the even sublattice of Gamma*. Poisson summation with its two
possible character signs gives

    theta_a(Gamma+t)/theta_a(Gamma)
      =(theta_(1/a)(E)-theta_(1/a)(O))
       /(theta_(1/a)(E)+theta_(1/a)(O)).

Take a=pi mu^2/((k+4)log 2). Equation(3) bounds the odd/even dual theta
ratio by 1/4. The primal ratio is therefore at least 3/5, hence at least 1/2.
Applying(3) on the primal side proves

    lambda mu<=(log 2/pi)sqrt((k+2)(k+4))<k+2.

This proves(2). A single short odd dual gives a LOWER bound on lambda.
It cannot supply the upper bound: that needs a lower bound on the ENTIRE
odd dual minimum. A finite list of dual vectors does not suffice.

The argument also applies after an isometry to a specified positive Euclidean
metric, with its corresponding dual metric. Numerical prices cannot be
transferred between unweighted coefficients and a source-weighted or combined
coefficient/image metric. The [[theory/g1_tower/L11763_pointwise_dual_price/_index|existing pointwise dual theorem]] provides the general affine comparison. The Gaussian argument above derives this two-torsion specialization directly; it is not a new general transference theorem.

## Literal coordinates and the one-integer consumer

Let A contain every coefficient equation, so K=ker_Z A is primitive in the
ambient coefficient lattice Z^m. Indeed, Z^m/K is isomorphic to the
integer image of A, hence is free abelian. An integral basis of K therefore
extends to a basis of Z^m, so every integral functional on K extends to
Z^m. With pi_V the orthogonal projection onto its real kernel,

    K*=pi_V Z^m.

Let a(C) be the integral ambient evaluation row and g_C=pi_V a(C).
The modular quotient is cyclic of order 2^(b-nu), and g_C/2^b generates its
full dual quotient. It pairs with t as a half-integer, while K* pairs
integrally. Thus

    Gamma*=K*+Z g_C/2^b,
    O=K*+(2Z+1)g_C/2^b,
    mu=2^(-b) min_(j odd,z in Z^m)
         ||pi_V(j a(C)+2^b z)||.                      (4)

This is the entire odd projected class, not a chosen dual certificate,
rational relaxation or image index.

For the literal triangular module deg S_j<=s+j,

    E(S)(X)=sum_j 3^(s+j)S_j(2/3)(1-X)^j,
    a(C)_(j,i)=2^i 3^(s+j-i)(1-C)^j,
    m=(d+1)(s+1)+d(d+1)/2.

For ONE ordinary integer C>=2, projection does not enlarge a(C), and
g_C/2^b itself is in the odd dual. Consequently

    mu<=sqrt(m)3^s[3(C-1)]^d/2^b,
    H=(b+log2 mu-s log2 3-(1/2)log2 m)/d
       <=log2(3(C-1)), d>=1.                          (5)

This is the integer consumer in dual form. It does not forbid an
H1-conditioned contradiction supplier: a cofinal H1 lower bound making H
unbounded would contradict(5).

The corresponding fully debited primal coefficient gain is

    G=(b-1-log2 lambda-s log2 3-(1/2)log2 m)/d.

The exact transference loss is

    H-(1+log2(k+2))/d<=G<=H.                           (6)

For growing d with s=O(d), it is O(log d/d). In other regimes the displayed
loss must remain; bare unbounded dual and primal quantities are not silently
identified.

An actual-H1 supplier violating(5) remains target-equivalent by the integer
consumer and converse vacuity. No strictly weaker K or referee ruling is
asserted. The concrete tool is the shortest vector in(4), or its completely
priced primal coset with loss(6).

## Safe finite-prefix dependence

K and a(C) modulo 2^b determine the selected coset. If C'=C mod2^B,
B>=b, their complete evaluation rows agree modulo 2^b. Provided the whole
source head is unchanged, their primal cosets are IDENTICAL. With the same unweighted coefficient
metric, their minima and intrinsic odd duals are identical as well. A
source-dependent metric must be held fixed or priced again. The selected exact valuation is b-1.

This is a safe replacement for the failed operation of manufacturing ever
higher valuations at changing finite real centers. It claims nothing beyond
the common precision. An infinite formal source supplies no fixed ordinary
row a(C) with the archimedean bound(5). Increasing finite realizers recover
finite residues, not one integer realizing the entire word. The integrality
input is exactly the fixed finite row in(5).

## The attempted H1 estimate and its failure

For an integral row basis B of Gamma, each squared dual norm is a positive
integer divided by det(BB^t). Hence the available determinant estimate is

    mu>=1/sqrt(det(BB^t)),
    lambda<=(k+2)sqrt(det(BB^t)).                      (7)

The modular index contributes exactly 2^(b-nu). The primitive row lattice
of the full coefficient system and its primitive kernel have the same
covolume. An independent set of integer constraint rows has at least that
row covolume, so Hadamard bounds the kernel covolume by the product of their
Euclidean norms.

On a hypothetical divergent H1 integer orbit, [[theory/g1_tower/L11053_distinct_odd_source_price/_index|the distinct-odd-state real-prefix estimate]] gives

    sum_(l<N)2^E_l(2/3)^l=O_C(N^(1/6)).

Indeed G=(F+1)/(1-z), and the nonnegative truncated G series at 2/3 is at
most 3(1+sum_(l<N)c_l(2/3)^l). A contact row at
degree l is therefore bounded by

    sqrt(m) A_C^d (N+1)^(d/6)(3/2)^l

for fixed A_C>=1. This yields the available logarithmic covolume estimate

    (b-nu)+(log2(3)-1)N(N-1)/2
       +N[d log2 A_C+(d/6)log2(N+1)+(1/2)log2 m].       (8)

The exact modular contribution cancels b in the resulting bound on H,
leaving nu minus the kernel cost. Eliminating the initial identity rows
shortens that cost but does not remove its quadratic-in-N estimate. Fractional contact has N of order d^2, while b is of
order N in the tested regime. Thus this bound loses the desired margin.
This is a failure of the determinant estimate, not a lower bound on the
actual selected cost or an impossibility theorem for stronger dual methods.

Rank, total index and phase order do not supply the needed replacement. What is missing is a lower
bound on the ENTIRE odd projection class(4) using complete literal H1
stretches at the same cuts. Homogeneous row bounds and qualitative
nonvanishing do not give that minimum.


## Relation to the existing value-fiber construction

The unrestricted real-limit theorem and finite boundary window are in
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/scalar_kernels/reset_fibers/value_classes/full_fibers|the complete value-fiber construction]]. The full binary coset includes all odd value
multiples, so its two-torsion phase differs from the phase of a fixed exact
value fiber. The source-seven control remains9(M-7)/4096. Positive ternary,
signed ternary and quinary cycle controls retain zero full actual-value
ideals; their nonzero binary cosets are empty. No map-independent lattice
argument here excludes those cycles.


**Verification record.** Complete author argument, with the real-prefix input at its recorded author standing. No independent review is claimed. The [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/scalar_kernels/reset_fibers/value_classes/finite_tests|finite tests]] and [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/scalar_kernels/reset_fibers/value_classes/evidence/_index|exact evidence]] separate full-coset optima from absolute-budget feasibility and primitive-image price. They do not prove a cofinal lower bound on the full odd dual.
