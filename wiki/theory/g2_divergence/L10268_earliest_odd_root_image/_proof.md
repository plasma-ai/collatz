---
name: theory/g2_divergence/L10268_earliest_odd_root_image/_proof
title: Earliest odd-root image and complete first-return conductor — proof
desc: |
  Complete author proof with original-source accounting and explicit controls.
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Earliest odd-root image and complete first-return conductor — proof

Use the shifted shortcut maps `E(y)=3y/2` for even y and
`C(y)=(y+1)/2` for odd y. The whole original prefix is
`P_t=(a_t,E_t)`, with `a_t=3^k_t` and `a_t z+E_t=2^t z_t`.
Every coefficient below multiplies this whole prefix. For a row c define
`F_i=sum c_t P_(t+i)`; require `F_0(z)=0` and `F_1(z)!=0`.
An odd source root means that the leading coefficient of F_0 is odd.

## The first independent three columns

At L=M-1, `z_L=2v` with v odd and `a_L z+E_L=2^M v`.
The next letters are E,C, followed by E if K=1 and by C if K>=2.
For coefficients `(c0,c1,c2)` on `(L,M,M+1)`, the root equation is

```
v c0+3v c1+(3v+1)c2=0.
```

Since `gcd(v,3v+1)=1`, write `c2=vj` and
`c0=-3c1-(3v+1)j`. The leading coefficient of F_1 is `m u`, where

```
K=1:   u=-2c1-j,        F_1(z)=-2^M D0 c1;
K>=2:  u=-2c1-(2v+1)j,  F_1(z)=2^(M-1)(D0 u+D1 j).
```

The source-root leading coefficient is odd if and only if u is odd;
u and j have the same parity. These two equations have nonzero determinant
because D0 and D1 are nonzero. Thus the original three-row column matrix
has rank three. Columns from T through L are proportional before the C
column at M, so M+1 is the first rank-three endpoint.

## Least scalar and exact row

For the stated target set `s=2^(nu-M)d`, `b=gcd(m,p)`,
`m0=m/b`, `p0=p/b`. The leading coordinate forces `sigma=m0 r`.

When K=1, the value equation forces `D0 | sigma s`. As D0 is odd,
this is `D0/gcd(D0,d) | sigma`. Together with the leading coordinate,
it gives exactly the stated least common multiple. Recover

```
u=sigma p/m,
c1=sigma s/D0,
j=-u-2c1,
c0=-3c1-(3v+1)j,  c2=vj.
```

When K>=2, solve

```
j=(-2 sigma s-D0 u)/D1,
c1=-(u+(2v+1)j)/2.
```

The numerator is integral precisely when
`D1 | r(2m0 s+D0 p0)`. Since D1 is odd and `D0=D1+2v`,
this is equivalent to `D1 | r(m0 s+v p0)`. It gives the stated
least scalar. The equation modulo 2 makes `j=u mod 2`, so c1 is
integral as well. These divisibility conditions are necessary and sufficient,
not merely a feasible clearing factor. In particular `gcd(m,p)` is retained.

All displayed least scalars are odd; u and j are then odd. Consequently
the initial root is genuine and c2 is nonzero. The actual last column is
M+1 and its full endpoint cost is `K_(M+1)=a_(M+2)+E_(M+2)`.
The target f is primitive because p is odd and `gcd(p,d)=1`, so the
complete output gcd is sigma. If the row had a common divisor h>1,
then h would divide sigma and the divided row would realize f with a
smaller positive scalar. Thus the coefficient gcd is one.

The rational row `c/sigma` is unique on these three columns. Therefore
its exact normalized endpoint price is
`K_(M+1)(|c0|+|c1|+|c2|)/sigma`, and the column price is
`sum K_t|c_t|/sigma`. Larger scalars cannot improve either on this bank.
No minimum over earlier or later columns is asserted by this argument.

## The sharp precision floor

For every column t>=T, the integer `P_(t+1)(z)` is divisible by 2^M.
Before M this follows from the initial e consecutive E steps; from M
onward it follows from its literal factor 2^(t+1). Thus an output with
odd scalar and value `-sigma 2^nu d` cannot have nu<M. The construction
above attains every nu>=M, proving sharpness. The floor concerns the full
root class; it does not impose a restricted early-head cancellation.

## Every column of the first return

Suppose K>=2. On columns L through N=M+K let cR be the coefficient
of the returning E column. For the K intervening C columns put
`S=sum c_(M+j)` and `W=sum 2^j c_(M+j)`, `0<=j<K`, and set
`u=c0+S+3cR`. Direct use of the literal prefixes gives

```
W=-v u-(2v-1)S-(2^K-1)cR,
leading(F_1)=m u,
F_1(z)/2^M=v u-D1 S+(2^K-1)cR.
```

Arbitrary integers S,W are supplied already by the first two C
coefficients `(2S-W,W-S)`. Hence u,S,cR are independent integer
parameters. Without the return column, cR=0 and the output congruence
is `V=v u mod D1`; further C columns cannot enlarge that image. With
the return column, Bezout's identity makes the modulus exactly
`g=gcd(D1,2^K-1)`. This proves the complete coupled lattice, rather
than just inclusion in a product lattice.

For the target f the remaining condition is
`g | r(m0 s+v p0)`, which proves its least scalar. To construct a row,
take integers x,y with `xD1+y(2^K-1)=g`, put
`R=v u+sigma s`, `S=xR/g`, `cR=-yR/g`, and use the displayed W.
Set `c0=u-S-3cR` and use the first two C coefficients above. All
other C coefficients are zero. The source-root leading coefficient is
`a_L(u+2S)`, hence odd. The complete output gcd and row gcd follow
as before. The actual endpoint is the last nonzero coefficient, which
may precede N when cR=0. A Bezout row is not generally price-minimal.

## Signed height and its exact scope

For d=1 choose p odd nearest to `-2^nu/z`. Then
`|p+2^nu/z|<=1`, `|B|=|-2^nu-zp|<=z`, and
`(|p|+|B|)/2^nu -> 1/z`. Every such sufficiently high target is
represented on the same earliest bank. Its actual signed quality tends
to z. Conversely, for any primitive nonzero original `(A,B)`,
`2^v2(Az+B)<=|Az+B|<=z(|A|+|B|)`, proving Q<=z.
The supremum is therefore z. This says nothing about a paid certificate
or a source-dependent contradiction under DIV+H2.

## Controls and evidence

The lattice algebra also holds for signed-three originals, with signed v
and absolute conductor factors. For the native odd-prime map
`E(y)=ell y/2`, `C(y)=(y+1)/2`, use
`m=ell a_L`, `D0=ell(ell-1)v-1`, `D1=2(ell-1)v-1`.
In the K>=2 scalar formula replace `v p0` by `(ell-2)v p0`.
The first two C deposits remain 1 and 3. The full-return image is
`V=(ell-2)v u mod gcd(D1,(ell-2)(2^K-1))`.
In particular ell=5 has conductor `gcd(8v-1,3(2^K-1))` and
coupling `V=3v u`. The native five-map ordinary lattice is `z=3x+1`;
formal five-map tests outside that lattice are only algebra controls.
No control orbit is excluded.

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/source_clock_selection/paid_selection/source_price_transport/signed_price_bodies/evidence/_index|finite evidence compares least scalars with exact inverse denominators and complete images with unimodular integer-kernel HNF]].
All statements retain one unchanged source and all original prefix costs.
