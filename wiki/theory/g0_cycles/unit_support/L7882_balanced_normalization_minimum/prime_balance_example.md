---
name: theory/g0_cycles/unit_support/L7882_balanced_normalization_minimum/prime_balance_example
desc: |
  A sharp prime-valuation certificate excludes every balanced normalization on ten literal unit-3 rows.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/g0_cycles/unit_support/L7882_balanced_normalization_minimum/prime_balance_example

***

This is an unconditional statement about the following literal finite
row list. Identifying it with all nontrivial supported positive unit-3
rows on its primes is a separate conditional enumeration statement.

| Multiplicity | Input | Exponent | Output |
| --- | ---: | ---: | ---: |
| $a$ | 5 | 4 | 1 |
| $b$ | 7 | 1 | 11 |
| $c$ | 11 | 1 | 17 |
| $d$ | 13 | 3 | 5 |
| $e$ | 17 | 2 | 13 |
| $f$ | 65 | 2 | 49 |
| $g$ | 85 | 8 | 1 |
| $h$ | 121 | 2 | 91 |
| $i$ | 385 | 2 | 289 |
| $j$ | 833 | 2 | 625 |

Every row satisfies $3u+1=2^a v$, with the exponent taken from the
table rather than the multiplicity label. Let $k$ and $A$ denote total
row count and exponent sum of a nonempty balanced multiset. Balance
means equality of the products of all inputs and outputs.

## Exact certificate at every length

For a row put $d_{
m row}=v(v)-v(u)$, with prime coordinates
$(5,7,11,13,17)$, and set

\[
 w=(-29,-35,-43,-46,-51).
\]

Direct arithmetic shows that $13\cdot\text{exponent}-21$ equals
$w\cdot d_{
m row}$ plus the following slack, in table order:

\[
 (2,0,0,1,0,0,3,0,0,0).
\]

Prime balance cancels the weighted valuation sums. Thus, exactly,

\[
 13A-21k=2a+d+3g\ge0.
\]

In particular $A/k\ge21/13$, with no multiplicity bound.
The full balance equations also have a useful direct elimination. Put
$q=d$. Every balanced vector satisfies

\[
\begin{aligned}
 f&=q+3a+7g+3i,& j&=a+2g+i,\\
 b&=2q+4a+10g+3i+h,& c&=2q+4a+10g+2i-h,\\
 e&=2q+3a+7g+3i-h.
\end{aligned}
\]

Here $q,a,g,i,h\ge0$, and the displayed $c,e$ must also be
nonnegative. Summing counts and exponents gives

\[
 k=8q+16a+37g+13i,\qquad
 A=13q+26a+60g+21i.
\]

Nonemptiness forces at least one of $q,a,g,i$ to be positive, so
$A<2k$. These are direct equalities from prime balance, not an
extrapolation from a finite list of atoms.

## A longer balanced family

The multiplicities

\[
 (a,b,c,d,e,f,g,h,i,j)=(0,3,2,0,3,3,0,0,1,1)
\]

have $k=13,A=21$, so the lower bound is sharp. This family is
indecomposable. In any decomposition into nonnegative balanced vectors,
$q=a=g=0$ must hold in every part, while the total $i=1$ can occur
in only one nonempty part. A part with all these coordinates zero
is empty by the formulas.

The three indecomposable balances of length at most nine all have
$k=8,A=13$. Thus that finite census misses the genuine thirteen-row
balance and cannot justify a lower bound of $13/8$ at all lengths.

Order the thirteen rows by increasing input, with repeats. Clearing the
successive endpoint ratios gives a primitive simple raw loop supported
on exactly the five displayed primes. Every edge is proper. Its unit
exponent word is five ones followed by eight twos, with conductor
$2^{21}-3^{13}=502829$ and reduced denominator 502829. The shared
evidence reconstructs every raw state, gcd, literal equation and
normalized coordinate from this row list.

## Integral normalization is impossible

Suppose an exponent ordering normalizes to positive integer states
$x_1,\ldots,x_k$. They are odd, as shown in the
[minimum-anchor proof](_proof.md). If all $x_i\ge17$, then

\[
 2^{A/k}=\left(\prod_i(3+1/x_i)\right)^{1/k}\le52/17.
\]

This contradicts $A/k\ge21/13$, because the exact integer inequality
$52^{13}<2^{21}17^{13}$ holds. Hence some state is at most 15.
All such positive odd starts reach 1:

    3->5->1; 5->1; 7->11->17->13->5->1;
    9->7->11->17->13->5->1; 11->17->13->5->1;
    13->5->1; 15->23->35->53->5->1.

An integral periodic normalization would therefore be identically 1,
requiring $A=2k$, contrary to $A<2k$. This excludes every ordering
and every nonempty balanced multiplicity vector on the ten rows.
Adding trivial $1\to1$ rows preserves the lower bound and $A<2k$
as long as at least one nontrivial row remains. The all-trivial case
normalizes to 1.

This argument is author-recorded and does not apply uniformly to the
support of an unknown nontrivial positive cycle. The five-prime row
list and its exact balance cone are essential inputs.
