---
name: theory/models_computation/moving_height_blocks/L12158_loose_reference_tail_bound/_refutation
desc: |
  Exact argument and scoped mathematical limitations.
tags: []
sources: []
created: 2026-10-29T05:45:00Z
updated: 2026-10-29T05:45:00Z
---

# theory/models_computation/moving_height_blocks/L12158_loose_reference_tail_bound/_refutation

***

Let B be the accelerated odd 3x+1 block, ending when its accumulated
valuation first exceeds the starting integer's binary height, or at 1.
The state 1 is absorbing. Put W_0=2^(h-1), rho=29/30 and
c_h=(7/3)*rho^h.

For 1<=k<=h put P=3^k and N_k=binom(h-1,k-1). For each integer
z in [P,2P), take its raw tail

    e=z mod2; m=3z+1 if e=1, otherwise m=z;
    v=v2(m); y_1=m/2^v; x_ref=2^h*z/P.

Then y_(i+1)=B(y_i). Let T_j=k+e plus the odd edges in the subsequent
j-1 blocks, and A_j=h+v plus their valuations. Absorption at 1 freezes
both the endpoint and subsequent counts. Put g_j=sqrt(3^T_j/2^A_j).

The **loose reference** retains only y_1>=x_ref:

    R_loose_j = sum_k (N_k/P) sum_(P<=z<2P) 1[y_1>=x_ref] g_j.

R_loose_2 is the reference bounded in L11478; that contextual identification is not a premise of the counterexample. The **killed reference**
retains the same original threshold at every boundary:

    R_kill_j = sum_k (N_k/P) sum_z 1[min_(1<=i<=j)y_i>=x_ref] g_j.

Neither average is asserted to be a native conditional law. In particular,
its rational x_ref is not silently substituted for a new ordinary source.

## An unbounded counterfamily

For every integer h>=8192, a single term of R_loose_32(h) exceeds
W_0*c_h^32. This rules out the desired reference bound even before a native
comparison is attempted.

Construction, valid already for h>=32:

    L=log2(3), p=1/L,
    k=ceil((h+5)/L), P=3^k,
    a=2*floor(log4 P), y=(2^a-1)/3,
    v=min{v>=0:2^v*y>=P}, z=2^v*y.

All these integers are exact. Since 2^a<=P<4*2^a and P>=16,

    P/16<y<P/3,  2<=v<=4,  P<=z<2P.

Also 2^(h+5)<=P<3*2^(h+5)<2^(h+7). The reference tail from the even z
has e=0 and ends at y. Its first guard holds since

    y>=2^h*z/P  iff  P>=2^(h+v).

But 3y+1=2^a and a>floor(log2 y), so the next actual block is B(y)=1,
using one odd edge. The loose reference retains this atom forever; the
killed reference removes it at boundary 2. For all j>=2 its frozen weight
satisfies

    g_j^2 = 3P/2^(h+v+a) > (3/7)2^-h > (1/4)2^-h,

because 2^(v+a)=3z+2^v<6P+16<=7P.

Let H_b be binary entropy and I=1-H_b(p). With
q=(k-1)/(h-1), h>=32 gives p<=q<4/5 and q-p<4/(h-1).
On [p,4/5], |H_b'|<=2. The binomial probability at its mode is at least
1/h, giving

    N_k >= 2^((h-1)H_b(q))/h >= 2^(hH_b(p)-9)/h.

For clarity, this mode bound needs no asymptotic theorem: in the
Bin(h-1,q) distribution k-1 is a mode, and the h probabilities sum to 1.
Thus the single reference atom is strictly larger than

    (2^-17/h) * 2^(-(I+1/2)h).                         (R-atom)

All constants needed for comparison can be checked with integers:

    3^79>2^125,
    125^1000>2^949*79^632*46^368,
    30^1250>2^61*29^1250,
    7^4<32*3^4.

The first two give p<79/125 and H_b(p)>949/1000, hence I<51/1000.
The third gives log2(30/29)>61/1250. Therefore

    delta=32log2(30/29)-3/2-I > 1/100.

The last gives (7/3)^32<2^40. Dividing (R-atom) by W_0*c_h^32 gives

    atom/(W_0*c_h^32) > 2^(h/100-56)/h > 1, h>=8192.

The final inequality holds at 8192 and increases thereafter: for h>=8192,
(1+1/h)^100 <=1/(1-100/h)<2, so 2^(h/100)/h increases on integers.
This is an unbounded exact construction, not a fitted extrapolation.

An exact atom check also violates the allowance at h=4096 with k=2588,
a=4100,v=4; the general proof above deliberately uses the simpler sufficient
threshold 8192. Its square at h=4096 exceeds the squared allowance by more
than 2^14; at h=8192 it exceeds it by more than 2^137.

**Scope:** the atom is an element of the defined reference inventory. Its
presence does not assert that a first word of count k has this z as its
native representative. It is not a D16 or AW32 counterexample.

**Verification record.** Complete author argument with exact finite replay, without independent review. All unproved population comparisons remain explicitly open.
