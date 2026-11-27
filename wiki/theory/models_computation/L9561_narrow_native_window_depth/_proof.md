---
name: theory/models_computation/L9561_narrow_native_window_depth/_proof
desc: "Distinct native plus-one paths in a multiplicative window of ratio a have linear factor complexity and logarithmic length."
tags: []
sources: []
created: 2026-10-28T13:15:00Z
updated: 2026-10-28T13:15:00Z
---

# theory/models_computation/L9561_narrow_native_window_depth/_proof

***

An even input whose image stays in $I=[z,az)$ lies in
$J_0=[2z,az)$. An odd such input lies in $J_1=[z,2z-1/a)$.
Consider the partial real map

$$f(t)=t/2\quad(t\in J_0),\qquad f(t)=(at+1)/2\quad(t\in J_1).$$

Its two image intervals are $[z,az/2)$ and $[(az+1)/2,az)$.
They are disjoint, and each branch is strictly increasing. Thus $f$ is
injective on its domain. Every native path in $I$ is a path of this map.

For a prescribed length-$r$ branch word, the set of real starting points
that stay in $I$ for those steps is a half-open interval or empty: each
successive branch restriction intersects intervals under an increasing
affine map. Its image after $r$ steps is also an interval. Images for
distinct surviving words are pairwise disjoint, since $f$ is injective.

Let $M_r$ be the number of nonempty word images, with $M_0=1$.
Extending a word intersects its image with $J_0$ and $J_1$. At most one
of the disjoint image intervals meets both, since any such interval spans
the gap between $J_1$ and $J_0$. All other images produce at most one
extension. Hence $M_{r+1}\le M_r+1$ and $M_r\le r+1$. Every
parity factor of the native path is among these words.

Put $n=\lceil\log_2((a-1)z)\rceil\ge1$. Two integer sources having
the same next $n$ parities differ by a multiple of $2^n$: their affine
iterates have difference $a^k(x-x')/2^n$, which is integral, and $a$ is
odd. But two points of $I$ have difference strictly less than
$(a-1)z\le2^n$. Consequently equal length-$n$ factors on this distinct
path cannot occur at different positions. If $L\ge n$, there are
$L-n+1$ such positions, so $L-n+1\le M_n\le n+1$, giving $L\le2n$.
For $L<n$ the conclusion is immediate.

The real injection controls the language; integrality and distinctness
convert the language count into a length bound. Real or $2$-adic paths
do not satisfy that final argument. The plus-one sign creates the image
gap. The native minus-three map has the collision $5,14\mapsto7$ in
$[5,15)$, so this proof does not transfer to it. The theorem does hold
for $5x+1$ at ratio five; it makes no assertion about transitions through
many such windows or about divergent orbits. For plus-three in a wider
window $[z,U)$, the branch domains can overlap when $U>3z+1/2$ and
their images when $U>3z+1$. The wider-path charging input remains open.
