---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/balanced_auxiliaries/prime_rows
title: "Prime-certified rows and the missing weighted height bound"
desc: "Odd-prime Hankel indices remove qualitative nonvanishing from one-row supply but do not bound its original-source price."
tags: []
sources: []
created: 2026-10-28T20:30:00Z
updated: 2026-10-28T20:30:00Z
---

# Prime-certified rows and the missing weighted height bound

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/balanced_auxiliaries/_index|..]]

***

[[theory/g2_divergence/L4797_prime_certified_auxiliaries/_index|L4797]] supplies
unbounded degrees $h$ with a primitive integer pair $(A,B)$, order at least
$2h+1$, and $A_h\not\equiv0\pmod p$, whenever the binary sequence is not
eventually periodic and $p\mid a$, $p\nmid bM$. For every ordinary source,

$$
J=Ma^hA(b/a)+ay_0a^hB(b/a)\equiv Mb^hA_h\not\equiv0\pmod p.
$$

The full proof uses principal Hankel determinants over $\mathbb F_p$ and
then the primitive integer cofactor vector. It retains every content factor.
The three literal targets all permit $p=3$. This is a certificate for each
selected row, requiring neither a second independent row, a positive real
approximant nor extra future digits beyond its certified formal order.
Reduction of an arbitrary 2-adic state modulo this odd prime would be invalid;
ordinary integrality is used here explicitly.

## A failed sign repair

Binary digits do not force the real normal approximant to be positive. For
prefix 000101100 the unique coprime degree-four order-nine pair is

$$
A=-X^3+2X^4,\qquad B=-1+2X+X^2-X^3-3X^4.
$$

At $x=128/243$ the integer evaluations are $27262976$ and $-160919697$.
This word and an actual next zero macro are realized by one positive ordinary
literal original

$$
u_0=24263879777070687485095,\qquad
y_0=77509615954531362799616\equiv106\pmod{115}.
$$

Here $36y_0=115(u_0+1)+136$. The evidence checks all 70 parity bits and
all normalized endpoints. The original value is a nonzero multiple of
$128^9$ and is unpaid. This refutes a finite-prefix positivity lemma; it
is not an infinite GE_bin counterexample. The degree-two prefix 01011,
$A=X-X^2$, $B=1-X-X^2$, already has negative values at $8/9$ and
$2048/2187$. L4797 avoids this sign requirement altogether.

## Exact remaining inequality

At a selected row's actual order $\ell$, the original-state estimate must give

$$
\xi r^{h+1}|B(b/a)|+c\|B\|_1<b^{\ell-h-1},
\quad \xi=y_0+(M/a)F_0(b/a),\quad c=M/(a-b).
$$

If this holds, L4796 and the prime certificate contradict each other at the
same original source. The estimate is open. A nonzero finite-field determinant
has no quantitative bound on its lifted integer cofactors. Additional order
and primitive content may help, but cannot be discarded from the price.

For a finite prefix, the sufficient source cap obtained from $\xi\le y_0+c$ is

$$
y_0<\frac{b^{\ell-h-1}-c\|B\|_1}
{r^{h+1}|B(b/a)|}-c,
$$

when the numerator and denominator are positive. It is a sufficient cap for
this particular bound, not an upper bound on every possible cancellation.
The exact evaluation and all source powers remain even if the cap is large.

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/evidence/filtered/_index|finite replay]] selects principal Hankel indices modulo 3,
lifts the kernels over $\mathbb Z$ and checks all prices:

| source or code | selected rows through degree 128 | within the held original 128-digit prefix |
| --- | ---: | ---: |
| Thue-Morse | 50 | 29 |
| LCG seed 1 | 86 | 44 |
| actual complete-digit T1 source 1 | 88 | not a power-prefix comparison |
| actual finite GE_bin source, degree at most 7 | 7 | not a power-prefix comparison |

The actual finite GE_bin normalized source is
2608289966896035103518189240573311 and has 18 allowed digits. All actual
source values are nonzero, are divisible by their forced moduli, and remain
unpaid. Each added literal target has three selected rows through degree
three for an ordinary guarded source with code 01101001, again unpaid.

Generated Thue-Morse/LCG digits beyond the held 128-digit source are explicitly
formal calibration. They are not asserted to be later digits of that original.
The finite LCG generator is not an infinite nonperiodicity premise. The
original source $y_0>3^N$ is never replaced by a small modular realizer.

For comparison the unselected rank-one tests at degrees 8,16,32,48,64,96,128
have sufficient source-cap bit lengths 50/51,90/89,179/160,279/232,366/294,
566/419,743/530 for Thue-Morse/LCG. The later degrees are likewise formal
calibration. The native complete-digit source supplies certified nonzero
rows at unbounded orders too, so a successful height argument must use
additional sparse arithmetic unavailable to that control.

The next input is a weighted height estimate on these prime-selected indices
for one hypothetical sparse ordinary path. This refines the quantitative
question; it does not prove the universal supplier, and gives no independent
strict-keystone ruling relative to L528.
