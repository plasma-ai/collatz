---
name: theory/g1_tower/L12233_fraction_free_contact_frame/_proof
desc: "Complete author argument, retained finite certificates and exact limitations."
created: 2026-10-29T16:15:00Z
updated: 2026-10-29T16:15:00Z
---

# theory/g1_tower/L12233_fraction_free_contact_frame/_proof

This proves [[theory/g1_tower/L12233_fraction_free_contact_frame/_index|L12233]] at author standing.

Let $m=d+1$. All contacts in this proof have $Y$-degree at most $d$.
Inductively the current rows are a basis over $\mathbb Q[z]$
of all order-$n$ contacts. Writing a contact as $\sum h_iS_i$, its next
discrepancy is $\sum h_i(0)\delta_i$. The kernel of this one scalar
condition has basis $zS_{p_0}$ and
$\delta_{p_0}S_i-\delta_iS_{p_0}$ for $i\ne p_0$, up to nonzero rational
scalars. A nonzero discrepancy exists: otherwise the whole order-$n$
module would have order $n+1$, whereas $z^n$ belongs to it.
Dividing by full integer contents therefore preserves precisely the
rational polynomial module, not necessarily its integral lattice.

The leading coefficient vectors initially form the identity. If
$\delta_i\ne0$ then $D_i\ge D_{p_0}$. At larger degree the pivot row
does not affect the leading vector; at equal degree its subtraction is an
invertible elementary change, with the pivot vector retained. Rows of
lower degree have zero discrepancy and are merely rescaled. Thus the
leading vectors stay independent, other degrees are unchanged, and only
the pivot degree increases by one. It follows that $\sum_iD_i=n$.

The elementary row update multiplies the polynomial determinant by
$z\delta_{p_0}^{d}/\prod_{i\ne p_0}g_i$. Starting from determinant one
therefore gives $\det S(z)=\Delta_nz^n$. The new $\Delta_n$ is a
nonzero integer because every updated coefficient is integral.
Specialize at $q$, multiply row $i$ by $p^{D_i}$, and change coefficient
column $j$ by $(-1)^j$. The result has determinant

$$
(-1)^{d(d+1)/2}p^{\sum D_i}\Delta_n(2/p)^n
=(-1)^{d(d+1)/2}2^n\Delta_n.
$$

It is nonzero. The original images span all degree-at-most-$d$ polynomials
over $\mathbb Q$, so evaluation at any $C$ cannot annihilate them all.
Applying the same specialization to each update proves the displayed
image identities, including every clearing factor and full content.
When $\delta_i=0$ the second term is defined as zero even if $D_i<D_{p_0}$.

If $F$ is transcendental over $\mathbb Q(z)$, the minimum row degree
tends to infinity. Otherwise infinitely many cuts would contain a
nonzero contact in one fixed finite-dimensional coefficient space. The
decreasing sequence of kernels in that space stabilizes at a nonzero
all-order algebraic relation, a contradiction. This argument gives no
fractional degree balance or height bound.

## Complete capped-image first tests

For comparisons take the common cap $D=\max_iD_i$ and use
$p^{D-D_i}J_i$ for the image of a frame row. These odd factors leave its
odd saturation unchanged. Recompute the **full integral contact kernel**
at these caps before measuring the missing binary index.

| Literal source | Order | Degrees | Binary index missing from the frame | Frame value conductor | Full-cap conductor |
| --- | --- | --- | --- | --- | --- |
| $x=11417944064$, $p=3$ | 8 | $(2,2,2,1,1)$ | 75 | 71 | 50 |
| $x=7$, $p=3$ | 14 | $(3,3,3,3,2)$ | 0 | 14 | 14 |
| $x=94208$, $p=5$ | 14 | $(3,3,3,3,2)$ | 32 | 68 | 54 |
| $x=62$, $p=3$ | 64 | $(13,13,13,13,12)$ | 7 | 89 | 88 |

The signed $x=-5$ frame has four captured rows and one nonroot row;
determinant escape does not erase its root classes. The full weighted
series $(1+6z)/(1-8z^{10})$ through order 31 gives degrees
$(4,3,8,8,8)$ and original determinant valuation 42; no integer source
is asserted for that control.

At $C=63$, order 64, individual primitive frame rows have 478--908 bits
of original norm, while the complete odd-saturated frame image attains
norm $2^{89}$ by root carries. Large basis rows are not a lattice lower
bound. This degree-four frame image is different from the degree-six,
unequal-cap image in L12231. The open input is an H1-conditioned bound
in the fully saturated residual fiber, not a bound on the raw frame.

The [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/adaptive_contacts/residual_price/evidence/_index|finite evidence entry point]] checks the
stated controls from retained exact inputs using integer and rational arithmetic.
