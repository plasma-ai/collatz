---
name: theory/g1_tower/L3342_paired_thue_source_obstruction/_proof
desc: |
  Finitely many window polynomials force eventual periodicity, which contradicts each phase of the paired Thue source.
tags: []
sources: []
created: 2026-10-26T16:50:00Z
updated: 2026-10-26T16:50:00Z
---

# theory/g1_tower/L3342_paired_thue_source_obstruction/_proof

***

### A finite-alphabet recurrence lemma

Let K be a field of characteristic zero, let q be nonzero and not a
root of unity in K, and let a_n take values in a finite subset of K.
Suppose, eventually,

    sum_(j=0..R) P_j(q^n) a_(n+j)=Q(q^n),                 (1)

where the P_j and Q are rational functions over K and some P_j is
nonzero. Then a_n is eventually periodic.

Clear the rational denominators. Their zeros meet the distinct points
q^n only finitely often, so this loses only a finite prefix. For each
possible window w=(w_0,...,w_R), form the polynomial

    F_w(Z)=sum_j P_j(Z)w_j-Q(Z).

There are finitely many windows. Every nonzero F_w has finitely many
roots; their union meets q^n only finitely often. Consequently, for
all sufficiently large n, the polynomial belonging to the window at n
is identically zero. Choose a power Z^k whose coefficients in the P_j
are not all zero. Its coefficient identity is a fixed affine recurrence

    sum_j c_j a_(n+j)=c.

At the largest j with c_j nonzero, the next value is uniquely determined
by finitely many preceding values. There are finitely many such states,
so a state repeats and deterministic propagation gives eventual
periodicity. If this largest j is zero, the sequence is eventually
constant. This proves the lemma without an approximation or size bound.

### No Thue phase is eventually periodic

Write sigma_n=(-1)^(binary digit sum of n). Its exact identities are

    sigma_(2n)=sigma_n, sigma_(2n+1)=-sigma_n.

If sigma had eventual even period 2P, its even-index restriction
would have period P. Repeating reduces any proposed period to an odd
P=2c+1. Comparing the period relation at 2n and at 2n+1 then gives

    sigma_(n+c)=-sigma_n=sigma_(n+c+1)

for all large n. This makes sigma eventually constant, contradicting
sigma_(2n+1)=-sigma_(2n).

Now fix s in {0,1,2}. If sigma_(3n+s) had eventual period P, then
sigma would have period 3P on that residue class. For every sufficiently
large k, choose j in {0,1,2} with 4k+j=s modulo 3. Iterating that
residue-class period four times gives

    sigma_(4(k+3P)+j)=sigma_(4k+j).

Since j<4, the two sides are sigma_(k+3P)sigma_j and sigma_k sigma_j.
Thus sigma itself would have eventual period 3P, a contradiction.

### The source after pairing

Set A_m=b_(2m), B_m=b_(2m+1), and e=t_m. The Thue identities give
d_(2m)=A_m+e and d_(2m+1)=B_m+1-e. Composing the two affine
reset steps yields

    Y_(m+1)=q^(A_m+B_m+1)Y_m/4+F_m,
    F_m=eta(q^(B_m+1-e)+2)/4
       =eta/2+eta q^B_m ((q+1)+(q-1)sigma_m)/8.           (2)

The homogeneous factor is independent of e. For m=3ell+s,

    B_m=2ell+beta_s, (beta_0,beta_1,beta_2)=(2,2,3).

Suppose the recurrence forbidden in the statement held. Substitute
(2), set Z=q^ell, and divide by eta q^beta_s Z^2(q-1)/8.
It becomes

    sum_j q^(2j)P_j(Z) sigma_(3(ell+j)+s)=R(Z),

for a rational function R. At least one coefficient on the left is
nonzero, because q is nonzero. The finite-alphabet lemma would make
sigma_(3ell+s) eventually periodic, contrary to the preceding section.
This proves the scalar assertion, including rational inhomogeneous terms.

For the state-system assertion, augment an affine state vector by a
constant coordinate. Suppose v_(ell+1)=A(q^ell)v_ell is a fixed
D-dimensional system with rational matrix A, and the source is one
coordinate. Each of the next D+1 output values is a rational row vector
in Z=q^ell applied to v_ell: multiply successive matrices at
Z,qZ,... to obtain these rows. The D+1 rows are linearly dependent over
K(Z), yielding a nonzero scalar recurrence of the forbidden kind.
Invertibility of A is unnecessary. Finitely many poles again affect
only the discarded initial segment.

### Exact scope and controls

This is an exact additive-index obstruction. It supplies no lower bound
on the order or coefficient height of an operator chosen separately for
each finite prefix. It also does not concern identities that replace
the index by twice that index. Those are different operations.

Both q=3/2 and q=5/2 are nonzero and not roots of unity, and q-1 is
nonzero. Both offset signs multiply the source by a nonzero scalar.
No inequality or coefficient property specific to 3 enters the proof.
The multiplier-5 integer chart still requires 2^d M=eta modulo 3;
the theorem neither uses nor removes that filter.

No positive integer bank was assumed. The original bank in the paired
reset calculation remains Y_0=2M because d_0=1. Introducing a
complementary source does not produce a second integer bank. The
seed-seven control Delta(s)=9(s-7)/4096, with root s=7 and M=1,
is unaffected. This proof makes no statement about coefficient content,
endpoint content, or the primitive-size supplier needed for L527.
