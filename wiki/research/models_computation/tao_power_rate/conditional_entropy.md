---
name: research/models_computation/tao_power_rate/conditional_entropy
title: "Exact-size entropy and the actual composition field"
desc: "Exact-size digit entropy gives a positive equivalent mixing interface; coherent posterior packets and tilted composition fibers isolate the remaining actual-law estimate."
tags: []
sources: []
created: '2026-10-24T22:56:41Z'
updated: '2026-10-24T22:56:41Z'
---

# Exact-size entropy and the actual composition field

***

The target remains a power upper bound for the logarithmic density of
positive odd starts whose Syracuse minimum exceeds $K$.
The [[theory/models_computation/tao_power_rate/L1174_exact_size_entropy/_index|exact-size entropy interface]]
is equivalent to the joint Fourier hypothesis (H) at the level of
existence of a positive exponential rate. It provides a positive
conditional-information problem; it does not weaken that hypothesis.
The relation of either formulation to the strength of the density target
is unknown.

## End-to-end sketch

Use the [[theory/models_computation/tao_power_rate/notation|joint law]]
$\nu_n=\mathcal L(X_n,A_n)$, with independent geometric letters and
all logarithms in nats. Let $P$ uniformly lift the lower residue at
each exact size. Put

$$D_n^A=D_{\rm KL}(\nu_n\Vert P\nu_n),\qquad
 V_n^A=\mathbb E|z(\mathcal L(D\mid L,A_n))|^2,$$

where $D,L$ are the top and lower ternary digits and
$z(q)=\sum_dq_de^{2\pi id/3}$.

1. **Open input:** prove $D_n^A\leq Ce^{-cn}$. A sufficient stronger version is [[theory/models_computation/tao_power_rate/L1177_composition_window_balance/_index|uniform exponential fine balance on a linear composition window above the entropy threshold]].
2. **Held conditional transfer:** L1174 gives (H). It also proves the converse implication at some possibly different positive rate.
3. **Held conditional density argument:** [[theory/models_computation/tao_power_rate/L1150_twisted_mixing_power_density/_index|L1150]] passes from (H) through twisted oscillation, supported Gaussian renewal, finite integer CRT transport, and summation of power errors to the target.

All these new deductions have author standing. The open input is not a
theorem, and no independent review or Lean construction is retained.
The [[research/models_computation/tao_power_rate/tree_and_pinning|unmarked-path and tree mechanisms]]
remain alternative suppliers; the entropy reformulation does not
discharge their common-frequency lower-tail gap.

## What the information identities establish

For an independent $m$-letter head $w$,

$$D_{k+m}^A=D_k^A-I(w;D\mid L,A_{k+m}). \tag{1}$$

The untwisted quantity
$\delta_n=\log3-H(D\mid L)$ obeys the same formula without size, and
$D_n^A=\delta_n+I(D;A_n\mid L)$.
A sufficient fixed-block estimate is

$$I(w;D\mid L,A_{k+m})\geq cD_k^A
 \quad(k\geq k_0) \tag{JC}$$

for fixed $m,c>0$. It is not proved necessary for exponential decay.

For $J_n=\|\nu_n-P\nu_n\|_1$ and $M_n$ the supremum over size twists
of finest oscillation,

$$\frac12J_n^2\leq D_n^A\leq2J_n,\qquad
 \frac13V_n^A\leq D_n^A\leq2V_n^A,$$

$$M_n\leq J_n\leq(Rn+1)M_n+C_Re^{-c_Rn}\quad(R>2). \tag{2}$$

Thus exact size costs only a polynomial number of Fourier-inversion
slices and an exponential tail. The ternary density ratios are bounded
by three. Global density spikes and
[[theory/models_computation/tao_power_rate/L1159_stationary_collision_growth/_index|the failure of finite global L2 density]]
do not invalidate these conditional comparisons.

Tao's positive white-point estimate extends to the size twist because
conditioning on the pair sums fixes that phase. L1174 gives the
polynomial head separation explicitly, so $D_n^A,J_n,M_n,V_n^A$
are all superpolynomially small. A finite profile resembling $1/n$
cannot be their asymptotic behavior.

Posterior entropy is an average, not a pointwise assertion.
For the full three-adic observation $X$,
$H(w_m\mid X)=m\log(4/3)$; even a pointwise Shannon lower bound would
not control posterior collisions. The law
$(1-\varepsilon,\varepsilon/M,\ldots,\varepsilon/M)$ has arbitrarily
large Shannon entropy while its collision probability stays near one.

## Why the generic contraction fails

With $\pi_w$ the actual posterior and $z_w$ the transported tail
coefficient, retaining the orientation when $A_w$ is odd gives

$$V_k^A-V_{k+m}^A
 =\frac12\mathbb E\sum_{w,v}\pi_w\pi_v|z_w-z_v|^2. \tag{3}$$

The KL loss in (1) is at least one third of this variance.
An off-diagonal bound alone is insufficient: two identical
$q=(2/3,1/6,1/6)$ components of weight $1/2$ satisfy a half-energy
off-diagonal bound but lose no variance.

More decisively,
[[theory/models_computation/tao_power_rate/L1175_positive_posterior_packets/_index|positive dyadic packets]]
preserve the actual lower-residue and exact-size marginal and hence
every relevant head posterior, while their output/input fine-KL ratio
tends to one for every fixed head length. Their distance in total
variation to the actual law even tends to zero.
A uniform Poincare or entropy contraction over arbitrary compatible
positive fine fields is false.

This eliminates positivity, posterior width, and a fixed neighborhood
as sufficient repairs. It does not refute (JC) for the particular
field generated by the original geometric word process. A successful
repair must quantify its actual history or exclude concentration in
all sufficiently coherent packets.

The real self-similar analogy is motivation only: no reduction from
this countable three-adic system to a real Fourier-decay theorem is
used as a premise.

## The entropy threshold and a more specific repair

Let $d_{n,h}$ be the top-digit KL conditional on $A_n=h$.
The conditional word is a uniform positive composition. Geometric
tilting changes the height distribution but leaves every $d_{n,h}$
unchanged. At mean $s>1$, the tilted letter entropy is

$$\mathfrak h(s)=s\log s-(s-1)\log(s-1).$$

The tilted average digit KL is at least $\log3-\mathfrak h(s)$.
Define $s_*\in(1,2)$ by $\mathfrak h(s_*)=\log3$.
[[theory/models_computation/tao_power_rate/L1176_entropy_rate_ceiling/_index|The change-of-measure argument]]
proves that any original entropy exponent must satisfy

$$r\leq I(s_*),\qquad I(s)=s\log2-\mathfrak h(s),\qquad
 I(s_*)=0.0393926772052\ldots. \tag{4}$$

In particular (JC) requires $c\leq1-e^{-mI(s_*)}$.
The large finite gains cannot persist as the same eventual gain.

Low-height fibers therefore have a real entropy obstruction.
The open window estimate asks for $s_*<s_0<2<R$ and
$d_{n,h}\leq Ce^{-\kappa n}$ for $s_0n\leq h\leq Rn$.
The excluded height tails are exponentially rare under the original
law; this would prove the needed average bound.
A lower edge strictly below $s_*$ would be false, by tilting to a
mean between it and $s_*$.

The [[theory/models_computation/tao_power_rate/L1177_composition_window_balance/recursion|exact Pascal recurrence]]
has an explicit information loss:

$$d_{n,h}=\frac{h-n}{h-1}d_{n,h-1}
 +\frac{n-1}{h-1}d_{n-1,h-1}-I(B;D\mid L,A_n=h). \tag{5}$$

Its phase form keeps one integer $u$ and the boundary data:

$$\psi_{n,h}(u)=\frac{h-n}{h-1}\psi_{n,h-1}(u)
 +\frac{n-1}{h-1}e(-u2^{h-1}/3^n)\psi_{n-1,h-1}(u).$$

The missing arithmetic estimate is on the actual branch fields in
(5). Dropping the loss gives only the deterministic boundary bound;
assuming random relative phases is unsupported.
Height monotonicity is also false:
$d_{2,7}=0$ but $d_{2,8}=(2/7)\log(9/8)>0$.
The above-threshold window remains open.

## Finite tests and what they decide

The [[research/models_computation/tao_power_rate/evidence/entropy/_index|retained evidence entry point]]
recomputes all counts and diagnostics. Integer composition counts are
exact; entropy and Fourier outputs below are floating approximations,
not certificates of rates.

| $n$ | $D_n^A$, retaining $h\leq80$ | $d_{n,2n}$ | Fraction at $h\leq\lfloor s_*n\rfloor$ |
| --- | --- | --- | --- |
| 8 | 0.235233285305 | 0.090867836353 | 0.731521 |
| 10 | 0.192147029770 | 0.056961482998 | 0.669715 |
| 12 | 0.160539391417 | 0.034661711138 | 0.615666 |
| 14 | 0.135925504399 | 0.020517225529 | 0.567146 |

The omitted original entropy at level 14 is at most about
$3.524\cdot10^{-10}$. The floor affects the fractions, whose
monotonicity is not claimed. The central fibers decrease faster than
the total over this range. This supports testing the height split,
but gives no uniform bound above the entropy threshold.

At ambient level 12, with all heads of total height at most 30,
the untwisted normalized variance loss is distributed as follows.

| Head length $m$ | Tail length $k$ | Relative actual loss | Retained pair variance | Equal tail-context contribution |
| --- | --- | --- | --- | --- |
| 2 | 10 | 0.24649 | 0.006081325 | 0.000043309 |
| 3 | 9 | 0.35232 | 0.010112306 | 0.000125725 |
| 4 | 8 | 0.44941 | 0.015173638 | 0.000291203 |

More than 98 percent of each retained loss comes from distinct tail
contexts. This locates the finite gain; it does not bound it uniformly
in level. The equal-height exact-split contribution is zero for
$m=2,3$ and about $5.01\cdot10^{-13}$ for $m=4$.

There nevertheless are exact equal-multiplier split pairs at every
ambient level $n\geq2$. Put $r=2\cdot3^{n-2}$ and $h=r+2$.
The heads $(1,h-1)$ and $(h-1,1)$ have integral numerators
$2^{h-1}+3$ and $5$. Their difference is $2(2^r-1)$ and has
three-adic valuation $n-1$. They have the same multiplier and lower
output but different top digits. Their tiny weights $2^{-h}$ supply
no uniform gain. Absence claims require a head-height restriction;
even a bound $h\asymp2m$ does not bound all head numerators by $O(4^m)$
without additional prefix control.

The Haar packet calculation gives these output/input normalized
energy ratios:

| $m$ | $k=64$ | $k=128$ | $k=256$ |
| --- | --- | --- | --- |
| 1 | 0.93333 | 0.96667 | 0.98333 |
| 2 | 0.90851 | 0.95425 | 0.97713 |
| 4 | 0.87030 | 0.93513 | 0.96757 |

The analytic packet proof accounts for all head heights.
This finite table checks its Fourier bookkeeping only.

For the actual field $f_k=(\mu_k-P\mu_k)/(P\mu_k)$, weighted
projections give:

| $k$ | Energy fraction in all $\pm2^s$, $0\leq s\leq2k$ | Fraction in the coherent cosine/sine packet $k\leq s\leq\lfloor1.4k\rfloor$ |
| --- | --- | --- |
| 6 | 0.50366 | 0.29404 |
| 8 | 0.32415 | 0.19579 |
| 10 | 0.21040 | 0.12959 |
| 12 | 0.14494 | 0.09723 |

These tests use the actual weight $P\mu_k$, with squared norm $2V_k$,
rather than the global unweighted collision norm.
They show that the tested packets do not exhaust the actual field.
They do not control other cores, multiplicative orbits, or phase
patterns, so the remaining energy cannot be declared contractive.

## Next hard link and controls

The concrete next attempt is to use the actual Pascal boundary data to
bound the average information gain above $s_*$. A proposed inequality
must pass the exact height-monotonicity counterexample, the coherent
packets, and the low-entropy tilted laws before being used. A direct
count imbalance estimate is another formulation; no such uniform
estimate is supplied.

The stalled link is unknown, not refuted. The entropy reformulation
repairs false exclusions of exact size and normalized energy, while
the packet theorem rules out a specific generic supplier. It does
not prove a density rate or a permanent logarithmic window loss.

Negation preserves the entropy identities and packets, as required
by 3x-1. In base five the original letter entropy $\log4$ is below
$\log5$, giving $D_n^{A,(5)}\geq\log(5/4)$; the proposed mixing
conclusion fails at that control. Integrality for the density
conclusion enters L1150's positive-integer valuation cylinders,
finite inverse ancestors, CRT comparison and harmonic sums.
No single orbit conclusion follows. The stronger predecessor-density
bridge to convergence, with threshold $K=b-1$, remains separate and
unproved.
