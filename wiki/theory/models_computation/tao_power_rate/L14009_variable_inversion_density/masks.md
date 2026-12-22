---
name: theory/models_computation/tao_power_rate/L14009_variable_inversion_density/masks
title: "Conditional counts for low masks"
desc: |
  Retaining residue information improves the minimum weight per slice.
  The power test includes the crossing of each polygon with its constant.
tags: []
sources: []
created: 2026-12-20T17:00:48Z
updated: 2026-12-20T17:00:48Z
---

# Conditional counts for low masks

[[theory/models_computation/tao_power_rate/L14009_variable_inversion_density/_index|..]]

***

The [two-digit comparison](digits.md) uses the following estimates.

Use the [weighted shift bound](peak.md) with the same masks
and carry limits. Two improvements here are to compute the minimum
weight only after accumulating the contributions of all possible
mark counts, and to keep the exact crossing of the constant bound and
the binomial profile. The result is a new set of row inequalities,
checked using integer arithmetic.

## Conditional lower counts

Fix the actual width $l$. For each count $k$ retain a table indexed
by residues modulo $3^{d(k)}$, where $1\le d(k)\le k+1$. The number
at $s$ is a lower bound on the count at **each** residue congruent
to $s$ modulo $3^{d(k)}$ in the true histogram modulo $3^{k+1}$.
To reduce $d(k)$ take the minimum over the lifts.

Initially the empty mask at residue zero has count one. At a new
position $b$, process the mark counts in descending order. Skipping
leaves the old entries in place. Adjoining a mark to a $k-1$-mark
numerator $x$ gives $3x+2^b$. Hence, for an output residue $t$ with
$t\equiv2^b\bmod3$, the new contribution comes from the unique
preimage modulo $3^k$. We know that preimage modulo $3^{d(k)-1}$,
even when the output is specified only modulo $3^{d(k)}$. Take the
minimum incoming count over the possible preimages at the retained
precision. Add this to the skipped count. This rule also works for
nonnegative weighted counts since the correspondence at full
precision is one-to-one.

[cond.cpp](evidence/util/cond.cpp) uses $d(k)=k+1$ through 14 marks and $d(k)=11$
above that, first reducing the 14-mark table to 11 digits when sending
to 15 marks. The two cases of the update in the program are therefore
one preimage when a digit of precision is gained, and three possible
preimages when the precision stays constant. The latter count uses
the minimum of the three, independently for each target. Low counts
are clipped from above at $2^{61}$ so additions fit in 64 bits.

## Adding the header

Use the same bound $D(h,j)$ as in the
[weight assignment](peak.md)
with $D(h,0)=1$. For the specified $q,h$ keep only low counts
$k\ge\max(1,q-J_h)$ through $q$. For a low count $k$ the number
of marks still needed is $j=q-k$. Give the mask weight
$\lfloor2^{54}/D(h,j)\rfloor$, in units of $2^{-54}$.
The table can now be reduced to $d(k)=\min(k+1,8)$.
Process the $h$ positions $l$ through $l+h-1$ with the same update
as above, adding the weight on every extension. The weights depend
only on the number of low marks, which has already been fixed.
Multiplication by a weight fits in 115 bits and entries are clipped
at $2^{120}$ during the header updates, so additions fit in 128 bits.

Finally take the minimum among all unit residues of the $q$-mark
table. If [cond.txt](evidence/assets/cond.txt) has entry $Z$ on the line $l,q,h$,
the argument just given proves that each unit residue receives total
weight at least $2^{-54}Z$. Each binary shift still receives total
weight at most one across slices. Thus
$$
   \frac{3^q Z}{2^{54+l}}
$$
is a valid coefficient for the maximum estimate. For each $l$
take the larger of this coefficient and the [previous coefficient](evidence/util/profiles.py)
which was already uniform over lengths through $l$. Then take
the minimum over $1\le l\le m$ for each nominal width $m$.
The changed coefficient is used only for $12\le q\le22$ and
$m\le100$.

## Exact interpolation

[The checker](evidence/util/digits.py) rounds each constant
height and each polygon ordinate down in units of $1/2^m$,
and uses weights with denominator $W=2^{56}$.
In the variable $x=2^m p$ insert every intersection inside an
interval between consecutive binomial knots. The weighted profile
in units of $1/(2^m W)$ has the form $(I+b x)/a$ with $a$ the
distance between the binomial knots. Each intersection changes
$b$ by an integer increment $d$ and $I$ by $-dx$, which is an
integer because the crossing is with a constant integer height.

Include the cutoff $C=\max(1,2^{m-K})$. On each piece compare
the profile with $Wx(2^m/\max(x,C))^{t/n}$, $0<t<n$.
Check both endpoints by clearing denominators and raising to $n$.
Below the cutoff the target is linear. In the power region the
ratio of target to profile has only one possible strict interior
maximum, at $x=(n-t)I/(tb)$ when $b>0$. Substitution at that point
is the same as in the [earlier check](evidence/util/profiles.py).
Thus all $1\le x\le2^m$ are covered.
