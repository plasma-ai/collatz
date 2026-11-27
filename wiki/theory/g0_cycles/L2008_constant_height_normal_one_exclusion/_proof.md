---
name: theory/g0_cycles/L2008_constant_height_normal_one_exclusion/_proof
desc: "An integer crossing seed strictly decreases when every normal letter is one."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T00:00:00Z
---

# theory/g0_cycles/L2008_constant_height_normal_one_exclusion/_proof

***

Put $c=B-1$ and suppose the divisibility held. The fixed point is
$w_0=\rho_s/M$. Define $W_i=cw_i$. Every phase has odd numerator and
odd denominator: its rotated signed numerator has an odd first term and
even remaining terms. Starting with integral $W_0$, the recurrence has
denominator a power of two; the odd-denominator fact therefore propagates
ordinary integrality. Every $W_i$ is a nonzero odd integer, and

$$
2^{\alpha_i}W_{i+1}=\epsilon_i(3W_i-c).                       \tag{1}
$$

No numerator in (1) is zero. Outside $0<3W_i<c$, $3W_i-c$ has the
same sign as $W_i$; inside that interval it has the opposite sign.
Multiplying signs around the loop, its odd number of reversals forces
an odd number of crossings. Choose a positive odd seed $r$ with
$0<3r<c$. Such a seed requires $H\ge3$.

A reversal at this seed would divide the positive integer $c-3r<B$
by $2^\ell$ with $\ell>H$, producing a positive integer smaller than
one. Thus its first letter is normal, hence one, and its successor
is negative. Further normal steps stay negative until the next
reversal. Write this segment as $n-1$ normal letters one followed
by a reversal letter $\ell>H$. Its output $s$ is positive and odd,
and $n\ge2$. Iterating the affine recurrence gives

$$
3^n(c-r)=c2^n+2^{n-1+\ell}s.                                \tag{2}
$$

The right side has exact two-adic valuation $n$, since
$\ell\ge H+1\ge4$. Hence $n=v_2(c-r)<H$. As $c=2^H-1$,
also $n=v_2(r+1)$, so $r\ge2^n-1$. Equation (2) now implies

$$
0<s<\frac{3^nc}{2^{n+H}}<
\left(\frac32\right)^n\le2^n-1\le r.                         \tag{3}
$$

The middle comparison holds for $n=2$ and propagates by multiplying
by $3/2$, because $(3/2)(2^n-1)<2^{n+1}-1$.
Thus $s$ is another crossing seed, strictly smaller than $r$.
Following the closed loop repeatedly produces an infinite strictly
decreasing sequence of positive integers, a contradiction.

The ordinary integer inputs are $0<c-r<2^H$ and
$r\ge2^{v_2(r+1)}-1$. Neither is supplied by a two-adic loop.
At forcing $k$, $c$ becomes $k(B-1)$ and these height bounds fail.
For instance $H=2$, $k=59$, $\alpha=(1,1,3)$, $R=\{2\}$ has
the difference loop $57,-3,-93,57$ with difference forcing $177$.
Its full ordinary source has exponent word $(1,1,5,1,1,1)$ and
phases $589,913,1399,133,229,373$. The seed returns to itself.

For multiplier five the required comparison in (3) would use
$(5/2)^n\le2^n-1$, which is false. The positive-forcing, positive-source
setting also matters when comparing with negative cycles and $3x-1$.
The shared evidence records those controls and the first test allowing
one normal exponent two. That finite repair test proves no uniform
statement about normal defects.
