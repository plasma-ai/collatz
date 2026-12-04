---
name: theory/models_computation/sparse_transport/L8091_aligned_projection_localization/_proof
desc: "Complete author argument and exact limitations."
tags: []
sources: []
created: "2026-10-28T00:00:00Z"
updated: 2026-10-28T03:17:53Z
---

# theory/models_computation/sparse_transport/L8091_aligned_projection_localization/_proof

***

## Native projection and its exact source value

Assume Y_s are positive integers and epsilon_s are binary. Fix a starting
time t. Set E_(j,i)=epsilon_(t+i+j) for 0<=j<w,
0<=i<=D, and Lambda=ker_Z E. All required digits and integer endpoints
are assumed available through these ranges and the displayed shifts.
Write Z_s(f)=sum f_i Y_(s+i), b_j=sum f_i epsilon_(t+j+i).
The recurrence B Z_(s+1)=A Z_s+Md b_(s-t) propagates Z=0 through
shifts 0,...,q when b_0,...,b_(q-1)=0. At the next shift,
B Z_(t+q+1)=Md delta_f. Since gcd(B,Md)=1, B divides delta_f.

Let column i of J be X^(q-w+1+i)f, 0<=i<w, in degree range 0,...,D.
Then T=EJ is zero before its anti-diagonal and has constant anti-diagonal
delta_f, so det T=+/-delta_f^w. Put

    P=det(T)I-J adj(T)E.

EP=0, and P acts as det(T) times the identity on Lambda. Each column of
J has zero source value. Therefore Z_t(P_i)=det(T)Y_(t+i), which is
nonzero. Dividing P_i by its coefficient content g_i preserves integrality
and gives the exact source value det(T)Y_(t+i)/g_i.

For H=||f||_1, triangular substitution bounds a column of adj(T) by
(|delta_f|+H)^(w-1). Columns of E have norm at most w, giving

    ||P_i||_1 <= |delta_f|^w+wH(|delta_f|+H)^(w-1).         (1)

In the native case H>=|delta_f|>=B. This upper envelope cannot supply a
rate below 63-c log2(A/B). It is not a lower bound on the normalized
columns; coefficient content and subsequent lattice operations matter.

## Source-image lower bound and the exact lost index

For a full-rank sublattice Gamma of Lambda define G_Gamma to be the positive
generator of Z_t(Gamma), and similarly G_Lambda. These ideals are nonzero
for the projection lattices just constructed. A detecting c in Gamma obeys

    ||c||_1 >= G_Gamma/max_(0<=i<=D)Y_(t+i).                (2)

This follows because |Z_t(c)|>=G_Gamma and |Z_t(c)|<=||c||_1 max Y.
It survives every integer combination or change of integer basis in Gamma.
With Lambda_0=Lambda intersect ker Z_t, evaluation induces the exact sequence

    0 -> Lambda_0/(Gamma intersect Lambda_0)
      -> Lambda/Gamma -> G_Lambda Z/G_Gamma Z -> 0.

Hence [Lambda:Gamma]=[Lambda_0:Gamma intersect Lambda_0] G_Gamma/G_Lambda.
A large presentation index and a large detecting-image index are distinct.

## Two filters remove presentation-specific primes

Pad f and g to a common degree and suppose both source values vanish
through q, both digit convolutions vanish before q, and both discrepancies
at q are nonzero. Choose the sign so f+g or f-g also has nonzero
discrepancy. For each filter u, raw projection columns are integer multiples
of the primitive columns and P_u c=det(T_u)c for c in Lambda. Thus
det(T_u)Lambda lies in its primitive-column lattice. Bezout on the two
determinants gives

    h^w Lambda subset Gamma subset Lambda,
    h=gcd(delta_f,delta_g).

For a g whose first discrepancy is later, at q_g>=q, replacing it by
X^(q_g-q)g aligns that discrepancy. Its shifted source values remain zero
through q because the old ones vanished through q_g. The paid degree is

    D=q+max(deg f,deg g+q_g-q).                            (3)

This can exceed a proposed terminal-degree cap; it is not a free alignment.
The algebra does not assume g(A/B)=0. Selecting such a root direction
alongside a nonroot f is one tested way to cancel source-specific factors.

## Exact dyadic saturation and the remaining coefficient price

If h=2^a, the quotient Lambda/Gamma is killed by 2^(aw).
For a current lattice Gamma_i define
Gamma_(i+1)=(Gamma_i/2) intersect Z^(D+1). It stays in Lambda, since
Lambda is saturated. In a basis, retain rows independent modulo two.
For every other row, subtract the binary combination of those rows with
the same residue and divide by two. The resulting rows form a basis of
Gamma_(i+1): their doubled rows recover the old dependent rows, and the
corresponding binary relations span every modulo-two row dependency.
After at most aw full steps the result is Lambda.

For rank r and basis price H_i this explicit construction gives
H_(i+1)<=max(1,(r+1)/2)H_i, and therefore

    H_final <= max(1,(r+1)/2)^(aw) H_initial.              (4)

For r proportional to w this has exponent of order a w log w. It does
not supply the required linear exponent. A large index removed is also
insufficient: for any saturated lattice with basis b_1,...,b_r, r>=2,
the primitive vectors b_1,b_1+2^m b_2,b_3,...,b_r generate an index-2^m
sublattice. Dyadic saturation returns the same Lambda for every m and
does not alter its intrinsic last-direction price.

## Exact finite obstruction and repaired representation

The retained original named runs, at w=8,D=24, gives a primitive-column
lattice whose detecting vectors all have mass at least 2^17047 by (2).
The full saturated contact kernel has a displayed detector of mass below
four. Integer combinations of those primitive columns cannot recover that
cheap detector without further saturation. This is a finite obstruction
to the presentation, not to an eventual source-dependent estimate.

Eleven aligned two-filter panels on four unchanged originals have h equal
to 2^63 or 2^64. Exact dyadic saturation reaches the entire kernel in each.
The mixed-period original at width six pays D=28 and a shift of ten;
this exceeds D<=4w. Its width-eight seed range has no eligible nonroot
source-zero form. Every finite source-adjusted affordability margin remains
nonpositive. The finite checks supply neither eventual filter existence,
bounded alignment cost nor an improved version of (4).
