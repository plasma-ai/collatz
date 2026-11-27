---
name: research/spine_potential/g1_tower_kill_l527/fixed_source_windows/modular_forms
desc: |
  Modular relaxation and common-root division give a nonzero image;
  a guarded coset leaves a precise cofinal covering-price problem.
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# research/spine_potential/g1_tower_kill_l527/fixed_source_windows/modular_forms

***

The target remains [[theory/spine_potential/L527_g1_tower_kill/_index|the H1 exclusion]].
This construction treats the complete unit-gap grammar
d_i=16+i+floor(sqrt(i)). The source is fixed before any order is chosen.

The end-to-end subroute has three distinct links:

1. [[theory/g1_tower/L11696_modular_source_image/_index|A modular coefficient lattice and common-root deflation]]
   give nonzero evaluated pairs with unbounded potential gain. This is
   proved at tier 0, but their values at an integer source might be zero.
2. [[theory/g1_tower/L11697_ternary_guarded_source_coset/_index|A specified nonempty ternary coset]] gives primitive
   pairs that cannot vanish at any ordinary integer. Its exact original
   price is T_r-log2 W, where T_r=E-(log2 3)[n(m+17)+1]. This is proved
   at tier 0; the small vector from the first link is not asserted to
   belong to this coset.
3. [[theory/g1_tower/L11699_eventual_coset_price/_index|The eventual coupled-coset price]] would make that gain
   unbounded. It is open. After it, a separate supplier for arbitrary
   actual-H1 complete carries would still be required for L527.

Throughout d=16, m=3r, n=2r, L=m+n+1,
E=m(m+1)/2+mn+18L, z=2^18/3^17,
c_i=i(i-1)/2+sum_(j<=i)floor(sqrt(j)),
q_j=2^(mj)a_j/3^[j(m+n-j)] and W=sum_j|q_j|z^j.
The full definitions and their complete native pullback are in
[[theory/g1_tower/L11697_ternary_guarded_source_coset/_proof|the coset proof]].

## Whole-coset finite cover certificates

Let Gamma_r be the head-zero difference lattice of the defining coset of L11697, and take an
integer basis b_1,...,b_n. Replace w_j=2^(mj)z^j/3^h_j by dyadic weights
within a factor two above w_j. In those weighted tail coordinates let
b_i^* be the Gram--Schmidt vectors, with the common dyadic scale removed.
Nearest-plane rounding, followed by Cauchy--Schwarz, gives a member of
*every* affine Gamma_r coset with

    W <= 1+(1/2)sqrt[n sum_i ||b_i^*||^2].               (C6)

The head contributes one and is never moved. C6 is a full covering bound,
not merely the size of one favorable selected vector. It still requires
an arithmetic bound on this basis or on a suitable alternative basis.

All nine first tests use one source realizing the same 82 retained rows;
it has 5260 bits. The exact replay proves the following integer lower
bounds for T_r-log2 W by integer and rational comparisons only:

| r | 1 | 2 | 3 | 4 | 5 | 6 | 8 | 12 | 16 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| full cover gain, at least | 14 | 55 | 84 | 107 | 134 | 161 | 218 | 348 | 494 |

These finite cover bounds are much smaller than the fixed source's
height; there is no finite-source contradiction. The retained affine
representative need not coincide with the checker’s nearest-plane
output; the cover certifies the existence and price of the latter.

`evidence/assets/modular_cosets.json` retain full basis and
coefficient certificates. `evidence/main.py` regenerates no lattice: it
checks every row's binary constraints and ternary congruence, full rank,
all Gram--Schmidt and rounding inequalities, the complete original pair,
whole content, both residuals separately, and ordinary nonvanishing. A
full-rank sublattice suffices for the upper cover certificates. A separate
index check is required for the lower-bound refutation below.

## Attempts at a cofinal cover bound

**Shortness forces the ternary guard: false.** Imposing contact through
3^G instead of exactly G-1 supplies vectors within the the formal height bound of L11696 height allowance
that fail the ternary guard. At r=4,8,16 examples have log2 W=28.996458,18.258976,
-41.536839, below the formal height bound of L11696's 45.521292,93.821263,207.636260. Their primitive
A is a ternary unit. They still have same-sign pairs in these tests; this
refutes only automatic ternary guarding, not every nonroot test.

**Uncoupled coordinate cover: insufficient.** For the last coordinate
j=n, set i=m+1-n and

    b=max(0,E-mn-c_i-(d+2)(m+1)),
    Rbin=w_n 2^b,
    t=c_(m-n)+(d+1)(m-n)+d.

The diagonal vector enforcing both prime conditions has weighted length
Rbin 3^t. Even its half-length in the coordinate cover consumes too much:
the remaining leading gain is

    -(alpha-1)(m-n)^2/2 < 0.

The exact first tests give failed upper-bound margins -24.588,-44.156,
-92.483,-153.508,-223.478 at r=2,4,8,12,16. This is failure of that
coordinate-cover proof, not a lower bound on the true cover. Coupling the
coordinates, as the retained certificates do, is essential.

**A sharp all-order coset bound: false at r=1.** The tempting bound

    inf_(a in Xi_r) W(a) <= 2(n+1) max(1,Rbin)           (C7)

passes the retained covering certificates at r=2,3,4,5,6,8,12,16. At r=1
its right side is about 2^20.186, but an exact dual functional forces the
tail norm above 2^37.743. Its rational coefficients, phase and bound are
displayed in [[theory/g1_tower/L11698_sharp_coset_cover/_refutation|the exact dual refutation]]. Here the complete head-zero binary
conditions reduce to

    a1+3 a2=0 modulo 2^39,
    4 a1+27 a2=0 modulo 2^18,

so their index is 2^57. Adding the ternary functional gives index
2^57*3^34, exactly the determinant of the retained basis. Thus the dual
functional is integral on the full difference lattice, not only on a
selected sublattice, and the refutation applies to the entire coset.

**The cofinal repair is open.** C7 need only hold eventually, or with a
factor 2^o(r^2). In that regime b>0 and Rbin>1, and exact cancellation of
the price terms gives

    T_r-log2 Rbin=c_(r+1)+(d+2)(r+1)-alpha.

Hence that repaired bound would supply a gain r^2/2-o(r^2) and exclude
an ordinary source realizing this nonlinear grammar. Its small-order
first test is the retained exact cover calculation above, including the
r=1 obstruction to the stronger uniform formulation. No cofinal estimate
has been proved. A general determinant estimate or a generic index-three
coset avoidance principle cannot supply it: a short lattice direction
may lie entirely in the forbidden subgroup. The arithmetic of this
particular difference lattice is the missing input.

## Scope and controls

This is an actual auxiliary construction on complete native rows. It is
not yet an arithmetic restriction valid on every divergent H1 orbit.
Even a proof of the cofinal repaired cover would settle only the specified
nonlinear grammar; a complete-carry supplier for arbitrary actual H1
orbits remains a separate broken link in the L527 sketch.

The negative-toll cycle through 17, the five-map chart 2^d u=1 modulo 3,
and the exact source-zero fixture at 7 pass the retained controls. Merely
replacing alpha by log2(5) makes the leading available price
21/2-6log2(5) negative; W>=1 then prevents this price argument. The
complete seed21819 test preserves its initial local content 9 and its
new pullback content 3: (1,7) pulls back to (9,57), whose primitive pair
is (3,19), with value 16384 at its original bank 5455. No extra contact
of 27 is claimed. Both endpoint residuals, all Gaussian denominator
powers, and all primitive outside factors are paid.

GE_bin with inverse-root credit, the additional native block floor with
exact binary reconstruction, and the common-endpoint primitive-run
obligation remain unsupplied. No external implication, no strictly weaker keystone standing, and no
transfer to L528, L529 or the full conjecture is claimed.

## What the failed normalizations actually show

An exact Toeplitz system of n rows and n+1 columns with rank n has only
one rational projective kernel direction. When its evaluated image is
nonzero, changing its normalization does not change the primitive original pair or remove the outside
denominators of that pair. The modular relaxation in L11696 changes the
coefficient constraints themselves; it is outside that obstruction.

There is no general prohibition on growing affine anchors. In the known
affine Gaussian family, the global forms can be localized at t=r+1 and
pulled back unchanged with new content one: their original ternary
coefficient order equals P_(r+1). Their full original gain retains the
quadratic coefficient (21-13log2 3)/2>0. The
[[theory/g1_tower/L11695_affine_patch_source_cost/_index|single-patch barrier]]
instead prices the particular quadratic patch locations in the nonlinear
grammar. It must not be extended to all growing anchors or to combined forms.

Nor can an odd outside prime be declared absent from every q-integer
factor: each prime p not dividing 6 divides 3^a-2^a for some a, by the
multiplicative order of 3/2 modulo p. The relevant question is whether
the actual finite form supplies and pays the required factors.

For a primitive local pair (a,b) with a odd at bank t, the original pullback
has full common content

    gcd(3^P a, aC+2^K b)=3^min(v3(a u_t+b),P+v3(a)),

when the local value is nonzero and 3^P u_0+C=2^K u_t. Primes other
than three cannot divide both entries, and the binary content is one.
There is no assumption that 3 does not divide u_0. This is the content
identity underlying the seed21819 control, not an automatic growing
refund theorem.

The inverse localization of a primitive (A,B) of precision at least K
has integral constant B_t=(3^P B-AC)/2^K and common content
gcd(A,B_t)=3^min(v3(A),P). Thus the original ternary coefficient order
can be consumed by the prefix; local contacts cannot simply be added.

The complete exit in a collision calculation is y_i=3^d_i u_i-1.
Replacing d_i by a grouped row's full odd count D_i changes that state.
For distinct exits a<b, put M=v2(y_a-y_b) and h=min(d_a,d_b). Then

    2^M <= |3^(d_a-h)u_a-3^(d_b-h)u_b|
         < max(3^(d_a-h)u_a,3^(d_b-h)u_b).

The original-source form retaining both prefix carries is

    A=3^(P_a+d_a)2^(K_b-K_a)-3^(P_b+d_b),
    B=3^d_a 2^(K_b-K_a)C_a-3^d_b C_b,
    Au_0+B=2^K_b(y_a-y_b).

Its full common content is odd, so its primitive precision is K_b+M.
If both S_i=C_i/3^P_i are below one, the displayed real upper bound is
less than (u_0+1) times

    max(3^(P_a+d_a-h)/2^K_a,3^(P_b+d_b-h)/2^K_b).

These identities price unequal-depth collisions exactly. The missing
input is a cofinal pair supply with a useful precision-to-size advantage.
Neither finite source collisions nor unrestricted image rank supplies
that input, the coupled-coset bound or the actual-H1 carry restriction.
