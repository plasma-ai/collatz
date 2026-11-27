---
name: theory/g1_tower/L3757_head_rank_and_depth_scope/_proof
desc: Unit equations give the rank implication; exact integer families show why prime support, depth and timed-character payment cannot be identified.
tags: []
sources: []
created: 2026-10-28T21:41:17Z
updated: 2026-10-28T21:41:17Z
---

# theory/g1_tower/L3757_head_rank_and_depth_scope/_proof

***

## Unit-equation consumer

For v=(a-2)x+c>0 the odd branch sends v to av/2 and the even branch
sends v to(v+c)/2. If v_b=2^j u with u odd, there are j odd inputs
followed by one even input. Hence 2v_(b+1)-a^j u=c.
In G_B=<-1,2,a,v_0,...,v_(B-1)> each pair

```text
X_b=2v_(b+1)/c,       Y_b=-a^j u/c
```

satisfies X_b+Y_b=1 and lies in G_B x G_B, of rank2r_B.
Distinct next heads give distinct solutions. The bound quoted in
equation(1.5) of the held Evertse--Schlickewei--Schmidt paper is
2^(9(R+1)) for a rank-R subgroup of the two-variable multiplicative
group. It gives

```text
B-1<=2^(9(2r_B+1)),
r_B>=log2(B-1)/18-1/2.
```

This published result is an imported premise, not a reconstruction of
its proof. The exact printed constant suffices. A divergent deterministic
integer orbit has distinct states and heads. It has infinitely many
even inputs: an all-odd positive shifted integer tail would require one
nonzero integer v to be divisible by every power of two. Thus a cofinal
rank bound o(log B) contradicts divergence. A bounded orbit conversely
has finitely many heads and bounded rank. No all-level H1 upper bound
on rank has been proved.

The unit-equation count also applies to chains of distinct nonzero
rational heads satisfying the identity; it is not by itself an
ordinary-integer selection theorem. The signed fixed point x=1 for
3x-1 has v=0 and is excluded from the character chart, not from the
actual dynamics. Its additive periodic multiplier handles it separately.
Positive signed and quinary cycles retain their usual periodic factors.

## Prime support is not rank

For the source27 the heads through time33 are

```text
(0,28),(3,32),(9,122),(11,92),(14,104),(18,176),
(23,446),(25,335),(26,168),(30,284),(33,320).
```

Before the last head, the valuations at5 and67 agree on every listed
head and on2,3. The head335=5*67 introduces both primes together.
The head320=2^6*5 violates that relation while adding no new prime.
Its rank increment is one, from10 to11. Exact rational row reduction
replays this certificate.

Every head adds zero or one to rank. If I_B counts these exact births
among all B heads, r_B=2+I_B. A dependent-head density merely
1-o(1/log B) would only give I_B=o(B/log B); it does not give the
o(log B) rate sufficient above.

## Deep present-dominated heads can add no rank

For odd D>=3 put n_D=(2^(D+2)-5)/3. Its first two full-block heads are

```text
v_0=2(2^(D+1)-1)/3,       v_1=2^D at time2.
```

The first odd depth is one and the second is D. The second head adds
no rank to<2,3,v_0>. It is globally present-dominated. Indeed
y_(2+k)<=(3/2)^k 2^D implies, for k>0,

```text
3d_(2+k)-2k<=3D+k log2(27/32)<3D.
```

After that entire run and its even step, the next head is (3^D+1)/2
at timeD+3, with depth one. Its complete following block ends atD+5.
After removing the first head from the graph the relative character is
eta=s^2 chi(2^D/v_0). This is independent of w=s chi(3/2).
To prove it, set h=(D+1)/2>=2. The coprime odd factors 2^h-1 and
2^h+1 are both greater than one, and at most one is divisible by3.
Thus (2^(D+1)-1)/3 has a prime outside{2,3}, occurring in eta but
not in w. No nonzero eta power lies in<w>. L3753 gives kappa=0 and
strictly positive baseline almost everywhere at this return.

This is an exact separation of absolute rank and relative timed phase.
It supplies neither an infinite H1 source nor a contradiction to a
source-dependent cumulative allowance.

Complete covariance corrections provide additional exact first tests.
With A=1-w, R=AZ, and P the positive-time part of |A|^2+|R|^2, let
rho=||P||^2 and gamma=||AP||^2+||RP||^2. The polynomial
k=1-(rho/gamma)P has time-zero row one and

```text
||Ak||^2+||Rk||^2=2+2B-rho^2/gamma.
```

This follows from integral V P=||P||^2 for V=|A|^2+|R|^2 and the
quadratic expansion; both products remain complete. For D=5, source41,
the energies at cuts2,8,10 are10/3,120/23,407/61. The tested D=7,9,15
give the same values at their corresponding cuts. D=3, source9, gives
10/3,51/10,335/52. These are explicit trials, not infima.

## Fixed places control fractional depth, not unbounded depth alone

Fix a finite prime set S containing2,3. For an odd positive S-supported
integer A, use (A,1) with forms X,Y at infinity, X+Y,Y at2, and X,Y
at the other places of S. Each pair is independent and the product of
their absolute values is exactly2^(-v2(A+1)). If
v2(A+1)>=delta log2 A for a fixed delta>0, the product is at most
H(A,1)^(-delta). Theorem4 of the held Evertse1984 source places these
vectors in finitely many proper rational lines. Each line contains at
most one vector(A,1). This proves the fixed-place fractional-depth
claim, conditional on that published theorem. Its proof is imported.

For each D>=2 there is k_D>=2^(D+1) with
v2(3*5^k_D+1)=D+1. The identity v2(5^(2^r)-1)=r+2 proves that the
next exponent bit switches the next residue bit in1+4Z_2. Solve the
required congruence, force the next bit to make its valuation exact,
then add a multiple of2^D to k_D. Put u_D=5^k_D and n_D=2u_D-1.
The actual first block has length two and next head(3u_D+1)/2, of
depthD. The pre-head odd support is fixed, whereas

```text
D/log2(3u_D)<=D/(2^(D+1)log2 5)->0.
```

These are varying finite integer sources; the next heads need not stay
in that prime set. They refute only the local inference from unbounded
incoming depth to new pre-head primes. The subspace theorem is not
uniform in moving places or generators, and H1 does not here supply
a fixed fractional-depth hypothesis. Neither limitation rules out an
analytic proof of the original signed mass bound.
