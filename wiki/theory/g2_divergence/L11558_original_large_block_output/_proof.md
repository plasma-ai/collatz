---
name: theory/g2_divergence/L11558_original_large_block_output/_proof
title: "A paid dyadic output for the 2187 over 2048 language"
desc: "Complete author argument with ordinary guards and original-source scope."
tags: []
sources: []
created: 2026-10-29T16:00:00Z
updated: 2026-10-29T16:00:00Z
---

# A paid dyadic output for the 2187 over 2048 language

***

For the positive shortcut map T(x)=(3x+1)/2 on odd x and x/2 on
even x, put d(x)=v2(x+1), J9(x)=(x+1)^9/2^(8d(x)), and
D(x)=sup_(h>=0)(3d(T^h x)-2h). A source is paid when its ORIGINAL J9 is smaller.
All clocks and gains in this argument start at the stated positive integers.
S denotes the divergent positive ordinary starts with cofinally bounded D.
Author-recorded proof; no independent verification or whole-target conclusion.

Let C=11110111000, E=11110110100. The common multiplier is2187/2048,
with shifted deposits2224,2352. The exact dyadic graph

    K(Z)=(Z-4272)/64

has outputs

    C -> 00111101110, deposit9313,
    E -> 01101100111, deposit9315.

Both input words force Z=48 mod64, and the next input word does so again;
endpoint integrality forces the output words. For Z>4336 the graph source is
positive. The only positive first-block inputs with Z<=4336 are native
1647,2031,3695,4079. Each exits this alphabet at its second block, checked
exactly; none can be a whole input.

Take as the fixed original source the graph source after its two initial
halvings in case C or one halving in case E. Then

    M_C=(Z-4080)/256,    d(m_C)=4,
    M_E=(Z-4208)/128,    d(m_E)=2,
    d(n)=4.

Prices are respectively less than2^(-72) and2^(-47) times J9(n).
The two complete output words have odd runs at most four, including seams,
so the SAME source has whole D<=12. Positive block growth transfers divergence.
Thus no complete J9 minimum in S has this whole original input language.
Again this does not exclude all positive realizers, because the output changes
the language. The block deposit series is bounded by9315/139 at the raw graph
origin, with the finite initial source halvings explicitly retained.
In particular C_m=2^(-r) C_raw for r=2 or1, so
C_m-(m+1)<=(9315/139-(2^r-1))/2^r. At paired clocks
t=11j, s=t-r, the exact ORIGINAL gain ratio is P_t/Q_s=2^(-r).
The gain script checks these ratios and the complete original partial deposit
sums at560 guarded block cuts on the eight retained originals.

Eight long positive finite originals replay the graph, original prices and
literal words. The evidence also checks the four small exclusions. As above,
finite traces alone are not the whole-language hypothesis.

The signed native residual is602565/65536 on each edge. The two quinary
residuals are161502465/65536 and162742785/65536. All are nonzero; the displayed conjugacy residuals vanish for the
specified positive ternary map.

The [[research/g2_original_source_carry/forced_outputs/evidence/_index|local exact evidence]] replays the
integer guards, prices and finite obligations. Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/g2_original_source_carry/forced_outputs/evidence/main.py
```

The [[research/g2_original_source_carry/forced_outputs/_index|whole-source sketch]] identifies the missing arbitrary-H2
acquisition and same-source infinite continuation. Finite evidence does not
discharge those hypotheses.
