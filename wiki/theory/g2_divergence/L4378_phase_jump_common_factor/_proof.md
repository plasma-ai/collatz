---
name: theory/g2_divergence/L4378_phase_jump_common_factor/_proof
title: "Proof: Global jump obstruction and finite local completion"
desc: "Exact jump accounting yields the common Laurent factor; singleton classes give finite row targets and source perturbations."
tags: []
sources: []
created: 2026-10-27T02:37:52Z
updated: 2026-10-27T02:37:52Z
---

# Proof: Global jump obstruction and finite local completion

***

Work with right-continuous functions on the logarithmic circle. Let
g(theta)=3^(-{theta}) and psi_R(theta)=3^(-theta)floor(R3^theta)
on 0<=theta<1, extended periodically. Let X and Y denote translation
by rho=log_3 2 and -log_3 5 respectively.

## Complete jump symbol

The jumps of psi_2 occur at the circle cut and at 3^theta=3/2,2,5/2.
The corresponding weighted translates of g give exactly

```text
psi_2=[1/2+X+(3/4)X^(-1)+(3/5)XY]g.
```

For example the jump of g at its cut is 2/3; the three interior jumps
of psi_2 have sizes 2/3,1/2,2/5. The cut jump has size 1/3.
These match all four terms. Between jumps both sides satisfy
f'=-ln(3)f. Their difference is continuous and periodic and satisfies
that same differential equation, hence is zero. Right continuity fixes
the values at the jumps too.

The additional chain with base phase 5/3 is Y^(-1)psi_2 and therefore
has symbol Y^(-1)P, not a coprime new symbol. Any finite combination
from the two chains is P Q g for a finite Laurent polynomial Q.

Distinct monomials X^a Y^b translate the one jump of g to distinct
circle points: equality would give 2^a 5^(-b)=3^c, forcing all three
integer exponents to vanish. Thus no nonzero Laurent polynomial
annihilates g. The ring Q[X^(+/-1),Y^(+/-1)] is a domain. The
difference between the largest and smallest Y exponents of a nonzero
product is the sum of those differences for its factors, since the
extreme coefficients multiply nontrivially. P has Y-width one, so
P Q cannot have width zero. In particular it cannot be a nonzero
constant or monomial. This proves the stated global obstruction.

## Isolated local targets

In the phase coordinate x=3^theta, the aligned rows are

```text
H_s=3^ceil(s rho)/2^s,
N_s(x)=floor(R H_s x)                 if H_s x<3,
       3 floor(R H_s x/3)            otherwise.
```

Suppose an integer k in (R,3R) is alone in its multiplicative
{2,3}-class among the interior jumps, and its class differs from the
cut. Its rotated jump in row s is shared by no other row. Its size
is one or three. Two phase columns on its left and right, sufficiently
close to exclude every other jump through order N, give e_s or 3e_s.
Multiplying by at most three gives 3e_s at coefficient norm at most six.
For s=0,...,N-1 sum the negative of these differences and add mu=3.
The rows are exactly (0,...,0,3) with coefficient norm at most 6N.
The source contribution of each pair tends to zero with its width;
all finitely many pairs can therefore give source arbitrarily close
to zero while their integer value rows stay unchanged.

At R=2, k=5 is such an isolated class. For every R>=4 there are
at least two integers coprime to six in (3R/2,3R): for R>4 the
interval length exceeds six, and at R=4 the integers 7 and 11 work.
Each such integer has no other integer in its {2,3}-class in (R,3R),
since the next possible integer multiple is at least 2k>3R.
They have distinct classes, at most one of which meets the cut class.
This proves existence of a usable isolated class.

For fixed R the joint partition of rows 0 through N has O_R(N)
cells: each row has only boundedly many floor jumps and a clock cut.
One cell has width at least c_R/(N+1). A difference of two columns
well inside it annihilates every row and has phase-source magnitude
comparable to that width. An integer multiplier of order O_R(N)
changes the total source by a prescribed fixed amount, up to one
pair-source step. It preserves every value row. Full costs and actual
occurrence are separate questions.

## Consequence for averaging and controls

A convergent-denominator bounded-variation average has an error of
order (H+|mu|)/q for q<=N, where H is coefficient norm. It pins the
source only when that error tends to zero, or after an explicitly
justified normalization. The completions just constructed have H=O(N)
and mu=3, and permit source tending to zero. Thus the averaging
inequality does not pin every linear-cost completion. The inequality
itself is not contradicted.

Exact finite checks include six ternary orders through 128 and the
quinary isolated class k=7 at R=2. The changed multiplier changes the
row weights and symbol; isolated local completion alone is not a
Collatz-specific exclusion mechanism. These ideal phase statements
neither use nor supply the fixed positive integer premise.
