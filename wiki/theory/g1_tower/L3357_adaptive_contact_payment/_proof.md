---
name: theory/g1_tower/L3357_adaptive_contact_payment/_proof
desc: "Exact Schur and image-index costs, block containment, unchanged full-prefix margin, and the transverse price of extra odd divisibility."
tags: []
sources: []
created: 2026-10-27T13:06:38Z
updated: 2026-10-27T13:06:38Z
---

# theory/g1_tower/L3357_adaptive_contact_payment/_proof

Throughout a is an odd prime, with applications a=3 and a=5.
All source coefficients, including f_0, remain in the formulas. The ambient
integer image is saturated at every odd prime; coefficient content is never
substituted for endpoint content.

## 1. A contact row has two separate costs

Fix n, a coordinate support, and a rank-two image of K_(n,N). Let K denote
the full coefficient module over Z_(2), and let V=K tensor R. Write T:V->R^2
for the evaluation image and F=ker T. Equip V with the weighted coefficient
Euclidean norm. Let L:R^2->V be its minimum-norm right inverse, with squared
image norm Q(w)=||Lw||^2. Thus V=L(R^2) orthogonal-sum F.

The next contact condition is the linear functional

    h(P)=[Pf]_N=0.

Let b(w)=h(Lw), and let delta=||h restricted to F||_*^2, where the dual norm
comes from the coefficient norm. If delta>0, the new image still has real
rank two, and its exact minimum lift is

    L_new(w)=Lw-b(w) h_F^sharp/delta,
    Q_new(w)=Q(w)+b(w)^2/delta.                         (1)

Indeed every old lift is Lw+z with z in F. The least norm z satisfying
h(z)=-b(w) is the displayed multiple of the Riesz vector h_F^sharp.
Its norm is b(w)^2/delta and it is orthogonal to Lw. If delta=0 and b is
nonzero, the new image is the line b(w)=0. If delta=b=0, the new row is
redundant. These cases are exhaustive.

For computation, if B is a row basis of K, E its weighted Gram matrix,
I its two-column image matrix, and h the column of new-row values on B,

    Q=(I^t E^-1 I)^-1,
    t=I^t E^-1 h,
    delta=h^t E^-1 h-t^t Q t,
    b(w)=w^t Q t.                                      (2)

No integer lattice index is included in (1). It must be paid separately.
Let Lambda be the complete odd-saturated integer image. Choose an integer
basis w_1,w_2 of Lambda and lifts l_1,l_2 in K. The image of h on the
zero-image module is an ideal

    h(F intersect K)=2^t Z_(2)

for a finite integer t if h is nonzero there. Put beta_i=h(l_i). Then

    Lambda_new={c_1 w_1+c_2 w_2:
                c_1 beta_1+c_2 beta_2 belongs to 2^t Z_(2)},
    [Lambda:Lambda_new]=2^kappa,
    kappa=max(0,t-min(v2(beta_1),v2(beta_2))).            (3)

When both beta_i vanish the index is one. The condition does not depend on
the chosen lifts: changing a lift changes beta_i by the free ideal. To prove
(3), a coefficient lift can satisfy h=0 precisely when its h-value can be
cancelled by a zero-image vector. The nontrivial condition is one surjective
linear congruence modulo 2^kappa after dividing by its least valuation, so
its index is exactly 2^kappa. All denominators in this argument are odd.

In a 2-saturated coefficient basis B, integer HNF row operations separate
two image rows from a basis of the zero-image module. Scaling the first
two images to the 2-primary HNF basis uses only odd denominators. Thus t
is the minimum valuation of the new-row values on the free rows; beta_i
are its values on the two adjusted image lifts. This is exactly the
procedure checked against independently recomputed new images.

The elementary source precision changes by

    M_(N+1)-M_N=1+e_(N-n).

There is no equality between this change and kappa. For example on the
actual positive seed-27 orbit, n=18 and N=25->26, they are 2 and 4.
The guarded Euclidean minimum increases by 4.0182409... bits. This
disproves a rowwise estimate that pays only the new elementary precision.
It is not an H1 counterexample or a refutation of a cofinal estimate.

## 2. Block containment is a valid but lossy repair

At fixed n, let two contacts N_0<N_1 both have rank-two images. Write
H_0,H_1 for integer row bases of their complete images, and
U=H_1 H_0^-1. This is an integer matrix. Suppose its Smith factors are
2^s and 2^e, s<=e. Then

    2^e Lambda_0 is contained in Lambda_1.              (4)

The exponent e, not the sum s+e, is the sharp uniform scalar in (4).
One can compute it without a full Smith reduction: s is the minimum
valuation of the nonzero entries of U, and e=v2(det U)-s. For an odd prime
a, multiplying by 2^e preserves the guard a|u, a not dividing v. Hence

    mu_1 <= 2^e sqrt(lambda_max(Q_0^-1 Q_1)) mu_0.      (5)

The matrix Q_0^-1 Q_1 has positive real eigenvalues even though it need
not be symmetric in these coordinates: it is similar to the symmetric
positive matrix Q_0^-1/2 Q_1 Q_0^-1/2. Since Q_1>=Q_0, its eigenvalues
are at least one. Its trace lies between its largest eigenvalue and
twice that eigenvalue. The executable checks use the rational trace as
an upper bound, so no floating threshold enters the conclusion.

Formula (5) attacks blocks rather than multiplying one-row worst costs.
It still need not follow a cheap vector through the sublattice: it scales
every old image uniformly. A potentially useful bound must control the
actual selected direction, its complete content, and its new lift, rather
than replacing them by this worst-direction scalar containment cost.
The retained executable evidence recomputes the finite comparisons.

On the retained formal support at n=181, the block 288->301 has e=13,
precision gain 27 and half-log trace 7.5057004..., so (5) certifies more
than six bits of improvement in the Euclidean ceiling margin. The strict
six-bit comparison is checked as a rational inequality. In contrast,
270->289 and 270->301 give lower bounds -27.3458... and -8.8092... on
that improvement. Their negative bounds say only that this uniform
transport estimate fails there. Actual minimization on 270->301 gains
63-49.3204984...=13.6795015... bits before the unchanged price and
fixed support factor. The bound therefore genuinely overpays direction.

For an actual integer bank Y, let g_j be the value ideal of Lambda_j.
Then (4) forces g_1 to divide 2^e g_0. Consequently

    e >= v2(g_1)-v2(g_0).                              (6)

Thus the bank's already forced divisibility cannot be omitted from this
block payment. Neither a short contact interval nor small real row norms
alone bounds the scalar in (4).

One may enlarge degree between blocks using L3353's (P,C)->(P/a,C/a),
which preserves the image and coefficient norm. Pure scalar containment
then keeps the initial image direction fixed: after exponents E it has
image 2^E w_0. For any 2-adic source bank rho with L_rho(w_0)!=0,
its certified precision necessarily satisfies

    M-E <= v2(L_rho(w_0)).                             (6a)

This is an exact warning about the implementation, not an H1 no-go theorem.
Unbounded precision gain along such a fixed direction would instead prove
rho=-v_0/u_0 when u_0!=0 (and is impossible for a nonzero constant image).
To use adaptive contact without seeking that rationality conclusion,
one must allow actual image reselection or mixed directions, paying their
cost. The finite block success alone gives no such cofinal reselection rule.

## 3. Exact transport from a moving bank to the original source

Let r>=1 be an odd ordinal. Split the complete source as

    f(q)=F(q)+2^j q^r g(q),
    F(q)=sum_(i<r) f_i q^i, j=J_(r-1).

The new source g begins immediately after the r-th odd step, before its
following even steps; g_0 is retained. Write

    A=a^r, b=2^(r+j), H=a^r F(2/a),
    Z=(A Y+H)/b.                                      (7)

H is an integer divisible by a. On an actual orbit, Z is the actual
integer chart bank at that time. At multiplier five it still satisfies
the necessary chart congruence. A formal word at a fixed real Y gives
only a rational/real Z; (7) does not turn it into an integer bank.

Suppose (p,c) has degree at most u and pg-c=O(q^v), u<v. Transport it as

    P=p,
    C=p F+2^j q^r c,
    n=r+u, N=r+v.                                     (8)

Both degrees are at most n and Pf-C=O(q^N). For local image (U,V) and
global image (U_G,V_G), including their indicated degree normalizations,

    (U_G,V_G)=(A U, H U+b V),
    Y U_G+V_G=b(Z U+V).                               (9)

Let D be the complete odd content of the local integer image. Suppose its
normalized image (u_0,v_0) is guarded: a|u_0 and a not dividing v_0.
The global complete odd content is **exactly D**. For an odd prime p!=a,
the matrix in (9) is invertible over Z_p, preserving the minimum of its
two coordinate valuations. At p=a, H u_0+b v_0 is nonzero modulo a.
The local normalized pair also has no common odd divisor. These facts
prove the assertion at every odd prime and every multiplicity. In
particular the factor a^r cannot be divided out as new endpoint content.

With the weighted coefficient one-norm and this same complete division,

    D_global(P)=a^r D_local(p).                        (10)

If M_L=v+J^g_(v-u-1) is the local precision, the transported image retains

    M_G=r+j+M_L=r+v+J_(r+v-u-1).                      (11)

This can exceed the elementary global degree-n bound
N+J_(N-n-1). Using that weaker bound would unnecessarily discard bits.

For eta=+1 and a positive original bank, define the complete prices
B_G=Y+S^f_(r+u), B_L=Z+S^g_u. Equations (7) give

    B_G=(b/a^r) B_L,
    2^M_G/(D_global B_G)=2^M_L/(D_local B_L).           (12)

Thus the paid ceiling margin is exactly unchanged by this transport.
With a signed source and absolute prices, the triangle inequality gives
a^r B_G>=b B_L, so the global margin cannot improve. The value identity,
guard and complete-content identity remain exact for both controls.

This closes a particular proposed implementation: choosing a short good
reset and simply transporting a cheap local auxiliary cannot gain margin
by assigning its moving bank a free original-source price. It does not
exclude combinations of transported auxiliaries or general polynomials
using both sides of the cut. Such mixing is precisely what a global
current-row construction must quantify.

## 4. Controls, tests and remaining gap

The evidence driver checks (1)-(3) at 35 actual contact extensions:
15 for seed 27 at a=3, eta=1; 15 for seed 7 at a=5, eta=1; five for
seed 17 at a=3, eta=-1. Six restricted-support extensions of the retained
n=181 critical formal word provide the independent noninteger-bank
comparison. Each new kernel, odd image and real metric is recomputed.
Its block checks verify (4)-(5) with the same actual controls and three
larger formal blocks. All comparisons of matrices, indices and norm
bounds are exact rational computations.

Its prefix transport checks verify (7)-(12) at nine actual cuts (three
per control) and four formal cuts. It retains f_0, both endpoint images,
complete odd gcd, original and moving bank, contact, precision and prices.
At seed 17 in the negative control, r=10 gives absolute-price ratio
2685817/2381824>1; the positive controls have ratio exactly one.

The algebra is not a 3-specific exclusion. The L527 rate comparison still
uses 3^5<2^8 and the positive actual-orbit source price. H1 selection and
that comparison must be added to any successful supplier. The original
admissible-root control remains Delta(s)=9(s-7)/4096, reset M=1 and
chart Y=8 at s=7; none of the current-value formulas replaces it.

The missing input is now concrete: on cofinal actual H1 cuts, bound the
direction-aware simultaneous contact cost in (1)-(3), or construct a mixed
prefix/tail vector with a strict complete-content paid margin. A selector of short complete resets alone supplies neither delta and beta_i estimates nor this mixed lift.
No estimate here proves L527 or establishes a strictly weaker arithmetic supplier.

## Added odd divisibility has an exactly paid transverse cost

Let Lambda be a rank-two integer lattice with positive definite
coefficient-fibre metric Q. Fix an integer Y and L(u,v)=Yu+v. Let
g>0 generate L(Lambda), let r generate ker L in Lambda, and choose
w_0 in Lambda with L(w_0)=g. Then (r,w_0) is a lattice basis. Put

    ell^2=Q(r),
    gamma^2=Q(w_0)-<r,w_0>_Q^2/Q(r)>0.

For an odd prime p and k>=0, let nu_k be the least norm of a
lattice vector with nonzero value divisible by p^k g. Then

    p^(2k) gamma^2 <= nu_k^2
                         <= p^(2k) gamma^2+ell^2/4.       (1)

Every eligible vector is i r+j p^k w_0 with j!=0. Its component
orthogonal to r has norm |j|p^k gamma, proving the lower bound.
Choose j=1 and the integer i nearest the continuous cancelling
coefficient. The component along r has norm at most ell/2, proving
the upper bound. In particular nu_k/p^k tends to gamma.

For the completely odd-saturated full-source lattice, g is a power
of two. Requiring p^k in its value strengthens the integer ceiling
by the same multiplicative scale as this transverse cost. There is
no free square-root saving from the two-dimensional determinant:
the inactive root stays in every filtered lattice. An estimate of
gamma or correlated control as n changes remains necessary. Equation
(1) does not bound that cofinal cost.


The evidence checks this inequality for p=a and k=0,1,2,4,8,16 in all three signed/multiplier controls.
