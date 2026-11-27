---
name: research/g2_original_source_carry/reset_retention/valuation
title: A valuation consumer beyond finite state sets
desc: Bounded count range and binary valuation of a primitive shifted carry transfer complete depth, while bounded count range separately transfers divergence.
tags: []
sources: []
created: 2026-10-29T13:31:21Z
updated: 2026-10-29T13:31:21Z
---

# A valuation consumer beyond finite state sets

***

This is the proof of
[[theory/g2_divergence/L4873_half_source_valuation_locking/_index|L4873's half-source consumer]]
applied to the odd rational slopes of the cofactor banks. It is not a
new all-time supplier. Let $x$ be the source and $y$ the input, at fixed
relative clocks. Their actual state is $y=ax+b$, with
$a=a_03^e>0$, $e=O_y-O_x$. Write $a=p/q$ in lowest terms and assume
$p,q$ are odd. The primitive shifted carry

$$
c=q(y+1)-p(x+1)=q(b+1-a)
$$

is an integer. Suppose on the **whole tail** $e$ has span at most $E$
and each nonzero $c$ has $v_2(c)\le H$.

During a source odd run $e$ is nonincreasing, and at most $E$ input
even steps occur. They separate at most $E+1$ common odd segments.
On such a segment $p,q$ stay fixed and $c'=3c/2$. If $c\ne0$, its
binary valuation drops by one on each step; integrality bounds the
segment length by $H$. Thus an odd run of length greater than

$$
M=(E+1)H+E
$$

reaches $c=0$ within its first $M$ steps. Since $p,q$ are odd,
$c=0$ makes the input odd whenever the source is odd and preserves
that locking relation; the remaining odd-run lengths are equal.

At a run starting $u-t$ steps after any cut $t$, with length $L>M$,
lock at $u+\delta$, $\delta\le M$. Then

$$
D(y_t)\ge3(L-\delta)-2(u+\delta-t)
=3L-2(u-t)-5\delta.
$$

Shorter runs cost at most $3M\le5M+D(y_t)$.
Taking the supremum over every future starting clock gives

$$
D(x_t)\le D(y_t)+5M.                              \tag{1}
$$

Real carry magnitudes and the number of affine states may be unbounded.
Only the stated binary valuation and count range are used. Bounds
observed on a finite prefix do not establish (1) for the whole tail.

## Divergence from bounded count range

Suppose $y_t\to\infty$ and the positive ordinary source $x$ is bounded.
It is eventually periodic. Its positive cycle, of length $\ell$ with
$o$ odd letters, satisfies $(2^\ell-3^o)x=C$ with $C>0$.
Hence $3^o/2^\ell<1$.

Put $W_t=y_t/a_t$. The exact native recurrence is

$$
W_{t+1}=(3^i/2)W_t+j/(2a_{t+1}),
$$

where $i,j$ are source/input parity. Bounded count range bounds $a_t$
above and away from zero. Across each source cycle the recurrence has
a multiplier below one and bounded nonnegative forcing. It bounds
$W$, hence $y$, a contradiction. Finally an ordinary deterministic
positive orbit which does not tend to infinity visits a finite set
infinitely often, repeats a value and is bounded. Thus the source
diverges. Together with (1) this is a conditional same-source supplier.

This positive-cycle step fails for the signed control: its cycle through
$5$ has homogeneous multiplier $9/8$. A quinary positive cycle does
contract, but no all-time count or valuation supplier for a divergent
quinary pair is supplied. Native control cycles are retained in the evidence.

## Exact failure point of the proposed repair

At a mixed reset $y=(5/9)(x+1)$ and along a source odd/input even
excursion, $c=3^{j+2}$ is odd, but the count defect drops once at each
step. L11555 permits arbitrary excursion length with a finite ancestor
floor and finite whole credit. Valuation control alone therefore fails.
The [enlarged-bank test](retention.md) also defeats the proposed
finite-floor count span $E\le2d(n)$ on every one of thirty-nine originals.
An original-dependent **whole** count and valuation bound under complete
minimality remains unknown, as does the paired-even alternative when
count is unbounded.
