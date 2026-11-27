---
name: theory/g0_cycles/L11798_cyclic_mixing_root_admission/_proof
desc: "Cyclic mixing and admission through the primitive target determinant."
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g0_cycles/L11798_cyclic_mixing_root_admission/_proof

***

## Cyclic transport

Write \(z_t=\sum_i r_i^{(t)}X_{i+t}\). Since the new weights sum to one,
\[
\begin{aligned}
z_{t+1}&=\sum_i r_i^{(t+1)}(u_{i+t}X_{i+t}+b_{i+t})\\
&=p_tz_t+h_t.
\end{aligned}
\]
Every weight crosses each source arc exactly once. Consequently
\(r_i^{(n)}=r_i^{(0)}(\prod_t p_t)/(\prod_i u_i)\).
Both weight vectors sum to one, so this common factor is one. This proves
both return of the weights and the composite slope. No positivity of the
weights is used. Each required normalization must be nonzero; literalness
and positivity of the target are additional hypotheses.

For two arcs \(U(x)=ux+b\), \(V(x)=vx+d\), and initial weights
\(r,1-r\), set
\[
q=rv+(1-r)u,\quad p=uv/q,\quad
j=rd+(1-r)b,\quad h=(rvb+(1-r)ud)/q.
\]
Then the target arcs \(P(x)=px+h\), \(Q(x)=qx+j\) close at
\(z=rX+(1-r)Y\). These formulas include signed weights. A common word
before each source arc can be absorbed into those arcs, so a complete
count-allocation test at fixed source phases need not separately enumerate
common prefixes.

## Ordinary admission and the root

If all source values are integers, then \(Mz\) is an integer. If the
literal target is \(h^j\), its affine map is the j-th power of that for h.
A positive determinant makes the slope different from one, and both maps
have the same unique fixed point
\[
z=\rho(h)/(2^{\sum h}-3^{|h|}).
\]
Its reduced denominator divides both M and the root determinant. Their
coprimality makes z integral. Along a closed positive-exponent word an
existing nontrivial dyadic denominator cannot disappear: an odd numerator
over \(2^v\) maps to another odd numerator over \(2^{v+e}\). Thus an
integral initial point cannot leave the integers and later close. An even
integer followed by an odd-forcing step would leave the integers, so every
odd-word phase is odd and all prescribed divisions are exact. The literal
positive numerator and positive determinant give positive values at every
rotation. The least odd period divides \(|h|\).

An integer unit cycle consisting only of the usual orbit through one has
all exponents equal to two. If f has the source counts and their ratio is
strictly below two, f cannot be a repetition of that orbit. When the source
was chosen to have globally least nontrivial odd period, this admitted
proper power gives a contradiction. Without literal target closure, the
second denominator is unavailable and the coprimality test proves nothing.

## Exact checks and limits

For the physical return word with padding (0,1,3), source phases 3 and 21
and r=9/17 give a literal square. The full determinant has gcd17 with the
weight denominator, whereas the root determinant has gcd1. The replay
reconstructs the complete target, so this is a check of root admission,
not merely a check of a divisor identity.

For source exponents (1,2,3), the phase values are (23,53,49)/37. Equal
weights give z=125/111. The correct successive slopes are
(9/14,3/4,7/8), with constants (3/14,1/4,7/24), and composite
27x/64+125/192. Using the old weights at the last constant instead gives
27x/64+47/64, whose residual at z is1/12. This explicitly refutes that
implementation rule, not cyclic transport.

The identities work with each map's own multiplier and forcing. The
replay checks the native signed and changed-forcing controls at every
phase pair and target count allocation. Clearing a source denominator q
changes the forcing to q; it cannot supply a unit target by this argument.
Existence of the required admitted literal target remains open.

**Verification record.** Complete author argument and exact replay, tier0.
No independent review or solution of L526 is asserted.
