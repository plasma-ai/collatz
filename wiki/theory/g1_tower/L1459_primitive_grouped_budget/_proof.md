---
name: theory/g1_tower/L1459_primitive_grouped_budget/_proof
desc: |
  Factoring grouped carries proves the raw covering bound and its exact
  common-factor correction; finite integer witnesses delimit two repairs.
tags: []
sources: []
created: 2026-10-24T23:09:42Z
updated: 2026-10-24T23:09:39Z
---

# theory/g1_tower/L1459_primitive_grouped_budget/_proof

***

This is the author-recorded proof of
[[theory/g1_tower/L1459_primitive_grouped_budget/_index|L1459]]. Throughout,
all banks in the stated finite chain are positive odd integers, all depths
are positive, and `alpha=log2 3`. Direct composition gives

```
2^K m_k = 3^D M + sum_(l<k) 3^alpha_l 2^beta_l.
```

The beta values increase strictly; set `beta_k=K`.

## Raw budget

For a carry-only group with least and greatest indices a,b, exact
factorization gives

```
y_G = 3^alpha_b 2^beta_a I_G,
I_G = sum_(l in G) 3^(alpha_l-alpha_b) 2^(beta_l-beta_a).
```

Its first summand is odd and all later summands even. Its last summand
is a 3-adic unit and all earlier summands divisible by 3. Hence
`out(y_G)=I_G`, and
`I_G>=3^(sum_(a<l<=b)d_l)`.

Let j be the first carry omitted from the bank group, or k if none is
omitted. That group contains the complete prefix through carry j-1.
The prefix identity gives exact 2-valuation `beta_j`; every other
included carry has strictly larger 2-valuation. Each carry-only group
starts at an index at least j. Thus

```
min_G v2(y_G) = v2(y_bank) = beta_j.
```

If the bank group includes a carry and b is its last index, then
`y_bank=3^alpha_b J`, where `3` does not divide J and
`v2(J)=beta_j`. Moreover
`J>=3^(sum_(a<=b)d_a) M`. After including the raw budget's
`beta_j`, this contributes at least the indicated depth mass plus
`log2 out(M)`. If the bank is a singleton it contributes exactly
`log2 out(M)`, with b=-1.

The bank interval `0..b` and the intervals `(a,b']` of the carry-only
groups cover all indices except possibly the least index of each group
starting beyond b. There are at most r-1 such indices. Summing their
positive lower bounds proves the stated raw covering inequality.

For the partition consisting of bank plus carries `0..j-1` and all
other carries as singletons, the raw budget is `log2(2^beta_j m_j)`
when `j>=1`. At `j=0` it is `log2 out(M)`. The latter cannot be
replaced by `log2 M`: banks `(3,7)`, depths `(2,1)`, give terms
`(27,1)` and raw budget zero.

## Primitive correction and its role

Writing `C=gcd_G y_G`, all outside parts divide multiplicatively:
`out(y_G)=out(C) out(y_G/C)`. Since
`min_G v2(y_G)=v2(C)`, the correction is exactly

```
B_prim = B_raw-r log2 out(C).
```

If the fixed-term source inequality used in L1452 is applied to the
positive primitive integers `y_G/C`, it takes the form

```
K <= B_prim + epsilon log2(max_G y_G/C) + c(r,epsilon).
```

This sentence is conditional on that published input, whose proof is
not re-derived here. Common 2-powers cancel between the valuations;
common 3-powers still reduce the height. Common outside factors change
the budget itself. For r=1, `B_prim=K` and normalized height 1, so
the inequality is tautological.

## A reversal at every depth

For theta>=1 set `a=3^theta`, `b=2^(theta+1)`, `I=a+b` and
`K=2(theta+1)`. Choose the least positive residue u satisfying

```
a^2 u+1 = 2^K modulo 2^(K+1),
M=Iu.
```

The residue u is odd and I is prime to 6. The composed terms are
`(a^2 Iu,a,b)`, whose sum is `I(a^2u+1)` and has exact
2-valuation K. The intermediate division is exact and odd because
`a Iu+1=(a^2u+1)+abu`; after division by b the first term is even
and the second odd. Thus these are actual two-reset positive integer
chains of constant depth theta, with no missing intermediate condition.

The ungrouped budget exponent is `I out(u)`. Grouping the two
carries gives sums `(a^2 Iu,I)`, gcd I, raw budget exponent
`I^2 out(u)`, and primitive budget exponent `out(u)`. This proves
the two opposite cost changes.

At theta=4 the data are

```
u=415, I=113, M=46895,
banks=(46895,118703,300467),
terms=(307678095,81,32),
primitive grouped pair=(2722815,1).
```

Direct shortcut iteration from `x=2^4 M-1=750319` realizes the
whole prefix. M varies with theta; no fixed integer infinite H1 orbit
is constructed.

## Restricted repairs and their limits

If the bank is a singleton, `out(C)` divides `out(M)`, and the raw
bound gives

```
B_prim >= alpha(D-sum_(a in U)d_a)-(r-1)log2 out(M).
```

This has a useful but restricted asymptotic consequence. On a fixed
nondecreasing unbounded tape with increments at most h, `k=o(D)` and
`max_(a<k)d_a=o(D)`. For the latter, the depth maximum is O(k),
while `D/k -> infinity`; equivalently one may sum a triangular tail.
Also `K=D+d_k-d_0+k=D+o(D)`. With fixed M and r, the lower bound
is `alpha D-o(D)>K`, so that restricted partition class cannot
contradict the source inequality at the budget term.

The bank-merged extension is false. The actual chain

```
M=1, depths=(17,1,1,5,2),
banks=(1,32285041,24213781,1135021,34476263),
terms=(282429536481,2187,2916,3888,1024), K=13
```

has grouped sums `(282429538668,7828)` when the bank is joined
to carry 0. Their gcd is 412, with outside part 103; the primitive
pair is `(685508589,19)`. Direct iteration from x=131071 verifies
the prefix. The outside gcd exceeds `out(M)=1`. A prefix bank
group instead permits charging the factor to its restart bank m_j.
That is a fixed constant only when j is fixed.

There is a further exact restriction on fixed-r partitions. If all
depths are at least 2, successive carry terms have ratio at most 8/9.
For every carry-only group of span `L_G=sum_(a<l<=b)d_l`,

```
3^L_G <= I_G <= 9*3^L_G.
```

On the diffuse tape just specified, `B_prim<=K` would therefore require

```
log2 out(C) >= ((alpha-1)/r)D-o(D),
L_G >= ((alpha-1)/(r alpha))D-o(D)
```

for every carry-only group, because `out(C)` divides every I_G.
One group of span o(D) prevents usefulness. Macroscopic interleaved
groups and growing r are not excluded by this argument.

## Control boundary

For `(q,eta)=(3,1),(3,-1),(5,1)` the chart
`y=(q-2)x+eta` gives reset
`2^(g+d')m'=q^d m+eta(2^g-1)`. Composing two or three resets keeps
each signed carry. Gcd normalization is valid whenever the group sums
are nonzero, using absolute outside parts for signed sums and removing
{2,5} for q=5. The positive raw lower bounds require positive carries:
on the 3x-1 cycle, terms `(81,-9,-8)` total 64, below 81. The
5x+1 chart additionally requires `2^d m=1 modulo 3`. The exact
evidence preserves all three known cyclic controls. None satisfies H1.
