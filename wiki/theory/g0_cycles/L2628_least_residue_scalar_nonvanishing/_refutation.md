---
name: theory/g0_cycles/L2628_least_residue_scalar_nonvanishing/_refutation
desc: A noninteger flat word has nonzero row defects whose ordinary and actual-rank-weighted sums both cancel.
tags: []
sources: []
created: 2026-10-28T06:45:00Z
updated: 2026-10-28T06:45:00Z
---

# theory/g0_cycles/L2628_least_residue_scalar_nonvanishing/_refutation

***

Take the cyclic exponent word `1122212121222` at its phase-zero record
rotation. It has $K=13$, $E=21$, reduced cycle denominator $q=502829$,
and $B=7$. Its rational unit-cycle values are distinct and greater than
one. Every row satisfies the size-forcing criterion of L2626.

The depth-six joint residues, in cyclic phase order, are

$$
\begin{split}
r={}&(274375,411563,617345,836257,253945,190459,1405433,\\
&307579,461369,719275,705665,156001,863497).
\end{split}
$$

The corresponding defects and actual rational-value ranks are

$$
\begin{split}
D={}&(0,0,1492992,-1492992,0,2239488,-2985984,0,\\
&1492992,-746496,-1492992,2985984,-1492992),\\
k={}&(0,6,12,9,4,1,7,2,10,5,11,8,3).
\end{split}
$$

Each $D_i$ is computed by $2^{e_i}r_{i+1}-3r_i-1$ and is divisible by
its joint modulus. Direct summation gives

$$
\sum_iD_i=0,\qquad \sum_i k_iD_i=0,
$$

although $q>1$ and several defects are nonzero. This refutes the statement.
The residues are not an ordered assignment inside the transported intervals;
no feasibility counterexample to L2625 is asserted.

The separate scalar repairs fail already on shorter words. At full height
depth, `122` has $q=5$ and scalar pair $(0,-20736)$; `11221222` has
$q=1631$ and scalar pair $(62208,0)$. These exact examples distinguish
unweighted cancellation from rank-weighted cancellation before the
thirteen-letter word defeats their joint use.

The integer source condition missing from this proposal is simultaneous
interval occupancy and equality of every shared row. Summing divisible
row defects loses their individual signs and sizes. The rank is global,
but its use as one scalar moment does not recover that lost information.
