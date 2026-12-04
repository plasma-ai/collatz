---
name: research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/block_transport
desc: "Exact run transport and mixed-block counterexamples leave odd nonlocal norm supply open."
tags: []
sources: []
created: 2026-10-28T14:00:09Z
updated: 2026-10-28T20:32:21Z
---

# research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/block_transport

The [source supplier sketch](_index.md) seeks a nonzero norm below one
on one complete source, allowing growing coefficients.
The identities below explain the pair mechanism on repeated blocks, but
two mixed-block extensions fail on the full source of
[[theory/models_computation/L9653_two_block_local_sparse_failure/_index|L9653, which retains an odd nonlocal certificate]].
These are author-recorded arguments and finite counterexamples. They do
not prove that an ordinary nonterminal cycle is impossible.

## Native block recurrence

Let the cyclic exponent word have maximal blocks
$(1^{k_s-1},\ell_s+1)$, with $k_s,\ell_s\geq1$. For the map with multiplier
$p$ and offset $c$, define the quotient at the block start $i_s$ by

$$
q_s=\frac{(p-2)x_{i_s}+c}{2^{k_s}}.
$$

Composing the $k_s$ odd steps gives

$$
2^{\ell_s+k_{s+1}}q_{s+1}
 =p^{k_s}q_s+c(2^{\ell_s}-1).
$$

Indeed the coordinate $(p-2)x+c$ multiplies by $p/2$ on an
exponent-one step; the final exponent $\ell_s+1$ yields the displayed
identity. Define

$$
a_s=\ell_s+k_{s+1},\qquad
\lambda_s=\frac{p^{k_s}}{2^{a_s}},\qquad
b_s=\frac{c(2^{\ell_s}-1)}{2^{a_s}},\qquad
F_s=\frac{b_s}{1-\lambda_s}.
$$

Thus $q_{s+1}=\lambda_s q_s+b_s$. The map depends on the next block
length, as well as the current block. For $p=3,c=1$ all original
numerators remain over $D=2^A-3^K$.

## Repeated identical blocks

Write $\sigma(y)=|y|_\infty|y|_2|y|_3$, with $\sigma(0)=0$.
For repeated identical blocks $(k,\ell)$, every internal edge has
$\lambda=3^k/2^{k+\ell}$ and
$F=(2^\ell-1)/(2^{k+\ell}-3^k)$. Affine iteration gives

$$
\Delta^t q_j=\lambda^j(\lambda-1)^t(q_0-F),\qquad
\sigma(\Delta^t q_j)
 =|3^k-2^{k+\ell}|^t\sigma(q_0-F).
$$

Here $\sigma(\lambda)=1$, and the numerator of $\lambda-1$ is coprime
to six, proving the norm identity. The $t$th difference has coefficient
mass $2^t$, support at most $t+1$ and height at most
$\binom{t}{\lfloor t/2\rfloor}$. These statements require all the
indicated positions to lie inside the run.

For a pair separated by $h$ internal edges,

$$
\sigma(q_{j+h}-q_j)
 =|3^{kh}-2^{(k+\ell)h}|\sigma(q_0-F).
$$

If $q_0\ne F$, the adjacent pair minimizes these run-internal pair
norms, since $|U^h-V^h|\geq|U-V|$ for positive integers $U,V$.
Higher unscaled differences do not help either. This is not a statement
about all integer polynomials in the affine map.

The sufficient pair condition is strictly

$$
0<|3^k-2^{k+\ell}|\sigma(q_0-F)<1.
$$

The lower inequality cannot be dropped: terminal words $(2)^n$ have
$q_j=F=1$, so every such difference is zero. The word $(1,2)^n$ is not
a terminal positive $3x+1$ word; its rotations are $-5,-7$.
On an ordinary source a nonzero pair is an integer and has norm at least
one. The identity itself does not force the strict small norm.

## Variable blocks and two failed suppliers

Put $z_s=q_s-F_s$. Then

$$
z_{s+1}=\lambda_s z_s+F_s-F_{s+1}.
$$

Over a complete list of $r$ blocks, with
$\Lambda=\prod_{s=0}^{r-1}\lambda_s$, closure gives

$$
(1-\Lambda)z_0=
\sum_{j=0}^{r-1}\left(\prod_{h=j+1}^{r-1}\lambda_h\right)(F_j-F_{j+1}).
$$

This identity leaves the simultaneous real-size and valuation bound
open. The product of local absolute values has no triangle inequality:
$\sigma(2)=\sigma(3)=1$ but $\sigma(5)=5$.

One source-dependent construction subtracts adjacent transported
differences:

$$
R_s=q_{s+2}-(1+\lambda_{s+1})q_{s+1}+\lambda_{s+1}q_s
 =(\lambda_{s+1}-\lambda_s)q_s+b_{s+1}-b_s.
$$

A nonlocal extension permits every ordered pair of block edges:

$$
Y_{s,t}=2^{a_t}(q_{t+1}-q_t)-3^{k_t}(q_{s+1}-q_s).
$$

The coefficient sum is zero, support at most four, mass at most
$2(2^{a_t}+3^{k_t})$, and height at most $2^{a_t}+3^{k_t}$.
Clearing a power-of-two denominator does not change $\sigma$.
The adjacent construction is included by taking $t=s+1$.

Neither family universally supplies a nonzero norm below one on thin
primitive positive rational sources. On the complete 41-letter source
of L9653, all 289 ordered pairs give one exact zero and no strict
success. The minimum nonzero norm is one, attained by

$$
16q_{19}-43q_{16}+27q_{13}=2.
$$

Here and below the subscript on $q_i$ denotes the rotation index of the
block start. The full numerator is $840983540496633658=2D$, with
$D=420491770248316829$; mass is 86, height 43, support three.
All 17 adjacent defects also fail. The [exact evidence](evidence/_index.md)
reconstructs the source and enumerates these families, including zeros.

This source has repeated blocks: the identical-block edges start at
rotations 33, 34 and 39. Their norms are
$2133279637947830293/22131145802542991$ for the first two and
$189225718501805545/22131145802542991$ for the last. All exceed one.
Thus it belongs to the fixed-point-far class with runs; it cannot serve
as a run-free test instance.

The nonlocal family fails both calibration words $(1,2,2)$ and
$(1,1,3)$. On the three complete shadow words $(1,2)^n$ with final
exponent increased by $t$, for $(n,t)=(6,2),(10,3),(20,4)$, the strict
success counts are respectively 28 of 36, 73 of 100 and 342 of 400;
exact-zero counts are 4, 8 and 18. Their quotients satisfy
$q_j=(9/8)^j Z-1$, and their first three forward-difference norms equal
$\sigma(Z)$. This finite coverage explains why a shadow-only test does
not validate the mixed supplier.

## The odd nonlocal expression that survives

The 41-letter source still has the certificate

$$
y=x_{13}+x_{18}-x_{34}
 =8q_{13}+18q_{16}-2q_{34}-1,\qquad
Dy=-3^9\cdot3226238371242083.
$$

This follows from $x_{i+j}=3^j2^{k_i-j}q_i-1$ within a block. Moreover
$q_{16}=(27q_{13}+1)/16$, so

$$
8y=307q_{13}-16q_{34}+1,\qquad
\sigma(y)=\frac{169802019539057}{22131145802542991}<1.
$$

The exponent-one unit $u=(-3,2)$ has image one and mass five.
Substituting it for the constant gives mass at most 33, height at most18
and support at most five in the first quotient expression. For $8y$ it
gives an even-sum vector of mass at most328, height at most307 and support
at most four. The original rotation witness has mass three and height
one; the conversions explain its transport without reducing its cost.
[[theory/models_computation/L9652_s_adic_residual_compilation/_index|The norm compiler converts a supplied small norm into a literal residual]].

The universal odd supplier remains open: complete closure and positive
integer height have not been shown to force such a small nonzero image
without assuming nonintegrality. The combined PS OR PS_3 assertion
survives these particular block tests, but is refuted by the complete
[[theory/models_computation/L9660_pair_triple_supplier_counterexample/_index|15601-letter source]]. Its successful guarded quad and
[[research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/_index|growing affine families]] retain the source-dependent selection gap.
The block failures do not refute the cycle-exclusion target.

The four native $3x-1$ and $5x+1$ controls satisfy the same identities
using their native $\{2,p\}$ product. Their quotient lists are integral,
and every tested nonzero image has norm at least one. Terminal
repetitions retain the zero fibre. The missing distinction must occur in
the source-forcing argument, not in these transport identities.
