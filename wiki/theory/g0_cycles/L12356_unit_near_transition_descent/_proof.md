---
name: theory/g0_cycles/L12356_unit_near_transition_descent/_proof
desc: "Strict even errors on complete source-paid near transitions vanish at actual unit forcing."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g0_cycles/L12356_unit_near_transition_descent/_proof

***

## Exact seam

Each row is

$$
2^{f_i}Z_{i+1}=3Z_i+c-2^{f_i}\varepsilon_i.
$$

Successive substitution, with $S_i=\sum_{j<i}f_j$, gives

$$
(2^a-3^k)Z_0=cN(f)-
\sum_{i=0}^{k-1}3^{k-1-i}2^{S_{i+1}}\varepsilon_i.          \tag{1}
$$

Every intermediate error is present, including the closing error. At actual
$c=1$, both the image and next marker are odd integers, so each error is
even. The strict bound $|\varepsilon_i|<2$ forces it to vanish. The markers
then form an actual positive ordinary cycle, all states greater than one.
Its closing divisor must be positive by (1). A proper primitive root
strictly lowers positive excess, and otherwise the displayed strict rank
already contradicts global leastness.

For a multi-step actual edge with length $r$, total $s$, endpoint $Y$, and
reset marker $W$, the row is
$2^sW=3^rZ+cN-2^s(Y-W)$; the same composition applies. An actual prefix
from $Z$ back to $Y$ has

$$
2^s(Y-Z)=cN-(2^s-3^r)Z.
$$

An even endpoint error of magnitude less than two vanishes at $c=1$.
The strict excess and all intermediate states greater than one must still
be checked. Starting above one does not prevent a later visit to one.

## Specified paid language and first tests

The finite tests use

$$
Z=c+\frac{2(X_i-c)-(X_j-c)}{2^h},\qquad
2^{h+1}\mid2(X_i-c)-(X_j-c),
$$

where $X_i$ are all rows of one complete native source. Divisibility pays
the denominator and oddness on that source. The graph uses all edges
satisfying the strict error bound, and optionally requires markers and
actual images at least half the source minimum.

The retained $306$-letter source has $(K,A,G)=(306,485,1)$ and $E=179$.
The finite results, reconstructed by the shared evidence, are:

| Marker set and search | Vertices | Edges | Result |
|---|---:|---:|---|
| Unscaled, nearest successor | 58711 | 33654 | Only the source circuit |
| Unscaled, every successor, excess below179 | 58711 | 37388 | No circuit; cyclic component size341 |
| Same graph, full rank comparison | 58711 | 37388 | $(k,a,E,b)=(306,485,179,176)$ |
| All paid dyadic divisions, full comparison | 132746 | 137472 | $(147,233,86,57)$ |

The last cyclic component has $7182$ vertices. These are found strict-rank
witnesses, not claimed optimizers. Their numbers of nonzero errors are
$25$ and $132$. Both meet the half-minimum floor. The first target word
happens to be admitted at the original forcing, but its marker starting
point is not its actual fixed point. The second target word has gcd five
and is not admitted there. Neither marker circuit is a native actual
return; the second is not a native excess-$86$ descent.

All $206$ retained classes also admit a signed centered radius-at-most-three
actual prefix with positive smaller excess and sub-two native endpoint
error, after primitive reduction of all $38$ repeated presentations.
Every such error is nonzero. The maximum tested seed count is $79$, and
the maximum paid height is two. On the long source the seed $2X_{31}-X_{19}$
has a $29$-step prefix of total $46$, excess $17$ and $b=10$, but its
minimum is below half the source minimum. Testing all $58405$ eligible
unscaled pair seeds gives no such half-minimum prefix.

## Missing supplier and controls

Uniform selection of a circuit or prefix with the stated margin is open.
At $c=1$ the graph's edges are exact by definition; existence does not follow
from the graph construction. Unrestricted affine spanning conceals a base
artifact: for any odd $c>1$, $c+8$ maps in one exponent-two row to $c+6$,
with error $-2$ of magnitude below $2c$. At $c=1$ the strict bound fails.
The chosen source-paid language and height diagnostics matter.

The arithmetic consumer preserves actual $3x-1$ and $5x+1$ cycles; it
asserts no strict supplier for them. Positivity and unit-three structure
must enter a coverage theorem. The common-count contraction of
[[theory/g0_cycles/L12354_common_count_integer_contraction/_index|L12354]]
supplies such a margin for its restricted block family only.
