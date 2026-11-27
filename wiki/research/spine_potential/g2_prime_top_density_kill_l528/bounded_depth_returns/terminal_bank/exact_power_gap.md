---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/terminal_bank/exact_power_gap
title: The exact-power repair and its remaining separation problem
desc: A congruence at three distinguishes true powers from countermodels, but the available real bounds do not give the pointwise separation needed for future exclusion.
tags: []
sources: []
created: 2026-10-26T06:13:25Z
updated: 2026-10-26T06:13:25Z
---

# The exact-power repair and its remaining separation problem

***

The [[theory/g2_divergence/L4051_rational_boundary_countermodels/_index|rational-bound countermodels]]
leave one specific escape: their U is not 3^k. Keep k=3a+2 and the same
ordinary integer Z_a throughout an actual history. At every prefix let
D_w=22E-7*3^O. Then

```text
22*2^T*y - D_w = 7*3^(k+O),                            (P)
y = D_w*(22*2^T)^(-1) mod 3^(k+O).                    (P3)
```

These are exact identities. The countermodels would put 7*3^O*U on the
right of (P), with valuation O+v_3(U) instead of O+k. Thus (P3) is genuine
additional arithmetic; the countermodels do not refute a repair using it.

## First test and exact failure

Combine (P3), D-membership, the positive endpoint, and the signed bank. The
following facts describe exactly why this combination has not yielded a bound.

For a nonempty word the deposit recurrence gives E=2^(T-1) modulo three,
so D_w is a 3-adic unit. The sum

```text
7*3^(k+O) + D_w = 22*2^T*y
```

has valuation zero at three. Applying a second-place valuation to this same
sum therefore supplies no new large valuation. Likewise, after a switch,
L4050 gives v_3(U-A)=v_3(A)=2-O; the large valuation of U is lost in this
subtraction. This is a failure of the proposed inference, not a contradiction
in the true-power hypotheses.

The direct real estimate is only

```text
Z*3^O/2^T <= y < (Z+4)*3^O/2^T.                       (I)
```

Since O>=2T/3 and 3^2>2^3, both the interval width and its leading scale
grow with T. Positivity or the integer lower bound does not force y to vanish
or leave D. Substituting the actual endpoint in (P3) simply recovers (P),
which recovers the affine history identity.

**Open input.** At the required future threshold, an independent estimate
must exclude the least positive residue in (P3), or its relevant translates,
from interval (I), subject to the actual-word depth conditions. For sufficiently
large k, (I) lies below the modulus: (Z+4)/3^k<1 and the ratio of its upper
endpoint to 3^(k+O) is (Z+4)/(2^T*3^k). Thus even the least-residue version
already contains the pointwise difficulty. No such separation estimate is
proved here, and its strictness relative to the target is unknown.

Both full fixed-parameter fixtures satisfy (P) at every prefix. The retained
countermodels have exactly the lower 3-adic order predicted above. The first
test therefore distinguishes the repaired hypotheses correctly, but supplies
no estimate beyond their restatement. A product-formula bound for the same
single bank still retains its previous height.

## Exact root formulation of the stronger target

[[theory/g2_divergence/L1023_dense_p5_boundary_family/_index|L1023's root]]
R=(28*16^a-8)/11 satisfies

```text
2^(4a+1) < R < 2^(4a+3/2),
8a+2 < 2*log_2 R < 8a+3,
fut(R)=4a+3+fut(Z_a).
```

The first lower bound follows from 6*16^a>8. The upper bound follows by
squaring 28/11<sqrt(8). Since future time is integer-valued,

```text
fut(Z_a)<4a  iff  fut(R)<=8a+2  iff  fut(R)<2*log_2 R. (S)
```

This is an exact equivalence for W+. It does not identify W with W+.
The displayed target W corresponds asymptotically to root slope
1+(3/4)*log_2 3, which is larger than two. A claim equating these two
thresholds would discard a term linear in a.

## Tested comparison with another periodic past

For a fixed word u with odd count o, time t, and deposit E, put
A=3^o, B=2^t. Repetition yields, whenever the roots are integral and the
blocks have their prescribed depths,

```text
R_n=(C*B^n-E)/(A-B),
f_u^n(R_n)=(C*A^n-E)/(A-B).                            (R)
```

This follows by composing the affine return n times and summing its geometric
series. Appending a fixed word v gives an affine expression
c*3^(no+O_v)+c'. For fixed u,v,C the coefficients are fixed. A slope-two
bound at R_n would require an endpoint future bound with leading coefficient
t/o in the power exponent, and 4/3<=t/o<=3/2. It is not always 4/3.

For the first test take u=23, so (A,B,E)=(243,128,172). Define
K(z)=min{j:3^j>2^bit_length(z)}, let Y be the terminal anchor and V its last
predecessor, and put surplus=5n-K(Y), kappa=K(Y)-K(V).

| n | C | root bits | endpoint bits | maximal past odd count | prefix time | surplus | kappa | endpoint future |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 58 | 68 | 406 | 459 | 290 | 406 | 0 | 0 | 0 |
| 59 | 76 | 413 | 467 | 295 | 413 | 0 | 0 | 0 |

Both roots are one modulo three, every later anchor is two modulo three, all
blocks of (23)^n occur literally, and the endpoint has depth three. The same
greedy inverse argument as in L1023 gives exactly this maximal rooted past.
The inequalities 0<=surplus<3-kappa certify the first-boundary condition.
The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/terminal_bank/evidence/_index|exact checker]]
recomputes these data. Their slope coefficient is 7/5, not 4/3.

This comparison yields a dictionary of affine power families. It supplies no
reduction of all boundary histories, or even all periodic pasts, to the
commissioned family. Classification of which root families share a usable
pointwise separation input is an open direction, not an available repair.

## Counting and the pointwise limit

Let theta^4=theta+1 with theta>1. First-crossing words at time T number
O(theta^T). For each, terminal depth two or three fixes one cylinder modulo
2^(T+O(1)). L1023's parameter lifting puts the corresponding admissible a in
one residue class modulo 5*2^(T+O(1)). Therefore

```text
#{admissible a<=A: fut(Z_a)>=T} <= C*theta^T*(A*2^(-T)+1).
```

At T=floor(log_2 A), this gives O(A^(log_2 theta)) possible exceptions to
W+ or W, after removing O(log A) small parameters whose threshold is below T.
It does not rule out one specified exception or an infinite future. The
constant is absolute; no probabilistic independence of future digits is used.

Density of different parameters refutes a fixed finite forbidden-word
separator. It does not refute a precision-dependent statistic at the size of
the same a. Analogies with restricted digits of powers are analogies only;
no reduction to another open problem is asserted.

## Limits of adjacent tests

Periodic-tail targets of up to four blocks on two short futures do not refute
arbitrary periodic compression. A per-run logarithmic or conditional abc
estimate that still charges O at each run permits arbitrarily many short
runs; that observation does not rule out a simultaneous use of several
equations. No abc premise is used here. A uniform all-rational certificate at
one true power does not decide the behavior of other true powers.

The remaining link is pointwise power-specific separation. The signed sum,
real variation, rational-approximation comparison, and first periodic-root
test provide no concrete next estimate at that link. A new construction
using the exact power or ancestry remains possible, but none is proved or
identified here as a weaker replacement target.
