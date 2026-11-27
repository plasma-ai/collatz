---
name: theory/models_computation/source_elimination/L5489_unconditional_shadow_closure/_refutation
desc: "An actual equality-valuation exit makes the fixed companion smaller than the source before the original rank falls."
tags: []
sources: []
created: 2026-10-27T02:20:00Z
updated: 2026-10-27T02:20:00Z
---

# theory/models_computation/source_elimination/L5489_unconditional_shadow_closure/_refutation

***

For [[theory/models_computation/source_elimination/L5489_unconditional_shadow_closure/_index|the universal dominance assertion]],
take the single positive original and its companion

    n=2098057969659=2^21*1000432-5,
    m=1573543477247=(3n+11)/4,
    rho(n)=2098057969660,       rho(m)=1049028984832.

The source has the stated literal prefix. At clocks 26/16 the two odd
checkpoints satisfy X=256Z+895, with source odd index 17 and companion
odd index 16. All subsequent pairs below preserve that index offset:

| Source / companion clocks | Source Z | Companion X | Exact relation |
| --- | --- | --- | --- |
| 51 / 49 | 46615636652777 | 46615636652785 | X=Z+8 |
| 53 / 51 | 34961727489583 | 34961727489589 | X=Z+6 |
| 54 / 56 | 52442591234375 | 3277661952149 | X=(Z+9)/16 |
| 55 / 62 | 78663886851563 | 153640404007 | X=(Z+21)/512 |
| 139 / 180 | 8758702119869 | 1 | X=(Z+37390902339)/2^43 |

The ordinary source rank first falls at clock 154. Its next odd
checkpoint, number 98, is at clock 156. In particular the source has
not paid at clock 54, whereas its matched companion at 56 is strictly
smaller. This already contradicts the statement. At matched odd
indices 89/88, clocks 139/180, the companion is 1 and the source is
still unpaid. The latter is not a comparison at equal ordinary clocks;
no claim is made that the source remains unpaid through clock 180.

The exact obstruction occurs at X=Z+6. The source's next odd gap is
g=1. With Z'=(3Z+1)/2, the companion becomes

    X'=(Z'+9)/2^b,       b=v2(Z'+9)=4.

The alternative g=2 would give X'=2Z'+9 and re-enter a critical
integer state, but it is not this original's binary guard. Choosing it
would silently change the source.

The [retained exact input](../../../../research/models_computation/recursive_source_guards/evidence/assets/fractional_shadow_exit.json)
lists every odd value and gap on both checked orbit segments. The
research evidence recomputes these transitions, the original parity
prefix, the paired offsets, and the first ordinary rank drop. This is
a finite counterexample to the displayed universal assertion, not an
experiment offered as an asymptotic conclusion.
