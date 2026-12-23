---
name: theory/models_computation/tao_power_rate/L14195_dispersion_for_the_odd_floor_test/evidence
desc: |
  Exact checks of both exponents and 530 scaled interval masses
  with a uniform substitute for the real tail. Two intervals
  are clipped at the upper endpoint of the tail.
tags: []
sources: []
created: 2026-12-22T22:25:39Z
updated: 2026-12-22T22:31:10Z
---

# theory/models_computation/tao_power_rate/L14195_dispersion_for_the_odd_floor_test/evidence

[[theory/models_computation/tao_power_rate/L14195_dispersion_for_the_odd_floor_test/_index|..]]

[[theory/models_computation/tao_power_rate/L14195_dispersion_for_the_odd_floor_test/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14195_dispersion_for_the_odd_floor_test/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14195_dispersion_for_the_odd_floor_test/evidence/main.py --quick
~~~

Allow a few seconds in the repository environment. Both modes
use exact integers and fractions with no input files. They check
the arithmetic of both exponents, the entropy comparisons and
$2(6/7)^5<1$.

For [[theory/models_computation/tao_power_rate/L14195_dispersion_for_the_odd_floor_test/_proof|the change of variables in (2)]],
keep $H_m\le12$ and substitute an independent uniform variable
on $(0,B)$ for the restarted real series. Keep the original
prefix probabilities without renormalizing. In the direct
calculation enumerate the partial sums $H_1<\cdots<H_m=h$
and write the prefix as $a/2^h$. Intersect
$$
 \left(\frac a{2^h},\frac{a+3^m B}{2^h}\right)
 \quad\text{with}\quad (y,y+w_m h_m(y))
$$
for positive odd floors $y\equiv 2^{-h}a\bmod 3^m$. Multiply
the length by $(7/2)^m/(3^m B)$. In the inverse calculation start
at each positive odd $x<B$, run $m$ odd returns, reverse the
gaps and use $\min(h_m(y),(B-x)/\lambda_m(x))/B$.

The positive masses must agree individually by partial sums and
floor. Both calculations evaluate $g(\log_2 v)$ as $u+2/u-2$
with $u$ the rescaling of $v$ by a power of two into $[1,2)$.
For five gaps of two ending at one, $u=256/243$ in the second
term. The scaled masses are $(7/8)^5/2$ at $B=2$ and
$(256/243+243/128-1)/512$ at $B=512$.

| $m$ | Positive masses at $B=2$ | Positive masses at $B=512$ |
| ---: | ---: | ---: |
| 5 | 1 | 207 |
| 6 | 1 | 158 |
| 7 | 0 | 105 |
| 8 | 0 | 58 |

Full mode checks all rows. Quick mode checks the first row.
Only $x=1$ at $B=2$ for $m=5,6$ gives clipping.

This finite substitution does not evaluate the actual density
or the original probabilities. No positive start missing one
is known. The check tests no instance of the limiting law on a
miss. The [[theory/g2_divergence/L14098_fewer_images_by_changing_pair_order/evidence/_index|three integer vector bounds for L14098]]
have their own full verification procedure. Neither mode here
checks those bounds or the asymptotic argument.
