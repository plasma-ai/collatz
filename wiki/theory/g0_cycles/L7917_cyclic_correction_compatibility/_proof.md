---
name: theory/g0_cycles/L7917_cyclic_correction_compatibility/_proof
desc: "Exact cyclic cokernel, homogeneous block amplitudes, modular classes and positive digital paths."
tags: []
sources: []
created: 2026-10-27T20:00:00Z
updated: 2026-10-27T20:00:00Z
---

# theory/g0_cycles/L7917_cyclic_correction_compatibility/_proof

***

## Cyclic integrality

Unrolling L R=f gives D R_0=sum c_i f_i. The cyclic rational solution is
unique since D is nonzero. At every rotated cut its denominator divides D.
If R_0 is integral, forward propagation puts every coordinate in Z[1/2];
intersection with (1/D)Z gives integrality, because D is odd. Conversely
an integral row has divisible numerator. The map f to sum c_i f_i modulo D
is onto since c_0=3^(t-1) is a unit modulo D. Its kernel is exactly L(Z^t).

For the target forcing d*2^q, subtracting an integral seed neither creates
nor removes integrality. On a homogeneous run, let A_j be the local alpha
sum of its first j edges. Then E_(i+j)=3^j E_i/2^A_j. Integrality at the
last endpoint forces 2^A_l to divide E_i, giving the asserted form. This
proof uses cyclic indices and includes runs crossing the chosen seam. If
every edge is homogeneous, cyclic closure and D nonzero force E=0.

If inclusive bounds 1<=R_j<=C_j are imposed on a run, its exact amplitude
interval is the intersection, over both endpoints and all intermediate
indices j, of

    ceil((1-B_(i+j))/kappa_j) <= m <= floor((C_(i+j)-B_(i+j))/kappa_j),
    kappa_j=3^j*2^(A_l-A_j).

A nonempty interval on each run does not prove that all other edges close.

For legal v, y_i=R_i/2^q_i satisfies 2^v_i y_(i+1)=3y_i+d. If R is
integral, y is dyadic rational; its cyclic formula also has denominator
dividing D, so y is integral. Reducing the edge modulo 2 makes y odd.
The positive cyclic inverse gives y>0. The assumption v_i>=1 cannot be
dropped: at alpha=(2,1,2), R=(10,8,13) has forcing (2,2,1) but q=(1,1,0)
gives v=(2,0,3) and cores (5,4,13).

## The modular class and a simultaneous repair

For L R=0 modulo positive odd d, each next residue is uniquely
3*2^(-alpha_i) times its predecessor. Closure is D R_0=0 modulo d.
It has the g=gcd(d,D) initial values (d/g)*sigma. If one coordinate of a
kernel vector is zero, it propagates around the cycle, so every coordinate
is zero. Apply this to the difference of two admissible rows to prove
the proper-support conservation statement.

For a sum seed B with L B=d(1+2^H), an arbitrary modular class tau is
reachable by a simultaneous positive-forcing change. Let eta be the
least nonnegative kernel representative with

    eta_0=(d/g)(tau-2*sigma_B) mod d.

Then B'=2B+eta is in class tau. Every coordinate is positive and
L B'>=4d+L eta>4d-3d>0. This is an integer variable-forcing construction,
not a literal target. It also does not keep an imposed canonical envelope.

## Positive paths within a fixed class

Choose lambda=2^b such that lambda*min(B_i,T_i)>d and

    lambda*min((L B)_i,(L T)_i)>d(3+2^alpha_i)

at all phases. The integer vector n=lambda*(T-B)/d exists. For each
coordinate i with n_i nonzero, schedule its |n_i| signed moves of size d
at times k/|n_i|, k=1,...,|n_i|; break equal-time ties arbitrarily.
Each intermediate row is within d in each coordinate of the straight
segment from lambda B to lambda T. Its forcing error at edge i is at most
d(3+2^alpha_i). The chosen margins ensure strictly positive rows and
forcings. Residues modulo d are unchanged, so all forcings are divisible
by d. The finite event list terminates at lambda T.

The path requires the endpoint T as input. Its values may exceed the
canonical target envelope and its intermediate forcings need not be single
powers. This proves conditional integer reachability, not a supplier of T.

## Finite witnesses and controls

The [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/cyclic_compatibility|compatibility account]] records the
5063 class obstruction, its dyadic repair, the 2617 simultaneous repair
and the complete three-row bounded positive-forcing cone. The checker
uses exact source words from retained assets. It checks all 14 and 504
ordinary canonical targets, full source charges, wrapped blocks,
original ranks, and 125/251 ordinary-mode controls. The explicit positive
paths have 12580,792,352 moves, every vertex checked. No source census or
general unit implication is inferred from these witnesses.
