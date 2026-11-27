---
name: theory/g1_tower/L3671_proportional_gap_coupled_interpolant/_proof
desc: A finite Vandermonde sum solves the combined-source interpolation equations
  and has exact three-adic content. Proof and scope.
tags: []
sources: []
created: '2026-10-27T16:00:00Z'
updated: '2026-10-27T16:00:00Z'
---

# theory/g1_tower/L3671_proportional_gap_coupled_interpolant/_proof

***

Take the determinant whose first $N$ rows are
$(x_k^j-A_k(x_k/c)^j)_{j=0}^N$ and whose last row is
$(v^j)_{j=0}^N$. Applying the $k$th interpolation functional to
that last row duplicates a row, proving
$P_N(x_k)-A_kP_N(x_k/c)=0$. Expanding the first $N$ rows into their
two summands gives exactly the stated Vandermonde sum.

It remains to show that its leading coefficient is nonzero and has
the claimed three-order. Number the nodes by $j=0,\ldots,N-1$,
$k=m+j+1$. The three-order of the chosen node is
$m+j+12-\epsilon_j$. In a Vandermonde difference the earlier
node ordinarily supplies the lower order. The only tie occurs for
adjacent indices with $(\epsilon_j,\epsilon_{j+1})=(0,1)$.
Its normalized difference has the factor $1-t^{-6}$, a unit at three:
a common root of $t^{20}=2$ and $t^6=1$ in characteristic three would
give $t^{60}=2$ and $t^{60}=1$.

The all-zero choice therefore has leading-coefficient order

$$C_{N,m}=\sum_{j=0}^{N-1}(N-j-1)(m+j+12).$$

Changing $\epsilon_j$ to one changes the Vandermonde-plus-weight
order by $(m+j+11)-(N-j-1)=m-N+2j+12>0$.
Thus the all-zero choice is the unique least summand. Its normalized
coefficient is a unit. Every lower polynomial coefficient adds products
of nodes of nonnegative three-order, so all coefficients have order at
least $C_{N,m}$; the leading one has exactly that order.
All initial parameters and node coordinates have only powers of two
in their denominators. Clearing these powers does not affect the
common three-order, proving the content assertion.

The determinant identity itself holds for odd $a\ge3$ with the
corresponding parameters. The unit and exact-content argument stated
here is for $a=3$. The full coefficient norm, rational descent and
integer escape required for a useful bank polynomial remain separate
obligations. The finite evidence reconstructs all interpolation
equations and complete field coefficient gcds through $N=10$ at
$m=2N+4$; those norms are not affine-bank margins.
