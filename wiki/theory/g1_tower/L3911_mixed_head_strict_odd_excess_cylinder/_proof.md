---
name: theory/g1_tower/L3911_mixed_head_strict_odd_excess_cylinder/_proof
desc: Proof with exact source, conductor and scope qualifications.
tags: []
sources: []
created: 2026-10-27T23:03:38Z
updated: 2026-10-27T23:03:38Z
---

# theory/g1_tower/L3911_mixed_head_strict_odd_excess_cylinder/_proof

***

Use shortcut T and Y=x+1. The proof uses
[[theory/g1_tower/L3904_equal_odd_bank_prefix_transport/_index|L3904's exact transport]]
and the complete [[research/spine_potential/g1_tower_kill_l527/coupled_source_descent/multiwindow_transport/growing_banks/changing_heads/all_cuts|matching-cut partition]].
The finite partition calculation is part of this author-recorded proof;
it is not independently reviewed. All arithmetic is exact.

Define the local quarter-donor words explicitly:

```text
w=1^12 0^9 1^12 00,
v=1^10 000111010000 1^9 01.
```

Direct composition gives F_v(Y/4)=F_w(Y). The following construction
retains the original price through the full earlier prefix.

## A mixed repair on a cylinder with no cheaper odd-count head

For the quarter donor w=1^12 0^9 1^12 00 and its equal-carry word v,
prepend p=1^7 0. Transporting its (-2,0) bank through p with paddings
3,1,0,1,0,1,2 gives (5,-18). The matched word is

    a=100101101101000 111111111100011101000011111111101.

Prepend h=1^11 0. The full original word W=pw has length 43 and
31 odds; V=ha has length 60 and 42 odds. Its source is

    U=2048*(64Y-37)/177147,
    u=(131072n-121851)/177147,
    lambda=131072/177147<1.

The guard is 64n+27=0 mod 177147. The exact positive family is

    n=688923490960567935+1558201490605080576*R,
    u=509738126003734527+1152921504606846976*R,     R>=0.

This original source is divisible by three; its selected local quarter
donor is larger than n, and its original prefix never drops below n.

For this fixed W, complete matching-cut enumeration at price<=1 and S<=31
has only the original head. This is an exact finite state computation,
independent of the binary realizer; the [[research/spine_potential/g1_tower_kill_l527/coupled_source_descent/multiwindow_transport/growing_banks/changing_heads/evidence/_index|retained checker]] reruns it.
The numerical conclusion is also unrestricted in price. For any head with
S=s-r<=s and length L, its unshifted normalized carry f_h satisfies
0<=f_h<2^(L-S). Thus

    u=lambda*(n+f_W)-f_h > lambda*n-2^(L-S).

For clarity, the normalized unshifted carry is defined by
T_h(x)=(3^S/2^L)(x+f_h). Number the odd letters by p=0,...,S-1,
and let e_p be the number of evens before that odd. Then
f_h=sum_p 2^e_p*(2/3)^p/3. Since e_p<=L-S, its geometric sum is
at most 2^(L-S)*(1-(2/3)^S), which is strictly below 2^(L-S).
The S=0 case has f_h=0. This proves the bound for every clock L.

For each r, start at the smallest L>=S with lambda=2^(L-t)*3^r>1.
The inequality u>n holds once n>=2^(L-S)/(lambda-1), and continues to
hold for every larger L. Enumerating r=0,...,31 gives maximum threshold
16384, attained at r=2,L=40,lambda=9/8. The least binary realizer of W
is 4689368215167, well above that threshold. Hence every positive source
in this W cylinder has no smaller head with S<=s at any clock, while the
displayed guarded family has a genuine excess-eleven contraction.

Indeed, increasing L by one changes that threshold from x/(lambda-1)
to 2*x/(2*lambda-1), which is smaller for lambda>1. This is why one
threshold per r covers every larger clock. A donor beginning with even
letters would give a still smaller source after deleting those letters;
an all-even donor is at least the original endpoint. The endpoint is
larger than n throughout this cylinder, as is also immediate from its
positive affine carry and homogeneous factor 3^31/2^43>1.

This is another finite-cylinder repair, not an H1 coverage theorem. Its
purpose is to test the mixed mechanism on a cylinder where fewer-odd heads cannot pay.
