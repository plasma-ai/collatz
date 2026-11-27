---
name: theory/g1_tower/L12227_jet_and_cut_images/_proof
desc: "Odd saturation of homogeneous jet filters, exact index formulas, centered scalar flags and complete many-cut price."
created: 2026-10-29T12:10:00Z
updated: 2026-10-29T12:10:00Z
---

# theory/g1_tower/L12227_jet_and_cut_images/_proof

For an integral lattice $L$, its odd saturation consists of the integral
vectors $v$ such that $mv\in L$ for some positive odd integer $m$.
Use the original norm $\|J\|_C=\sum|[X^j]J|\,|C|^j$.

## Homogeneous full jets

For $L_h=(L\cap p^h\mathbb Z^{k+1})/p^h$ one has

$$
L\subseteq L_h\subseteq p^{-h}L.
$$

Both inclusions become equalities under odd saturation, including at
deficient rank. Thus a fixed homogeneous full-coefficient filter changes
neither the primitive image classes, their actual-root guard, nor their
optimum original price.

Smith reduction over $\mathbb Z_p$ changes domain and target coordinates by
invertible matrices. A diagonal entry of valuation $\sigma_i$ requires its
coefficient to be divisible by $p^{\max(h-\sigma_i,0)}$. Multiplying these
independent indices proves the selection formula in
[[theory/g1_tower/L12227_jet_and_cut_images/_index|L12227]].
For the unconstrained degree-$k$ module, the full-prefix substitution is,
over $\mathbb Z_p$, a composition of invertible translations and powers of
two with the diagonal substitution $X\mapsto p^OX$. Its exponents are
$0,O,\ldots,kO$.

This does not undo the possible strict gain for corresponding polynomials
under L12226. It concerns filtering one image after that transport.
Requiring a tail vector primitive at $p$ in addition to specified jets is
not a homogeneous lattice condition and is not disposed of by this argument.
For example at $T=23,O=2,\Pi=15728631$, the polynomial
$(2^{23}Z-\Pi)^4$ is primitive at three and pulls back to
$2^{92}3^8X^4$. At the actual source $C=11417944065$ its tail value is
$3^8C^4$, which is odd. Maximal ternary gain here fails every positive
binary contact condition.

## Complete scalar-image pullback

Because $C_i$ is an integer, translating from powers of $Z$ to powers of
$Z-C_i$ is integral and unimodular. The scalar image $E_{w_i}(C_i)$ has
basis

$$
2^{w_i},\quad Z-C_i,\quad\ldots,\quad (Z-C_i)^k.
$$

Write the complete prefix identity as
$p^{O_i}C+\Pi_i=2^{T_i}C_i$. Its pullback sends these basis elements to

$$
2^{kT_i+w_i},\qquad
2^{(k-j)T_i}p^{jO_i}(X-C)^j,\quad 1\le j\le k.
$$

After odd saturation the factors $p^{jO_i}$ are units. Padding by $2^{h_i}$
therefore gives a diagonal module in one common centered integral basis.
Adding such modules takes the minimum exponent in each direction. This
proves the asserted full sum image, not just its index.

Every nonzero value at $C$ is a nonzero multiple of $2^{e_0}$, and
$\|J\|_C\ge|J(C)|$. The constant $2^{e_0}$ lies in the sum and attains
that bound. Thus $\mu_C=2^{e_0}$, and

$$
V-\log_2\mu_C
=V-\min_i(V-N_i+w_i)
=\max_i(N_i-w_i)\le0.
$$

Different coefficient-degree caps only introduce powers of the odd
multiplier in a common clearing. Their removal is exactly part of the odd
saturation already stated. The replay reconstructs an integral sum after
one common odd denominator, including this cap conversion.

## Exact controls

For $C=11417944065$, take $k=4,V=122$ and the three full literal cuts:

| $T_i$ | $O_i$ | Tail cap | $N_i$ | $w_i$ | Unpadded pulled flag |
| --- | --- | --- | --- | --- | --- |
| 20 | 0 | 20 | 42 | 50 | $(130,60,40,20,0)$ |
| 22 | 1 | 16 | 34 | 38 | $(126,66,44,22,0)$ |
| 26 | 4 | 8 | 18 | 18 | $(122,78,52,26,0)$ |

Here all three $N_i+4T_i$ already equal 122. The sum flag is
$(122,60,40,20,0)$ and its exact margin is zero.
The seed-seven sum at $V=26$ has flag $(35,0,0,0,0)$ and margin $-9$,
with $X-8$ still an actual root. The multiplier-five sum at $V=74$
has flag $(74,36,24,12,0)$ and margin zero. Its affine source is
$C=3x_0+1=282625$, and every clearing uses five.

The
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/adaptive_contacts/transport/evidence/_index|complete finite replay]]
recomputes each contact kernel and verifies equality with each scalar
image before applying the theorem. A general image with the same evaluation
ideal can still have additional binary constraints, so this equality check
cannot be replaced by an evaluation-gcd check.
