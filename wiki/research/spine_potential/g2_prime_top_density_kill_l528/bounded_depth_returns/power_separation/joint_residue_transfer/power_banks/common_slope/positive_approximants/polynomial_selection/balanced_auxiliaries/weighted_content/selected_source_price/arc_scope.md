---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/balanced_auxiliaries/weighted_content/selected_source_price/arc_scope
title: "Arc scope and the finite-width ladder"
desc: "Exact ordinary arc encoding and a finite complexity bound, with the width-doubling gap kept open."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Arc scope and the finite-width ladder

***

[[theory/g2_divergence/L11089_ordinary_arc_equivalence/_index|L11089 gives the exact ordinary arc encoding]].
For M=a-b, a positive ordinary binary path corresponds to
||eta*(a/b)^n||<1/a for all n. This is an arc of total width 2/a,
not1/a. The third literal language has the additional residue condition
after scaling by 139; the scaled charge and price both multiply by 139.
The set of ordinary survivors is at most countable. A real-tail
iterated system admitting all binary codes does not imply an uncountable
family of ordinary sources.

The comparison source is Artūras Dubickas, *Powers of a rational number
modulo 1 cannot lie in a small interval*, Acta Arithmetica 137 (2009),
233–239, Theorems 1 and 3, DOI 10.4064/aa137-3-4. Its
[[../library/dubickas_2009_powers_small_interval/_index|recorded Theorem 1 requires a closed torus interval of width 1/a and coprime integers1<b<a<b^2]].
It excludes eventual confinement there for any nonzero real parameter.
It supplies no width 2/a exclusion. The finite calculation below is
derived explicitly; no larger-width source theorem is imported.

## Finite conditional bound

Let eta>0, r=a/b, and suppose every eta*r^n lies modulo 1 in a
fixed closed arc of width L=(1+delta)/a. Translate the arc by -s
and write eta*r^n-s=g_n+f_n, with g_n integral and 0<=f_n<=L.
The carry letters u_n=b*g_(n+1)-a*g_n satisfy

```text
u_n=a*f_n-b*f_(n+1)+(a-b)*s.
```

Their interval has diameter(a+b)L. It contains at most two consecutive
integers if delta<(a-b)/(a+b). This is a sufficient threshold;
the weaker delta<(a-b)/b does not justify the two-letter argument.

Encode those two possible letters by 0,1. Suppose opposed factors
0v0 and 1v1 of length m occur at positions i,j. Subtracting their
length-m real recurrences cancels the middle letters and the translate:

```text
f_(j+m)-f_(i+m)=r^m*(f_j-f_i)-(r^(m-1)+1)/b.
```

Consequently (r^(m-1)+1)/b<=L*(r^m+1), which simplifies to
r-1<=delta*(r^m+1). Thus opposed factors of length m cannot
both occur when delta*(r^m+1)<r-1.

If opposed factors are absent through length N, there is at most one
right-special factor of each length k<N. For if two distinct such
factors existed, their longest common suffix v would have distinct
preceding letters. Their two right extensions would contain both 0v0
and 1v1, of length at most k+1. Every factor of an infinite word has
a right extension, so its factor complexity obeys
P(k+1)-P(k)<=1 and hence P(m)<=m+1 for m<=N.
This argument does not use an infinite Sturmian classification.

If eta>=1/(r-1), then g_n is strictly increasing. Among the first
m+2 length-m carry factors two agree, at i<j<=m+1. Their
recurrences imply
b^m*(g_(j+m)-g_(i+m))=a^m*(g_j-g_i), so

```text
b^m divides the positive integer g_j-g_i,
b^m<=g_j-g_i<eta*r^(m+1)+1,
eta>(b^m-1)/r^(m+1).
```

A smaller eta can be advanced on the same sequence to the first
parameter meeting the monotonicity bound; that shift changes the
parameter and must be retained. For a fixed delta>0 the allowable m
are bounded, so the argument gives only a finite lower bound. At
delta=0 all m are available and b^2>a makes the lower bounds diverge.
At the literal width 2/a, delta=1, even the two-letter premise fails.
A theorem narrowing the ordinary arc enough to use this ladder is
unknown here. The exact rational first tests and the finite balanced-word
test support the finite calculation, not such a narrowing theorem.

## Global checkpoint coverage remains separate

The pd score is D3(x)=max_(j>=0)[3*v2(T^j(x)+1)-2j]; pd means
the maximum is attained at j=0. For every L>=2, the two positive
integers 2^L and 2^L*(2^(2L+1)-1) share their first L parity digits,
all zero. The first is pd: before reaching1 the depth is zero,
and on the 1,2 cycle the score is at most3-2L<=0.
The second reaches depth2L+1 at time L, giving a strictly positive
score3*(2L+1)-2L and defeating pd at time zero. Thus no prescribed
finite parity length classifies pd globally. This is not a Div-H2
counterexample. It leaves the actual return/excursion bridge and
L11082's joint affine cofactor/weight/endpoint estimate open.
