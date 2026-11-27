---
name: theory/g0_cycles/L8678_localized_return_descent/_proof
desc: "A closed literal unit word with localized anchors is ordinary integral and gives strict descent when shorter than its integer source."
created: 2026-10-28T11:35:00Z
updated: 2026-10-28T11:35:00Z
---

# theory/g0_cycles/L8678_localized_return_descent/_proof

Every target anchor belongs to $\mathbb Z[1/6]$ because it is formed
from an actual ordinary integer source value. Applying literal unit
steps preserves this localization. Exact joining gives a closed word
with $k$ letters, exponent sum $B$, and integer numerator $N$, so

$$ (2^B-3^k)y_0=N. $$

The nonzero integer $2^B-3^k$ is coprime to six. A reduced denominator
of $y_0$ is supported on two and three and divides this integer; hence
it is one. The same argument at every rotation makes every intermediate
value an ordinary integer. Each is odd: its next integer row gives
$3y_i=2^{e_i}y_{i+1}-1$, which is odd. Positive exponents are therefore
the exact shortcut exponents. Positivity follows along the literal
positive unit steps. Since an anchor exceeds one, the target is not
the odd fixed point one. Its least period is at most $k<K$.

The conclusion contradicts a source chosen with globally least odd
period among nontrivial positive unit integer cycles. Without that
global minimality premise this is a construction of another cycle,
not a free exclusion of the source.

For a common chart compare the constant terms of
$h((3^lX+C)/2^B)$ and $(3^lh(X)+N)/2^B$.
Their slopes agree, and the constant equation is exactly
$N=\alpha(C+D)-sD$. This identity must hold at the joined boundary;
separate successful charts on separate returns do not supply it.

For physical forcing $c$, use $h_c(X)=\alpha(X+c)-sc$.
The same calculation preserves forcing $c$. Clearing a rational source
by $q$ produces forcing $q$ in both source and target, never forcing
one. A nonclosed path does not have the denominator intersection above.
