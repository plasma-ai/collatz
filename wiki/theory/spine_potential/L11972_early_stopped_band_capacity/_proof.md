---
name: theory/spine_potential/L11972_early_stopped_band_capacity/_proof
desc: "Complete author argument for L11972 at its stated scope."
tags: []
sources: []
created: 2026-10-29T10:50:00Z
updated: 2026-10-29T10:50:00Z
---

# theory/spine_potential/L11972_early_stopped_band_capacity/_proof

***

[[theory/spine_potential/L11972_early_stopped_band_capacity/_index|Claim L11972]]. All standing is author tier 0.

Put a=2^(-1/4), b=(3/2)^(1/4). For any K>=0
and 1<=H<=K+1 let

```text
E=2^(K+1)-1,  Y=3^H 2^(K+1-H)-1,
A=2^(-K)b^H.
```

A is the contribution of this one unchanged original to P^H beta_K at Y.
For every J and every choice of clocks tau(x) in {0,...,H-1}, one per
unchanged x in B_J, define

```text
R_tau beta_J = 2^(-J) sum_(x in B_J) lambda_tau(x)(x)^(1/4)
                                      delta_(T^tau(x)(x)).
```

Then

```text
(R_tau beta_J)(Y) / A <= 1/(2b),
```

and the bound is attained at J=K+1 with the single useful predecessor
3*2^K-1 at clock H-1. The assertion includes ordinary single-clock columns.
In fact the unaveraged sum of every earlier-clock column in a fixed band
obeys the same bound, so choosing a clock separately cannot evade it.

Here is the exact predecessor accounting. If a positive z reaches Y in
c<H steps with o odd steps, put h=H-c and d=c-o. The affine formula and
3^H divisibility give

```text
z=2^(K+1-h) 3^(h+d)-n,
T_minus^c(n)=1,  odd_minus(n,c)=o,  1<=n<=2^d.            (P1.1)
```

Conversely every guarded native-minus ancestor in (P1.1) gives a guarded
positive predecessor. To see the guards, translate the minus trajectory
by its affine 2-power multiple at every step; at depth c the 3-power
divisibility is still available since o<=c<H. Equivalently, reverse the
positive tree with even predecessor 2y and odd predecessor (2y-1)/3 only
when y=2 mod 3, and translate the reverse minus tree of 1. The bound
n<=2^d follows because an odd native-minus step never decreases a positive
integer and each even step halves it. Thus there are at most 2^d such n;
for d=0,1,2 there are at most 1,1,2, respectively. Indeed the only possibilities in those size ranges are n=1, n=2, and n in {3,4}; their native-minus trajectories give those deficits.

For a fixed c, the d-level intervals are separated by a factor greater
than two, so one dyadic band can meet at most one such interval. More directly,
each z in (P1.1) lies in a band J>=K+d+1. Its band's whole fixed-clock
mass relative to A is at most

```text
2^(K-J) 2^d b^(-h) 3^(-d/4) <= 1/(2b).
```

To sum over all c as well, write L=J-K-1>=0. Put
s=(3/2)^h 3^d. Since c<=K, membership in B_J implies

```text
2^L < s < 2^(L+1)+1/2.
```

For L>=1 there are at most two h for each d: three successive h would
span a ratio 9/4, at least the width of this strict interval. For L=0 the
only possible pair is (h,d)=(1,0): the other candidate (2,0) would require
K>=1 and gives z=9*2^(K-1)-1>=2^(K+2), outside B_(K+1).
For L=1,2,3 the possible (h,d) are,
respectively,

```text
L=1: (2,0),(3,0);
L=2: (4,0),(5,0),(1,1),(2,1);
L=3: (6,0),(3,1),(4,1),(1,2).
```

Using the small-d multiplicities, their relative total masses are bounded
by (b^-2+b^-3)/4; by
(b^-4+b^-5+3^(-1/4)(b^-1+b^-2))/8; and by
(b^-6+3^(-1/4)(b^-3+b^-4)+2*3^(-1/2)b^-1)/16.
Each is strictly below 1/(2b): after multiplying by 2b, bound negative powers of b and 3 by one, with strictness in the first two cases; the third is at most 5/8.

For L>=4 let D_L be the largest d with 3^d<(2^(L+2)+1)/3. Summing the
coarser multiplicities gives the bound

```text
Q_L = 2^(-5L/4) (2^(D_L+1)-1).
```

Q_4=7/32 and Q_5=15/2^(25/4), both below 1/(2b).
D_(L+2)<=D_L+2, and D_L>=2 here, so
Q_(L+2)/Q_L <= (31/7)/2^(5/2)<1. This proves the bound for every L.
No backward branch with a failed odd-predecessor guard has supplied mass.

**Price consequence.** Every useful reference band has J>=K+1 and
tau<H<=K+1, so its prefix credit is at most the free prefix
F_(H-1)=sum_(t<H-1) kappa^t<40. The useful columns of any positive mixture
covering this atom have coefficient sum at least 2b. With the admissible
nonnegative prices Gamma_J-C and Gamma_J=400 theta^J, theta>=1, its
price is therefore at least

```text
2b (400 theta^(K+1)-F_(H-1)) > 400 theta^K.
```

The original prefix is additional. Thus **every** such whole-band cut
with H<=K+1 fails, including stopped-reference cuts and arbitrary bands.
This is a genuine all-band obstruction to a proposed early rule, not an
LP infeasibility claim from a truncated reference set. It does not rule
out H>K+1, signed comparisons, or the residual supplier L11975.

`evidence/util/early_cone.py` under the research owner independently enumerates the guarded positive and minus
trees at the stated finite K through 32, checks the exact lift, and checks
both the fixed-clock and summed-earlier-clock bounds. The sharp fourth
power is 1/24. The universal warrant is the argument above.
