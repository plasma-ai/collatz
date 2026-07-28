# Stewart crossover diagnostic

Parsed source-code rungs: 4; W=200000; demand `ceil(log2 W)=18` bits.

| rung | D | sign minima / z_max | formal max RHS over C sweep |
|---|---:|---|---:|
| (5,3) | 5 | +:1/2, -:1/2 | 0.848665 |
| (8,5) | 13 | +:1/3, -:1/3 | 0.001865 |
| (19,12) | 7153 | +:1/12, -:11/9 | 1.796111 |
| (27,17) | 5077565 | +:13/18, -:73/16 | 1.718345 |
| (46,29) | 1738366812781 | not computed (prose-only rung) | 1.769376 |
| (65,41) | 420491770248316829 | not computed (prose-only rung) | 1.828618 |
| (84,53) | 40432553845953101497907 | not computed (prose-only rung) | 1.875865 |
| (149,94) | 6658797337875234031939788887132653648015943 | not computed (prose-only rung) | 2.012300 |

The C=0 row is a deliberately optimistic formal diagnostic although Stewart's theorem states C>0. Values with D<=25 are also outside n>25.

At the live source-code rungs, the largest valid swept integer consequence is one digit, while the W=200000 demand is 18 bits. The unknown effective constant prevents a certified numerical application; the published theorem contributes only asymptotic digit-complexity repulsion, not the required anchored window bound.
