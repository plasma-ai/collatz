---
name: theory/g1_tower/L3675_proportional_gap_image_escape/_proof
desc: Two explicit cofinal bounds on the actual output image would exclude the fixed tape
  with a positive quadratic margin. Proof and scope.
tags: []
sources: []
created: '2026-10-27T19:00:00Z'
updated: '2026-10-27T19:00:00Z'
---

# theory/g1_tower/L3675_proportional_gap_image_escape/_proof

***

The map $S_h\to I_h$ is surjective by definition. Its kernel is
contained in the bad sublattice, so the exact input index from L3668
descends to $[I_h:B_h]=3^{e_h}$. Every leading coefficient is divisible
by $3^{e_h}$. Thus a vector outside $B_h$ cannot vanish at any
integer; complete primitive division preserves that nonvanishing.

Minkowski in dimension two gives a nonzero $Q_h\in I_h$ with
$\|Q_h\|_2\le\sqrt{2J_h}$. The assumed shape bound gives

$$\log_2\frac{\lambda_h}{\sqrt{2J_h}}
=\frac{e_h\alpha}{2}-\delta_h-\frac12
\ge\frac\alpha2h^2+o(h^2)>0.$$

Consequently this small vector lies outside $B_h$. No bound on the
size of an input representing it is needed: its complete output
coefficients are the quantities in the integer evaluation estimate.
Its coefficient one-norm is at most $2\sqrt{J_h}$, and the assumed
index upper bound gives

$$K_h-\log_2\|Q_h\|_1
\ge\frac{299-41\alpha}{40}h^2+o(h^2)>0.$$

Here $K_h=(299/20)h^2+O(h)$ and $\alpha<2$ suffices for positivity.
If the common coefficient gcd is $2^v g$ with $g$ odd, division
subtracts $v$ from the lower value and $v+\log_2g$ from the log-height.
It cannot decrease this margin. The nonzero small polynomial cannot
be constant for large $h$, since a nonzero integer constant of
dyadic value at least $K_h$ has size at least $2^{K_h}$.
Hence the resulting primitive polynomials have degree one.

A realizing orbit supplies the same positive integer $M=\rho$ at
every prefix. Each selected $Q_h(M)$ is a nonzero ordinary integer,
so

$$2^{K_h}\le |Q_h(M)|\le\max(1,M)\|Q_h\|_1,$$

contrary to the unbounded margin. The argument uses integrality
exactly here; it does not replace the bank by real evaluation, an
odd-place value, a rational bank or a varying finite realizer.

The index assumption is an **upper bound**, including every prime
and all excess dyadic factors. L3673 supplies lower divisibilities
only and does not prove it. The shape assumption is independent:
local indices alone do not force ordinary separation, as L3677 shows.
The two assumptions must hold along the same cofinal sequence.
Their logical strength relative to the fixed-tape target is unknown.
No proof of either assumption or of the target is claimed.
