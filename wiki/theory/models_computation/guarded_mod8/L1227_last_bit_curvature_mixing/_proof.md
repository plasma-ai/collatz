---
name: theory/models_computation/guarded_mod8/L1227_last_bit_curvature_mixing/_proof
desc: "Last-bit curvature gives sufficient twist-uniform mixing; multi-step contraction can hold when the one-step fixed-point test fails. Complete argument at author standing."
tags: []
sources: []
created: 2026-10-25T01:13:28Z
updated: 2026-10-25T01:13:28Z
---

# theory/models_computation/guarded_mod8/L1227_last_bit_curvature_mixing/_proof

Put H[l,b]=rho(h(l,b)). Each twisted matrix is

    M_k=(H tensor I) diag(I tensor tau_k(0), I tensor tau_k(1)).

The second factor is unitary. Set
A=rho(h00^-1 h01), B=rho(h10^-1 h11). Then

    H* H = [[2I,A+B],[(A+B)*,2I]],
    ||H||^2=2+||A+B||.

The eigenvalues of A^-1 B are those of rho(kappa^-1), since
kappa=h00^-1 h01 h11^-1 h10. Thus

    ||H||^2 = 2+2 max_j |cos(phi_j/2)|,
    ||M_1...M_n|| <= (2 max_j cos(|phi_j|/4))^n.

This proves CC. A strict ONE-STEP factor exists exactly when rho(kappa)
has no eigenvalue 1. It does not prove the stronger proposed necessity assertion:
one-step norm-attaining subspaces need not align at consecutive steps.

### A concrete non-FPF reader with uniform two-step contraction

Take G'=S3, r a 3-cycle and s a reflection, and

    h00=r, h01=1, h10=1, h11=s.

Then kappa=r^-1 s is a transposition and its normal closure is all S3.
The standard two-dimensional real representation has a fixed line for
kappa, so FPF fails. Write its matrices R,S; the transfer is

    H=[[R,I],[I,S]].

Its singular values are 2,sqrt(2),sqrt(2),0. Choose a unit vector w fixed
by SR=r^-1 s. The unique top right and left singular vectors are

    v=(w,Rw)/sqrt(2), u=(Rw,w)/sqrt(2).

For arbitrary ancillary unitary twists, the norm of a two-step product
reduces to `max_|z|=1 ||H diag(I,zI) H||`: factor the common ancillary
unitary out of the first diagonal twist and diagonalize its relative
unitary. This reduction works in every ancillary dimension. Now

    |v* diag(I,zI) u|=|(1+z)/4| <= 1/2,

because <w,Rw>=-1/2. For H/2, enlarge its other singular values to
1/sqrt(2). The squared norm of the resulting product of two contractions
is at most

    (17+sqrt(33))/32 < 1.

For completeness, if the top singular lines have overlap c, the two
nontrivial squared singular values of this enlarged product have sum
`1+c^2/4` and product `1/4`. Their larger root is increasing in c; set
c=1/2. Enlarging the diagonal singular-value matrix is legitimate by
factoring the smaller matrix on both sides through contractions.

Consequently

    ||M_1...M_n||/2^n
       <= ((17+sqrt(33))/32)^(floor(n/2)/2).

The sign representation has the strict one-step factor 1/sqrt(2).
Thus every nontrivial representation contracts for this reader, uniformly
against arbitrary letter readers and arithmetic twists. Its full S3
cocycle coordinate mixes independently of them. No tail bracket for this
particular reader is supplied here. This is a concrete reopening of the
non-FPF mixing arm, not an assertion about all non-FPF cocycles.

More generally, [[theory/models_computation/guarded_mod8/L1228_last_bit_reset_guarded_comparison/_index|L1228 uses this mixing input for guarded comparison]] and needs uniform finite-block
contraction on the representations nontrivial on the curvature normal
closure. FPF is a sufficient test for that input, not a necessary one.

## Abelian fibers and arithmetic conditioning

In additive notation put

    d=h00+h11-h01-h10, phi0=0, phi1=h10-h00,
    c0=h00, c1=h01+phi1.

Then, exactly,

    h(l,b)=c_b+phi_l-phi_b+d*l*b.

Changing the state coordinate to q+phi_l decomposes the reader into an
ordinary letter sum, a boundary change, and d times the adjacent-11 count.
There is no assumption that the subgroup <d> splits off as a direct
factor. Uniformity means uniform measure on its translation fiber.

Fourier averaging over <d> keeps exactly the characters trivial on that
subgroup. Every other character has chi(d)!=1 and the curvature estimate contracts its
twisted sum, uniformly in the ordinary reader representation and the
value-modulo-3^M character. After conditioning on the progression, the
atom error is bounded by

    C 3^M c_*^n,

with the fixed leading/trailing bits absorbed in C and the free digit
length n understood. More precisely, compare the conditional joint law
with its averaging under translations by the curvature subgroup, keeping
the ordinary reader and quotient coordinates. If the progression event
has probability p_n in the fixed-boundary free-bit model, Fourier inversion
gives atom error at most C p_n^(-1) c_*^n. The displayed bound follows
when p_n>=eta*3^(-M) for a fixed eta>0, absorbing eta^(-1) in C.
This states what a populated progression means; conditioning again on
an ordinary-reader atom requires its own positive probability bound,
supplied on the actual support by L1221. The rate c_*<1 does not depend
on M. The factor 3^M cannot be omitted. On the
quotient by <d>, the boundary-adjusted cocycle is an ordinary digit
reader; include it in the joint ordinary group before invoking [[theory/models_computation/guarded_mod8/L1221_finite_digit_group_reader_quotient/_index|L1221 for the actual fixed-length progression support]].
