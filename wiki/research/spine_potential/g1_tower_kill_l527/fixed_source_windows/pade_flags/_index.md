---
name: research/spine_potential/g1_tower_kill_l527/fixed_source_windows/pade_flags
desc: |
  Homogeneous ternary contact, exact Padé flags and a fixed-source barrier isolate the unproved native price.
tags: []
sources: []
created: 2026-10-29T16:10:00Z
updated: 2026-10-29T16:19:55Z
---

# research/spine_potential/g1_tower_kill_l527/fixed_source_windows/pade_flags

[[research/spine_potential/g1_tower_kill_l527/fixed_source_windows/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/fixed_source_windows/pade_flags/evidence/_index|evidence/]]: Exact retained witnesses and portable checks for Padé image ideals, profile barriers and native source prices.

[[research/spine_potential/g1_tower_kill_l527/fixed_source_windows/pade_flags/two_state|two_state]]: Complete alternating native carries give a two-value theta series; two exact nonroot constructions leave their prices unpaid.

***

The target remains [[theory/spine_potential/L527_g1_tower_kill/_index|L527]].
The construction below is confined to the nonlinear unit-gap grammar
d_i=16+i+floor(sqrt(i)). All statements are author-recorded. The
[[research/spine_potential/g1_tower_kill_l527/fixed_source_windows/_index|complete original-source sketch]]
still owes an arithmetic supplier for every growing-phase H1 orbit.

## Complete notation and the homogeneous alternative

Fix r>=1, m=3r, n=2r, L=m+n+1, q=2/3 and z=2^18/3^17.
All indices in sums start at zero. Set

    c_i=i(i-1)/2+sum_(v=0)^i floor(sqrt(v)),
    h_j=j(m+n-j),    E=m(m+1)/2+mn+18L,
    F(X)=sum_(i>=0) q^c_i X^i,
    Q_a(X)=sum_(j=0)^n 2^(mj)a_j X^j/3^h_j,
    P_a(X)=[Q_a(X)F(X)]_(degree<=m),
    t_k(a)=[X^k]Q_a F,
    Lambda_bin={a in Z^(n+1): v2(t_k(a))+18k>=E for all k>m},
    H_j=h_j+c_(m-j)+17m,    H=max_j H_j,
    H_Q=n(m+17)-16,    G=H-H_Q,
    ell(a)=3^H P_a(z),
    Araw(a)=3^(H+16)Q_a(z),    Braw(a)=ell(a),
    w_j=2^((m+18)j)/3^(h_j+17j),    W(a)=sum_j |a_j|w_j.

Here v2(0)=+infinity. The coefficient obligations for k>=L are
automatic, since min_j[mj+c_(L-j)]+18L>=E and c is increasing.
Consequently Lambda_bin has finite power-of-two index in Z^(n+1).
Both raw columns are integers, with 3^G dividing Araw. These are the
complete denominator and precision conventions of
[[theory/g1_tower/L11696_modular_source_image/_index|L11696]] and
[[theory/g1_tower/L11697_ternary_guarded_source_coset/_index|L11697]].
For one positive ordinary source realizing every native prefix,
v2(Araw*u_0+Braw)>=E, with both full residuals retained.


Put alpha=log2(3), T=E-alpha[n(m+17)+1], and

    Lambda_G={a in Lambda_bin: 3^G divides ell(a)}.

If N(a)=Araw(a)u_0+Braw(a) is nonzero, its full content g is divisible
by 3^G and 2^v2(g). Thus primitive division gives precision at least
E-v2(g) and height at most 3^(H+16-G)W(a)/2^v2(g). Every outside
prime remains in g. The paid gain is at least

    T+alpha-log2 W(a).                            (HC1)

The positive multiple 2^E 3^G e_0 belongs to Lambda_G and has
N>0. Hence N is a nonzero linear functional on this rank-(n+1)
lattice. Any n+1 independent vectors contain a source nonroot.
Consequently the following sufficient estimate would exclude the
specified grammar at one fixed positive ordinary source:

    lambda_(n+1)(Lambda_G;W)
       <=2^(T+alpha-omega(r))
    for infinitely many r, with omega(r) tending to infinity.       (HC2)

**HC2 is open.** It needs the last minimum. A first minimum, formal
rank, or a determinant does not supply it. No assertion is made that
the source functional is nonzero on an arbitrarily chosen short
subspace.

## Absorbing the ternary index with a useful unit

The [[theory/g1_tower/L11700_binary_triangular_profile/_index|binary flag]]
gives n+1 independent b_i of norm at most
B_r=(n+2)max(1,R_r)/2. If a in Lambda_bin has ell(a) prime to three,
choose centered residues t_i=ell(b_i)/ell(a) modulo 3^G. Then
b_i-t_i a and 3^G a belong to Lambda_G and together span its rational
space. They have norm at most B_r+3^G W(a). Therefore

    lambda_(n+1)(Lambda_G;W)<=B_r+3^G W(a).        (HC3)

A direct unit price

    log2 W(a)<=E-alpha(H+16)-omega(r)             (HC4)

with unbounded surplus suffices for HC2 after a harmless reduction of
the surplus: T+alpha-log2 B_r has positive quadratic leading term.
HC4 also yields a nonroot directly, since 3|Araw and 3 not dividing
Braw. **HC4 is open.** This threshold differs from the stricter
scalar threshold ruled out by
[[theory/g1_tower/L11701_scalar_ternary_absorption_obstruction/_index|L11701]].

## A real nonroot guard and its limit

Let F_R be the positive real sum, and T_k=sum_(i>k)q^c_i z^i.
Termwise rearrangement of the finite polynomial gives exactly

    P(z)=F_R Q(z)-sum_j q_j z^j T_(m-j).

Here 1<=F_R<1/(1-z)<3/2 and
T_k<=g_(k+1)/(1-z). If

    |Q(z)|F_R>sum_j |q_j|z^j T_(m-j),

then 0<P(z)/Q(z)<2F_R<3. It cannot equal -3^16 u for any
ordinary integer u. Thus this inequality certifies an integer nonroot.
The stronger rational condition |Q(z)|>W g_(m-n+1)/(1-z) is a
directly checkable sufficient test. The coefficient tests include it.

Conversely any integer source root obeys

    |Q(z)|<=W T_(m-n)/F_R,

because |F_R+3^16 u|>=F_R for every integer u. It also has full
ternary contact Braw=-u Araw. This confines possible roots to a thin
region near Q(z)=0, but supplies no cofinal vector outside it. The
profile twin below shows why a general real-positivity argument cannot
select such a useful nonroot.

## Forced exact cancellation and the content theorem

Write g_i=q^c_i z^i, a decreasing positive sequence, and
H_k=max_j[h_j+c_(k-j)]+17k for k>m. The rational coefficient
t_k(a)z^k has denominator dividing 3^H_k, binary order at least E,
and absolute value at most W(a)g_(k-n). Thus

    W(a)g_(k-n)3^H_k<2^E implies t_k(a)=0.        (HC5)

This supplies exact Padé equations for sufficiently cheap vectors,
without adding an unpriced cancellation assumption. Let
V_S={t_(m+1)=...=t_(m+S)=0}, F_S=Lambda_bin intersect V_S,
k=n+1-S. The [[theory/g1_tower/L11704_pade_flag_ternary_content/_index|exact ternary-content theorem]] proves

    nu_S=v3(gcd ell(F_S))=H-max_(j>=S)H_j<G.      (HC6)

It closes the content question for every cut and the integer nonroot
question for the full exact line. It does not bound a representative's
ordinary height. In particular not every cut contains a ternary unit:
r=4,S=8 has nu_S=1.

If k independent vectors have W<=L, an image of exact order nu_S can
be obtained with W<=max(1,k/2)L by reducing an order-nu_S vector into
their centered parallelepiped. This works even when those vectors are
not an integral basis. The sufficient remaining price is

    log2 lambda_k(F_S;W)+log2 max(1,k/2)
       <=E-alpha(H+16-nu_S)-omega(r).            (HC7)

**HC7 is open.** The rank factor cannot be omitted when omega(r) is
merely assumed unbounded. HC7 need not imply HC4 when nu_S>0, but it
does give unbounded primitive gain by its exact ternary guard.

## First tests and failed price proofs

The [[research/spine_potential/g1_tower_kill_l527/fixed_source_windows/pade_flags/evidence/_index|exact checker]] retains the complete
inputs and verifies full lattices, not samples of congruence rows.
Exact saturated kernels at every cut for r=1,2,4,6 satisfy HC6;
denominator optimization also agrees at all cuts for r=8,16,32.
Twenty-six cofactor constructions give explicit ternary units at
eligible cuts. At (r,S)=(8,7),(16,13), their log2 weights are about
172.763 and 762.124, above the unadjusted thresholds 71.612 and
156.875. Existence does not price them.

Three exact coordinate flags and a covolume repair give these bounds:

| r,S | natural flag | reverse flag | alternating flag | exterior bound | threshold |
| --- | --- | --- | --- | --- | --- |
| 4,3 | 46.31 | 113.00 | 62.31 | 55.65 | 32.13 |
| 8,7 | 174.07 | 370.15 | 151.91 | 192.72 | 71.61 |
| 12,10 | 379.31 | 834.93 | 360.62 | 410.93 | 114.25 |
| 16,13 | 437.45 | 1579.40 | 977.03 | 483.20 | 156.87 |

Entries are approximate log2 upper bounds; exact rational comparisons
decide the failures. All determined tail coordinates are included in
each flag's weight. These bounds fail before the extra rank cost.
They are not lower bounds on the true minimum.

For the exterior bound let d_i be weighted natural HNF pivots, Delta
the Euclidean covolume in the rank-k span. Every independent k-1
lattice vectors have exterior norm at least the product of the k-1
smallest d_i. Indeed their integer-coordinate echelon minors have
some nonzero weighted pivot minor of at least that size. Minkowski's
second theorem and the cube contained in the Euclidean unit ball give
product_i lambda_i<=k^(k/2)Delta. Applying the exterior lower bound
to k-1 vectors realizing their successive minima and converting the
last Euclidean norm to W yields

    lambda_k(F_S;W)<=sqrt(n+1)*k^(k/2)*Delta
                         *max_i d_i/product_i d_i.           (HC8)

The classical inequality used here is stated and proved as Theorem
3.3, printed pages 27--28, in
[Ben Green's additive-combinatorics lecture notes](https://people.maths.ox.ac.uk/greenbj/papers/addcomb2009-3.pdf).
Only this failed upper-bound repair consumes it; HC6 and the
fixed-source counterexample do not depend on it. Exact Gram
determinants reproduce the table's insufficient bounds.

Weighted reduction of the full homogeneous lattices at
r=1,2,3,4,5,6,8,12,16 gives finite passing constructions and satisfies
HC5. At r=24,S=19, a rank-30 basis has W<=2 and contains a ternary
unit of W<2^-174 (log2 W about -174.505). These finite certificates
establish neither HC2 nor HC7 for unbounded orders.

## The restriction that the profiles cannot provide

The [[theory/g1_tower/L11705_fixed_source_profile_twin/_index|fixed-source profile twin]] keeps u_0=7
before every order, with positive integer carries, the same two-prime
valuations and strict minor valuations, bounded positive real sum,
and the same exact content HC6. It has

    lambda_k(F_S;W)>=2^[E-alpha(H+16-nu_S)-3],
    lambda_(n+1)(Lambda_G;W)>=2^(T+alpha-3).       (HC9)

Thus a profile-only version of HC2 or HC7 is false. The twin has
different coefficient units and can have a different lattice shape.
Its carries fail native realization and positive clearance, so it
does not refute either native price. A proof must use coefficient
units or another native arithmetic restriction absent from that twin.

## Native transfer, controls and remaining sketch

The complete seed21819 module has f_1=84 and binary first head 256;
unit-head transfer from the unit-carry grammar fails. Grouping the
retained alternating gaps in pairs produces the exact two-state
native series analyzed in [[research/spine_potential/g1_tower_kill_l527/fixed_source_windows/pade_flags/two_state|the functional-system repair]].
Its two fully priced Padé attempts leave an explicit outside-cofactor
or gcd-refund gap. No native useful-price theorem is supplied by them.

The full original-source consumer and HC1, HC3, HC5, HC6 are proved
at their stated scope. HC2, HC4, HC7, the canonical planar-pair price
of [[theory/g1_tower/L11702_bounded_binary_basis_phase/_index|L11702]],
and arbitrary-H1 acquisition remain open. The next concrete arithmetic
test is to retain the actual integer quotients in the binary canonical
rows and price their ternary images; a generic theorem invariant under
coefficient-unit changes would meet HC9. No proof of a strictly weaker
keystone is claimed.

The argument uses a fixed ordinary integer through nonzero integer
size. Its ternary guards use literal positive multiplier-three columns.
The negative-toll cycle, multiplier-five chart 2^d u=1 modulo 3,
both complete residuals and Delta(u)=9(u-7)/4096 remain in the checker.
The GE_bin floor with full inverse credit, the additional native G_B
floor with exact binary reconstruction, the common-endpoint primitive
run estimate and any required external digit estimate remain open.
No implication to L528, L529 or the full conjecture is established.
