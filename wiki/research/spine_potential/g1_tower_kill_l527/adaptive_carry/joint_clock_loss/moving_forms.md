---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/moving_forms
desc: Exact primitive moving forms, their residual dyadic clock, and the limits of smooth rescaling and fixed cuts.
tags: []
sources: []
created: 2026-10-27T09:56:58Z
updated: 2026-10-27T09:56:58Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/moving_forms

***

Use the complete-row notation of the
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/_index|joint-clock
sketch]]. Partition the positive composed terms into r>=2 nonempty groups,
with sums y_G and C=gcd_G y_G. Factor

```text
p_G=y_G/C=c_G u_G,        c_G=out(p_G),
q=v2(C),                 g=out(C),
h_y=log_2 max p_G,   h_u=log_2 max u_G,   h_c=log_2 max c_G.
```

Each of the three vectors p,u,c has collective gcd one. Their displayed
heights are their projective heights, and h_u<=h_y<=h_u+h_c.
The moving forms are the r coordinate forms and L=sum_G c_G X_G.
All c_G are nonzero, so these forms are in general position. The exact
dyadic proximity is

```text
lambda_(L,2)(u)/log(2)=K-q,                           (1)
```

because the coefficient norm and point norm at 2 are one, while
L(u)=X/C has valuation K-q. In particular q cannot be discarded.

The fixed-dimensional Evertse inequality specialized in
[[theory/g1_tower/L1452_fixed_term_run_concentration/_index|L1452]] applies
directly to the positive primitive integers p_G and gives

```text
K-q <= sum_G log_2 c_G+epsilon h_y+c(r,epsilon)
     <= r h_c+epsilon(h_u+h_c)+c(r,epsilon).           (2)
```

If r is fixed, h_u tends to infinity and h_c=o(h_u), divide (2) by h_u
and let epsilon decrease to zero. Then (K-q)/h_u tends to zero. Thus
small targets and a positive limiting residual-clock ratio cannot coexist.
An application toward L527 must produce both properties, or a positive
charged margin directly. Cheap coefficients alone do not suffice.

This route does not require a moving-target theorem or a coefficient-field
independence assertion. Ru--Vojta's moving-target lifting would require
small heights of coefficient monomials and no constant relation among the
lifted coordinates on a coherent infinite subset. Neither condition restores
q. Pointwise Siegel relations do not establish a relation over the coherent
coefficient field: the vector (1,2^n,3^n) has pointwise integer relations,
but no nonzero constant rational relation on an infinite subsequence, by
real domination. No Ru--Vojta premise is consumed by (2).

## Smooth diagonal rescaling does not repair the clock-to-height ratio

After primitive normalization, any positive rational smooth diagonal
reallocation has coefficients

```text
a_i=c_i 2^b_i 3^e_i,       min b_i=min e_i=0,
b_i,e_i>=0,               h_a=log_2 max a_i>=h_c.
```

The canonical c vector is primitive and prime to 6, so clearing smooth
denominators and removing their common powers gives this form. Put
z_i=v2(u_i), w_i=v3(u_i), B=max_i(b_i-z_i) and E=max_i(e_i-w_i).
Since u is primitive, B,E are nonnegative. The new primitive smooth point is

```text
u'_i=2^(B+z_i-b_i)3^(E+w_i-e_i),
a_i u'_i=2^B 3^E p_i.
```

Coordinate comparisons give

```text
B<=h_a,       log_2(3)E<=h_a,
h_u-h_a<=h_(u')<=h_u+2h_a,
lambda_(L',2)(u')/log(2)=K-q+B.                       (3)
```

Indeed max u'<=max u (max a)^2 and max u<=max u' max a. If
h_a=o(h_(u')), then h_u/h_(u') tends to one, h_c=o(h_u), and
B=o(h_u). Hence smooth reallocation preserves the feasibility of small
targets with a positive residual-clock ratio. The extra local precision
B costs coefficient height; Evertse on the products simply removes the
common 2^B 3^E and returns (2). This rules out this particular repair,
not arbitrary moving linear combinations.

## A fixed source singleton retains the clock and fails small target

Keep the source 3^D M alone and group all carries into E_k. Suppose the
last carry has nu=v3(A_(k-1))<D_(k-1). It has the unique least ternary
valuation, so v3(E_k)=nu and v2(E_k)=0. Thus q=0,
g=out(gcd(3^D M,E_k))<=out(M), and the smooth point is

```text
u=(3^(D+v3(M)-nu),1),       h_u=log_2(3)(D+v3(M)-nu).
```

The first carry gives E_k>=3^(D-D_0)A_0. Dividing by the primitive
common factors proves

```text
h_c>=h_u-C_0,
C_0=max(0,log_2(3)(D_0+v3(M))+log_2 out(M)-log_2 A_0). (4)
```

On one original orbit C_0 is fixed. The cofinal terminals supplied by
[[theory/g1_tower/L3781_cofinal_valuation_gap/_index|L3781]] satisfy the
valuation hypothesis, and h_u tends to infinity there. Therefore this
particular partition has liminf h_c/h_u>=1. A later but fixed paid cut
has the same obstruction. Moving cuts and nontrivial common outside
content remain possibilities; neither is priced by (4).

The constant-depth g=1 geometric identity has the same source issue.
Writing A=3^theta and B=2^(theta+1), n equal-depth resets satisfy
B^n((A-B)m_n+1)=A^n((A-B)M+1). The initial coefficient still contains
M. It excludes an infinite constant-depth block with one fixed positive
M and theta>=2, since B^n would divide the fixed nonzero right coefficient.
It is not an all-H1 compression with freely changing joining banks.

## Exact finite first tests and their scope

The retained evidence constructs the regular deep ramp d_j=5+j, g=1,
and the shallow-burst ramps d_j=7+j with stretches 0(110)^n or 0(10)^n.
Each finite word has one original positive realizer kept fixed across all
its tested prefixes. All complete tolls are paid. The exact identities are

```text
A_(0(110)^n)=9^(n+1)-8^(n+1),
A_(0(10)^n)=4^(n+1)-3^(n+1).
```

These tolls are ternary units, so their full phases already strictly
decrease. Tested consecutive partitions of sizes 2,3,4 and arbitrary
size-3 partitions in the shorter prefixes retain substantial coefficient
height and do not supply a useful margin. These finite results do not
rule out a different partition, an asymptotic supplier, or the mechanism.

The seed-45 family in
[[theory/g1_tower/L3782_general_toll_grouping_charge/_index|L3782]] instead
has h_c=0 and h_u=(t+1)log_2(3), but K-q=2. The deeper
[witness family](witnesses.md) has both large selected depths and cheap
coefficients, still with (K-q)/h_u tending to zero. Seed seven retains
M=1 throughout the fixed-cut check. Together these tests distinguish
coefficient height from the surviving clock, without treating different
finite sources as one infinite integer.
