---
name: theory/models_computation/tao_power_rate/L14206_higher_differences_of_the_signed_row/evidence
desc: |
  Exact checks of both period means, the last-pair identity
  and its two cutoff terms through 16 departures. Coefficient
  checks for the walk multiplier through five differences.
tags: []
sources: []
created: 2026-12-22T23:05:04Z
updated: 2026-12-22T23:13:04Z
---

# theory/models_computation/tao_power_rate/L14206_higher_differences_of_the_signed_row/evidence

[[theory/models_computation/tao_power_rate/L14206_higher_differences_of_the_signed_row/_index|..]]

[[theory/models_computation/tao_power_rate/L14206_higher_differences_of_the_signed_row/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14206_higher_differences_of_the_signed_row/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14206_higher_differences_of_the_signed_row/evidence/main.py --quick
~~~

Allow a few seconds in the repository environment. Both modes
use integers and exact fractions with no input files.

For [[theory/models_computation/tao_power_rate/L14206_higher_differences_of_the_signed_row/_proof|the identity (4) and the cutoffs before (5)]],
compute both $W^\pm$ from the actual shortcut words, clearing
the denominator $2^{2N-2}$. Compare their means with $\mp q$
and test (4) pointwise against the balance and final two parities.
Full mode uses every $1\le x\le4^N$ for $1\le N\le8$, or
87,380 addresses. Quick mode stops at $N=5$. On each row
sum the signed reciprocals directly through each cutoff
$X=1,2,7,16,31,64$. Compare with the base term, the signed
source through $(3X+1)/2$ and the two boundary sums.

For the multiplier in (9), compare the order $k$ forward
difference of $p_m(u)$ in steps of two with the coefficient
of $z^u$ in
$$
       \left(\frac{z+z^{-1}}2\right)^m
       \frac{(z-z^{-1})^{2k}}{4^k}.
$$
Clear $2^{m+2k}$. Use $0\le m\le31$, $0\le k\le5$ and
$|u|\le m+2k+2$ of the parity of $m$, giving 4,512 coefficients.
Quick mode uses $m\le7$, $k\le2$, giving 204.

The checks cover the finite algebra. They do not test the
residue estimates, the limit of the boundary sums, the uniform
Gaussian error or the passage to the law of tilted minima.
