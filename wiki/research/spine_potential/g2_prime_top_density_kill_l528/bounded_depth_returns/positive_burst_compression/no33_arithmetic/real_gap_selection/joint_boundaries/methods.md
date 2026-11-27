---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/joint_boundaries/methods
title: "Joint lifts, conditional height and failed shortcuts"
desc: "The live uniform constructions, their tested repairs and the precise missing degree, integral-height and image inputs."
tags: []
sources: []
created: 2026-10-29T08:30:00Z
updated: 2026-10-29T08:30:00Z
---

# Joint lifts, conditional height and failed shortcuts

***

## Conditional product height and original-image escape

Assume mu_max<=alpha n^2+O(n), and choose t=(alpha+eta)n^2+O(n), eta>0.
All profile capacities t-mu_i+1 are >=eta n^2+O(n). The predictable
shifted-degree argument for the literal profile module and the weighted-minima proof of [[theory/models_computation/burst_compression/L9944_surplus_degree_product_height/_index|L9944]]
then yield a full function-field family with

    log2 product_i H(R_i)=O(n log n/eta).

This uses the literal coefficient lattice and all equations. For clarity,
one may use [[theory/models_computation/burst_compression/L9944_surplus_degree_product_height/_index|L9944]]'s Euclidean bound
`product lambda_l <= N^(N/2) covol(L_t)`, with N=dim B_t=O(n^3), instead
of bringing in Vaaler's cube-section theorem. Independent original rows
have norms <=sqrt(2n+1), so log covol=O(n^3 log n). Divide the weighted
product estimate by the minimum capacity eta n^2. The conversion to
coordinate l1 heights costs only O(n log n) for the whole family.

Here is the weighted step explicitly. Choose a shifted row-reduced rational
basis with indices mu_0<=...<=mu_n, and put w_j=t-mu_j+1 and
S_j=sum_(i<j)w_i. Predictable degree identifies B_t with the tuples of
polynomials of respective degree at most t-mu_i. Its intersection with any
function-field subspace of rank j has rational dimension at most S_j:
project injectively onto j pivot coordinates, whose capacities sum to at
most the j largest capacities. No height estimate on this rational basis
is used.

Let lambda_1<=...<=lambda_N be Euclidean successive minima of the actual
integral lattice, attained by independent rows v_l. Greedily take the first
row increasing function-field rank; if its j-th norm is eta_j, the capacity
bound puts its index at most S_(j-1)+1. Partition the minima into blocks
of lengths w_0,...,w_n. Each entry of block j is at least eta_(j+1), so

    product_j eta_(j+1)^w_j <= product_l lambda_l
        <= N^(N/2) covol(L_t).

The last inequality is the Euclidean form of the minima estimate in L9944;
the unit ball contains the cube of side 2/sqrt(N) in an orthonormal basis.
All eta_j>=1 because the vectors are nonzero and integral. Dividing logarithms
by min w_j>=eta*n^2+O(n) bounds sum_j log eta_j by O(n log n/eta).
Coordinate-l1 conversion costs only O(n log n) in the product. This proves
the conditional product-height assertion while leaving specialization open.

With the candidate alpha=1/2, eta=1, all these field rows would be paid,
with leading surplus c0-3log2(3)>0. Thus quadratic slack is an affordable
repair of the false small-slack theorem. Both the universal cutoff and
point transversality are still missing. This conditional argument is not
an unconditional height bound on the final representatives.

## Cheap field rank need not reach the required image

The field-first test selected rows by increasing l1 height and independence at
Y=2 over a large finite field, never by their values at q or by bottom
jets. At n=4,t=16 and n=6,t=9,36, on TM, random and center words, all nine
selected full field families happened to have full point rank. In each
case a nonzero polynomial minor was computed exactly and had zero
multiplicity at 9Y-8. Its factorization was also computed. These are
finite tests of a root-avoidance construction, not its proof.

Jet fullness of the selected family often failed. For TM6,t=36 the seven
selected rows have full point rank seven but bottom rank only two mod 2;
the logarithm of their l1-height product is about 34.44. For rand1 the
corresponding ranks are seven and five. Thus insisting that an arbitrary
C' family already covers every jet is an unjustified extra assertion.
The sufficient existential joint-lift supplier itself is not refuted.

A direct control inside the literal profile body is also retained. Start with
any full point family R_0,...,R_n in B_t and replace it by

    R_0, R_0+(9Y-8)R_1, ..., R_0+(9Y-8)R_n.

These exact integral rows lie in B_(t+1), have full function-field rank,
but have point rank one. At TM4, using t=1, the masked family has H=121
and uniform strict surplus 216 in B_2. So even paid **full field rank**
does not imply full point rank. Subtraction followed by exact division
repairs this particular mask at its actual cost. It is not a refutation
of the existential supplier. [[theory/models_computation/burst_compression/L9976_paid_partial_point_transversality/_index|L9976]]'s stronger original-pair warning about
paid partial *point* rank is retained in the executable controls.

The small exterior multiplicity bound from [[theory/models_computation/burst_compression/L9944_surplus_degree_product_height/_index|L9944]] remains available under
C'. It does not pay degree-preserving row saturation: the retained
rational-point recovery may charge cubic denominators, and the tested
factorizations provide no uniform root exclusion. This is the exact open
failure point of the root-avoiding selection route.

## Bit-flip transfer and exact elimination

The fixed-slack bit-flip lift mechanism is false as a uniform statement:
one bit turns the zero-word B_1 full span into an edge body whose image
rank is only n, for n>=4. No finite height multiplier repairs a missing
direction at that cutoff. The correct repair must allow the quadratic
slack above, or a proved cofinal order selection. A height-transfer theorem
at such a larger fixed slack remains open; the explicit edge repair does not prove it.

Pure unit back-substitution also stalls, already on TM4: 48 unit pivots
leave a nonzero residual system (10 variables, four nonzero rows) with
coefficients as large as 97. Thus a claimed all-unit elimination must not
replace the actual remaining equations.

A working exact repair is to retain the residual system, obtain its integer
kernel by HNF, lift through all recorded unit substitutions, then apply
LLL just to the lifted kernel. Every original coefficient equation is
checked. This avoids using LLL on a large transposed constraint matrix.
At TM12, slack 1, the original system has 1194 variables and 1180 nonzero
rows; 881 unit pivots leave 313 variables and 299 residual rows. HNF gives
25 kernel rows. Their raw lifted coefficients can have 1012 bits; the
reduced basis has maximum coordinate l1 height about 2^46.615. The random
fixture has 1038-bit raw coefficients and about 2^63.917 after reduction.
The exact construction proves no uniform HNF or LLL height estimate. The remaining general height bound is still [JOINT]
or direct paid original-pair selection, not a consequence of the runtime.

## Formal closure and its insufficient approximate price

For TM at n=10, the formal l1 height through L=100 is about 2^94.47,
well below the proved bound. Nevertheless **every one of the eleven
truncated basis rows has a nonzero normalized residual beginning at 101**.
The analogous first residual is L+1 for the tested TM, random and center
rows at the smaller orders too. Truncation therefore fails as a map into
L_t. This is an exact failure, not merely absence of a proof.

Allowing those residuals does not rescue the current uniform price. With
common relative truncation L, the first local equation gives only

    W >= 99n^2+68n+7+3L,

before taking the minimum with the exact far-tail precision. The same native
height bound is at most `5H*3^(E+2L)*(8/9)^(n^2)`. Their certified surplus
has leading terms

    (96-66log2(3))n^2 + (3-2log2(3))L - log2(H),

both displayed numeric coefficients being negative. This is failure of
that sufficient certificate, not a lower bound against every approximate
method or against the actual pair height. The retained original equations
must not be discarded.

The always-exact repair is Cramer's rule: free block det(A) times the
identity and even block -adj(A)C. It has integral coefficients, bottom
free identity (det A(0)=1), full point rank at q (det A(q) is a 2-adic
unit), and coefficient l1 height <=n!. Its degree bound is cubic. It
proves eventual integral jet surjectivity, but does not pay the cutoff.

**Exact open link [JOINT].** Choose free polynomials and their exact even
lifts so that every component has relative degree <=s_k-o_k+t, the free
bottom jets span modulo two, and the actual coefficient height satisfies

    log2 H+2t log2(3) < c0 n^2+c1 n+7-log2(5)-omega(1).

Equivalently, close the formal top tail with integral corrections of zero
bottom jet at that paid cost. The bottom basis is explicitly small;
the degree and integral top correction, including all remaining equations,
are unproved. The expensive-lift control x=K(2y+z), K=8 and 2^64, is
retained. It rules out inferring this correction cost from the small quotient.

## Exact coefficient-kernel procedure

Encode one variable per allowed coefficient (k,e), and one zero-one equation
per (i,e+Phi(i-k)). Eliminate only coefficients +1 or -1, recording every
substitution. A pivot with coefficient c in {1,-1} gives the exact integral
expression x_v=-c*sum_(w!=v) a_w x_w; elimination is an isomorphism of
integral kernels. Choose a sparse pivot to limit fill, but no mathematical
claim depends on that heuristic.

For the retained residual matrix A, compute U A^transpose=H in Hermite
normal form, with U unimodular. The rows of U corresponding to zero rows
of H are a full integral kernel basis; the nonzero H rows are independent.
Back-substitute through every recorded unit pivot. LLL is applied only to
this kernel basis. Finally check every original polynomial equation, every
coordinate window, every actual point value and both full original integers.
This procedure preserves saturation, but its intermediate or final height
has no uniform theorem here. The formal chart cannot justify omitting the
residual HNF stage.

The retained Thue-Morse word is fixed at all orders. Center words and the
seeded random fixtures are explicitly finite tests. Native-three strict
surpluses at TM12 are 2216..2223, with native exponents removed 456..459;
native-five surpluses are -5143..-5138. The order-12 seeded random fixture
has ternary surpluses 2196..2203 and quinary surpluses -5154..-5149. These
numbers use the complete unchanged prefix of each stated fixture.

The evidence entry point also repeats the nine field-first selections,
exact nonzero minor factorizations and point multiplicities, the paid
specialization mask with H=121 and strict uniform surplus 216, the TM10
formal residual, and the exact small-slack witness repairs. These are
finite certificates, not estimates on all binary words.


## Homogeneous local-price reformulation

For any nonzero integral r in ker T(q), put tau=q^M z,

    c_k=(2M+5)k+e_(M-k), e_j=j(j-1)+2C_j+5j,
    w_k=3Mk+3 binom(M+n+1-k,2)+3C_(M+n+1-k)+7(M+n+1),
    A_infinity(r)=max_k(|r_k| tau^k),
    A_3(r)=max_k(3^c_k |r_k|_3),
    A_2(r)=max_k(2^(-w_k) |r_k|_2),
    S(r)=-log2(5(2n+1) A_infinity(r) A_3(r) A_2(r)).

The native exponent is E_r=max_k(c_k-v3(r_k)), and the coordinate error
precision is W_r=min_k(v2(r_k)+w_k), as in L9979. The complete real pair
height is at most 5(2n+1)3^E_r max_k(|r_k|tau^k), by bounding each actual
partial sum. Thus S(r) is a certified lower bound on surplus. It is invariant
under r -> +/-2^a3^b r whenever the scaled vector remains integral.

For each nonzero r_k, the integer product formula gives
|r_k| |r_k|_2 |r_k|_3>=1. Bounding each of the three maxima by its k-th
term therefore gives the ceiling

    S(r)<=w_k-c_k log2(3)+k log2(1/tau)-log2(5(2n+1)).

This is a ceiling on that sufficient certificate, not on the actual pair
surplus. It neither supplies short integral representatives nor forces
successive minima to be balanced. The paid zero-pair control still applies.
The polynomial body is one way to supply vectors for this reformulation,
not an extra source hypothesis.

## Coefficient-dependency defect

For t>=0, let N_t be the number of allowed coefficient variables and Eq_t
the number of nonzero coefficient equations, and set

    delta_t=dim B_t-(N_t-Eq_t).

Each variable appears with coefficient one exactly once in each of the n
polynomial equations. Summing all coefficient rows belonging to one equation
therefore gives the all-ones vector. Differences between the sums for
successive equations are n-1 independent row dependencies; hence
delta_t>=n-1. This is the coefficient form of T(1) having all entries one.

Suppose the exponent support of each polynomial equation is an interval at
some t0>=0. It remains an interval as slack increases. Then N_t-Eq_t grows
by 2n+1-n=n+1 at each step beyond t0. The evaluation-kernel identity yields

    delta_(t-1)-delta_t=(n+1)-rank(ev_q B_t)>=0.

Thus the defect is nonincreasing, and full point rank at a step is equivalent
to equality of the two successive defects. In particular delta_(t0)=n-1
would imply full point rank for all t>t0. This is a conditional rank criterion;
it does not assert that the defect reaches n-1 for every word. Constant and
periodic words can have additional dependencies, and the sharp edge examples
rule out the attempted universal small cutoff. The repaired quadratic cutoff
and any cofinal good-order version remain open.
