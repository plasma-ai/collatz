---
name: theory/models_computation/tao_power_rate/L14009_variable_inversion_density/digits
title: "Using both output digits"
desc: |
  Two quantiles control each binary shift. Concave interpolation and
  the conditional counts give the profile for the last 322 policies.
tags: []
sources: []
created: 2026-12-20T17:00:48Z
updated: 2026-12-20T17:00:48Z
---

# Using both output digits

[[theory/models_computation/tao_power_rate/L14009_variable_inversion_density/_index|..]]

***

Use the [integer lift](lift.md) with the ordinary inverse
word identity. When $q>0$ give the two output digits equal reference
weights $a_q/2$. Include the digit in the history. When $q=0$ use
the deterministic digit. The continuation bound must hold for both
unit digits. For fixed $q$ and actual row length $d'$, write
$l=d'-h$ and $m=d-h$ for the actual and nominal low widths. Suppose
$1\le l\le m$. Put $S=3^q$ and suppress all other subscripts.

## Translating the two output functions

For the rest of the argument assume $q>0$. Write $A$ for the odd
multiplier in the lift. As in the
[one-digit row](peak.md), let $f_v(x)$ be the input
function on slice $v\bmod S$, and $f$ its uniform average.
On either digit $y=1,2$ the allowed words have numerators satisfying
$$
 N\equiv2^{d'}i+3v-3^q y\pmod{3^{q+1}}
$$
and their shifts are $A(2^{d'}i-3^q y-N)/3$ on the low cube.
Translate the argument of each output function by $-A3^{q-1}y$.
With $G_y$ denoting the translated function, the inequalities are
$$
       f_v(x)\le G_y(x+t),\qquad
       t\equiv A(2^{d'}i-N)/3\pmod{2^l}.
$$
The fraction is taken modulo $2^l$. A given low mask fixes $t$,
regardless of the high completion and the digit. Put $G=(G_1+G_2)/2$.
The reference weights therefore use $a_q\mathbb E G$ for this
pair. The next clock can use its usual uniform bound on digits, and
the entropy cost of choosing a digit conditionally on $q$ is at least
zero by nonnegativity of relative entropy.

## Slice quantiles

Take any low mask with $k$ marks and numerator $C$. There are
$j=q-k\ge1$ marks to place in the header. For $y$ fixed their
numerator $L$ must satisfy
$$
 2^l L\equiv2^{d'}i+3v-3^q y-3^j C\pmod{3^{q+1}}.
$$
The required residues range bijectively over all residues of one
fixed unit digit modulo three. Changing $y$ by one changes the
required residue by $\pm 3^q$ at this precision. For each prescribed
unit digit let $D$ be the subset represented by headers. The two
counts needed are $|D|$ and $|D\cup(D+3^q)|$. The opposite sign
gives the same cardinality. Minimize each count over the two digits.

For the ordinary radius $r$ both counts are $S$. For $k>r$ use the
table above and take running minima $c_k,p_k$ for the two counts
respectively, including all smaller radii. These lower bounds apply
to every chosen shift of radius at most $k$. The code stops at a
chosen coverage threshold, or earlier if a table entry is unavailable.
Thus all added shifts use fewer high marks than the ordinary maximum.
For these extra moves the header may use its full width. Their
number of marks is at most 13, 12, 11, 10, 9 at widths 54, 58,
64, 70, 81 respectively, so the displacement bounds of
[the sweep](variance.md) suffice.

Fix $x$ and let $Q(v)$ be the $v$th smallest of the $S$ input values
at that point, indexed from one. Let $b_k(x)$ be the minimum of
$G(x+t)$ over the full list of putative shifts with at most $k$
low marks. At a minimizing shift, sort the two translated output
values in increasing order. At least $c_k$ slices have input at
most the smaller one, and at least $p_k$ have input at most the
larger one. Hence
$$
                Q(c_k)+Q(p_k)\le2 b_k(x).
$$
Take nonnegative integers $w_k$ summing to $S$ such that
$$
  \sum_k w_k(1_{c_k\le v}+1_{p_k\le v})\le 2v
               \qquad(1\le v\le S).                            \tag{1}
$$
It suffices to test the listed atoms. By monotonicity of $Q$ the
average over the distribution in (1), normalized by $2S$, dominates
the uniform average. We obtain the pointwise inequality
$$
                  f\le\sum_k a_k' b_k,\qquad a_k'=w_k/S.       \tag{2}
$$
The weights in (2) are local to this proof. They have no effect on
the reference weights. The [checker](evidence/util/digits.py) chooses them greedily
from larger radii downwards, retaining enough space at every atom
for (1) and assigning the remainder to the ordinary radius.

## The comparison at every output density

Write $P_j=\sum_{i=0}^j\binom mi$, $B=2^m$, and $F_k$ for the
ordinary normalized binomial profile. For $0\le y\le1$ let
$z_k(y)$ be the greatest $x$ with $F_k(x)\le y$. At $0\le j<m$,
$$
 Bz_k(P_j/B)=\begin{cases}
    P_{j-k}&j\ge k,\\
    P_j/P_k&j<k .
 \end{cases}
$$
At $y=1$ use $z_k(1)=1$. Between listed points including zero,
$z_k$ is linear except possibly for an upward jump at one.

Use a nondecreasing concave polygon $H$ through zero with nodes at
$P_j/B$, value one at one, and satisfying
$$
      \sum_k a'_k H(z_k(y))\le y.                               \tag{3}
$$
It suffices to check the listed points because each summand is
linear between successive points, with at most an upward jump at
one. One initial choice of ordinates interpolates the points
$(\sum_k a'_k z_k(y),y)$ and optionally replaces an initial piece
by a chord from zero. The code raises individual ordinates when
possible. It checks monotonicity, concavity and (3) exactly on
the resulting polygon. Only these checks matter. For a single
radius take the ordinary profile directly.

For a nonnegative function $u$ on the actual binary cube write
$$
      \mathcal L_H(u)=\int_0^\infty H(\mu\{u>t\})\,dt
$$
with uniform probability $\mu$. It is monotone, subadditive and
positively homogeneous by concavity of $H$, since the sorted values
of $u$ enter with nonincreasing nonnegative weights. At a level
where $G$ has superlevel measure $y$, the corresponding measure for
$b_k$ is at most $z_k(y)$. Indeed every shift of the superlevel set
of $b_k$ in the full list lies in that of $G$. Apply the translated
cube comparison, lifting to the nominal width on shortened rows.
This controls $\sum a_k'\mathcal L_H(b_k)$ by $\mathbb E G$ using
(3) at every level.

## Retaining the maximum estimate

Let $s$ be the largest retained radius. Choose $C$ in $[0,1]$
such that
$$
    \sum_{k<s} a_k' H(z_k(y))\le Cy .
$$
Use the same nodes as in (3). The code may round these ordinates up
in units of $1/B$, using linear interpolation below the first node,
or take $C=1$ when needed. Since $b_s$ is the smallest of the minima,
(2) gives for every $t\ge0$
$$
 \min(f,t)\le\sum_k a_k'\min(b_k,t)+\sum_{k<s}a_k'(b_k-t)_+ .
$$
Indeed if $b_s\ge t$ the first sum already equals $t$, and
otherwise the right side is the bound in (2). The two comparisons
applied below and above level $t$ give
$$
  \mathcal L_H(\min(f,t))
    \le\mathbb E\min(G,t)+C\mathbb E(G-t)_+ .
$$
Apply the [conditional mask count](masks.md) to $G$ itself.
To see why this works, a word serving slice $v$ for digit one
serves slice $v+3^{q-1}\bmod S$ for digit two, with the same shift
on the translated outputs. Thus the input
$$
    \widetilde f_v=(f_v+f_{v+3^{q-1}})/2
$$
is bounded by the corresponding translate of $G$ for each word
used by the digit-one count. Its slice average is still $f$.
Consequently the same coefficient $\lambda$ gives
$$
      \lambda(\max f-t)_+\le\mathbb E(G-t)_+ .
$$
Add this inequality multiplied by $1-C$ to the preceding one.
Choose $t$ at the crossing of $H(\mu\{f>u\})$ with $(1-C)\lambda$,
allowing either endpoint. This proves the comparison with the profile
$$
                 \max\{ H(x),(1-C)\lambda\},\qquad x>0.
$$
Set its value to zero at zero. The code rounds both the node
ordinates of $H$ and the constant down to multiples of $1/B$.
Only the original polygon needed concavity.

## Counting the available words

The [small counts](evidence/util/smallcov.cpp) use an ordinary subset recurrence
for $q\le12$ on residues modulo $3^{q+1}$. In descending count
order append a mark at $b$ via $x\mapsto3x+2^b$. The
[larger counts](evidence/util/paircoverage.cpp) use the same five-mark
initialization and rotating bitsets as the
[previous gap checks](averaged.md).
They fix the last five ternary digits of $L$ to $a$ modulo 243.
Adding a new lowest mark to $j-1\ge5$ existing marks adds
$3^{j-1}2^b$ to $L$. This preserves those five digits and rotates
the bitset indexed by $(L-a)/243$ at modulus $M=3^{q+1}/243$.
The code uses the same rotation routine with shift $M/3$ to
compute the union with the other digit. Using the highest $h$
of 81 slots multiplies the represented residues by a unit, so
the lesser count over prescribed digits is unchanged.
