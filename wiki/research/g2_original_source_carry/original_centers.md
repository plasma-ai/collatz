---
name: research/g2_original_source_carry/original_centers
title: Original centers with full binary and real guards
desc: Exact pullbacks expose the paid contact quotient and a local versus original height tradeoff without changing either positive source.
tags: []
sources: []
created: 2026-10-27T23:40:00Z
updated: 2026-10-27T23:40:00Z
---

# Original centers with full binary and real guards

***

All results here are author-recorded, tier 0. They concern auxiliary
negative rational centers of one fixed positive input and the actual
deposit of one fixed positive output. No center is substituted for an
original source, and no infinite supplier is proved.

## The exact coordinates now available

Write $x_t=(3^kn+A_t)/2^t$, $P_t=3^k/2^t$, and
$\beta_t=A_t/3^k$. For a primitive local center $-u/v$ matching
$x_t$ modulo $2^K$, the
[[theory/g2_divergence/L4680_original_center_transport/_index|exact original transport]]
retains

$$
c=\min(k,v_3(x_tv+u)),\quad
U=\frac{2^tu+A_tv}{3^c},\quad V=3^{k-c}v,\quad
h=\frac{x_tv+u}{2^K3^c},\quad nV+U=2^{t+K}h.
$$

The original center is $-U/V$. The full sign guard through $t+K$ is
$u>\rho v$, where $\rho=P_t(\beta_{t+K}-\beta_t)$.
With $C=(1+\beta_{t+K})/(n+\beta_{t+K})$ and $M=2^{t+K}$,

$$
H_{\rm original}=CMh+
\frac{(n-1)2^t(u-\rho v)}{3^c(n+\beta_{t+K})}.
$$

This separates the integer contact quotient, the entire ternary
cancellation and a nonnegative whole-word sign surplus. The formula
holds for the actual original, not a newly realized positive cylinder.

For the fixed pair $m=(43n-21221)/64$, let
$y_t+1=(3^{O_m(t)}(m+1)+E_t)/2^t$. The original-shadow center is
instead $\chi_t=-U/V+E_t/((43/64)3^{O_m(t)})$. It need not be
negative. Its exact residual is
$q_0-\chi_t=(q_t-\xi_t)/P_t$, with $q_0=21157/43$.

## The literal six-burst pair

The original pair and complete actual words are retained in the
[[theory/g2_divergence/L4678_fixed_formula_shadow_bursts/evidence/_index|fixed-formula evidence]].
The six chosen local centers are displayed in the
[[research/g2_original_source_carry/center_accounting|center account]].
Their primitive pullbacks have the following data. Height columns are
approximate base-two logarithms; all checks use exact integers or rationals.

| Clock | K | Cancelled threes c | Original denominator v3 | Original height bits |
| --- | --- | --- | --- | --- |
| 36 | 32 | 1 | 28 | 60.628 |
| 99 | 32 | 0 | 73 | 133.123 |
| 158 | 48 | 1 | 113 | 203.672 |
| 253 | 64 | 0 | 182 | 320.266 |
| 460 | 112 | 0 | 341 | 594.308 |
| 665 | 80 | 1 | 464 | 770.725 |

All six compensated pullbacks $\chi_t$ are positive, as are the ten
selected pullbacks of the two raised-margin fixtures. Negative local
sign therefore cannot be passed through the compensated inverse word.
Among the 57 eligible starts of the six-burst pair, successive bare
pullbacks have 30 negative, 18 zero and 8 positive differences. The five
nonzero adjacent residuals between the displayed six centers have
binary valuations $32,33,50,64,113$; divisibility alone gives no
favorable real sign.

Nor does a negative local center remain negative through its matched
word. At clock 99 the center $-3747/67099$ becomes
$27929/67099>0$ after its next actual odd step. The centers starting
at 158,253,460,665 first become positive at 205,275,468,705,
respectively. The first center stays negative through its 32-bit word.
These are counterexamples to an omitted sign guard, not failures of
the binary congruences.

A conductor-aware repair was tested: choose a matching original
center below $-\beta_t$ and propagate it forward. All six repaired
centers have original denominator valuation zero at three. Their
approximate original-height logarithms are
$39.183,68.688,105.882,160.224,287.193,374.789$, while local-height
logarithms rise to $46.209,82.765,126.058,194.382,365.429,444.046$.
This repairs the original conductor and the sign at the chosen cut;
it is not itself a whole-future sign or local-height estimate.

## Two repaired optimizations and their exact limits

[[theory/g2_divergence/L4681_guarded_original_center_height/_index|The whole-word original-height optimum]]
is explicit once $2^L\ge2n^2$: maximize the positive odd
$V<2^L/(n+\beta_L)$ and set $U=2^L-nV$. Its normalized logarithm
$\log_2H^*_L-L$ has bounded total variation. All intermediate real
signs and the first $L$ actual parities are retained. The leading
term still contains the full matched precision $L=t+K$, so this
particular telescoping charge supplies no negative cost for the
output-run length $K$.

Separately, uniformly bounded real local centers always exist.
[[theory/g2_divergence/L4682_compensated_center_variation/_index|Their bare pullbacks have finite real variation on a divergent input]],
but finite variation after the output deposit is included is equivalent
to divergence of that same output original. This is already a missing
source comparison, and even that conclusion supplies no H2 condition.

The joint identity is stronger than either separate minimization. An
original budget $H_{\rm original}<2CM$ forces $h=1$. For each
$0\le c\le k$, the least local height comes from the largest odd
$v<2^K3^c/(x_t+\rho)$, omitting multiples of three when $c>0$.
This finite search covers every center under that strict budget.
It was compared with 252 independent small primitive-center searches.

The six early bursts cannot have $h=1$: each has $t+K<\log_2n$,
whereas $nV+U\ge n+1$. Their selected centers have contact-quotient
logarithms between about 2063 and 2097. Thus those finite burst
examples do not test the late small-quotient regime of a fixed original.

Three later probes keep the same 2072-bit original. The specified $K$
values are input contact precisions, **not observed output bursts**;
no continued price floor is asserted at these clocks.

| Cut | K | Least local height bits at h=1 | Least local height bits with original height below 2CM | Cancelled threes for the latter |
| --- | --- | --- | --- | --- |
| 4152 | 1 | 462.570 | 466.853 | 586 of 1608 |
| 4184 | 32 | 446.974 | 456.083 | 545 of 1619 |
| 4224 | 112 | 432.899 | 439.052 | 460 of 1636 |

Independent whole-word negative-center replays through precisions
4153,4216,4336 have optimal original-height logarithms approximately
$3692.320,3775.674,3933.966$. Their adjacent original-center
differences have exactly the earlier contact valuation. Extra binary
precision is not forced by full negativity.

## Scope of local precision arguments

[[theory/g2_divergence/L4685_local_negative_center_height/_index|The local positive-shadow height estimate]]
has matching upper and lower bounds only when the precision is large
relative to both primitive shadow coordinates. The family
$q=2^K+1$ has least negative-center height exactly $2^K$, although
$K-\log_2q$ tends to zero. The unqualified excess equivalence is false.

The retained fixed-template preload is not an unbounded positive-excess
family either: its primitive shadow is
$q=(2112\,3^{j+5}-301)/43$, with $j\ge4K+10$. Its numerator is
greater than $2^{11}3^{j+5}$, so
$K-\log_2H(q)<K-11-(j+5)\log_2 3$ tends to minus infinity.
Its earlier all-parameter preload charge remains valid.

The open dynamic question is a joint accumulated estimate for $h$,
$c$ and the sign surplus, correlated with actual output-even deposits
and the global original ancestor floor. It must deliver the complete
interval or return-gap hypothesis of the conditional consumer. The
pointwise tests above neither prove nor refute such an estimate.
The [[theory/g2_divergence/L4680_original_center_transport/evidence/_index|shared evidence]]
reconstructs every displayed fixture and replays the native signed
and quinary cycles. The pure height identities exclude neither control;
the infinite completion step uses positive ternary integer arithmetic.
