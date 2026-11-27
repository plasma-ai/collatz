---
name: theory/g1_tower/L3352_bounded_source_area_family/_proof
desc: An exact two-deposit normal-cut kernel gives quadratic area despite a bounded full source, while positive integer depth imposes a missing bank constraint.
tags: []
sources: []
created: 2026-10-27T08:10:00Z
updated: 2026-10-27T08:10:00Z
---

# theory/g1_tower/L3352_bounded_source_area_family/_proof

***

## Exact finite kernel and complete content

Fix n>=6, g=floor(n log2(3/2))-2>=1 and b=2(2^g-1).
The prefix 1^n 0 1 0^g 1^n has grouped positive source

    f(q)=q^n+b q^(n+1) modulo q^(2n+1).

Reversing the columns of (f_(i+j+1))_(i,j<n) makes it triangular
with diagonal ones, so h_n=plus or minus one. For
P=sum_(j=0..n)p_j q^j the cancellation equations are exactly

    p_j+b p_(j-1)=0, 1<=j<n.

The parameters p_0 and p_n are unrestricted integers. Therefore an
entire integer kernel basis, with C=[Pf]_(<=n), is

    U=(sum_(j=0..n-1)(-bq)^j,q^n),
    V=(q^n,0).

Their polynomial contact is -q^(2n). At q0=2/a the affine image
determinant is -4^n for every odd a. Thus its integer index is a
power of two: no odd content remains to be removed in
[[theory/g1_tower/L3348_primitive_character_quotient/_index|L3348's complete quotient]].
Nor is there a missing coefficient saturation, since p_0,p_n freely
parametrize the full kernel.

The weighted coefficient vectors of U,V are orthogonal. Their squared
norms are a^(2n)sum_(j<n)(2b/a)^(2j) and 4^n respectively. The
image is injective and Q is the unique-lift metric, so its covolume is

    d_n=(2a)^n sqrt(sum_(j=0..n-1)(2b/a)^(2j)).

For a=3, log2 b=n log2(3/2)+O(1), and the last geometric term
dominates within a constant factor. Consequently

    log2 d_n=log2(3/2)n^2+O(n).

This formula involves the full specialized integer content, not a
formal divisor or a selected prime support.

## Full positive source and formal H1

After the displayed prefix, put a single even step between successive
odd runs, starting with the last depth n and replacing each depth d
by ceil(3d/2). The first later deposit is
2^(g+1)q0^(2n+1). The ratio of each following deposit to its predecessor
is at most 2q0^n, where q0=2/3. Hence the entire real source obeys

    S_infinity <= q0^n+b q0^(n+1)
      +2^(g+1)q0^(2n+1)/(1-2q0^n)<1.

Indeed b<2^(g+1)<=q0^(-n)/2 and q0^n<=q0^6<1/8; the displayed
upper bound is at most
1/8+1/3+(1/8)/(3(1-2/8))=37/72<1.
The bound pays every later deposit, not just the two visible ones.

To check formal H1, write B(t)=3d(t)-2t, where d(t) is the remaining
odd depth. At consecutive run starts its change is

    3d_next-5d-2, d_next=ceil(3d/2).

This is negative and its sum tends to minus infinity. Inside an odd
run B decreases by five per step; an intervening even step is dominated
by the following run start. Therefore B tends to minus infinity and
every future maximum is attained. A present-dominated point inside a
run must dominate the next run start. If its remaining depth is r,
that comparison gives

    5r>=3d_next-2.

The right side tends to infinity. Choosing the last maximizing time
for each future tail gives present-dominated points arbitrarily far
out, and their depths tend to infinity. This is H1, unchanged by the
finite prefix.

## Quantifiers and the surviving integer constraint

The result gives a different infinite formal word for each n, and
one selected normal cut on that word. It refutes a uniform finite-cut
subquadratic bound based solely on formal H1 and S_infinity<1.
It gives neither a cofinal area law on one fixed formal word nor an
infinite positive integer orbit.

For any actual positive-offset orbit,
[[theory/g1_tower/L3350_root_pinned_quotient/_index|the original-bank identity]]
reads Y+S_m=2^(m+J_m)V_m/a^m. If the next d_m steps are odd, the
integer V_m is divisible by 2^d_m. Positivity yields

    V_m>=2^d_m,
    Y+S_m>=2^(m+J_m+d_m)/a^m.

At ordinal zero in the constructed family, this requires Y>=2^n.
Every finite parity prefix has positive integer realizers, but these
cannot remain one fixed bounded bank as n varies. Whether the full
collection of these bank inequalities controls the cofactor ratio or
area cofinally on an actual H1 orbit is not established.

The kernel and area algebra transport to a=5. Replacing eta=1 by
eta=-1 negates f and C and changes the contact sign, but not the
area. The positive source bound and stated formal H1 completion are
the 3x+1 assertions; no positive-offset reasoning is silently carried
to the negative-offset cycles.
