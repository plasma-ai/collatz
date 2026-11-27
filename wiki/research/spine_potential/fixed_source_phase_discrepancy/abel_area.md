---
name: research/spine_potential/fixed_source_phase_discrepancy/abel_area
desc: "The renormalized dyadic potential leads to an open Abel bound, with an exact selected-cut phase identity and a stronger area conjecture."
tags: []
sources: []
created: 2026-10-27T08:41:12Z
updated: 2026-10-27T11:35:28Z
---

# research/spine_potential/fixed_source_phase_discrepancy/abel_area

***

Use $x_u=T^u(m)$, $o_u=\#\{v<u:x_v\text{ odd}\}$,
$\lambda_u=3^{o_u}/2^u$, $s_u=\log\lambda_u$,
$\sigma=\min\{u\ge1:\lambda_u<1\}$ and $a_m(u)=1_{\sigma>u}$.
Set $a=\log(3/2)$, $b=\log2$, and $d=(b-a)/2>0$.
Whenever a live height is multiplied by $a_m(u)=0$, define that term as
zero. The source $m$ is fixed throughout.

## The missing estimate

[[theory/models_computation/pair_trace/L7751_negative_carry_potential/_index|L7751 supplies the fair lifetime $V$, its bounds, and the terminal-atom decomposition]].
For $0<\zeta<1$, put

$$
A_m(\zeta)=(1-\zeta)\sum_{u\ge0}\zeta^u a_m(u)V(s_u),\qquad
B_m(\zeta)=(1-\zeta)\sum_{u\ge0}\zeta^u a_m(u)s_u.
$$

The fair stopped-drift calculation gives

$$
\frac{B_m(\zeta)}d\le A_m(\zeta)
\le\frac{B_m(\zeta)+b}d. \tag{1}
$$

The unconditional bound $s_u\le au$ on live prefixes gives
$B_m(\zeta)\le a\zeta/(1-\zeta)$. Thus the renormalized potential
$\widetilde U_r$ of L7751 is $O((1-r/2)^{-2})$ for $r<2$.
The missing one-power improvement is

$$
\sup_{0<\zeta<1} B_m(\zeta)<\infty
\quad\text{for every fixed ordinary positive integer }m. \tag{AB}
$$

By (1) and L7751's formula, (AB) is equivalent to a source-dependent
bound $\widetilde U_r(m)=O_m((1-r/2)^{-1})$ as $r\uparrow2$.
Finite $\sigma(m)$ makes (AB) immediate. Conversely the proof of
[[theory/models_computation/pair_trace/L6001_coefficient_stopping_divergence_bridge/_index|L6001, using L6000, gives $\lambda_u\to\infty$ for an infinite coefficient survivor]].
Then $s_u\to\infty$. For any $R$, all sufficiently late heights exceed
$R$, so the liminf of their nonnegative Abel means is at least $R$.
This contradicts (AB). Consequently, under those author-recorded premises,
(AB) is equivalent to coefficient extinction, and therefore to L529.

The [[theory/models_computation/pair_trace/L7756_logarithmic_abel_consumer/_index|quantitative escape consumer]]
allows a weaker upper estimate: logarithmic growth with any coefficient
less than $40/39$ suffices. The
[[research/spine_potential/fixed_source_phase_discrepancy/factorial_supplier|open factorial supplier]]
would furnish coefficient one. Thus boundedness in (AB) remains a sufficient
equivalent obligation, but is not the only sufficient scale to attack.

The elementary extended Abel-mean argument also appears in the final
Abel-sum remark of
[[theory/g2_divergence/gf/L172_rational_genfun_periodicity/_proof|L172's proof]].
The new open input here is its actual coefficient-height bound, not a
general Abel theorem.

## Exact phase identity with both boundaries

Let $q<K=\min(H,\sigma(m))$ be any original-source cut. Write

$$
B_{[q,K]}(\zeta)=(1-\zeta)
       \sum_{u=q}^{K-1}\zeta^{u-q}s_u.
$$

Since
$s_{u+1}-s_u=-(\log3/2)(-1)^{x_u}-d$,
finite summation by parts gives

$$
\begin{aligned}
B_{[q,K]}(\zeta)={}&s_q
-\frac{\zeta\log3}{2}\sum_{u=q}^{K-1}\zeta^{u-q}(-1)^{x_u}\\
&-d\zeta\frac{1-\zeta^{K-q}}{1-\zeta}
-\zeta^{K-q}s_K. \tag{2}
\end{aligned}
$$

The terminal height is negative at a dip and cannot be dropped with a
surviving-terminal sign. The initial height also remains. Every sign is
the exact original-source character

$$
(-1)^{x_u}
=\exp\!\left(\frac{2\pi i(3^{o_u}m+B_u)}{2^{u+1}}\right).
$$

Exact rational coefficients of $\log2$ and $\log3$ verify (2) for
$m=27,31$, $\zeta=31/32$, and the original $I_{16}$ cuts:
$(q_{27},q_{31})=(10,8)$ at $H=22$ and $(11,8)$ at $H=55$.
The retained checker also exercises a coefficient dip in the terminal term.
No common cut replaces these separate cuts.

## A stronger, falsifiable budget

The open
[[theory/models_computation/pair_trace/L7753_coefficient_area_budget/_index|coefficient-area assertion]]
is

$$
\sum_{u=0}^{H-1}s_u\le H\log(m+1),
\qquad 1\le H\le\sigma(m). \tag{AREA}
$$

It is exactly the integer inequality
$3^{\sum_{u<H}o_u}\le2^{H(H-1)/2}(m+1)^H$.
Extend the live sequence by zero after killing. Its prefix averages would
all be bounded by $\log(m+1)$, including horizons after a finite dip.
For any nonnegative sequence $t_u$,

$$
(1-\zeta)\sum_{u\ge0}\zeta^ut_u
=(1-\zeta)^2\sum_{H\ge1}H\zeta^{H-1}
 \left(\frac1H\sum_{u<H}t_u\right).
$$

The coefficients on the right sum to one. Hence (AREA) would imply (AB)
with constant $\log(m+1)$. The explicit source envelope imposes additional
quantitative content; no converse from qualitative extinction is asserted.

The
[[theory/models_computation/pair_trace/L7754_coefficient_area_through_64/_index|universal finite result]]
covers every positive source through $H=64$. Additional exact checks
cover every prefix through $\sigma$ for $m\in(16,32]$ and
$3,7,703,10087,63728127$. Among these tests the largest ratio of mean
height to $\log(m+1)$ is approximately $0.77014097$, at $m=27,H=54$;
the integer exponents there are $\sum o_u=1029$ and
$H(H-1)/2=1431$. The decimals illustrate the margins; all verdicts use
integer arithmetic.

The precise open link is an upper estimate on the ordered signed sum in
(2), or a proof/refutation of AREA or its factorial relaxation, using the
actual adjacent carry recurrence and the same ordinary positive integer.
The [[research/spine_potential/fixed_source_phase_discrepancy/valuation_corrector|run-valuation identity]]
retains the exact signed payment in this question. A height-only estimate,
a local monotone center, and a fair optional-stopping argument do not
supply it; the
[[research/spine_potential/fixed_source_phase_discrepancy/repairs|tested failures]]
explain those gaps.
