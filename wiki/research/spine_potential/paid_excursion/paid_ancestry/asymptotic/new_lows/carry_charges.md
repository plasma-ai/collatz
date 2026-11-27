---
name: research/spine_potential/paid_excursion/paid_ancestry/asymptotic/new_lows/carry_charges
title: "Carry charges and their exact failures"
desc: "Height, length and run-sensitive carry floors fail on admitted families; the complete telescope still lacks an original-source upper price."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Carry charges and their exact failures

***

Write E(w) for the first coefficient-stopping excursion when finite,
c(E) for its coefficient and g(E) for its normalized shifted carry.
[[theory/spine_potential/paid_excursion/L11378_primitive_new_low_decomposition/_index|L11378]]
gives S(w)+1=c(E)(w+1+g(E)). A start is climbable when it occurs
after a smaller ordinary original inside an admitted primitive word;
the precise prefix criterion is in that proof.

## Local floors and complete source admission

For every k>=0 the actual word 110 from y=8k+3 reaches
w=12k+5 after its first step. E(w)=10, S(w)=9k+4, c=3/4,
and g=2/3. These starts have density 1/12 in the positive integers.
No uniform lower bound for g growing with height holds even on this
climbable subclass.

Requiring long excursions does not repair it. Let
ell=ceil(h log2 3), e=ell-h and choose h with c=3^h/2^ell in
(2/3,1). There are arbitrarily large such h by irrational rotation.
Fully admit the word 1 E with E=1^h0^e by its affine congruence
modulo 2^(ell+1). Then E is a complete excursion from the actual
next state w, and

    g(E)=1/c-(2/3)^h<3/2.

Both w and ell tend to infinity, since 2^h divides w+1. Thus
neither length nor height after a large-length restriction forces
g to grow. The retained h=5000 example has ell=7925.

Nor is the number of excursions in a primitive uniformly bounded.
For any n, choose h above with c^n>2/3. Fully admitting
V=1.(1^h0^e)^n gives exactly n complete excursions. For h=5,
E=11111000, the n=3 example is

    8603711 -> 11037637, length 25,

and n=7 is

    14781044930857023 -> 15394321568923003, length 57.

Each source pays the whole word. The increasing sources demonstrate
a universal local failure, not an infinite ordinary orbit.

The stronger family
[[theory/spine_potential/paid_excursion/L11380_bounded_carry_many_run_excursions/_index|L11380]]
uses E=(110)^r0^e with e=ceil(r log2(9/8)) and c>2/3.
It has r runs, g<11/2, and arbitrarily small -log c along a
subsequence. Thus every trial

    R(E)<=A log(w+1)(-log c(E))^p+B, p>0,

fails for all uniform constants. Complete periodic admission still
gives 3y+11=2*8^r A with A positive integral and z>y, so this
family does pay R=O(log(z+1)). It leaves the mixed-word PR input open.

## The global charge retains the unpaid deficit

At successive primitive boundaries y_j, with factor coefficients c_j
and full local carries G_j, the exact equations are

    y_(j+1)+1=c_j(y_j+1+G_j),
    Gamma_(tau_(j+1))-Gamma_(tau_j)=G_j/lambda_(tau_j),
    log((y_N+1)/(m+1))
      =sum_(j<N) log c_j+sum_(j<N) log(1+G_j/(y_j+1)).

The last sum is log(Gamma_(tau_N)/(m+1)). At the survivor premise
L8999 it is bounded by log(Gamma_infinity/(m+1)). For q>3/2,

    N log q-log((y_N+1)/(m+1))
      >=N log(2q/3)-log(Gamma_infinity/(m+1)).

This is the existing ladder deficit, not an upper price. A new
arithmetic reason forcing divergence of the carry sum, or a
different unchanged-source price, is still required. Even a
hypothetical polynomial-logarithmic carry floor would still permit
a convergent normalized sum at geometrically increasing coefficients.

## Bounded excursion data already meets GE

Set A=1 and B=110. In shifted height their maps are

    A:Y -> (3/2)Y,     B:Y -> (9/8)Y+1/2.

Concatenating these primitive factors gives the canonical
factorization. B has only the excursion 10 with g=2/3; A has
none. Each B adds 4/(9 lambda_start) to original Gamma and every
factor expands by at least 9/8. Consequently every finite code
satisfies 0<=Gamma_end-(m+1)<4.
For B^r, the admitted original m=8^r-5 ends at z=9^r-5 and the
increment is exactly 4(1-(8/9)^r). The necessary condition
8^r | m+5 excludes infinite repetition at fixed positive m.
It does not exclude an arbitrary mixture of A and B.

GE has blocks BAB=1101110 and ABB=1110110. After r blocks,
N=3r and lambda=(243/128)^r. Thus a hypothetical infinite
positive GE code would violate the q=8/5 source price while
having uniformly bounded excursion length, carry and Gamma.
No infinite code is constructed. The finite test checks all
510 codes of block lengths one through eight; the least originals
at lengths one, two and three are 39, 4699 and 244391.

The complete affine equations, including the terminal endpoint, are

    128x'=243x+287 for BAB,
    128x'=243x+251 for ABB.

Only an interior endpoint after a completed first block with the
next block admitted permits x=36v-5. The next interior transition
is then 128v'=243v-d, d=8 or 9. A terminal 39->76 supplies the
guard: 76+5 is not divisible by 36. At the first interior boundary
the actual original normalization is
v_0=(243m+B_first+640)/4608.
The full
[[research/spine_potential/paid_excursion/paid_ancestry/block_obligations|three native block obligations]]
retain this and both further languages. None is replaced by a
finite count or a density argument.

The local carry proposal is false at its uniform scope. Its
length, excursion-count and contraction-weighted repairs are
also false. The global identity is proved but its proposed
source-price consequence is unproved. What can reopen the
argument is native arithmetic for mixed positive originals;
bounded local data and larger finite catalogs do not provide it.
