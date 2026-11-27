---
name: research/spine_potential/g1_tower_kill_l527/normalized_tail/nonperiodic_sources
desc: |
  Exact paired and doubling identities for a nonperiodic H1 tape, and the missing original-bank arithmetic estimate after finite source annihilators fail.
tags: []
sources: []
created: 2026-10-26T16:50:00Z
updated: 2026-10-26T16:50:00Z
---

# research/spine_potential/g1_tower_kill_l527/normalized_tail/nonperiodic_sources

***

The test tape is d_j=1+ceil(j/3)+t_j, g_j=1, where
t_j is the parity of the binary digit sum. Its depths are j/3+O(1)
and its reset times are j^2/6+O(j). The depth score tends to minus
infinity, so suffix maxima exist and pd times recur. Within an odd run,
a pd time of residual depth r must dominate the next reset, giving
5r>=3d_next-2. Its depth therefore tends to infinity. The intervening
even state is dominated by the next reset. This is a formal H1 tape;
no positive integer realizer is asserted.

### Pairing and the source that survives

Put q=a/2, y_(j+1)=(q^d_j y_j+eta)/2, and Y_m=y_(2m).
With A_m=1+ceil(2m/3), B_m=1+ceil((2m+1)/3), and
sigma_m=(-1)^(binary digit sum of m), direct composition gives

    Y_(m+1)=q^(A_m+B_m+1)Y_m/4+F_m,
    F_m=eta/2+eta q^B_m ((q+1)+(q-1)sigma_m)/8.

The homogeneous factor has no Thue bit. Complementing the bit gives a
deterministic sum source, but the source difference is
eta q^B_m(q-1)sigma_m/4. The complementary state has its own
compatible dyadic bank. It is not another expression for the original
integer M, and irrationality of a sum alone would not settle either bank.

[[theory/g1_tower/L3342_paired_thue_source_obstruction/_index|Each phase of this source has no fixed finite linear recurrence with coefficients rational in q^ell]].
The proof rules out even a fixed finite-dimensional affine state system
of that kind. Thus pairing followed by a finite additive-shift source
annihilator cannot restore the exact-ramp construction. Operators whose
order grows with the prefix and doubling identities are outside that
obstruction.

### A decomposition retaining the original bank

Let r=1/q=2/a, phi(j)=sum_(i=1..j)ceil(i/3), and
p_j=j+phi(j)+sum_(i=1..j)t_i. The original d_0=1 bank is

    rho=-eta a^(-1) sum_(j>=0)2^j r^p_j.                 (1)

The identities sum_(i=1..2m)t_i=m+t_m and
sum_(i=1..2m+1)t_i=m+1 give a useful exact rearrangement. Define

    Theta(X,Y)=sum_(k>=0)X^(k^2)Y^k,
    S_s(X,Y)=sum_(k>=0)sigma_(3k+s) X^(k^2)Y^k,
    X=r^6, Y_s=64r^(12+4s),
    (c_0,c_1,c_2)=(0,5,11), (e_0,e_1,e_2)=(3,8,15).

Then the series in (1) is exactly

    sum_(s=0..2) 4^s {
        r^c_s [(1+r)Theta(X,Y_s)+(1-r)S_s(X,Y_s)]/2
        +2r^e_s Theta(X,r^2 Y_s)}.                       (2)

For example the even index j=6k+2s has
p_j=6k^2+(4s+12)k+c_s+t_(3k+s); the odd index has
p_j=6k^2+(4s+14)k+e_s. These exponent formulas prove (2)
term by term. The series converge both in the dyadic and real places
at the stated rational parameters, but their values in those places
are not identified. The bank in (1) is the dyadic value.

The doubling relations are also exact:

    S_0(X,Y)= S_0(X^4,Y^2)-XY S_1(X^4,X^4Y^2),
    S_1(X,Y)=-S_0(X^4,Y^2)+XY S_2(X^4,X^4Y^2),
    S_2(X,Y)= S_1(X^4,Y^2)-XY S_2(X^4,X^4Y^2).

Theta has the corresponding plus-plus relation with itself on the
right. After R iterations, write h=2^R and split k=hu+b. With
c_b=floor((3b+s)/h), the exact formula is

    S_s(X,Y)=sum_(b=0..h-1)
      sigma_((3b+s) mod h) X^(b^2)Y^b
      S_(c_b)(X^(h^2),X^(2hb)Y^h).                      (3)

Only three coefficient states occur, but this direct formula contains
h distinct second arguments when X is not a root of unity. It does
not provide a fixed finite system at one common transformed argument.
The branch count by itself rules out no alternative algebraic relation.

The [[theory/g1_tower/L3342_paired_thue_source_obstruction/evidence/_index|exact formula checks]]
compare (2) with the original recurrence through 48 terms, both
multipliers and signs in the paired calculation, and finite instances
of (3). The formulas are not irrationality tests.

### First size test of the doubling replacement

Uniformly truncating every inner series in (3) at k<K and substituting
in (2) gives exactly the original prefix j<6hK. This operation merely
partitions that prefix. Its affine residual is, with N=6hK,

    L_N(M)=a^S_N M+E_N,
    S_N=sum_(j=0..N-1)d_j,
    T_N=S_N+N+d_N-d_0,
    E_(j+1)=a^d_j E_j+eta 2^T_j, E_0=0.

For N>=1, E_N is a unit modulo a, so L_N is already primitive at
a=3 and a=5. The unique least term of the compatible dyadic tail
gives v2(L_N(rho))=T_N. At the real place,

    ||L_N||_1=a^S_N (1+sum_(j<N)2^T_j/a^S_(j+1)).

The positive sum is bounded: its successive ratios are
2(2/a)^d_(j+1)<=8/9 because d_j>=2 for j>=1. Hence
a^S_N<=||L_N||_1<=4a^S_N for both multipliers. In particular

    T_N-log2||L_N||_1
       =-(log2(a)-1)N^2/6+O(N).

There is a simple exact cutoff for the sign. Use log2(a)>3/2,
S_N>=N^2/6+5N/6, and d_N<=N/3+8/3 to obtain

    T_N-log2||L_N||_1
       <(-N^2+11N+20)/12<0 for every N>=13.              (4)

Thus uniform truncation of the doubled system is refuted as a cofinal
primitive-margin supplier. This does not bound asymmetric polynomial
combinations or Padé-type cancellation among its transformed arguments.

A nonlinear elimination of the bit by itself also adds no constraint
on the original bank. Writing F_m=alpha_m+beta_m sigma_m gives

    (Y_(m+1)-q^(A_m+B_m+1)Y_m/4-alpha_m)^2=beta_m^2.

After substituting the two reset recurrences, this is an identity for
every starting Y_m. In particular it vanishes as a polynomial in M;
it is not a nonzero polynomial with a large finite value at the bank.
Additional arithmetic size information would be needed to use nonlinear
state relations.

### The remaining link

An arithmetic estimate must control the particular combination (2),
with its original positive integer bank and entire prefix, sufficiently
to produce primitive polynomials with certified nonzero value and
unbounded gain per degree. No such estimate follows from the three
coefficient states or from an irrationality claim about their sum.

The direct doubling identities give a precise alternative to the
forbidden finite additive-shift system, but leave the size and
elimination cost of their increasing argument set unbounded. This
calibration concerns one formal nonperiodic tape; even a successful
estimate here would require a further orbit-selected construction for
arbitrary H1. Other-prime content and other polynomial families also
remain open. No finite negative margin closes any of these questions.
