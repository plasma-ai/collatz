---
name: theory/g0_cycles/L2322_normalized_gap_reference/_proof
desc: "Exact affine normalization, alias spacing, denominator cost and a regional offset bound for canonical norm gaps."
tags: []
sources: []
created: "2026-10-27T18:38:32Z"
updated: 2026-10-27T18:42:13Z
---

# theory/g0_cycles/L2322_normalized_gap_reference/_proof

***

## Literal reference and actual normalization

Let x_0,...,x_(K-1) be a positive literal rational cycle satisfying

```text
2^a_t*x_(t+1) = 3*x_t+1,   a_t>=1,
x_t=n_t/D,   D>0,   gcd(D,6)=1.
```

Indices are cyclic. For a reference r, unroll each support label into
[r,r+K), and put A_t-A_r equal to the intervening exponent sum. Direct
induction in the rows gives

```text
P_(r,t) = 3^(t-r)/2^(A_t-A_r),
c_(r,t) = sum_(r<=k<t) 3^(t-1-k)*2^(A_k-A_t),
x_t = P_(r,t)*x_r+c_(r,t).
```

Thus for gamma_t in Z[1/6], Z=sum gamma_t*x_t has

```text
R_r = sum gamma_t*P_(r,t),   C_r = sum gamma_t*c_(r,t),
Z = R_r*x_r+C_r,   R_r,C_r in Z[1/6].
```

These are identities on the closed source. Moving the reference across an
active label may add a closure term to R; it need not be a unit rescaling.
No reference state is treated as free after imposing closure.

For an integer-coefficient nonzero form T, define
N(T)=strip23(D*T)/D, where strip23 removes the sign and every factor two
or three. For two such forms, use their actual combined values to set

```text
s_i=v2(D*T_i),  t_i=v3(D*T_i),  m_i=strip23(D*T_i),
u_i=sign(T_i)*2^(-s_i)*3^(-t_i),
Z=u_1*T_1-u_2*T_2=(m_1-m_2)/D.
```

The same definition applies to Z because D*Z is an integer. The m_i are
positive odd integers prime to three. If 0<|N(T_1)-N(T_2)|<2, then their
difference is nonzero, even and smaller than 2D. Therefore

```text
N(Z) <= |m_1-m_2|/(2D) < 1.
```

When m_1=m_2 modulo three, another factor three can be removed. This is
an implication only. On the retained word with K=15601,E=24727,input 1,
the original canonical forms

```text
T_1=x_10-15*x_43+14*x_50,   (s_1,t_1)=(2,8),
T_2=x_18+x_26-2*x_46,      (s_2,t_2)=(3,2)
```

have norm gap strictly between four and five, although 1/8<N(Z)<1/7.
The exact replay checks those inequalities from the retained literal word.
Allowing every strict normalized difference enlarges the close-gap family.

## Aliases and denominator cost

If R_r=0, then Z=C_r belongs both to Z[1/6] and D^(-1)Z. Their
intersection is Z. Since D and both m_i are odd, 2D divides m_1-m_2.
Consequently Z is zero or has absolute value at least two. Every distinct
close gap has R_r!=0 at every reference.

Let r be the first active label of a chosen cyclic support arc, let S be
its exponent sum, and put s=max(s_1,s_2), t=max(t_1,t_2). The original
coefficients are integers, so

```text
R_r in (2^(S+s)*3^t)^(-1) Z.
```

For R_r!=0 and |Z|<2, the triangle inequality gives the exact bound

```text
x_r <= 2^(S+s)*3^t*(|C_r|+2),
S+s+t*log2(3) >= log2(x_r)-log2(|C_r|+2).
```

Neither the realized valuations nor C_r can be omitted. A row-count
bound additionally needs a bound on the actual row exponents.

## Uniform regional offset on the PS law

Use the parity-separated law of
[[theory/g0_cycles/L2317_parity_separated_block_sources/_index|L2317]]:
climb blocks are permutations of (1,1,1,3), descent blocks are (2,4) or
(4,2), and the deterministic closing piece has at most two rows. Assume
each active target state is at most 2^W*xmin. The reference can be anywhere.

For a climb-only arc with homogeneous prefixes P_k, its offset divided
by its final homogeneous multiplier is sum_k 1/(3P_k). Before the first
complete-block boundary there are at most four terms with P_k>=3/8.
In the j-th following complete block, P_k>=(9/64)*(81/64)^j. Hence

```text
offset / multiplier <= 32/9+768/17 < 64.
```

For a descent-only arc, the offset starting from zero stays at most one
under z -> (3z+1)/2^a, a>=2. A closing subarc has at most two rows and
offset at most 5/4.

A once-unrolled cyclic arc contains at most two pieces of each type. A
climb piece contributes at most 64 times the homogeneous multiplier from
its beginning to the target. Positivity of every affine translation bounds
that multiplier by x_target/x_begin<=2^W. The multiplier after a descent
or closing piece obeys the same bound. Consequently

```text
0<=c_(r,t)<=(128+2+5/2)*2^W=(265/2)*2^W.
```

Each canonical form has at most three actual integer coefficients. If their
absolute values are at most B, then |u_i|<=1 and sum|gamma_t|<=6B,
including coincident labels. Thus |C_r|<=795*B*2^W<800*B*2^W.
The same proof with B_u=max_(i,t)|u_i*c_(i,t)| gives
|C_r|<=800*B_u*2^W. A width bound is essential here; no estimate polynomial
in row span alone is asserted.

## Evidence, controls and verification

The [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/canonical_gaps/evidence/_index|exact replay]] includes
15939 form/reference checks on small sources, 44 alias checks, 2388 close
events, 3596 regional offset checks, and the displayed converse witness.
Every cyclic reference is tested on the small sources. These finite tests
support the author proof; they do not replace its uniform estimates.

For the 3x-1 and 5x+1 controls, absorb the sign of 2^E-q^K into the source
numerator and take D positive. The reference identity uses q and c, and
the alias proof uses Z[1/(2q)] with gcd(D,2q)=1. Normalized numerators are
still odd. The four known integer cycles through 5 and 17 for 3x-1 and
through 13 and 17 for 5x+1 are preserved in the replay. The PS regional
constants specifically use q=3,c=1 and are not asserted for those controls.

Verification: complete author argument and exact finite replay, tier 0.
The source may be rational; integrality enters a supplier contradiction
only when nonzero integer norms are at least one and distinct integer
norms differ by at least two. No integer cycle is excluded here.
