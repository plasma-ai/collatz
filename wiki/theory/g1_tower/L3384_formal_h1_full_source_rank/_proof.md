---
name: theory/g1_tower/L3384_formal_h1_full_source_rank/_proof
desc: |
  A unique least-valuation determinant term proves full source rank;
  comparison with the next anchor proves formal H1.
tags: []
sources: []
created: 2026-10-26T15:40:00Z
updated: 2026-10-26T15:40:00Z
---

# theory/g1_tower/L3384_formal_h1_full_source_rank/_proof

***

## Formal H1, including the interior present-dominated times

Let c_j=sum_(r<j)(d_r+1) be the jth anchor time. Its score is
B_j=3d_j-2c_j. The change to the next anchor is

~~~text
B_(j+1)-B_j=3(2j+1)-2(j^2+3)=-2j^2+6j-3.
~~~

Thus anchor scores strictly decrease for j>=3 and tend to minus
infinity. Within each odd run the score decreases by five per
shortcut step; the single even time has score -2t. Consequently
all time scores tend to minus infinity, so every future maximum
is attained and present-dominated times recur.

An odd interior time c_j+r, 0<=r<d_j, can be present-dominated
only if its score B_j-5r is at least B_(j+1). This implies

~~~text
d_j-r >= (3d_(j+1)-2)/5.
~~~

The right side tends to infinity. An even time has the next anchor
one step later, with score difference 3d_(j+1)-2>0, so it is not
present-dominated. This proves H1 at every present-dominated time,
not only at anchors.

## Unique least term

Put J=c+i+3k and e_J=d_J+d_(J-1)=2J^2-2J+5.
Factor 2^(c+i-2) from row i and 2^(3k) from column k. The
remaining entry is

~~~text
4+2q^d_J+q^e_J.
~~~

Its three binary valuations are 2, 1-d_J, and -e_J.
Since J>=3, the last is strictly the smallest. For a fixed
permutation pi, the product choosing the last summand in every
entry is the unique least-valuation part of that permutation term.

Among permutations, its valuation is minimized when
sum_i e_(c+i+3pi(i)) is maximized. Expanding the quadratic e
leaves the only permutation-dependent term

~~~text
12 sum_i i*pi(i).
~~~

Strict rearrangement makes this uniquely maximal at pi(i)=i.
Hence the whole determinant expansion has a unique term of least
binary valuation. It cannot cancel. Restoring the row and column
factors gives

~~~text
v2(det U)=sum_i(c+i-2)+sum_i3i-sum_i e_(c+4i)
         =n(c-2)+2n(n-1)-sum_i e_(c+4i).
~~~

This is finite for every n, proving full rank. No integer
realization or asymptotic estimate is used in the determinant proof.
