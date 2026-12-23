---
name: theory/models_computation/tao_power_rate/L14193_two_inverse_tests_for_extra_cycles/evidence
desc: |
  Check both inverse codes on 3776 word and target pairs, including
  493 pairs with both endpoints odd. Check the tail and mean bounds
  and 41 distinct examples with a different odd step.
tags: []
sources: []
created: 2026-12-22T22:24:41Z
updated: 2026-12-22T22:30:36Z
---

# theory/models_computation/tao_power_rate/L14193_two_inverse_tests_for_extra_cycles/evidence

[[theory/models_computation/tao_power_rate/L14193_two_inverse_tests_for_extra_cycles/_index|..]]

[[theory/models_computation/tao_power_rate/L14193_two_inverse_tests_for_extra_cycles/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14193_two_inverse_tests_for_extra_cycles/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14193_two_inverse_tests_for_extra_cycles/evidence/main.py --quick
~~~

Allow a few seconds in the repository environment. Both runs
use integers and exact fractions with no input files. They check
the rational comparisons for the two tails, the mass and mean
bounds and the entropy estimate in
[[theory/models_computation/tao_power_rate/L14193_two_inverse_tests_for_extra_cycles/_proof|the proof of L14193]].

Both runs also test the altered odd branch $(3x+c)/2$ for
$2\le K\le17$ and $1\le d\le3$. With $P=\lceil K\log_2 3\rceil$
take the least positive inverse $a$ of $2^P-3^K$ modulo $6^d$.
Use $c=a(2^P-3^K)$ and $y=aA$ for the offset $A$ of the word
$1^{K-1}0^{P-K}1$. The 48 parameter choices give 41 distinct
pairs $(c,y)$. Check $y\equiv5\pmod6$, reverse division, all
departure bits, the least period and the lap product. Compare
the first $d$ bits with the original map on all classes modulo
$2^d$.

Full mode also takes every binary word of length $0\le t\le9$
at every target $3\le y\le79$. Compare the single congruence
with successive inverse steps, then compute the offset weight
and correction product from the positive forward path. The
resulting triples $(x,t,y)$ must agree exactly with all forward
visits from $1\le x\le79\cdot2^9$. The upper endpoint reaches
$79$ in nine halvings. For the odd pairs read the actual odd
gaps and check the real offset and the ternary test in reverse
gap order.

| Length | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | Total |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Retained | 77 | 102 | 136 | 180 | 239 | 318 | 423 | 562 | 746 | 993 | 3776 |
| Both endpoints odd | 39 | 13 | 17 | 22 | 30 | 38 | 51 | 66 | 91 | 126 | 493 |

There are $74995$ failed congruences in this range. The separate
checks at targets one and two give 65 and 90 retained pairs,
respectively. Neither target enters the table. Quick mode skips
this enumeration.

Every retained path in the table has distinct sites through
arrival and $D>20/29$. No extra cycle of the original map is
known. The checks cannot test the mean gaps on such a cycle.
The uniform mass estimates, distribution bound and summed
limits require the proof.
