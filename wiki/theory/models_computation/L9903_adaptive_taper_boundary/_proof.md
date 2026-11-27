---
name: theory/models_computation/L9903_adaptive_taper_boundary/_proof
desc: "Author proof with exact integer compatibility and explicit scope."
tags: []
sources: []
created: 2026-10-28T12:42:04Z
updated: 2026-10-28T12:42:04Z
---

# theory/models_computation/L9903_adaptive_taper_boundary/_proof

***

Define the parity indicator to be zero once the halted trajectory has
reached 1. For fixed L, direct cancellation gives

```text
W_L(n)-W_L(T(n))=B p_0(n)-(B/L) sum_(t=1..L) p_t(n).
```

That identity does not account for a change in window length. For
n=2^H-1, its quotient m=3*2^(H-1)-1 has height H+1 and its first
H-1 indicators are one, since v2(m+1)=H-1 and these odd iterates do
not reach the halt. The coefficient of p_t(m), for t<L, increases by
t(1/L-1/L') when L is changed to L'. The new tail coefficients are
also nonnegative. Therefore

```text
W_(L')(m)-W_L(m)
 >=B(1/(2H)-1/(2H+2)) sum_(t=1..H-2) t
 =B(H-2)(H-1)/(4H(H+1)).
```

The lower bound tends to B/4, while B/L tends to zero. For every odd
H, n is a ternary unit, giving the same contradiction to uniform
O(B/L) on that domain. These are actual positive integer orbits, not
freely specified parity words. The fixed-window formula remains valid.
No conclusion about all alternative tapers or all adaptive reserves
follows from the failure of this estimate.
