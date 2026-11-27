---
name: theory/g0_cycles/L8680_cyclic_division_fold/_proof
desc: "Cyclic absorption of a leading division folds a five-return actual library whenever each return has at least two loops of padding."
created: 2026-10-28T11:35:00Z
updated: 2026-10-28T11:35:00Z
---

# theory/g0_cycles/L8680_cyclic_division_fold/_proof

For each retained actual return $R(X)=(3^lX+C)/2^B$, the following
table gives $W$ such that $hRL^3=T_Wh$. The evidence retains the
entire matched path for each row and checks its physical unit edges.

| $l$ | $B$ | $C$ | $W$ |
|---:|---:|---:|---|
| 3 | 7 | 25 | $2,2,1,2,2,1$ |
| 4 | 8 | 83 | $2,1,1,3,1,1,2$ |
| 6 | 12 | 923 | $2,1,2,2,1,1,3,1,2$ |
| 6 | 13 | 1819 | $2,1,2,3,2,1,2,1,2$ |
| 6 | 16 | 3635 | $2,6,1,1,1,3,1,2,2$ |

The map identities follow by comparing the two affine coefficients;
all five target words have length $l+3$ and sum $B+3$.
Also $hL=T_1h$. Thus padding $a\ge3$ gives the literal word
$1^{a-3}W$. At padding two, cancelling the first target step against
$T_1^{-1}$ gives $T_2T_1^{-1}(y)=y/2$. Consequently $hRL^2h^{-1}$
is $W$ with its leading 2 removed, preceded by division by two.

For a closed list of returns construct block $j$ as follows. Use
$1^{a_j-3}W_j$ when $a_j\ge3$, and the tail of $W_j$ when $a_j=2$.
Increase its final exponent by one exactly when $a_{j+1}=2$.
This moves the next block's leading division into the preceding
last step by $(y\mapsto y/2)T_e=T_{e+1}$. The resulting blocks join
at the actual values $h(X_j)/2^{[a_j=2]}$, including across the cut.
No new independent matching is selected.

Each unpadded tail removes one letter and exponent two. The incoming
division contributes exponent one to the preceding block. Thus the
global length is $\sum(l_j+a_j)=k$ and the global exponent sum is
$\sum(B_j+a_j)$. Every exponent is positive. For $X_j\ge1$ the
anchors are at least $47/24>1$, and lie in $\mathbb Z[1/6]$.
[[theory/g0_cycles/L8678_localized_return_descent/_index|L8678 supplies
ordinary integrality and strict descent from this exact joining]].

The five-map library is conditional; it does not exhaust the actual
return graph. The
[[research/g0_cycles/shared_integer_values/cyclic_return_decoders/decoder_limits|fixed-coefficient
padding criterion]] explains why mere extra loops cannot decode the
other 32 retained short returns with this same centered chart.
