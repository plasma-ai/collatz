---
name: theory/g0_cycles/L2350_two_copy_mean_exchange/_proof
desc: "Physical row exchange, exact binary and ternary spacings, the normal mean seed event and two uniform exceptional-core exclusions."
tags: []
sources: []
created: 2026-10-27T12:00:00Z
updated: 2026-10-27T12:00:00Z
---

# theory/g0_cycles/L2350_two_copy_mean_exchange/_proof

***

**Verification record.** Author-recorded complete argument for the stated necessary conditions. No independent verification is asserted.

## 1. Follow the same two ordinary rows

Take k=2, and group the primitive sum gamma at the s differing high flags.
The s columns are odd in number. For block i let N_i,A_i be its length
and exponent total, g_i=3^N_i/2^A_i, and
kappa_i=c*rho_i/2^A_i, with c=2^H-1. For forcing f>0 multiply kappa
and the affine forcing by f; the main statements below have f=1.

Keep the two actual W values in their physical row order while traversing
one sum period. Set

    Delta_i=W_i^(0)-W_i^(1),
    Sigma_i=W_i^(0)+W_i^(1),
    V_i=Sigma_i/2.

All W values share the original ordinary grid at this phase. Hence V_i
is an odd integer, Sigma_i is nonzero, and Delta_i is nonzero by original
primitivity. The exact first-difference identity gives

    v2(Delta_i)=A_i+1.                          (M1)

All interior flags of a group agree; its final flags differ. Thus, for
one sign eta_i and one actual signed offset e_i,

    W_out^(0)=eta_i*g_i*W_in^(0)+e_i,
    W_out^(1)=-eta_i*g_i*W_in^(1)-e_i,
    |e_i|<=kappa_i,
    Sigma_(i+1)=eta_i*g_i*Delta_i,
    Delta_(i+1)=eta_i*g_i*Sigma_i+2e_i.          (M2)

These use the actual complete block, not an independently assigned offset.
The ordinary grid puts both next W values in the same residue class
modulo four, so their sum Sigma_(i+1) is 2 modulo four. Applying
binary valuation to Sigma_(i+1)=eta_i*g_i*Delta_i in (M2)
gives (M1) exactly. Applying (M2) to the preceding block then writes
Sigma_i as twice 3^N_(i-1) times an odd integer.
In particular

    |Sigma_i| >= 2*3^N_(i-1).                  (M3)

One gamma period exchanges the two physical rows. Therefore the nonzero
quantity P_i=Delta_i*Sigma_i=W_i^(0)^2-W_i^(1)^2 changes sign after a
full turn. An odd number of groups exchange the ordering of absolute
magnitudes. At such a group, (M2) forces

    |Delta_(i+1)| < 2|e_i|,
    g_i*|Sigma_i| < 2|e_i|.

Together with (M1),(M3), this proves the necessary peak inequalities

    kappa_i > 2^A_(i+1),
    kappa_i > g_i*3^N_(i-1).                   (M4)

Since kappa_i<(3/2)^N_i, some block must consequently satisfy

    A_(i+1) < N_i*log2(3/2),
    N_(i-1)*log2(3) < A_i-N_i.                 (M5)

These are additional local restrictions, not consequences of having many
flags alone. For example, no two-copy source whose differing-column
groups all have N in {71,72} and A in {113,114} can exist at H42,
irrespective of the number of groups: every kappa is below 2^43 and
every required next spacing is at least 2^113. This applies to a
two-copy profile of those block lengths. It does not apply to the held
primitive-sum H42 rational countercontrol, which has k=1.

## 2. The odd mean has an extra-large exact valuation

Let alpha be the final letter of a differing group and let V be the
ordinary odd mean immediately before it. The two outputs have opposite
flags, so

    Delta_out/2 = +/- (3V-c)/2^alpha.

At the next cut (M1) gives v2(Delta_out/2)=A_next. Therefore

    v2(3V-c)=alpha+A_next >= 2H+2.              (M6)

This is an equality with the next grouped total, not only a large-value
heuristic. It concerns a mean of two actual ordinary copies. It cannot
be obtained from a single rational difference loop by duplicating it.

Let d=den(W/c) be the original actual difference denominator. The complete
odd-parity return gives d|M, where M=2^a+3^t is prime to three; also d|c
by ordinary W. The affine transitions preserve this odd three-free
denominator. Since c/d is odd and divides both W rows, it divides their
integer mean V. Thus the normalized mean V/c has reduced denominator d_V
dividing d, so d_V|2^H-1 and gcd(d_V,6)=1.
Odd scaling to d_V preserves the binary valuation in (M6). None of this
automatically makes its odd output eligible for the original Lambda(d)
condition 3*oddpart(3Y+d)>=d.

## 3. Normal exchange blocks give a seed-generated event

Suppose an absolute-order exchange group has no common reversal in its
interior. Then its pre-final mean path is the normal map

    2^alpha_j V_(j+1)=3V_j-c.

The group offset before its last sign is negative. The exchange condition
is exactly 0<V_in<c*rho/3^N, and the provisional final mean is negative.
Its path therefore crosses a positive seed 0<3V<c. That crossing cannot
be the last letter, because (M6) is at least 2H+2 whereas the crossing
numerator has magnitude below c<2^H. After the crossing the normal means
stay negative. Normalize by their unchanged actual denominator d_V.
The remaining negative magnitudes belong to the same complete S(d_V)
seed union defined in L2017. The terminal event has valuation at least 2H+2.

Consequently the following new sufficient input would exclude every
normal absolute-order exchange group:

    Gamma(d):=sup_{Y in S(d)} v2(3Y+d)
                <= 2*ord_d(2)+1                 (U2)

for every odd d>3 prime to three. The same supremum is understood if
S(d) is infinite. A normal crossing ensures d_V>3, and ord_(d_V)(2)|H,
so (U2) contradicts (M6).

This input is distinct from the original eligible-output U. It permits
eligible valuations above ord_d(2), but bounds also the noneligible ones
at a larger threshold. No equivalence or strict-strength classification
is claimed. It does not by itself exclude groups with common reversals:
there the mean follows a signed path before the terminal event, and
ordinary S(d) reachability has not been supplied. Nor does it address k=1.

There is a more structured exact input than the valuation alone. At a
normal exchange, (M1)--(M3) give positive odd integers u,v with

    V_in=3^N_prev*v,
    |Delta_out|/2=2^A_next*u,
    c*rho_i=3^(N_i+N_prev)*v+2^(A_i+A_next)*u.  (M7)

For changed forcing the left side is fc*rho_i. This is the next-block
cylinder of the same two original rows. It retains both the incoming
ternary factor and the entire outgoing binary total. A free solution of
this equation does not reconstruct the original sum or its ordinary grid.

## 4. Two normal-core families are excluded without U2

For an exchange group with no interior common reversal and rho<3^N,
the held elementary numerator classification (also derived in L1084)
leaves exactly two prefixes: all N-1 letters equal one, or the first
N-2 letters equal one and the penultimate letter equal two. Equality
rho=3^N is impossible modulo three. The exchange inequality gives
0<V_in<c. In the all-one prefix,

    V_j=c+(3/2)^j*(V_in-c).

Every prefix mean is odd. In the all-one case this forces
v2(c-V_in)>=N; in the second case the prefix before its two forces
v2(c-V_in)>=N-1. Since 0<c-V_in<c<2^H, one has N<=H in either
case. It follows that

    kappa < (3/2)^N <= (3/2)^H < 2^H < 2^A_next,

contrary to (M4). Thus the required exchange must occur either in a
group containing a common reversal or in a normal group with rho>3^N.
This is an unbounded family exclusion, not a word-length cutoff.

For changed forcing f, the analogous inequality is V_in<fc, so the
binary prefix bound involves fc rather than c<2^H. The forcing-one
exclusion cannot be applied after silently clearing denominators.


## Controls and remaining obligations

The local evidence entry point checks all identities on the same two
ordinary rows of 31 changed-forcing controls: 51 differing groups,
35 absolute-order exchanges, 51 exact mean valuations and 20 normal
coupled cylinders. The forcing-25, H1, gamma=(2) control has
mean valuation 4=2+2 and cylinder 25=3^2+2^4; suppressing its forcing
would give a false exclusion. There are also 5741 exact exceptional-prefix
checks for 1<=H<=12 and four balanced-profile comparisons.

For a general multiplier p and forcing f the local laws use p and fc;
the incoming factor is p^N_prev and the mean numerator is pV-fc.
The forcing-one multiplier-three local bound and its normal seed map
cannot be transferred to the positive 3x-1 or 5x+1 cycles.
Negative 3x+1 cycles fail source positivity.

The all-output bound (U2) is L2351, an open statement. It includes
noneligible outputs, unlike Lambda. Common reversals interrupt the normal
mean excursion and have no supplied S(d) reachability theorem.
The complete S and W planes, every inverse phase and original primitive
rank remain necessary. The same-source cylinder is a necessary identity,
not a converse construction of an ordinary orbit or a solution of E_min.
