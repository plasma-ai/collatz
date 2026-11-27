---
name: theory/g0_cycles/L8679_critical_return_fold/_proof
desc: "The actual three-state return grammar folds with one common affine map, for every amount of loop padding."
created: 2026-10-28T11:35:00Z
updated: 2026-10-28T11:35:00Z
---

# theory/g0_cycles/L8679_critical_return_fold/_proof

At the common matched state $Y=2X+1$, the actual return maps are
$L(X)=(3X+1)/2$ and $R_A(X)=(27X+25)/128$. Their matched physical
paths are displayed in L8677; the scalar row $R_A$ is not asserted
to be a literal three-step itinerary of $X$ without relabeling.

Put $h(X)=(11X+2)/9=(11/9)(X+1)-1$. Direct calculation gives

$$hL=T_1h,\qquad hR_A=T_{(2,3,2)}h,$$

where $T_e(y)=(3y+1)/2^e$ and a word is applied in temporal order.
Indeed $T_{(2,3,2)}(y)=(27y+53)/128$, with
$53=9+3\cdot2^2+2^5$. The same chart joins every return and loop,
and the target length is exactly $k$. For $X\ge1$,
$h(X)\ge13/9>1$. Apply
[[theory/g0_cycles/L8678_localized_return_descent/_index|L8678's
closed localization argument]] to obtain ordinary integrality and
strict period descent.

One can also see integrality directly. For integer anchors put
$U=(X+1)/2$. An $R_A$ return sends
$U$ to $9(3U+7)/128$, whose ternary valuation is exactly two,
and a loop sends $U$ to $3U/2$. Closure through an $R_A$ forces
$9\mid U$ at every anchor. Then $v=(X+1)/18$ is a positive integer
and $h(X)=22v-1$. This explains why the ordinary source, the literal
unit and the actual closed matching matter.

The varying separations $1,4,3$ give odd forcing parts $3,17,9$.
This result therefore covers a class outside the common-odd-part
hypothesis of L8670. It does not prove that every source has this grammar.
