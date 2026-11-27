---
name: theory/g2_divergence/L12989_fixed_prime_exchange_price/_proof
title: "Proof of L12989"
desc: "Complete author-recorded argument for L12989, with its precise scope."
tags: []
sources: []
created: 2026-10-30T00:21:54Z
updated: 2026-10-30T00:21:54Z
---

# Proof of L12989

***

Fix a finite set Pi of primes other
than2,3. For reduced positive R/S!=1 suppose every prime of non6(RS) lies in
Pi. Put H=max(R,S) and CS=non6(R)non6(S)non6(R-S). There are effective
constants c_Pi>0 and K_Pi>0 such that

    CS/H >= c_Pi (1+log H)^(-K_Pi).                         [FP]

The powers of primes in Pi are unrestricted. The constants depend on the
entire fixed set, so this is not a uniform bound for a growing prime pool.

Proof. If CS/H>=1/2 there is nothing to prove after decreasing c_Pi. Otherwise
the primitive triple has the following coloring:

    M=H=u p^i, Q=v r^j, D=M-Q,
    {p,r}={2,3}, i,j>=1, M/2<Q<M, 0<D<M/2,
    gcd(uvD,6)=1, CS=uvD.

Indeed, if the native primes do not occupy the two largest coordinates
separately, one of those coordinates is prime to6 and is at least H/2, which
already makes CS/H>=1/2. The positive ratio, up to inversion, is either M/Q
or M/D. These are exactly the two cases below.

On the near case M/Q, u and v are Pi-units. Write

    Lambda=log(M/Q)=sum_{ell in Pi union {2,3}} b_ell log ell.

This is nonzero and lies in (0,log2). Every |b_ell|<=log H/log2. Matveev2000
Corollary2.3 applies over Q, with A_ell=log ell (all exceed0.16), and B*
bounded above by B=max(3,log H/log2). Its printed linear-form bound gives
Lambda>exp(-K(1+log B)) for an effective fixed K. The exact comparison

    D/M=1-exp(-Lambda)>=Lambda/2

therefore gives [FP], since CS/M=uvD/M>=D/M.

On the small case M/D, u and D are Pi-units. They and p are r-adic units,
and

    Xi=M/D-1!=0, v_r(Xi)=j.

Use Yu1998, Theorem1, equations(1.2),(1.8),(1.9),(1.10), on the fixed bases
Pi union {p}. The coefficient bound is again B. For r=3 use K=Q: f=1 and
3^f=3 mod4, so the ground-field hypothesis holds. For r=2 use
K=Q(zeta_3), not Q. The polynomial x^2+x+1 is irreducible modulo2, hence
2 is unramified with e=1,f=2,d=2. This field contains zeta_3, as required,
and ord at its prime above2 equals v2 on the rational Xi. All bases have
order zero; negative and zero integer exponents are allowed. The theorem
gives

    j < C_Pi,r log B.

Its modified heights are fixed: max(log ell,f log r/d). Thus

    CS/M = uvD/(D+v r^j) > uD/(2r^j) >= (1/2) B^(-C_Pi,r log r),

proving [FP] in the remaining case. No multiplicative-independence assumption
is added to Yu's Theorem1, and its optional Kummer improvement is not used.

The primary transcription of Yu1998's setting and Theorem1 was read, together
with its source card. That card's standing is claims checked, every proof
unverified. Matveev's primary Corollary2.3 and logarithm convention were
reread; the conversion from its linear-form bound to D/M is supplied above.
These are published imports, not assertions taken from the unrefereed packet.

Since H<=C X^4 for a paid edge, [FP] makes Jstar/Y bounded below by a fixed
negative power of log X. It cannot satisfy Jstar/Y<=C' X^(eta-1) cofinally
at X->infinity with eta<1. Thus even arbitrarily large powers of a fixed
finite prime alphabet cannot supply the schedule. In a no-new-denominator
chain, if all U_j have support in a fixed set, then all R0,S0 have support
in that set together with the finite support of V0, by the exact exchange
law. Hence a putative cofinal chain must introduce unbounded new prime
support in its numerator cores. This does not force such introductions.

The finite evidence checks the coloring and both specializations on
all reduced pairs of {2,3,5,7}-units with H<=262144. It does not verify the
published theorems. The same arithmetic restriction applies to native-five
ratios with the appropriate ground field in Yu's theorem; it is not an orbit
exclusion. Signed-three cycles have no divergent X.

## Source premises and verification

The real bound is [[../library/matveev_2000_linear_forms/_index|Matveev (2000),
Corollary 2.3, printed page1219, equation(2.6)]], for a nonzero linear form,
not a directly quoted bound on a multiplicative difference. The p-adic input
is [[../library/yu_1998_padic_logarithmic_forms_i/_index|Yu (1998), Theorem1,
printed page31, under equations(1.2),(1.8),(1.9) on pages30--31]]. Those page
images were checked for these specializations on 2026-10-30. The source cards
retain claims-checked, proof-unverified standing. This proof derives the
specializations; it does not reconstruct either imported theorem.
