---
name: theory/g0_cycles/L2643_bounded_lift_rank_rotation/_proof
desc: "An ordinary source with maximum less than eight times its minimum has a transitive mechanical rank permutation after canonical dyadic lifting. Proof and scope."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/g0_cycles/L2643_bounded_lift_rank_rotation/_proof

***

For a nontrivial positive ordinary cycle, define the canonical lift
z_i=2^r_i*x_i in (M/2,M] as in [[theory/g0_cycles/L2640_integer_gap_source_bound/_proof|the canonical lift and integer-gap construction]]. If M<8m,
every r_i<=2, so the forcing f_i=2^r_i is one, two or four. Every
canonical exponent v_i is positive and at most two: a v_i>=3 would give
z_(i+1)<M/2 from (3M+4)/8<M/2, since M>4.

After sorting the distinct integer lifts, N_r=3Z_r+f_r is nondecreasing.
For an increase of at least one in Z, a decrease of f by at most three
cannot make N decrease. Equality is impossible on the actual cycle:
equal N with equal v would repeat an output, while unequal v would give
two outputs with ratio at least two, outside the strict band. Thus N is
strictly increasing on these actual inputs.

The output bounds put every v=1 input before every v=2 input, by the bounds N_r<=2M for exponent one
and N_r>=4Z_min for exponent two. All v=2 outputs are below all v=1 outputs: since the
original maximum M is odd, Z_min> M/2 implies Z_min>=(M+1)/2, and

    max(v=2 output) <=(3M+4)/4
                       <(3M+5)/4
                       <=min(v=1 output).

Therefore the rank successor is r -> r+t modulo K, t=A-K. It is one
cycle, so gcd(K,A)=1. In particular a nontrivial ordinary source with
noncoprime counts must have M>=8m. This conclusion does not apply to a
cleared rational source with forcing b, whose forcing variations are
b,2b,4b and can reverse the integer numerator order.

Let q be the number of low phases r_i>0. The cyclic rank gaps satisfy

    2^v_r*g_((r+t) mod K)=3*g_r+c_r,
    c_r=f_(r+1)-f_r (r<K-1),
    c_(K-1)=2f_0-f_(K-1).

For the usual gaps inside a branch, subtract the adjacent source rows.
At the input cut r=K-t-1 the output numerators differ by
4Z_0-2Z_(K-1)=2g_(K-1). At the artificial input wrap, twice the first
row minus the last row gives forcing 2f_0-f_(K-1) and output difference
4g_(t-1). These are all cases.

There are at most 2q+1 nonzero c_r. The rank rotation on gaps is one
cycle, so a zero-forcing run has at least floor((K-1)/(2q+1)) rows.
Its final integer gap is divisible by the corresponding power of three.

For q=1,2,3 the source minimum reaches a high phase within q steps, hence

    q=1: M<=3m+1<4m;
    q=2: M<=(9m+5)/2<6m;
    q=3: M<=(27m+19)/4<8m.

The last inequality uses m>=7, since the exact ordinary trajectories
3->5->1 and 5->1 exclude the smaller nontrivial odd minima. Thus the
mechanical form applies to all sources in these three classes.

With C_q=2q+2 and L=floor((K-1)/(2q+1)), the source-product argument and
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328's all-denominator effective measure, with its published-source qualification]] give

    3^L<=M<C_q*m<180*C_q*K^(143/10),
    2^A<(3+C_q/3^L)^K.

Put s=2q+1 and n=ceil(K/s). For each q=1,2,3 the evidence checks

```text
3^990 > (180*C_q)^10 * (100*s)^143,
3^10 * 100^143 > 101^143.
```

The first comparison excludes n=100 using K<=s*n and L=n-1;
the second makes that comparison stronger for every larger n. Thus
K<300,500,700 respectively. For every smaller K>=q+1 the complete
count search uses coprimality, 3^K<2^A<4^K and the exact inequality
2^A*3^(L*K)<(3^(L+1)+C_q)^K. Integer size pruning leaves:

| q | cells | largest K | forcing patterns | full-D hits | positive-exponent hits |
|---:|---:|---:|---:|---:|---:|
| 1 | 10 | 17 | 150 | 2 | 0 |
| 2 | 37 | 41 | 18084 | 6 | 0 |
| 3 | 83 | 46 | 1242904 | 8 | 0 |

For each cell, the mechanical word starts at rank zero. Every choice of
q exceptional positions and heights one or two is included, even when
it does not have the required ordering or source geometry. With its
weights w_i, ordinary base carry rho and D=2^A-3^K, the complete test is

    D | rho+sum_i (2^r_i-1)*w_i.

Every modular hit is retained and has some original exponent
e_i=v_i-r_i+r_(i+1)<=0. Thus there is no ordinary source among them;
modular admission was not mistaken for literal return.

`util/mechanical.py` in the shared evidence recomputes the complete count sets, all forcing
patterns and the retained hits. Its `direct_composition` function makes
a separate direct composition of every positive-exponent original word:
there are 63345 such words among all 1261138 patterns. Their composed
carry C satisfies

    2^r_0*C = rho+sum_i (2^r_i-1)*w_i,

and none is divisible by D. This direct test does not assume target
integrality or lose prime powers in a mode-wise reduction.

This supplies a second discharge for q<=3. The partial-gap graph proof
excludes q<=4 without any coprimality restriction or an assumed full
rank rotation. The methods' scopes should not be conflated.
