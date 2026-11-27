---
name: theory/g1_tower/L12231_unchanged_conductor_norm_jump/_proof
desc: "Complete author argument, retained finite certificates and exact limitations."
created: 2026-10-29T16:15:00Z
updated: 2026-10-29T16:15:00Z
---

# theory/g1_tower/L12231_unchanged_conductor_norm_jump/_proof

This proves [[theory/g1_tower/L12231_unchanged_conductor_norm_jump/_index|L12231]] at author standing.

The column set is $(j,h)$ with $0\le j\le6$, $0\le h\le6+j$.
Use every row $[z^{\ell-h}]G^j$, $0\le\ell<N$, and specialize column
$(j,h)$ to $2^h3^{6+j-h}(1-X)^j$. All entries are integers.
Since $G(2/3)=3(1-C)$ in $\mathbb Q_2$, this is the original value
of the same literal source. The evidence reconstructs its complete
integer kernel by transposed HNF with a checked unimodular transformation,
then its image and all image lifts. No coefficient or row is dropped.

For rank-deficient images, compute the full integer lattice in the rational
span by taking two integer kernels. In span coordinates, if the image index
has binary valuation $a$, adding $2^a\mathbb Z^r$ gives the exact odd
saturation. The two full image ranks and value ideals in the statement
then follow by exact HNF and gcd calculations.

At order 63, the complete root-carry construction of
[[theory/g1_tower/L12230_exact_root_carry_price/_index|L12230 supplies the exact-value boundary]]
with coefficients in increasing degree

$$
(8,49,36,25,116,140,2474949410117942).
$$

It has gcd one, norm and value $2^{87}$. Its actual integral contact lift
is checked after clearing an odd denominator. At order 64, the
[[theory/g1_tower/L12229_complete_residual_image/_index|L12229 residual projection recovers the entire new image]];
it equals the old odd-saturated image intersected with one primitive
rational annihilator. The old boundary is outside that rational hyperplane.
The old zero-polynomial coefficient kernel is zero. Nonetheless the
actual-value quotient has order one, so the conductor stays 87.

## Certificate for the whole norm ball

Weight coefficient column $j$ by $63^j$ in the complete rank-six
odd-saturated basis. A checked unimodular LLL transformation gives a new
lattice basis $b_i$. Recompute its Gram--Schmidt vectors $b_i^*$ in exact
rational arithmetic. The retained deterministic replay verifies

$$
\min_i\|b_i^*\|_2^2>2^{222}.
$$

For a nonzero integer combination, let $k$ be its last nonzero basis
coefficient. Projection onto the orthogonal complement of the previous
vectors has norm at least $\|b_k^*\|_2$. Its Euclidean norm, and hence
its weighted coefficient $\ell^1$ norm, exceeds $2^{111}$.
This certifies every lattice vector. LLL quality alone is not a lower
bound; the exact orthogonal lengths and complete unimodular basis are
essential.

An upper witness, in increasing coefficient order, is

```text
[-36381062796692502626702718595669,
 -46554684944471160681636641404468,
 702162142974126774287997881528,
 2833959056155233981294569127,
 35810196153081227859354658,
 -341664422669902339461904,
 51395101559479863909790]
```

Its norm is $10581429347665498520318124185687074<2^{114}$ and its
nonzero value is $3964616402067529853332132959617024$. The checker
retains its full integral contact after odd clearing. Any new section
of value $2^{87}$ differs from the old boundary by an actual-root
polynomial, whose norm is greater than $2^{111}-2^{87}$ by the reverse
triangle inequality. This is a lower bound on an **original polynomial
correction**, not on a coefficient correction in $\ker E$.

The literal orbit is already at state one with 53 even steps at odd
ordinal 63. It is not an H1 example. The theorem refutes an unqualified
cheap-repair inference from an unchanged value ideal; it leaves an
H1-conditioned repair open. Additional valuation of a selected value
must also be paid separately from the uniform conductor used here.

The [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/adaptive_contacts/residual_price/evidence/_index|finite evidence entry point]] checks the
stated controls from retained exact inputs using integer and rational arithmetic.
