---
name: theory/g1_tower/L3600_vanishing_rank_energy/_proof
desc: Fixed-rank tail domination proves finiteness, and weighted run insertion gives the paid reset law.
tags: []
sources: []
created: 2026-10-26T19:37:28Z
updated: 2026-10-26T19:37:28Z
---

# theory/g1_tower/L3600_vanishing_rank_energy/_proof

***

All logarithms are to base two. Write alpha=log2(3). Throughout, s is a fixed
nonnegative integer and w is a nonincreasing sequence in [0,1] with w_1=1
and limit zero. For an eventually zero sequence of run lengths ell_r in
decreasing order, define E_w=sum_r w_r(ell_r-s)_+. A superscript + on w
shifts the ranks by one and does not renormalize the weights.

## The infinite exponent tail

Fix a positive odd integer M. Any maximal one-run of z=3^a M-1 has lower
endpoint l>=1 and upper endpoint K-1. If u=z mod 2^l, the positive odd
integer c=2^l-u-1 satisfies v2(3^a M+c)=K and log2 c<l. Consequently, for
every epsilon>0, L3580 gives

```text
K-l <= Pi_epsilon(M)+epsilon*a.
```

The source input is exactly the finite priced-resonance conclusion of
[[theory/g1_tower/L3580_priced_resonance_resource/_index|L3580]], whose proof
uses Evertse (1984), Theorem 2, display (14), on two positive coordinates.
The source's full published proof is a premise; it is not rederived here.
Since epsilon is arbitrary, the longest run is o(a). Thus the sum G_R of
the R longest runs is o(a) for each fixed R. Also the total length of all
runs is at most alpha*a+log2 M+1. Therefore

```text
0 <= E_w(3^a M-1)
  <= G_R(3^a M-1)+w_(R+1)*(alpha*a+log2 M+1).
```

First let a tend to infinity with R fixed, then let R tend to infinity.
This proves E_w(3^a M-1)=o(a). For every kappa>0 the priced expression
tends to minus infinity. Its supremum is a maximum over a finite set and
is nonnegative by the exponent-zero candidate. This argument also applies
to w^+, including when all its weights vanish. It supplies no effective
cutoff: the constants inherited from L3580 are ineffective.

## Weighted subtraction

Deleting beta lowest bits of an integer shortens or removes its bottom
one-runs by a total of at most beta bits. Assign the surviving runs their
old weights before sorting them again. Sorting nonnegative lengths against
nonincreasing nonnegative weights only increases their weighted sum. Since
each weight is at most one and t maps to (t-s)_+ with Lipschitz constant
one, this deletion reduces E_w by at most beta.

Decrementing a positive integer shortens one old run by one bit and possibly
creates a new bottom run. The same assignment argument proves

```text
E_w(z-1) >= E_w(z)-1.
```

For z>=b>=1 put beta=bit_length(b) and z=2^beta Q+r. The upper quotient of
z-b is Q or Q-1. Its runs embed into those of z-b, with possible extension
of the lowest upper run. The deletion bound and decrement bound imply

```text
E_w(z-b) >= E_w(z)-beta-1.                         (1)
```

If Q=0, the case using Q-1 cannot occur because z>=b. This covers that
endpoint without defining energy on negative integers.

## Rank insertion and the reset

For positive odd Y, the binary expansion of 2^k Y-1 consists of a bottom
run of length k and the runs of Y-1 shifted up k places. Bit k is zero,
so these runs are separate. Assign weight one to the new run and weight
w_(r+1) to the r-th old run. Sorting can only improve this assignment:

```text
E_w(2^k Y-1) >= (k-s)_+ + E_(w^+)(Y-1).            (2)
```

Suppose 2^k m'=3^o B+A with the parameters of the statement. At exponent
a>=0 put z=2^k 3^a m'-1 and b=3^a A. Then z-b=3^(a+o)B-1>=0 and
bit_length(b)+1<=alpha*a+log2 A+2. Equations (1)-(2), followed by
subtracting kappa*(a+o), give

```text
Psi_(w,s,kappa)(B)
 >= (k-s)_+ + Psi_(w^+,s,kappa+2)(m')
             -log2 A-kappa*o-2.                  (3)
```

Here alpha<2 justifies the price increase to kappa+2. Every supremum is
finite by the first part, so ordinary subtraction is legitimate.
Multiplication through the complete odd run has the independent bound

```text
Psi_(w,s,kappa)(3^d m')
 = kappa*d + sup_(a>=d)(E_w(3^a m'-1)-kappa*a)
 <= kappa*d+Psi_(w,s,kappa)(m').                  (4)
```

Subtract (3) from (4). This is the stated reset inequality. Finally,
w^+_r<=w_r and the increased price show W(M)>=0 term by term before
taking the two suprema.

For geometric weights w_r=q^(r-1), 0<q<1, the shift is especially simple:

```text
Psi_(w^+,s,kappa+2)(M)=q*Psi_(w,s,(kappa+2)/q)(M).
```

The multiplier q is a real loss at every reset. Omitting it would replace
the proved inequality by an unsupported one.

## Scope and controls

The starting bank M is fixed throughout the exponent-tail argument. Its
constant is allowed to depend on M; varying M with a is not covered. The
subtraction step uses A>0. A negative offset instead calls for an addition
estimate, which is not supplied here. For a positive multiplier 5 the
elementary reset calculation can be repeated with a sufficiently large
price increase, but the H1 closing coefficient used in the research argument
has the wrong sign. This result changes no cyclic control or integer-root
condition.
