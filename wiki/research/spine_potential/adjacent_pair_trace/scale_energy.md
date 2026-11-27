---
name: research/spine_potential/adjacent_pair_trace/scale_energy
desc: "The scale-summed trace criterion, failure of every positive diagonal gradient norm on arbitrary profiles, and the remaining signed forcing estimate."
tags: []
sources: []
created: 2026-10-24T13:40:09Z
updated: 2026-10-24T15:03:39Z
---

# research/spine_potential/adjacent_pair_trace/scale_energy

***

These are author-recorded arguments. The target remains universal positive
Collatz convergence, and no bound on its actual late parity trace is proved.
The attempted step is to control the mixed-scale term in
[[research/spine_potential/adjacent_pair_trace/quadratic_trace|the whole-conjecture
quadratic sketch]] by summing positive spatial energies over all scales.
The generic diagonal operator estimate needed by that attempt is false for
every choice of positive weights. A discounted nonlocal repair is available,
but its estimate does not supply the required time cancellation.

## One summable energy retains every integer

Write T(n)=n/2 for even n and T(n)=(3n+1)/2 for odd n. Let A_H(n)
count odd entries in the first H shortcut steps, and put

```text
d_H(n)=A_H(n)-A_H(n+1).
```

Fix arbitrary real weights w_n>0 with W=sum_(n>=1) w_n<infinity. Define

```text
Q_w(H)=sum_(n>=1) w_n d_H(n)^2.
```

For this one fixed weight sequence, the following criterion is equivalent
to the conjecture:

```text
[GAP WQ] liminf_(H->infinity) Q_w(H)/H^2=0.       (WQ)
```

To prove the forward implication, suppose b is the least positive start
never reaching 1. Its good neighbor is b-1. Every endpoint of b is an
integer at least 3, so an odd step multiplies it by at most 5/3 and an
even step by 1/2. With tau=log(2)/log(10/3)>1/2,

```text
A_H(b)>=tau H-log(b/3)/log(10/3),
A_H(b-1)=H/2+O_b(1).
```

Consequently liminf Q_w(H)/H^2>=w_(b-1)(tau-1/2)^2>0, contradicting
(WQ). This uses the least bad positive integer and its fixed original
neighbor, with no density or random-prefix hypothesis.

Conversely, convergence makes d_H(n) bounded in H for each fixed n,
since both starts eventually enter the cycle 1,2. Also |d_H(n)|<=H.
The summable majorant w_n permits dominated convergence, giving
Q_w(H)/H^2->0. Thus (WQ) is equivalent to the annular criterion and to
the full conjecture. It is not a weaker keystone. The proposed advantage
was an operator estimate on a single norm, rather than control of an
unbounded family of annuli; the estimate below shows why a generic
diagonal norm cannot provide that advantage.

## The generic diagonal estimate fails for every weight

For an arbitrary real profile f on the positive integers, let

```text
E_w(f)=sum_(n>=1) w_n [f(n)-f(n+1)]^2,
(Kf)(n)=f(T(n)).
```

There is no finite constant C such that

```text
E_w(Kf)<=C E_w(f)                              (DB)
```

holds for every bounded finite-energy profile f. This conclusion needs
only that each w_n is positive and finite; their summability is not needed
for this version.

Here is a finite-block proof, uniform over all such weights. Fix an integer
L>=1, put I={2L,2L+1,...,3L}, and for each j in I set f_j(x)=1_(x>j).
Its only jump is at the edge j, so E_w(f_j)=w_j. For every n,j in I,
T(n) and T(n+1) lie on opposite sides of this jump. Indeed, if n=2m,

```text
T(n)=m<=2L<=j,
T(n+1)=3m+2>=3L+2>j.
```

If n=2m+1, the same inequalities hold with the two endpoints exchanged:
T(n)=3m+2>=3L+2>j and T(n+1)=m+1<=2L<=j. Therefore

```text
E_w(Kf_j)>=sum_(n in I) w_n=:B_L>0.
```

If (DB) held, summing its inequalities over all j in I would give

```text
(L+1) B_L<=C sum_(j in I) w_j=C B_L,
```

so C>=L+1 for every L, which is impossible. Each output energy in this
test is finite: beyond n=2j every positive T(n) is greater than j, so
the output profile is eventually constant.

For summable positive weights the obstruction also holds if the proposed
inequality is restricted to finitely supported f. Replace f_j by
f_(j,R)=1_(j<x<=R), with R beyond every T(n) and T(n+1) for n in I.
Its input energy is w_j+w_R, while the same output lower bound B_L
holds. Summability implies w_R->0. Letting R tend to infinity in the
summed inequality again gives C>=L+1.

Thus changing a power weight to an irregular scalar weight, even one
depending on valuations, cannot repair (DB). The issue is the large
spatial separation of the two branch images, not a bad exponent in a
particular norm. A fixed finite verified initial interval does not remove
the obstruction because I can be arbitrarily high.

The proof does **not** refute (WQ), nor an estimate applying only to the
actual profiles A_H. The threshold tests are arbitrary profiles, not
asserted Collatz odd-count profiles. Cross terms, additional state variables,
and inequalities exploiting the particular forcing are outside (DB).

The same block proof works for 3x-1: its upper endpoint is 3m+1,
still greater than 3L. It also works for 5x+1, whose upper endpoint is
5m+3. This is an obstruction to a shared operator ansatz, with no sign
distinction or conclusion about those maps' integer dynamics.

## The signed recurrence retains the missing information

For d(n)=f(n)-f(n+1), define a linear operator B by finite sums:

```text
(Bd)(1)=-d(1),
(Bd)(2m)=sum_(j=m)^(3m+1) d(j),
(Bd)(2m+1)=-sum_(j=m+1)^(3m+1) d(j),   m>=1.    (GR)
```

Telescoping proves D(Kf)=B(Df), where Df(n)=f(n)-f(n+1).
For q(n)=n mod 2 let e(n)=q(n)-q(n+1)=(-1)^(n+1). The exact actual
recursion is therefore

```text
d_0=0,
d_(H+1)=e+B d_H,
d_H=sum_(t=0)^(H-1) B^t e.                     (FORCE)
```

The two rows in each block cancel exactly:

```text
(Bd)(2m)+(Bd)(2m+1)=d(m),
d_(H+1)(2m)+d_(H+1)(2m+1)=d_H(m).              (PAIR)
```

More generally, for r>=0, m>=1 and H>=r,

```text
sum_(j=0)^(2^r-1) d_H(2^r m+j)=d_(H-r)(m).     (DYAD)
```

For H<r the left side is zero, and at H=r the right side is d_0(m)=0.
The direct proof is to telescope the left side to
A_H(2^r m)-A_H(2^r(m+1)); its endpoints have r initial even steps.
This is an all-time identity on fixed positive integers.
It is stronger information than a triangle inequality on each row of B,
but gives no bound on the opposing signs within a block.

In these coordinates the remaining estimate is exactly

```text
[GAP SF]
liminf_(H->infinity) H^(-2)
  sum_(n>=1) w_n [sum_(t<H) (B^t e)(n)]^2=0.    (SF)
```

This is (WQ), not another input known to be weaker. The potential tool is
a signed estimate on the cyclic subspace generated by this specific e,
or a coercive nonlocal form which preserves the row cancellation in (PAIR).
No such estimate or form is constructed here. In particular, the block
proof of (DB)'s failure cannot be used as a proof that every estimate on
this much smaller family fails.

## A discounted nonlocal repair and its exact loss

There is a general way to make K bounded which also shows why merely
constructing a new norm is insufficient. For lambda>1 put

```text
D_lambda(f)=sum_(r>=0) lambda^(-r) E_w(K^r f).
```

For bounded f this is finite, since E_w(K^r f)<=4W||f||_infinity^2.
It is a positive quadratic form on pairs of actual iterates and satisfies

```text
E_w(f)<=D_lambda(f),
D_lambda(Kf)=lambda[D_lambda(f)-E_w(f)].         (NL)
```

Thus sqrt(D_lambda) has operator factor at most sqrt(lambda). This
construction works for every map on a countable set. It does not supply
an integer-specific contraction.

For the actual parity q, E_w(K^r q)<=W. The triangle inequality for
the quadratic seminorm gives only

```text
D_lambda(q)<=W lambda/(lambda-1),
Q_w(H)<=D_lambda(A_H)
 <=H^2 lambda^(H-1) D_lambda(q)
 <=W H^2 lambda^H/(lambda-1).                   (LOSS)
```

At lambda=1+1/H this upper bound is of order H^3, worse than the
elementary Q_w(H)<=W H^2. At fixed lambda it grows exponentially.
It therefore fails precisely at the subquadratic assertion (SF).

Nor can one simply set lambda=1: even assuming convergence, q need not
have finite D_1. The positive starts 1 and 2 stay in opposite phases of
the cycle, so E_w(K^r q)>=w_1 for every r and D_1(q)=infinity.
Replacing q by its two-step centered observable

```text
h(n)=q(n)+q(T(n))-1
    =1_(n=3 mod 4)-1_(n=0 mod 4)
```

removes this cycle-phase example, but leaves an unproved summability
or cancellation estimate for the actual two-step trajectories. Pointwise
eventual vanishing of h along every positive orbit would already require
excluding a bad orbit, whose odd frequency is separated from 1/2.
Discount removal has not discharged that task.

## Arithmetic repair boundary and post-mortem

An inverse-Haar estimate is a different statement from (SF). For example,
the shortcut inverse operator

```text
(L_p g)(x)=2^(-p)g(2x)
 +(3/2)^p 1_(x=2 mod 3) g((2x-1)/3)
```

on the 3-adic integers has Haar L1 norm factor
(1+3^(p-1))/2^p<1 for 1<p<2. The change of variables on the residue
class has measure factor 1/3; strict concavity of log(2^p-1) and equality
at p=1,2 prove the displayed inequality. This average statement
does not provide a point-evaluation estimate at all positive integers.

The already retained
[[theory/g0_cycles/L901_inverse_transfer_potential_obstruction/_index|finite
residue and pole obstruction]] concerns an odd inverse-transfer ansatz,
not (DB). The
[[theory/g0_cycles/L937_haar_green_branch_concentration/_index|Haar Green
concentration and dense rational poles]] explain why continuity or an
almost-everywhere bound cannot silently bridge to integer values. In
contrast,
[[theory/g0_cycles/L902_positive_inverse_green_potential/_index|the positive
integer Green construction]] is finite at each positive odd integer but
has no uniform improvement below its stated critical factor. These results
retain their author standing and their own operator conventions. None is
used as a theorem excluding all possible corrections of (SF).

The attempted generic spatial contraction is false, and the discounted
nonlocal repair loses the required time power. The full target has not
advanced beyond its open signed trace estimate. The learning is specific:
no positive scalar reweighting can repair the generic nearest-neighbor
operator bound, and a nonlocal norm must do more than a discounted
transport construction. A retry needs an explicit inequality for the
forced sums in (FORCE), or a nonlocal form with both pointwise coercivity
and controlled cost as the discount is removed. No credible global
supplier of those properties is currently constructed. A larger finite
energy census does not provide one.

The retained 3x-1 and 5x+1 unequal-frequency cycles still force quadratic
growth on a fixed finite set, as proved in the linked quadratic sketch.
Any successful bound for 3x+1 must use arithmetic beyond the identities
shared with those controls and must keep the high bits of each original
integer fixed.


## Abel averaging and the point-evaluation gap

A separate time average makes the failure of a Haar-to-integer transfer
explicit. Write $q(n)=n\bmod2$ and, for $0<r<1$, put

$$a_r(n)=(1-r)\sum_{t\geq0}r^t(q(T^t(n))-1/2).$$

The absolutely convergent series satisfies

$$(I-rK)a_r=(1-r)(q-1/2).$$

Under Haar measure on the 2-adic integers, the parity-residue bijection
makes the parity bits independent fair bits. Orthogonality therefore gives

$$\|a_r\|_{L^2(\mathrm{Haar})}^2=\frac{1-r}{4(1+r)}.$$

This norm tends to zero. It does not bound evaluation at a fixed positive
integer. Conditional expectation on the first $k$ input bits retains just
the first $k$ terms, whereas the actual endpoint has the exact remainder

$$a_r(n)=(1-r)\sum_{t<k}r^t(q(T^t(n))-1/2)
             +r^k a_r(T^k(n)).$$

Making the remainder uniformly small requires $k$ larger than the
averaging scale $(1-r)^{-1}$. The retained finite sum is then the actual
long parity average whose bound is missing. Holding $k$ fixed and using
Haar conditional expectation replaces that unknown remainder by its mean.

This failure can be stated as an exact whole-conjecture criterion. For any
fixed positive summable weights $w_n$, universal convergence is equivalent to

$$\liminf_{r\uparrow1}\sum_{n\geq1}w_n a_r(n)^2=0.$$

If all starts converge, $a_r(n)\to0$ pointwise, and $|a_r(n)|\leq1/2$
permits dominated convergence. If $b$ is a bad positive start, its frequency
bound $A_H(b)\geq\tau H-C_b$, with $\tau>1/2$ as above, gives by summation
of the counting function

$$a_r(b)=(1-r)^2\sum_{H\geq1}r^{H-1}A_H(b)-1/2
       \geq\tau-1/2-C_b(1-r).$$

The term with weight $w_b>0$ prevents the required limit inferior from
being zero. Thus the atomic norm criterion is equivalent to the target,
not a weaker estimate supplied by the resolvent identity.

The $3x-1$ control has the same Haar calculation and the same first-bit
conditional identity. Its shortcut cycle $5\to7\to10\to5$ has odd frequency
$2/3$, so $a_r(5)\to1/6$. This directly refutes the inference from the Haar
norm to every positive integer evaluation. A useful repair would need an
arithmetic point-evaluation estimate; no such estimate is constructed here.
The two-step centered observable also has zero average on the trivial
$3x+1$ cycle, but has mean $1/3$ on this control cycle, so centering alone
does not repair that inference.
