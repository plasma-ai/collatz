---
name: theory/models_computation/moving_height_blocks/L12605_paired_source_drift/_proof
desc: |
  L12605: Exact author argument with original-source scope and remaining limitations.
tags: []
sources: []
created: 2026-10-29T11:29:23Z
updated: 2026-12-04T04:12:38Z
---

# theory/models_computation/moving_height_blocks/L12605_paired_source_drift/_proof

***

The argument proves the statement in four steps. The sections after this
summary give each step in full;
[[research/moving_height_block_potential/source_carry_phase/native_transport/paired_sources|the paired-source page]]
keeps the limitation.

1. The affine shortcut action T^3(n)=(9n+5)/8 on the word 110 gives
   the prefix (110)^(4r). The terminal residues 142 and 158 modulo
   256 give suffixes 011101 and 011110 and the first raw boundaries
   y=(83*3^k-259)/128, y_prime=(99*3^k-275)/128.
   Their full carries are 5*3^k-259*2^N and 5*3^k-275*2^N.
   The base parameter and 3^8>2^12 verify all four core guards.

2. Since k=4 modulo 8, 3^k=17 modulo 32. The actual states after the
   forced odd bit have opposite parities. Under the common-height
   guard their initial moment values coincide, so the moment
   increments cancel.

3. The full original-carry coordinates have R,R_prime>1,
   0<Z<1 and R-R_prime=(3/16)Z. Concavity and the derivative bound
   for u^(1/32) on u>=1 reduce the normalized pair drift to
   a coefficient times Z^(1/32). Exact radical enclosures prove

       (1/32)[(3/16)delta+(1+delta)/3]
         +12000[2^(1/32)(1-theta+theta*3^(-1/32))-1]
          < -1.23818,

   where delta=(3^(33/64)-1)/(3^(33/64)+1) and
   theta=3^(33/64)/(1+3^(33/64)).
   This is an inequality for two actual increments, not an assumed
   random law for native second words.

4. With g=(83/128)3^k, the interval guard
   (4/3)2^L<g<(3/2)2^L implies the exact common-height guard.
   Along k=52+64j, log2(g) modulo one is an irrational rotation
   by 64log2(3). The elementary density argument in the last
   section below shows that every tail meets this nonempty
   interval. Hence infinitely many parameters satisfy the guard.

The finite evidence checks terminal residues, base inequalities,
rational root bounds and native examples; the written argument for
irrational rotation supplies infinitude.
All carries retain the original of their own pair member. No
control-map theorem or uniform source payment is inferred.

## Statement and scope

Use the native core, moments and full-source carry of
[[research/moving_height_block_potential/source_carry_phase/native_transport/_index|the exchange construction]].
For r=6+8j, j>=0, put N=12r, h=N+6, k=8r+4 and

    x=83*2^N-5,       x'=99*2^N-5.

Both originals lie in A_h. Their first raw blocks have t=k and A=h+1.
Impose the exact common-height guard

    H=floor(log2(3^k x/2^(h+1)))
     =floor(log2(3^k x'/2^(h+1))).                  (HG)

There are infinitely many such r. At the first proper second-word reveal,
after the forced odd bit, the actual p-moment increments cancel and the
full-carry increments satisfy

    d_1^p(x)+d_1^p(x')=0,
    [d_1^Y(x)+d_1^Y(x')]/M_0 < -1.23818 Z^(1/32)<0.

Here M_0 is common to the pair and Z=2^(h+2)/3^(k+1) is its common
full-carry coordinate after the forced bit. This pays a sparse unbounded
class at one reveal. It gives neither a cover of A_h, a claim about later
reveals, nor a theorem for the k=t-1 family.

## Actual first words, boundaries, and carries

On the chronological shortcut word 110, T^3(n)=(9n+5)/8. Since -5 is its
fixed point, the first N bits of a*2^N-5 for odd a are (110)^(4r), and
the state after them is a*3^(8r)-5. This follows either by induction on
the affine map or by the parity-word congruence modulo 2^N.

For a=83 and a=99 the final six bits are, respectively, 011101 and
011110. To verify this for every parameter, use
3^48=193 mod256 and 3^64=1 mod256. The terminal inputs are 142 and
158 modulo 256; their six-bit outputs are both 2 modulo 4. Thus the
complete first words differ by one exchange in their last two positions,
and the next single halving gives the actual first raw boundary:

    y=(83*3^k-259)/128,       y'=(99*3^k-275)/128,
    C=5*3^k-259*2^N,         C'=5*3^k-275*2^N,
    t=t'=k,                 A=A'=h+1.

These formulas give 2^A y=3^k x+C and its primed analogue. At r=6,
3^k>2^(h+1) and both carries are positive. They persist since 3^8>2^12.
Also k/h=2/3. Hence all four core guards hold, H,H'>=h, and both raw
blocks are genuine first survivors.

Since k=4 mod8, 3^k=17 mod32. Therefore
y'-y=(3^k-1)/8 has valuation one. The states (3y+1)/2 and (3y'+1)/2
have opposite parities. Under (HG) their M_0 values agree, so the
increments delta M_0(2b-1) cancel exactly. The height guard is essential:
r=6 gives H=81 and H'=82.

## Full-carry drift

After the forced odd bit the coordinates satisfy

    R,R'>1, 0<Z<1, R-R'=(3/16)Z.

For example the lower raw R at the initial parameter is
5-275*2^72/3^52>1 and Z=2^80/3^53<1. The same 3^8>2^12 comparison
preserves these bounds. The forced-bit contribution increases both R
values by the same amount.

Write alpha=1/32, f(u)=u^alpha, theta=q/(1+q), and

    r_alpha=2^alpha(1-theta+theta*3^(-alpha)).

For u>=1, 0<f'(u)<=alpha. Write R_o for the member with next bit one
and R_e for the other member. Dividing the actual pair increment by M_0
gives exactly

    delta[f(R_o)-f(R_e)]
      +(1+delta)[f(R_o+Z/3)-f(R_o)]
      +12000(r_alpha-1)Z^alpha.

The first two terms are at most
alpha[(3/16)delta+(1+delta)/3]Z. Since 0<Z<1 implies Z<=Z^alpha,
the required coefficient is

    alpha[(3/16)delta+(1+delta)/3]+12000(r_alpha-1)<-1.23818.

The strict bound is certified by rational outward 32nd- and 64th-root
enclosures in `wiki/research/moving_height_block_potential/source_carry_phase/native_transport/evidence/util/paired_family.py`. The inequality is on two
actual deterministic increments; it assumes no tilted law for a native
second word.

## Infinitely many common heights

Set g=(83/128)3^k. A sufficient guard is that, for some integer L,

    (4/3)2^L < g < (3/2)2^L.                       (IG)

The two homogeneous endpoints are
g[1-5/(83*2^N)] and (99/83)g[1-5/(99*2^N)]. At r>=6 these both lie
strictly between 2^L and 2^(L+1) under (IG), because the lower margin
exceeds the displayed corrections and (99/83)(3/2)<2. Thus (IG) implies
(HG).

Along k=52+64j the fractional parts of log2(g) form a rotation by
64 log2(3). This angle is irrational: a rational log2(3) would give a
positive power of 3 equal to a positive power of 2. An irrational rotation
has a dense forward orbit. For completeness, pigeonholing fractional
multiples gives arbitrarily small nonzero circular steps. Positive
multiples of such a step, in its forward or backward orientation, make
an arbitrarily fine net of the circle. Translating this net proves that
every tail of every orbit meets any fixed open interval. Hence each
nonempty interval is visited infinitely often. Apply this to
(log2(4/3),log2(3/2)). This proves infinitude of (IG), independently of
the finite replay samples r=38,54,110.
