---
name: theory/spine_potential/paid_excursion/L9016_rank_price_cycle_envelope/_proof
desc: "Proof of the conditional cycle envelope L9016."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-12-24T10:51:36Z
---

# theory/spine_potential/paid_excursion/L9016_rank_price_cycle_envelope/_proof

***

## 2. Exact one-lap extraction

Let a positive native-three integer cycle have minimal period p, minimum M,
maximum X, o odd inputs and lap coefficient l=3^o/2^p. Rotate its actual
states so x_0=M. Write lambda_i=3^(o_i)/2^i and

    Gamma_i=(x_i+1)/lambda_i
           =M+1+sum_(v<i, x_v even) 1/lambda_v.

The affine cycle equation has positive carry, so l<1. Also

    M+1 <= Gamma_i <= Gamma_p=(M+1)/l.

Choose r in [0,p-1] with x_r=X, and let j minimize lambda_i on 0<=i<=r.
Set n=x_j and u=r-j. The actual segment from n to X is live, including
the possible length-zero case. Put

    alpha_v=lambda_(j+v)/lambda_j,
    G_v=(x_(j+v)+1)/alpha_v=lambda_j Gamma_(j+v).

Since lambda_j<=lambda_0=1, we have the stronger paid bounds

    n+1 <= (M+1)/l,        G_u <= (M+1)/l,
    alpha_u >= l (X+1)/(n+1),        X+1=alpha_u G_u.           (LAP)

All indices refer to one actual lap. Application to n invokes the
all-source supplier at that actual original and retains its cost n+1.
This is not a restart bound for Pi_M or an unpaid replacement of M.

Let kappa=41/40 and Z=M+1, Y=X+1. The immediate implications are:

* L9002 with constants C,A gives Y<=C(Z/l)^(A+1).
  [[theory/spine_potential/paid_excursion/L15001_clock_free_price_is_the_critical_floor/_index|L15001 (tier 0) gives an envelope under L9002 without l]],
  Y<=(C_1^(A+1)C+1)Z^(A+1), with a fixed constant C_1 from L3924; it is
  not used here.
* L8996 gives Y<=(27/8)C(Z/l)^2 p^kappa. To keep alignment, use
  v=4 floor(u/4); then alpha_u<=(27/8)alpha_v and v+1<=p.
* L8995 gives
  Y<=(27/8)C G_u (3/2)^a[(b+1)(d+1)p]^kappa, where
  n+1=2^a3^b d is this actual source. One coarse version is
  Y<=(27/8)2^kappa C(Z/l)^(kappa+1)p^kappa.

The identities preserve G_u instead of replacing it by an extra factor
1/l. In particular the first two displayed bounds need no additional
factor 1/l beyond the powers already shown.

## 3. The current rank price has a period-free cycle consequence

Assume L9005 with its same universal C>=1. Put

    r_*=log(3/2)/log(16/15).

Apply the L9003 record decomposition to the live segment in (LAP). If N
is its number of primitive records, alpha_u<=(3/2)^N and N<=D(X). The
rank price gives alpha_u<=[C(X+1)]^theta with theta=log(3/2)/log(8/5).
Substitute Y=alpha_u G_u and divide by alpha_u^theta. This is a finite
calculation, with no infinite-survivor premise:

    alpha_u <= (C G_u)^r_*,
    Y <= C^r_* (Z/l)^(r_*+1).                                  (RP-LAP)

Neither L6000 nor L8999 is used. The factor l may also be eliminated,
using positive integer cycle structure as follows.

Every cycle state is coprime to 3: a multiple of 3 has no odd predecessor;
following its actual cycle predecessors would force every predecessor even,
which cannot close a positive cycle. Hence every odd cycle state is coprime
to 6. The cycle product identity is

    log(1/l)=sum_(odd cycle states x) log(1+1/(3x)).

Distinctness of the minimal-period states and log(1+s)<=s give

    log(1/l) <= (1/3) sum_(M<=n<=X, gcd(n,6)=1) 1/n.

For t>=M, the number A(t) of such integers through t is at most
(t-M)/3+2, by blocks of six. Partial summation therefore proves

    sum_(M<=n<=X, gcd(n,6)=1) 1/n <= (1/3)log(X/M)+2/M,
    log(1/l) <= (1/9)log(Y/Z)+7/(9M).                            (UNIT)

For the second line, use
log(X/M)-log(Y/Z)=log((1+1/M)/(1+1/X))<=1/M.
This keeps the shift by one in both extrema.

For a nontrivial cycle M>=7. Indeed M is odd, M>1 cannot be 1 mod 4
because two steps would descend, and M is not divisible by 3. Thus
exp(7/(9M))<=exp(1/9)<=9/8, so

    l >= (8/9)(Z/Y)^(1/9).                                    (UNIT')

The elementary integer inequality 9*15^13<4*16^13 gives r_*<13/2.
Since C>=1 and G_u>=n+1>=2, (RP-LAP) implies

    Y^2 <= C^13 (Z/l)^15.

Cube this inequality and use (UNIT')^45:

    Y^6 <= C^39 Z^45 l^(-45)
         <= (9/8)^45 C^39 Z^40 Y^5.

Therefore L9005 implies the explicit period-free envelope

    X+1 <= (9/8)^45 C^39 (M+1)^40                             (CYCLE)

for every positive native-three integer cycle. The trivial cycle has
M=1,X=2 and satisfies (CYCLE) directly. The unrounded exponent from
(RP-LAP) is 8(r_*+1)/(8-r_*); the simpler exponent 40 is sufficient here.

This is a proved conditional implication, not a proof of the price or
of the cycle envelope without it. No proof that this implication is
strictly stronger than L529 is supplied. The result identifies arithmetic
content on hypothetical cycles which the global supplier must carry.

For comparison, the same unit-density bound makes the L8996 consequence
periodic-clock dependent:

    Y <= [(27/8)C]^(9/7) exp(2/M) Z^(16/7) p^(369/280).

This additional inequality is not used to prove any target.

## Checks and native controls

The [[research/spine_potential/paid_excursion/arithmetic/evidence/_index|exact evidence]]
replays 1625 positive 3x+d laps from words of length at most ten to test
the finite extraction, source budget, alignment and record identities.
The native-three rank hypothesis is never applied to those other maps.
It also checks 15488 exact unit-interval products and the integer exponent
comparison. The general unit-density estimate is proved above.

For 3x-1, the unchanged positive original 5 follows 5,7,10 with lap word
110 and coefficient 9/8. All prefixes are live; aligned times 12s have
coefficient (9/8)^(4s), defeating any polynomial clock at that fixed source.
The shifted budget x-1 decreases on even steps and the positive-carry
premise ell<1 fails. The argument does not transport by reflection.
The native-five cycle 1,3,8,4,2 has coefficient 25/32 and primitive cap 5/2;
q=8/5 cannot provide the rank consumer there.
