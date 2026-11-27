---
name: theory/g0_cycles/L8685_three_chart_padding_fold/_proof
desc: "Three compatible charts fold every cyclic padding word over zero through four avoiding 04 and 14."
created: 2026-10-28T15:30:00Z
updated: 2026-10-28T15:30:00Z
---

# theory/g0_cycles/L8685_three_chart_padding_fold/_proof

Put $P_a(X)=[3^{a+4}(X+1)+2^{a+1}]/2^{a+8}$. Use

$$G(X)=\frac{3230X+419}{2187},\quad
A(X)=\frac{6460X-377}{2187},\quad
B(X)=\frac{6460X+109}{2187}.$$

Let $n(G)=0$ and $n(A)=n(B)=1$. After a padding label 0 use $A$;
after 1 use $B$; after 2, 3 or 4 use $G$. At the first anchor use the
cyclic predecessor's label. The following are exact identities
$h_{\rm next}P_a=T_wh_{\rm current}$.

| Current | $a$ | Next | $w$ |
|---|---:|---|---|
| $G$ | 0 | $A$ | $(1,2,1,3)$ |
| $G$ | 1 | $B$ | $(1,1,3,1,2)$ |
| $G$ | 2 | $G$ | $(1,1,1,1,5,1)$ |
| $G$ | 3 | $G$ | $(1,1,1,3,1,2,2)$ |
| $G$ | 4 | $G$ | $(1,1,1,2,1,3,1,2)$ |
| $A$ | 0 | $A$ | $(2,1,4,1)$ |
| $A$ | 1 | $B$ | $(2,3,1,1,2)$ |
| $A$ | 2 | $G$ | $(2,2,1,2,3,1)$ |
| $A$ | 3 | $G$ | $(2,2,2,1,1,2,2)$ |
| $B$ | 0 | $A$ | $(1,2,4,1)$ |
| $B$ | 1 | $B$ | $(1,4,1,1,2)$ |
| $B$ | 2 | $G$ | $(1,3,1,2,3,1)$ |
| $B$ | 3 | $G$ | $(1,3,2,1,1,2,2)$ |

Each row has length $a+4$ and sum $a+8+n(\text{current})-n(\text{next})$.
For a direct verification, if $h=\lambda X+\mu$ and
$h'=\lambda'X+\mu'$, its target numerator must be

$$C_w=\lambda C_a+2^{a+8+n(h)-n(h')}\mu'-3^{a+4}\mu,
\qquad C_a=3^{a+4}+2^{a+1}.$$

Substitution of the displayed coefficients and word numerators proves
all 13 rows. The only missing predecessor-label transitions are 04 and 14.
The stated cyclic language therefore has an actual closed chart assignment.
The clock changes telescope, giving target length $k=4N+\sum a_i$ and
sum $e=8N+\sum a_i$.

Every chart is increasing, lies in $\mathbb Z[1/6][X]$, and has value
above one at $X=5$. All actual integer anchors give localized target
values. Literal intermediate steps stay localized. Exact closure gives
a denominator dividing $2^e-3^k$, prime to six, so every target value
is an ordinary integer. Positivity and nontriviality hold. Applying
[[theory/g0_cycles/L8678_localized_return_descent/_index|L8678's closed localized consumer]]
gives the strict period decrease. In particular no factor at 43 is lost.

This is a conditional theorem about the stated actual source grammar,
not a supplier of that grammar. The rational 300-row control in
[[research/g0_cycles/shared_integer_values/closed_padding_folds/limits|the limitations]]
is covered and keeps its original clearing forcing on both sides.
