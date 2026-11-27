---
name: research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/interfaces
desc: |
  Literal reset coefficients, full prefix costs, tail precision and the integral evaluation kernel.
tags: []
sources: []
created: 2026-10-27T09:00:00Z
updated: 2026-10-27T09:00:00Z
---

# research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/interfaces

***

## A paid coefficient interface and an exact factor sequence

This section proves algebraic links usable on an arbitrary actual reset
word. It supplies no cofinal size theorem.

### The actual series and the tail precision

Use z=2/3, distinguished from q=3/2 in the older ramp formulas.
For a reset tail beginning at depth d=d_0, let

    S_(j+1)=d_0+...+d_j,   G_j=g_0+...+g_(j-1),
    Phi(z)=sum_j c_(S_(j+1)-d) z^(S_(j+1)-d),
    c_(S_(j+1)-d)=(2^g_j-1)2^G_j.

Every shallow run and every even step is retained. Supported
coefficient valuations are exactly G_j, strictly increasing at the
successive supported exponents. The actual coefficient rule is
stronger than positivity, sparse support or a bound on entries.

For D<L, let Gamma(D,L) be the integer pairs (A,B) of degree at most D
satisfying B Phi-A=O(z^L). Equivalently,

    A=[B Phi]_(<=D),
    sum_(j=0..D) B_j c_(k-j)=0  for D<k<L.

For each B put

    e(B)=min_j { v2(B_j)+i_j+j+v2(c_(i_j)) },
    i_j=the first supported exponent at least max(0,L-j),

where zero B_j are omitted. Then

    v2(B(2/3)Phi_2(2/3)-A(2/3)) >= e(B).

Proof: in every remaining tail monomial, the source exponent and its
coefficient valuation are nondecreasing. Thus i_j is the least possible
order for that j. Cancellation can only increase valuation. This
bounds the entire infinite tail from the first relevant support
positions, not just a truncated residue calculation.

For a compatible reset bank M, Phi_2(2/3)=-3^d M. Set

    a=3^D A(2/3),  b=3^D B(2/3),
    g=gcd(a,3^d b),  W(M)=(a+3^d bM)/g,
    N_D(P)=sum_i |P_i|2^i3^(D-i).

These formulas apply when the evaluated pair is nonzero, so g>0;
a pair with both a and b zero has zero image and supplies no value.
The polynomial W has integral affine coefficients, guaranteed value
order e(B)-v2(g), and the valid coefficient-cost bound

    |W(M)| <= max(1,|M|) [N_D(A)+3^d N_D(B)]/g.

Dividing by g does not assert that A/g and B/g remain in the integer
source. It divides the evaluated integer form, with its precision
and its rational coefficient-lift cost recomputed. The dyadic part of
g cancels from the value-minus-cost margin; its odd part can improve it.

Two independent evaluated pairs, each with such a paid margin, give
a same-integer exclusion at the smaller of the two margins. The
precisions need not be identical: multiplication of the lower-precision
affine form by a power of two aligns them without changing its margin.

### Complete prefix map, both coefficient norms, and its actual image

Let a prefix before that tail contain o odd and e even letters and
write k=o+d. Its full source is

    f=F_pre+2^e z^k Phi,       deg F_pre<=o.

The literal forward map is

    (A,B) -> (C,B),   C=B F_pre+2^e z^k A,
    (D,L) -> (n,N)=(D+k,L+k).

It preserves contact and increases guaranteed evaluated order by e+k.
The cleared image at the same original Y=x_0+1 is

    u=3^k b,
    v=3^k b F_pre(2/3)+2^(e+k) a.

The evaluation determinant of this map is nonzero. Thus it preserves
independence of two evaluated pairs, at these same indices. Recompute
the full gcd of u,v; do not transport the old gcd by assumption.

The weighted coefficient norm is submultiplicative with degree bounds.
Writing F=N_k(F_pre), the complete pair costs satisfy

    N_n(B)+N_n(C)
       <= (3^k+F) N_D(B)+2^(e+k) N_D(A)
       <= C_pre [N_D(A)+N_D(B)],

    C_pre=max(3^k+F,2^(e+k)).

For a pair already in this image, the inverse formula is
A=(C-BF_pre)/(2^e z^k). It gives

    N_D(A)+N_D(B)
       <= 2^(-e-k) N_n(C)
          +[3^(-k)+F/(3^k 2^(e+k))] N_n(B).

The inverse estimate is not an inverse on the unrestricted carry
kernel. Membership in the specified image, including the low
coefficients and the exact divisibility by z^k, is essential.

The seed-27 control makes this distinction concrete:

    original seed 27, initial bank 7, tail at time 3: state 31, bank 1;
    o=2,e=1,d=5,F_pre=z^2;
    (D,L)=(8,14), (n,N)=(15,21);
    A=[1,2,0,4,-2,-16,-16,-8,-48],
    B=[1,0,0,0,-2,-12,0,0,0];
    (a,b)=(-17907,-6399);
    (u,v)=(-13994613,-10804020);
    gcd(u,v)=3;
    primitive value at Y=28 is -2^27;
    N_n(B)=42692427, N_n(B)/3=14230809;
    exact B-only cost factor 3^7=2187.

The source has rank 4; the unrestricted carry kernel at (15,21)
has rank 11. The map is therefore a proper source inclusion, not a
normal-cut identity. Here F=972, C_pre=3159, and the displayed inverse
bound on the image is 1/256 times the complete carry pair norm.

All 432 retained shear controls pass: horizons 1,2,5; residues 0,...,5;
shear parameters -1,0,1; first chart coordinates 3,9; second coordinates
1,2,4,5. The shears (1,6c;0,1) preserve the stated parity and prime-three
guards. These tests do not supply a cofinal character-cost estimate.

### Exact evaluation kernel, with a charged inverse

On the same literal integral source, for D>=1,

    ker(ev_(2/3):Gamma(D,L)->Q^2)
       =(3z-2) Gamma(D-1,L).

If both polynomials vanish at 2/3, Gauss's lemma divides both by the
primitive factor 3z-2 inside Z[z]. Since its constant coefficient is
nonzero, dividing retains formal contact L. The converse is immediate.
This is equality of integer source kernels, not an odd saturation.

For an integer polynomial R of degree at most D-1,

    N_D((3z-2)R) <= 12 N_(D-1)(R),
    N_(D-1)(R) <= (D/12) N_D((3z-2)R).

To prove the second inequality, put
R_tilde(X)=3^(D-1) R(2X/3). The scaled product is
6(X-1)R_tilde. Its coefficient sum is zero. Each coefficient of
R_tilde is a partial sum of those of (X-1)R_tilde, hence has absolute
value at most half their 1-norm. Summing its at most D coefficients
gives the bound. These two inequalities apply to the complete pair norm
as well. The prefix map commutes exactly with multiplication by 3z-2.

This is the actual-source counterpart of the common-factor kernel used
in L3295. It lets one charge an evaluation-zero fibre. It does not
control the quotient's second useful minimum, the exact-root line
a+3^d bM=0, or the larger-source inverse missing in the complete prefix map above.
The kernel gamma J(n-1,r+1,k+1) is a different Padé-variable
source; no equality with Gamma(D,L) is asserted.

These formulas were tested on all four rows of the seed-27 kernel,
including exact integer division, both norm bounds and commutation.
They prove a coefficient interface; the cofinal rank-and-size estimate
is still missing.


The shared evidence reconstructs these integer pairs, all 432 guarded shears,
and the exact factor-division and prefix identities. No cofinal conclusion
is obtained from the finite tests.
