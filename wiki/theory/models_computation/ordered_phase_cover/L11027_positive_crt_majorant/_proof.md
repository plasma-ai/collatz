---
name: theory/models_computation/ordered_phase_cover/L11027_positive_crt_majorant/_proof
desc: Positive majorization of the correlated native join and exact shell-count certificates.
tags: []
sources: []
created: 2026-10-29T13:17:22Z
updated: 2026-10-29T13:17:22Z
---

# theory/models_computation/ordered_phase_cover/L11027_positive_crt_majorant/_proof

***

Use the complete common-J band representation and fixed native depths
of [[theory/models_computation/ordered_phase_cover/L11020_native_two_end_cover/_index|L11020]].
In particular h_lo,h_hi come from the complete original numerator,
B=3h_hi+1, Q2=2^M>B and Q3=3^n>B are the first such powers,
N=ceil((M+1)r/A), and Q=Q2 Q3. Assume the phase window
[L0,H0]=[h_lo,B] has width W=H0-L0>0. An empty window excludes the
cell already; a one-point window can be checked directly.

For completeness, a common class c fixes one q in {0,...,r-1} and
one s_0 in {0,1}, with s_0=0 unless 0<q<t=A-r. Put
p_i=floor((q+iA)/r). Before the real-window restriction, the forward
cube F_c consists of least residues modulo Q2 with base

    -3^(-1)-sum_(1<=i<N)3^(-i-1)2^(p_i+s_0)

and independently chosen increments
3^(-i-1)2^(p_i+s_0-1) at eligible positions 0<(q+iA mod r)<t.
The backward cube G_c modulo Q3 has base

    sum_(1<=j<=n)3^(j-1)2^(p_(-j)+s_0)

and eligible increments -3^(j-1)2^(p_(-j)+s_0-1). The signs and
unit parts are retained. Repeated bit occurrences may be freed only
as the stated containment enlargement, not asserted to give a cyclic
source. The two ends always share q and s_0. Identical signed-time
signatures may be represented once; their breakpoints are
-iA,1-iA,t-iA modulo r for -n<=i<=N.

Let z(f,g) in [0,Q) be the CRT lift of f in F_c and g in G_c. Define

    delta(z)=min_(ell in Z)|2z-L0-H0+2Q ell|,
    K(z)=2W^2/(W^2+delta(z)^2),
    E=sum_c sum_(f in F_c,g in G_c) K(z(f,g)).

The kernel is positive. If x is in the correlated native join J(r,A),
then x in [L0,H0] is the least residue at both primes for at least
one common class. Its CRT lift is x and delta(x)<=W, so K(x)>=1.
Different integers supply different pairs. Duplicate classes only
increase E. Therefore |J(r,A)|<=E. By the original ordinary-source
inclusion of L11020, a primitive band source satisfies r<=E.

## Exact positive shell upper bound

Put T_0=W and T_j=min(Q,2^j W), stopping at T_s=Q. Let N_j count
all class-tagged pairs with delta(z)<=T_j. The maximal doubled
circular distance is Q, so N_s counts every pair. For the first
shell K<=2. For shell T_(j-1)<delta<=T_j,

    K <= 2W^2/(W^2+T_(j-1)^2).

Consequently

    E <= U=2N_0+sum_(j=1..s)
                 2W^2(N_j-N_(j-1))/(W^2+T_(j-1)^2).

All weights and counts in U are rational or integral. This is an
upper certificate, not an assumed equidistribution estimate.

To compute N_j efficiently, let a=Q2^(-1) modulo Q3 and put

    v_g=Q2*(a g mod Q3),  e_f=f(1-Q2 a) mod Q,
    z(f,g)=e_f+v_g mod Q.

Sort the v_g once for each class. The condition delta<=T_j is a
circular interval of integers from ceil((L0+H0-T_j)/2) to
floor((L0+H0+T_j)/2). Binary searches after translating by e_f
count the pairs exactly, including endpoints and wraparound.

## Scope

The retained finite evaluations of U are approximately 3.686754,
2.146889, 1.132498 and 0.037720 for (r,A)=(17,27),(41,65),
(306,485),(15601,24727). Every inequality U<r, and the last U<1,
is checked as an exact rational comparison. These cells were already
inside the established finite band range. They do not prove a
uniform upper bound or justify extrapolating the declining values.

A uniform E<=2^4096 B^(1/16) would supply the open L11024 count
through |J|<=E and inherit that claim's qualified conditional consumer.
It is an unproved sufficient estimate, not an added premise. The
[[research/models_computation/ordered_phase_cover/joint_majorants|native cluster analysis]]
records the exact remaining arithmetic input.

Positive 3x+1 supplies the band representation and original height
anchor. Ordinary unit integrality is used when each phase equals its
two least residues. None of the kernel manipulations alone excludes
the native control cycles, and no altered anchor, rational floor,
smaller conductor or independent choice of endpoint rank is used.
This proof has author standing only.
