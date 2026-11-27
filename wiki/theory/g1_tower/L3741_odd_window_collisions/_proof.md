---
name: theory/g1_tower/L3741_odd_window_collisions/_proof
desc: Word injectivity bounds every run-involving collision, while integrality excludes contracting partners and keeps the exact original-source equation.
tags: []
sources: []
created: 2026-10-28T07:45:00Z
updated: 2026-10-28T07:45:00Z
---

# theory/g1_tower/L3741_odd_window_collisions/_proof

This is an author-recorded proof of the [claim](_index.md). Fix the
odd multiplier a>=3 and toll c in {-1,1}. The first N states of one
positive integer shortcut orbit are assumed distinct.

## The quadratic count

A parity word w of length p with o odd steps has affine form

    T_w(x)=(a^o x+B_w)/2^p,
    T_w(x)-x=((a^o-2^p)x+B_w)/2^p.

The latter slope is nonzero. Equal words and equal displacements force
equal starting states. Thus each bucket of equal length-p displacements
has at most one occurrence of any word, in particular at most one
all-odd window. This injectivity itself does not require integer states.

Write B_p=N-p-R_p for the number of other windows. In a bucket with
one all-odd window and g others, exactly 2g ordered collision pairs
involve that window. Summing gives

    X_run,p<=2B_p,
    X_run<=2 sum_(p=1)^(N-1) B_p
          =N(N-1)-2 sum_p R_p<=N(N-1).

This includes all run-versus-gap partners, not only two all-odd
windows. If D_j are the lengths of maximal odd strings among the
transitions at times 0,...,N-2, then 2 sum_p R_p=sum_j D_j(D_j+1).
This gives the corresponding sharper expression.

For the ternary graph, L3715 gives

    M_N>=N^2 I(N)/(2N^2-N+2X),
    I(N)=((N+1)/N)^2 log(N+1)-3/2-1/N.

If M_N<=H, then X>=N^2 I(N)/(2H)-N^2+N/2. Subtracting the
quadratic upper bound for X_run proves the stated lower bound for
X_other. A bounded cofinal mass would require order N^2 log N
collisions in the other class. This condition is not sufficient for
bounded mass. It also does not remove odd runs from higher signed
correlations, or from the source constraints on the other windows.
Density of time positions in odd runs does not bound the fraction of
long lag windows crossing an even transition.

## Integer size of a run displacement

Put b=a-2 and y=bx+c. Along an odd branch y is multiplied by a/2.
For an integer all-odd p-window, 2^p divides y. Excluding the signed
fixed case y=0, positivity gives y>=2^p and

    Delta=(a^p-2^p)y/(b 2^p)>=(a^p-2^p)/b.

For a partner with a^o<2^p and c=-1, the displacement is negative.
For c=1 the toll satisfies B_w<=(a^p-2^p)/b: among length-p
words the all-odd composition maximizes the image of zero. This follows
inductively because both branches are increasing and the positive odd
branch dominates the even branch on nonnegative arguments. Thus a
contracting partner's displacement is at most

    (a^p-2^p)/(b 2^p),

strictly below the run displacement. Equality a^o=2^p is impossible.
Every partner must therefore satisfy a^o>2^p. This argument is the
point at which the integer divisibility of the original run is used.

The stronger claim that every contracting word has nonpositive
displacement is false. The literal source-7 segment

    7,11,17,26,13,20,10,5,8

has word 11101001 and affine map (243x+347)/256, with positive
displacement one. It does not match an all-odd window of that length.

## One source and the combined word

For starts t<s put q=s-t. Use the maps named in the claim and substitute
x_s=(R x_t+D)/2^q into the equality of displacements. Clearing
denominators gives

    [2^q(A-2^p)-R(A1-2^p)]x_t
          =(A1-2^p)D+2^q(B1-B).

A,A1,R are odd powers of a, so the coefficient on the left is odd
and nonzero. A fixed combined word determines at most one rational
height; an integer occurrence also requires divisibility, positivity
and the earlier prefix from the same original source. This is not a
count over independently chosen realizers.

The two actual windows 23,35,53,80 and 449,674,337,506 occur in the
source-199 orbit. They have words 111 and 101 and common displacement
57. Thus same-source compatibility does not exclude different-word
collisions. No bound for the growing collection of combined words or
their signed higher weights is proved here.

## Finite coverage and controls

The checker uses five fixed sources 27,199,65535,2^32-1,2^64-1 and
their nested complete odd-run/even-return cuts through the first 1.
There are 240 such cuts; they are not statistically independent.
At the final cuts (N,X,X_run) are respectively (71,72,0), (77,94,2),
(87,40,0), (290,100,0), and (555,82,0). The combined-word identity
is reconstructed at every encountered collision.

The signed source 27 is cut before repetition, quinary source 7 is a
finite 60-state test, and quinary source 13 is checked before repetition.
Periodic multipliers 1-s^p retain their full norm bounds for the ordinary
period two, signed fixed and period three, and quinary period seven.
No ternary-only analytic gain or divergent H1 source is asserted.
