---
name: theory/g0_cycles/L8690_two_chart_grouped_fold/_proof
desc: "A joined two-chart fold covers every cyclic padding word over 0, 1, 5 and a larger common-chart group language."
created: 2026-10-28T19:04:57Z
updated: 2026-10-28T19:04:57Z
---

# theory/g0_cycles/L8690_two_chart_grouped_fold/_proof

Write $T_e(x)=(3x+1)/2^e$, with $e\geq1$. Words are read in temporal
order. Padding labels are nonnegative integers; a zero label is never a
literal exponent. Put

$$P_a(X)=\frac{3^{a+4}(X+1)+2^{a+1}}{2^{a+8}},$$

and let $\Phi_s$ apply the listed $P_a$ in temporal order. For a padding
word with $N$ labels and sum $A$, write $k=4N+A$ and $e=8N+A$.
The actual source hypothesis is one positive unit integer cycle, of least
odd period $2k$ and minimum at least five, with its actual matched
$R_B$ half traversal given by this word and with $N$ odd. The two physical
paths of an unpadded return are $(3,1,2,1)$ and $(1,2,1,5)$; they exchange
the low/high sheets, whose values are $X$ and $2X+1$.

A closed joined literal word of length $k$ and sum $e$, with a localized
anchor greater than one, gives the ordinary integer target by
[[theory/g0_cycles/L8678_localized_return_descent/_index|L8678's denominator-intersection argument]].
Its least odd period is at most $k<2k$. Thus it contradicts a source
chosen once to have globally least nontrivial odd period. This source
hypothesis is conditional; an arbitrary rational word does not supply it.


## Two compatible charts

Set $A_0(X)=(6574X-2189)/729$ and $B_0(X)=(3287X-1216)/729$.
Use $A_0$ after label zero, $B_0$ after label one or five. Each row below
is the exact identity $h_{\rm next}P_a=T_w h_{\rm previous}$.
The table abbreviates $A_0,B_0$ by A,B.

| Previous chart | Padding | Next chart | Literal word |
|---|---|---|---|
| A | 0 | A | $(2,3,1,2)$ |
| A | 1 | B | $(4,1,1,2,2)$ |
| A | 5 | B | $(3,3,1,2,1,1,1,1,1)$ |
| B | 0 | A | $(1,3,1,2)$ |
| B | 1 | B | $(3,1,1,2,2)$ |
| B | 5 | B | $(2,3,1,2,1,1,1,1,1)$ |

Each target has $a+4$ letters and sum $a+8+c_{\rm previous}-c_{\rm next}$,
where $c_A=1,c_B=0$. The clocks telescope. Both anchors exceed one
at $X=5$, and both charts have coefficients in $\mathbb Z[1/6]$.
Choosing the chart from the actual preceding label makes the final join
literal, including an all-zero cyclic word. The conditional descent
therefore follows.

## Additional groups at the same boundary value

The two-chart paths give $B_0$-to-$B_0$ folds for $0^r1,0^r5$ for every
$r\geq0$. The following additional identities have the same chart at
both ends and preserve each group's exact length and exponent sum.

| Source group | Literal target |
|---|---|
| $(2,0,0,0,0,1)$ | $(2,1,7,1,4,1,2,1,1,2,2,1,2,1,1,1,1,1,3,1,1,2,1,5,1,1,4)$ |
| $(2,0,0,0,0,2)$ | $(2,1,7,1,4,1,2,1,1,2,2,1,2,1,1,1,1,1,3,1,1,2,1,4,3,2,2,1)$ |
| $(2,1,1,2,0,4)$ | $(2,1,7,2,2,1,1,1,2,1,1,1,1,3,1,1,2,1,1,1,2,1,1,3,2,2,4,1,1,2,1,3,1,1)$ |
| $(2,1,2,1,0,4)$ | $(2,1,7,2,2,1,1,1,2,1,2,1,1,1,1,1,1,1,2,2,2,1,1,1,3,4,1,3,1,2,1,3,1,1)$ |
| $(2,1,2,1,1,3)$ | $(2,1,7,2,2,1,1,1,2,1,2,1,1,1,1,1,1,1,2,2,2,1,1,1,1,1,2,3,1,2,1,5,3,1)$ |
| $(4,0,0,0,0,1)$ | $(2,4,1,1,6,1,1,1,1,3,1,2,2,1,2,1,1,1,1,1,3,1,1,2,1,5,1,1,4)$ |
| $(4,0,0,0,0,2)$ | $(2,4,1,1,6,1,1,1,1,3,1,2,2,1,2,1,1,1,1,1,3,1,1,2,1,4,3,2,2,1)$ |

For a composite source $(3^lX+C)/2^B$ and chart $h(X)=\lambda X+\mu$,
the target numerator is $\lambda C+\mu(2^B-3^l)$. This formula verifies
every displayed row by integer arithmetic. Arbitrary concatenations
join at the identical $B_0$ value, so they give the second asserted
language. This is not a union of unrelated chart components.

The extrapolation replacing the four zeros in $200001,200002,400001,400002$
by an arbitrary number at least four fails already at five zeros in
each case. The retained decoder checks that exact failure; no claim about
other common charts follows.

The evidence retains two full rational sources of least odd period 834
in the missing-43 branch, one for the two-chart language and one using
the extra group $200001$. Their source and target denominators agree;
clearing them retains that denominator as the forcing. The
[[research/g0_cycles/shared_integer_values/adaptive_grouped_returns/limitations|controls and coverage limits]]
explain why these calibrations are not integer countercycles.
