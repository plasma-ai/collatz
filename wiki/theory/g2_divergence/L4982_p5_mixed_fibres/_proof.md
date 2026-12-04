---
name: theory/g2_divergence/L4982_p5_mixed_fibres/_proof
title: 'Proof of the mixed-cylinder and zero-phase identities'
desc: |
  Exact branch, fibre and CRT formulas preserve ordinary counts and expose the missing estimate.
tags: []
sources: []
created: 2026-10-28T01:30:00Z
updated: 2026-10-28T01:30:00Z
---

# Proof of the mixed-cylinder and zero-phase identities

***

This proves [[theory/g2_divergence/L4982_p5_mixed_fibres/_index|L4982]]. Put I=[0,1/11].

## Complete one-step branches

If a real value is m-gamma with m integer and gamma in I, write the next
rounded gap as gamma'=lambda gamma+beta, where beta=m'-lambda m.
Exact interval intersection gives the following complete table.

| Letter | Residue of m | beta | Allowed gamma |
|---|---|---|---|
| 2 | 0 mod8 | 0 | [0,8/99] |
| 3 | 0 mod16 | 0 | [0,16/297] |
| 3 | 3 mod16 | -1/16 | [1/27,1/11] |
| 3 | 6 mod16 | -1/8 | [2/27,1/11] |
| 3 | 13 mod16 | 1/16 | [0,5/297] |

Only the 3 mod16 row is the actual letter-three affine branch. For example
m=6,gamma=1/11 gives the next real value 1755/176 and rounded integer 10,
with gap 5/176, while the actual P5 branch is nonintegral. Keeping just
the real window introduces three spurious branches.

For every r>=1 these spurious branches can persist for r steps: choose
m_0=16^r, gamma_0=(16/27)^r/22 and use the beta=0 three row. Then
m_j=27^j 16^(r-j), gamma_j=(16/27)^(r-j)/22. Every gap is strictly
inside I; every source before the last step is 0 mod16 rather than the
actual 3 mod16. This source-varying family is not an infinite ordinary
P5 orbit and does not refute estimates using the actual branches.

## Composition and the terminal guard

The forward numerator satisfies

```text
A_empty=0,
A_(w2)=9 A_w,
A_(w3)=27 A_w+2^J,                                 (M1)
```

where J on the right is the old shortcut cost. The inverse maps on gaps
are H_2=8u/9 and H_3=(16u+1)/27, both mapping I into I. Their
composition is H_w(gamma_n)=A_w/3^K+a_w gamma_n. This proves the exact
fibre and its length a_w/11. For every already integral finite word,
every terminal gap in I supplies a compatible initial gap. Along that lift,

```text
u_j-gamma_j=(3^K_j/2^J_j)(u_0-gamma_0).              (M2)
```

This finite-word conditional assertion does not say that arbitrary real
initial values pass the window or that infinite integer paths exist.
For ordinary u>=1, z=36u-4 lies in D exactly when u!=1 mod4.
The integral branch 8->9 illustrates why this final guard is additional:
its terminal z=320 has depth six. Earlier endpoints satisfy D when another
actual branch is taken from them.

Different words have disjoint binary cylinders because the first differing
branches are 0 mod8 and 3 mod16. A word's cylinder has Haar measure 2^(-J),
so its product with the real fibre has volume 1/(11*3^K). The affine map
of that cylinder onto terminal Z_2 is bijective; the congruence part of the
terminal D guard retains three quarters. Therefore the sum is

```text
(3/44) sum_w 3^(-K)=(3/44)(1/9+1/27)^n.
```

This Haar-volume model imposes no ordinary positivity or height condition
on its Z_2 coordinate. An individual surviving ordinary integer would have
shrinking real fibres while its integer count remained one.

## Exact ordinary counts

For Q_w=2^(J+2), let

```text
r_(w,e)=(A_w+2^J e)*(3^K)^(-1) mod Q_w, e in {0,2,3},
c_w(M)=sum_e [floor((M-r_(w,e))/Q_w)-floor(-r_(w,e)/Q_w)]. (M3)
```

The formula counts [1,M], including residue zero correctly. End integrality
implies all earlier branch integrality by reduction at successive binary
costs. Positive sources stay positive under the legal branches. No integer
can follow two words. Each residue contributes M/Q_w plus a signed error
strictly between -1 and 1. Since

```text
sum_w 2^(-J)=(1/8+1/16)^n,
sum_w a_w=(8/9+16/27)^n,
```

summing (M3) proves the claimed F_n and real-weighted V_n formulas and
error bounds. For each word, V's contribution divided by a_w is c_w/11:
restoring point units removes the apparent independent real-density gain.
Using only the smallest fibre gives F_n<=11(27/16)^n V_n; the elementary
error bound then grows as 3(5/2)^n. No absolute hit bound follows.

Even the simple signed repair D_n(M)<=0 is false. At n=2,M=19 the unique
accepted source is 19, with word 32 and endpoints 19,32,36. Thus
F_2(19)=1 and D_2(19)=1-513/1024=511/1024. Also D_1(56)=1/8.
The corresponding z trace 680,1148,1292 is fully terminal guarded but has
cost only seven; it is not an original complete bilateral hit. These
examples do not refute a signed bound at the original growing depth.

## Selected translation

For any chosen real lifts let U_a=m_a-gamma_a and U_p=m_p-gamma_p. Then

```text
m_a-m_p=U_a-U_p+gamma_a-gamma_p,
1_(m_a=m_p)=integral_0^1 exp(2*pi*i*t*(U_a-U_p))
                         exp(2*pi*i*t*(gamma_a-gamma_p)) dt. (M4)
```

The combined frequency is an integer. Removing its gap factor can change
even a literal zero: for m_a=m_p=19 and word 32 choose gamma_a=1/27,
gamma_p=1/27+(128/243)/22. Both are valid finite lifts, but
U_a-U_p=64/2673. Multiplication by 36 restores the original z difference.
For four histories retain both gap differences, just as both original
forward and backward deposits must remain. This exact signed correction
does not prove cancellation. Explicitly, the four-history collision is

```text
0=(U_a-U_p)-(U_a'-U_p')
  +(gamma_a-gamma_p)-(gamma_a'-gamma_p').             (M5)
```

Neither pair's gap difference may be removed or independently reset.

The native nonzero edge a=1496361244528650920,p=2286524905468081880
remains u_a=41565590125795859,u_p=63514580707446719 with
a-p=36(u_a-u_p) and 4*3^7 dividing the nonzero normalized difference.

## Controls and verification scope

The signed positive cycle 5,7,10 is the all-two point u=0 in the signed
normalization. Its real interval is [-1/11,0] and its fibres shrink without
removing that point. The signed physical domain includes u=0. The generic
mixed affine volume ratio for qx+1 is q^(-2)+q^(-3), which is 6/125 for
q=5. Its being smaller does not give a quinary exclusion. Ordinary source
integrality, the original band guards and ternary occupancy are not product
volume statements.

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/selected_zero/band_selection/complete_prefix/type_transfer/zero_fibre/marked_runs/evidence/_index|finite checks]] construct all 1022 words
through nine letters by exact CRT, with three real terminal gaps each,
and retain the sign and zero-phase counterexamples. No finite evidence
is claimed for a uniform signed error bound.
