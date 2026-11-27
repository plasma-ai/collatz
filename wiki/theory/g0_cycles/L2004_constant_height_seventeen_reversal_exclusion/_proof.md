---
name: theory/g0_cycles/L2004_constant_height_seventeen_reversal_exclusion/_proof
desc: "The phase-bound consumer: an analytic all-tail cutoff and exact finite exhaustion."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T00:00:00Z
---

# theory/g0_cycles/L2004_constant_height_seventeen_reversal_exclusion/_proof

***

Use the source and run conventions of
[[theory/g0_cycles/L2003_constant_height_phase_bounds/_index|L2003's phase-bound theorem]].
Put $\kappa=a/t$, $\Lambda=2^a/3^t$ and

$$\Omega=\log_2(1+2^{-H})+\log_2(t/3)+\log_2\frac{\Lambda}{\Lambda-1}.$$

For $\kappa<2$, discard the strengthening $F\ge1$ in that theorem.
Its two consequences are

$$\gamma=(\kappa-1)\Omega-(2-\kappa)H>0,                         \tag{2}$$

$$a<\frac{\gamma}{\kappa-1}\left(\sum_{j=1}^r\kappa^j-r\right)
+r(2H+\Omega).                                                  \tag{3}$$

## Reducing all small reversal counts to one rational inequality

Every positive odd integer below 37 reaches 1 by the exact trajectories
checked in the evidence. A nontrivial positive integer cycle consequently
has every value at least 37. The cycle product identity gives

$$\log_2 3<\kappa\le\log_2(112/37)<8/5,$$

where the last strict inequality is the integer comparison
$112^5<2^8 37^5$. Nonzero half-height excludes the trivial cycle.

For fixed $\kappa,H,\Omega$
satisfying (2), the right side of (3) increases with $r$. It increases
with $\kappa$ as well: its nonconstant product is

$$
\left(\Omega-H\frac{2-\kappa}{\kappa-1}\right)
\sum_{j=1}^r(\kappa^j-1),
$$

with two positive increasing factors. Thus set $r=17,\bar\kappa=8/5$ and

$$P=\sum_{j=1}^{17}(8/5)^j,\qquad Q=34-\frac23(P-17)<0.$$

For every source in the claim, (2)--(3) require

$$\Omega>70/3,\qquad a<P\Omega+35Q.                            \tag{4}$$

## The entire tail

[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328's all-denominator bound]]
gives $\eta=a-t\log_2 3>1/(360t^{133/10})$. Since $\ln2>2/3$ and
$e^x-1>x$ for $x>0$,

$$
\frac{\Lambda}{\Lambda-1}
=1+\frac1{e^{\eta\ln2}-1}<541t^{133/10}.
$$

For $H\ge35$ this implies $\Omega<(143/10)\log_2t+8$.
At $T=2^{21}$ exact rational arithmetic checks

$$\frac32T>P\left(\frac{143}{10}\,21+8\right).$$

The function $t/((143/10)\log_2t+8)$ increases for $t\ge T$:
its derivative has the sign of
$(143/10)\log_2t+8-(143/10)/\ln2$, positive there using $\ln2>2/3$.
Because $a>(3/2)t$ and $Q<0$, (4) is impossible for every $t\ge T$.
This is an all-tail argument, not a numerical check at finitely many tail
points.

## Every remaining period

For $1\le t<T$, an integer $a$ larger than $\lceil t\log_2 3\rceil$
has $\Lambda>2$ and hence $\Omega<21$, contradicting (4).
The evidence therefore checks just that ceiling at every $t$.

For $1\le x\le3$ put $z=(x-1)/(x+1)$. The finite positive series

$$
2\sum_{j=0}^{N-1}\frac{z^{2j+1}}{2j+1}
<\ln x<
2\sum_{j=0}^{N-1}\frac{z^{2j+1}}{2j+1}
+\frac{2z^{2N+1}}{(2N+1)(1-z^2)}
$$

gives rational intervals (with equality at $x=1$ understood).
At $N=150$ these enclose $\log_2 3$ inside one dyadic interval of width
$2^{-128}$. The program checks that this interval fixes the ceiling
separately at each of the 2,097,151 values of $t$; it fails on ambiguity.
Let $\eta_-$ be the resulting positive rational lower bound on $\eta$.
Using $\ln2>69/100$ and $H\ge35$ gives

$$
2^\Omega<X=
\frac{(2^{35}+1)t}{3\cdot2^{35}}
\left(1+\frac{100}{69\eta_-}\right).
$$

If $n$ is the floor of $\max(70/3,(a-35Q)/P)$, the exact comparison
$X\le2^n$ contradicts (4). Only $(t,a)=(14936,23673),(15601,24727)$
survive this coarse comparison. For each, the same rational series
encloses $\log_2X$ from above, and substitution of its actual rational
$\kappa=a/t$ into (3) excludes it. The coefficient of $H$ in (3), after
collecting terms, is checked negative, so $H=35$ covers every larger
height. No finite pair remains.

The program `certified_r17.py`, run through the shared evidence entry
point's `--section bounds`, performs exactly these obligations with
integers and fractions, including under `python -O`.

## Scope

Forcing one is used in the imported phase bound and in the basin-derived slope bound.
At forcing $d>0$ the sum bound gains $\log_2d$, and the same numerical
conclusion is not asserted. The negative $3x+1$ controls fail positivity;
the $3x-1$ controls change the sign of the forcing; multiplier 5 changes
the logarithm and all source recurrences. The theorem has no implication
for unbounded $r$ or varying height magnitudes.
