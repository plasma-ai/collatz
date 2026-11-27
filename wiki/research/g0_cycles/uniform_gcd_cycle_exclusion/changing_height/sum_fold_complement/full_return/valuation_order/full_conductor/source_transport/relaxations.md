---
name: research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/relaxations
desc: "A positive-weight joint-valuation obstruction and the exact failure of the primitive-sum radius relaxation."
tags: []
sources: []
created: 2026-10-27T08:30:00Z
updated: 2026-10-27T08:30:00Z
---

# research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/relaxations

***

## Joint valuations do not by themselves control the source radius

Consider the cyclic flag array with four copies and eight high slots,

```text
00100100 11011101 01110010 11101111
```

It has nineteen reversals. Give stretches 0,3,6 the weights $199/600$ and the other five weights $1/1000$. These weights are positive and sum to one. For each cut and pair of rows, add the forward stretch weights through the first differing flag to the backward weights strictly before the last differing flag. Exact enumeration gives maximum demand $251/750$. Since

$$\frac{251}{750}<\frac{11}{30}<\frac{\log(3/2)}{\log3},\qquad 3^{19}>2^{30},$$

the common-radius joint valuation relaxation is feasible. It remains feasible when all length weights are multiplied by $99/100$, because $251/750<(99/100)(11/30)$. This is a counterexample to that combinatorial relaxation, not an actual word, conductor or ordinary cycle.

An actual positive rational word realizing the same flag array has $H=40$, four copies of a sum word of length $547$ and total $867$, with blocks $1^{m-1},41$ for

$$m=(68,68,69,68,69,68,69,68).$$

Its original word is primitive and its minimum normalized sum exceeds $362$. All high-cut radii are below $2^{50}$, while every two-stretch total is at least $216$. Thus every cut fails the necessary ordinary spacing inequality. Its complete sum denominator has 862 bits and its difference denominator has 3469 bits. It passes neither actual plane, so it is not an SC sample or a counterexample to the target.

[[theory/g0_cycles/L2347_ten_high_letter_repeated_sum_exclusion/_index|The local transport theorem]] rejects every ordinary realization of this pattern by retaining where local forcing is transported. Its reset envelope is additional information absent from the feasible weight relaxation.

## The primitive-sum unit relaxation still loses the actual difference plane

At actual reversal cuts, let $R_i=c z_i$, $G=3^t/2^a$, and use the exact envelope of L2347 with totals normalized by $a$. The ordinary unit satisfies

$$v_i=\frac{g(z_i+W_i/c)}{2\,2^{A_i}}
<\frac{gR_i}{c\,2^{A_i}}.$$

Thus $v_i\ge1$ implies

$$E_i<T_i+\epsilon_A,\qquad
\epsilon_A=\frac{\log_2(rg/[c(1-G)])}{a}.$$

This inequality is necessary for the full source; it is not equivalent to its actual $q_M$ cancellation. Apply it to the same [[theory/g0_cycles/L2340_rational_normalized_unit_ceiling/_index|guarded primitive H42 rational source]]. There $r=2^{127}-1$, $g=35$, $c=2^{42}-1$, block lengths are 71 or 72, and totals are 113 or 114. Exactly,

$$rg/c>2^{89},\qquad (3/2)^{71}>2^{41}.$$

The local term makes $T_i>41/a$, and $\epsilon_A>89/a$, whereas $E_i\le114/a$. Hence every relaxed inequality holds with margin greater than $16/a$. The near-critical return factor is not even needed for this lower bound.

The source still fails actual difference cancellation modulo 79: its held closure gives $0=43$, with $M=0$, $D=16$ and $c=7$ modulo 79. It also fails the actual sum plane. The relaxed size argument is decided; the difference-conditioned version remains unknown. Reopening this link needs a restriction retaining the full $q_M$ cancellation, not merely either coarse gcd guard or positivity of the normalized units.

## Controls

For $p\ge3,f>0$, local forcing obeys $\kappa_i<f(p/2)^{m_i}/(p-2)$. The $3x+f$ controls retain $f$ in the radius error and in $b<n\log_2(3+f)$; the forcing-one fringe does not apply. For $5x+1$, the rational coefficient bounds $3/8$ and $8/5$ fail. Positive $3x-1$ cycles fail the positive-forcing, $G<1$ premises. Negative $3x+1$ cycles fail positive source phases. The literal cycles through 5 and 17 for $3x-1$, through 13 and 17 for $5x+1$, and the negative controls are checked directly. Their primitive length and exponent total are coprime, so an even-even exclusion does not address them. The local $(213,35)\mapsto(5,53)$ transition retains its exact valuations and has no closed-sum premise.
