---
name: theory/g0_cycles/L8693_virtual_repeat_obstructions/_proof
desc: "Exact rational virtual orbits exclude two specified repeat and recovery architectures for all repeat counts."
created: 2026-10-28T19:04:57Z
updated: 2026-10-28T19:04:57Z
---

# theory/g0_cycles/L8693_virtual_repeat_obstructions/_proof

Words are temporal and $T_e(x)=(3x+1)/2^e$ with $e\geq1$.
The normalized rational map uses the full dyadic valuation of $3x+1$.
If an odd rational with odd denominator is followed by a positive-exponent
literal path ending in a closed literal cycle, that path must use these
full valuations. An overdivision creates a dyadic denominator which no
later step can remove. An underdivision leaves an even value; the next
positive division creates a dyadic denominator. A closed literal cycle
has odd denominator and odd numerators throughout, so neither is possible.

## Pure fours from the two-run chart

$P_4$ fixes $x_4=-6593/2465$, and $h_2(x_4)=-407/85$. The exact normalized
rational trajectory from this value has preperiod 12, then a cycle
of least length 56 and exponent sum 100. The evidence reconstructs
all values with rational arithmetic, checks first repetition and
distinctness, and hence certifies these finite orbit facts.

If the stated entry and repeat existed, evaluation at $x_4$ would place
$g(x_4)=T_A(-407/85)$ on that cycle. The preceding observation makes
both literal words follow the normalized orbit. The nonempty repeat
would have length $56t$ and exponent sum $100t$ for some $t\geq1$.
Comparison of affine slopes instead forces $|V|=8m$ and $\sum V=12m$.
Since $56\cdot12\ne100\cdot8$, this is impossible.

## Recovering E4 through pure twos

$P_2$ fixes $x_2=737/295$. At this value $E_4(x_2)=43/45$ and
$K(x_2)=31/5$. The exact normalized orbit first reaches $31/5$ after
seven steps and exponent sum ten. Its cycle is
$31/5\to49/5\to19/5\to31/5$, with exponents $(1,3,1)$.
Consequently every arrival has

$$5|W|-3\sum W=5.$$

But the slope ratio $K'/E_4'=27/4$ forces any identity through $r$ twos
to have length $6r+3$ and sum $10r+2$, for which the same quantity is
nine. This is impossible for every $r\geq0$.

These are architecture obstructions, not exclusions of source cycles.
Different actual successors escape the second obstruction, as the
[[theory/g0_cycles/L8692_variable_padding_fold/_index|mixed recoveries through 2003 and 002003]]
demonstrate. Other starting charts, mixed four-successors, and a chart
chosen from the whole source word remain outside both statements.
