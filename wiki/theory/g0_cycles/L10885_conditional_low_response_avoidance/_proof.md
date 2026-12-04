---
name: theory/g0_cycles/L10885_conditional_low_response_avoidance/_proof
desc: "Argument and exact qualifications for L10885."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-12-04T04:12:38Z
---

# theory/g0_cycles/L10885_conditional_low_response_avoidance/_proof

***

The complete author argument with its stated hypotheses follows. Use [[research/g0_cycles/dyadic_hole_lifting/actual_transport/conventions|the actual BOD conventions]] throughout. [[research/g0_cycles/dyadic_hole_lifting/actual_transport/low_responses|The low-response page]] keeps the before-support correction, the controls and the exact tests.

All sections below form the proof, including the deterministic height scale,
complete cyclic response, fixed-arity deletion, response selection and uniform union.

Verification record: author argument and exact checks only. External premises
retain the qualifications at their consumption sites. No independent review
or promotion is claimed.

## Exact statement and inputs

Fix C>0 and L=ceil(C log(K+2)). Consider original ordinary pairs and
canonical triangles whose presentation labels all lie in [0,L]. Keep the
actual primitive coefficients, all reduced pairs and fallback presentations,
inactive anchors, and the signed actual normalizers u_j. This statement
concerns a difference of two **nonaligned** such nonzero forms. It does not
cover an unmatched aligned member or the full triangle-plus-pair family.

Write P=3^(K-1)/D, rho=3^K/2^E, and h=floor(log2 P), where
D=2^E-3^K. The BOD law fixes K,E,D,P,rho before any randomness. Assume:

1. For every fixed N and epsilon>0, a nonempty zero-subsum-free tuple of
   at most N signed 2,3-units has
   |sum z_i| >= c_(epsilon,N) max|z_i| Q^(-epsilon), where Q is its
   primitive integer projective height. The constant is uniform in the
   tuple. This is SU-infinity-N, the qualified statement specialization
   of [[../library/evertse_1984_sums_of_s_units/_index|Evertse Theorem 2 (14)]], not a rederivation of its proof.
2. For every fixed N, minimal vanishing relations of at most N signed
   2,3-units have uniformly bounded projective exponent ranges. Only a
   ternary range bound c3(N) is used. This follows from the *assumed*
   finiteness statement of [[../library/evertse_1984_sums_of_s_units/corollary_1|Evertse Corollary 1]], S0={2,3}, c=1,d=0,
   after clearing denominators and dividing by the gcd. No effective
   c3(N) or onset is claimed.
3. For every fixed b>0, with probability 1-o(1), all the nonaligned
   forms in this LOW family have actual content s+alpha*t <= b*h.
   Here s=v2(DT), t=v3(DT), alpha=log2(3). The separate L8585
   supplies this at its stated author scope: its bounds by a times the
   form's maximum height imply (3), because those heights are O_C(h).
   Nothing here audits L8585's full proof or extends it to aligned forms.

Then the probability of a distinct close normalized gap between two such
LOW members tends to zero. No affine residual bound (ARB) is assumed.

The same proof, with one form, excludes a nonaligned LOW canonical strict
member with probability 1-o(1), under the corresponding carrier premise.
It does not replace the complete bounded-family B-S theorem.

## A deterministic height scale

For mu_(a,i)=3^(i-a)/2^(S_i-S_a), set

    F0 = sum_(j=0)^(K-1) 1/mu_(0,j).

Then x0=P*F0. At a full block, F obeys F=c_B+r_B F_tail. For 1111,
(c_B,r_B)=(65/27,16/81); for the four other blocks, c_B is
179/27,125/27,89/27,65/27 and r_B=64/81. With V0=537/17,

    c_B+r_B*V0 <= V0

for every block. The final ell-term all-one sum is at most 65/27<V0.
Backward induction proves 1<=F0<V0<32 on **every** BOD word.
The rotated numerator gives x_i>=P for every state, hence

    P <= min_i x_i <= x0 < 32P.

Thus h differs from the actual minimum height by at most five. Also
h>=log2 K-O(1) and h<alpha*K, by the convergent inequality and D>=1.
Since x_i=mu_(0,i)(x0+eta_i), 0<=eta_i<=64 and mu_(0,i)<=(3/2)^i,
the maximum height of an initial LOW member is O_C(h). No random F0
event, Markov bound, or random choice of h is needed.

## Complete affine response, including the intercept

Fix a proposed recipe. Combine its coefficients as gamma_i, delete zero
combined coefficients, and let a=i1<...<in=m be its active labels, n<=6.
Let Lambda=sum gamma_i mu_(a,i), and
Lambda_>k=sum_(i>k) gamma_i mu_(a,i). Direct cyclic numerator rotation and
Abel summation give

    Z = Lambda W_a + sum_(k=a)^(K-1) w_k / mu_(a,k),
    W_a = (P/rho) sum_(j<a) mu_(j,a),
    w_k = Lambda P + Lambda_>k/3.                         (D)

In particular w_k=Lambda P after m. This is the same response identity
as L8599 after its block constant is divided by 27. The amplitude argument below uses precisely this conditioning;
no stronger independence is asserted.

Conditional on all block types and on permutations of blocks containing
an active label in their interior, Lambda and every block-boundary mu
are fixed. At most six blocks have been removed. A free non-1111 block
beginning at r>=a changes only the three interior summands of (D):

    Delta Z = [w/mu_(a,r)] Delta c_B.

The four values of c_B-1 are {152,98,62,38}/27. They are independent
uniform choices under that conditioning. This does **not** condition on
actual heights or normalizers; their realization stays in the event.

If selected amplitudes omega_j satisfy |omega_j|>=16|omega_(j+1)| and
the last has modulus at least 8, two distinct selected strings differ by
at least

    8[8/9-(114/27)/15] = 656/135 > 4.

Thus |Z|<2 contains at most one of the 4^q strings.

Within a constant-w run, amplitudes drop per block by 16/81 or 64/81.
Greedy ratio-16 selection requires at most twelve non-1111 blocks per
selection. If a fixed run has g complete free blocks and its starting
amplitude is at least 8(81/16)^g, all those amplitudes exceed 8 and
q>=N_other/12. Averaging over the independent fair types gives

    Pr(|Z|<2 AND the starting-amplitude inequality)
       <= beta^g,  beta=(1+4^(-1/12))/2<1.                (PSB)

The starting-amplitude event can depend on every type. The conditional
bound first includes its indicator, which is then dropped; it does not
condition the Bernoulli type distribution. Fixed recipe and deterministic
h ensure that the physical run and its length g are chosen before this
average. All remaining permutations can be conditioned on and averaged.

## Adaptive coefficients and the slope floor

Use [[theory/g0_cycles/L8609_conditional_low_affine_bound/_index|L8609's adaptive expansion]] with a fixed delta>0. The local height
span is at most C_W h. Expand a large actual primitive divisor
g_j=2^d_j-1 by the exact geometric quotient; retain only small divisors
in G_s. The resulting tagged unit expansion is

    G_s Lambda = sum z_r,
    G_s < 2^(2 delta h),
    number of terms <= N0=24+12 ceil(C_W/delta).

Every tag at label i has exactly

    v3(z_r)=i-a-t_j,                                    (TAG)

for one of the two actual contents t_j>=0. All extra exponents introduced
by geometric quotients or the other small divisor are binary. No
normalizer is replaced by a proposed free parameter after conditioning.

Each unit term has modulus at least 2^(-b h)/8. Consequently every
nonempty remainder R after complete zero-subsum deletion has

    B=max_(r in R)|z_r|/G_s >= 2^(-(b+2 delta)h)/8,
    log2 Q_R <= A h,

for fixed A. This does not assume a lower bound on the fraction of
original amplitude that survives deletion.

If Lambda is nonzero, SU-infinity on R yields

    |Lambda| P >= c 2^((1-theta)h),
    theta=b+2 delta+epsilon*A.                          (F)

If Lambda=0, the full constant is still in Z[1/6]. Actual normalized
numerators over D are odd, so Z belongs also to (2/D)Z. Thus Z is in
2Z and is not a distinct close gap. The zero coefficient vector is
included in this case.

## Why a long gap has a large response

Choose a fixed gamma in (0,1/100), then b,delta,epsilon sufficiently small
that b/alpha<gamma/4 and theta+4 gamma<1; also epsilon*A<1. The finite
dimension N0 and constants are fixed before K tends to infinity.
Call a consecutive active-label gap long if it has at least gamma*h
letters. Take g=floor(gamma*h/8). Each long gap contains g complete free
blocks eventually; the same is true after m. The latter follows from
m<=L=O(log K), h<alpha K, and gamma<1/100.

If there is no long gap, m-a<=5 gamma h. At the first complete block
after m, (F) and mu_(a,m)<=(3/2)^(5 gamma h) give

    |Lambda|P/mu_(a,r) >= c'2^((1-theta-3 gamma)h).

This eventually exceeds 8(81/16)^g. Apply PSB on the after-m run.

Otherwise let l be the last label before the first long gap, and C1 the
initial cluster a,...,l. Its span is at most 5 gamma h. Its slope is
Lambda_C1. On this gap

    3w=(3P+1)Lambda-Lambda_C1.                          (R)

Suppose its first full-block amplitude is smaller than 8(81/16)^g.
Since r-a<=5 gamma h+3, this implies

    |w| <= C 2^(4 gamma h).

By (F), |w|=o(P|Lambda|). Equation (R) therefore forces

    |Lambda_C1| >= 2P|Lambda|                            (L)

eventually.

Now apply (TAG). All C1 terms have ternary exponent at most l-a.
Every later term has exponent at least

    l-a+gamma*h-t_max >= l-a+(gamma-b/alpha)h.

This separation exceeds c3(N0) eventually. Decompose the deleted
zero sums into inclusion-minimal zero sums; no such group can cross the
cut, by the assumed projective finiteness. Thus deletion preserves the
**whole** C1 slope and

    |G_s Lambda_C1| <= N0 max_(r in R)|z_r|.

Applying SU-infinity to the global remainder R yields

    |Lambda| >= (c/N0) Q_R^(-epsilon)|Lambda_C1|
             >= (2c/N0) 2^(-epsilon*A*h) P |Lambda|.

Cancel the nonzero |Lambda|. The result contradicts P>=2^h and
epsilon*A<1. The assumed small-response branch is therefore empty
eventually. The first long gap has the PSB starting amplitude.

This is the load-bearing repair: separated zero groups cannot erase the
initial cluster's large slope. None of their affine constants is discarded.

## Uniformity and conclusion

For all sufficiently large K, every recipe on the good carrier event is
either the alias case or has a predetermined g-block run satisfying PSB.
The label choices, relative height recipes, primitive branches, signs,
and normalizer exponents have total count h^O(1): L=O(h), relative
heights are O(L), and 0<=s_j,t_j<=O(h). Local words are conditioned on
and averaged, not enumerated. Therefore

    Pr(a distinct close LOW gap on the good event)
        <= h^O(1) beta^(floor(gamma*h/8)) = o(1).

Add the assumed o(1) probability of carrier failure. This proves the
stated conditional LOW result. It gives no effective onset.

For one original nonaligned canonical form, use the same argument on
uT with at most three labels. If its slope vanishes, uT is in
Z[1/6] intersect (1/D)Z=Z and cannot be strictly between zero and one.
The other branches use the same interval bound. The larger bounded
family's extra primitive gcds and carriers are not silently included.
