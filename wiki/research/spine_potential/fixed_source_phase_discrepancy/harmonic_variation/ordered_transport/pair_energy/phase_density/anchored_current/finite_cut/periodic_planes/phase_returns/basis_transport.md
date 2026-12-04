---
name: research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/phase_density/anchored_current/finite_cut/periodic_planes/phase_returns/basis_transport
desc: "The coherent return basis expands in the original source coordinate, and both primitive quotient repairs lose the required native history."
tags: []
sources: []
created: 2026-10-29T10:20:00Z
updated: 2026-10-29T10:20:00Z
---

# research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/phase_density/anchored_current/finite_cut/periodic_planes/phase_returns/basis_transport

## Coherent return matrices

Use $z=(x+5)/2$ at odd $9/8$ native endpoints, with gaps
$k_i=K+e_i$, $e_i\in\{0,1\}$, and $S_i=\sum_{j<i}k_j$.
Retain the full carry $8^{S_i}z_i=9^{S_i}z_0+C_i$, so

```text
C_(i+1)=9^(k_i)C_i+8^(S_(i+1)-1),
R_i=((9/8)^(S_i),1,-C_i/8^(S_i)),
a=(9/8)^K, b=(9/8)^(K+1),
E0=(0,1-a,-1/8), E1=(0,1-b,-1/8).
```

Then $R_{i+1}=a_{e_i}R_i+E_{e_i}$, where $a_0=a$, $a_1=b$.
For the row basis $B_i=(R_i,E_0,E_1)$ this is the exact update

$$
B_{i+1}=U_{e_i}B_i,\qquad
U_e=\begin{pmatrix}a_e&1-e&e\\0&1&0\\0&0&1\end{pmatrix}.
$$

Direct expansion gives

$$
\det B_i=-(9/8)^{S_i}9^K/8^{K+2},\qquad\det U_e=a_e>1.
$$

The normalization is coherent across all returns, but is not volume
preserving. The local unit determinant residual does not remove this factor.
The original-source functional $L(R)=R\cdot(z_0,0,-1)$ gives

$$
(L(R_i),L(E_0),L(E_1))=(z_i,1/8,1/8)
\longmapsto(a_ez_i+1/8,1/8,1/8).
$$

The product of these matrices has first row $(\lambda_j,A_j,B_j)$ with
$\lambda_j=(9/8)^{S_j}$, $A_j,B_j\ge0$, and

$$
z_j/\lambda_j=z_0+(A_j+B_j)/(8\lambda_j).
$$

The full terminal source value is retained. For any fixed norm, its ratio
across a return tends to $a_e>1$ along admissible positive finite-prefix
lifts with $z\to\infty$. Such lifts are obtained by adding multiples of
the prefix conductor, so they are ordinary integer fixtures. A fixed
linear payment with positive coefficient on $z$ has the same failure;
removing that coefficient loses domination of the source weight. Adding
the required quarter weight introduces a further factor $a_e^{1/4}$.
This refutes a universal state-only norm payment, not a nonlocal
source-dependent signed estimate.

A finite original-$x$ cylinder need not have an odd final endpoint.
If it is even, adding $8^H$ to its source and $9^H$ to its endpoint
makes it odd. This source choice is made once, before the test, and kept
at every return. The five basis fixtures at $K=2,10,20,40,44$ have twelve
returns, native horizons $30,126,246,486,534$, and source bit lengths
$89,379,737,1459,1600$. Matrix multiplication and an independent inverse
basis solve both check the update and the original endpoint.

## The other families keep extra primitive content

In original $x$ coordinates the return word $0^{k-1}1$ has carry
$A_k=c_0(P^k-Q^k)/(P-Q)+\Delta Q^{k-1}$ and defect row
$L_k=(0,Q^k-P^k,-A_k)$. Expansion gives

$$
\det((1,1,0),L_K,L_{K+1})=-\Delta(P-Q)P^KQ^{K-1}.
$$

If $g_k$ is the complete gcd of $L_k$, the primitive determinant divides
this expression by $g_Kg_{K+1}$. In the three native families
$\Delta(P-Q)$ is respectively
$2$, $4140=2^2 3^2 5\cdot23$, and $17792=2^7\cdot139$.
For example the $243/128$ rows at $k=40,41$ have contents one and 23.
The $5/4$ control has $\Delta(P-Q)=1$. All sixteen declared family/gap
tests retain these gcds; the $9/8$ unit observation cannot be transferred
to the other families without this price.

## Primitive quotient descent fails

Replacing $z_i=8^{k_i-1}h_i$ by the smaller odd bank $h_i$ would need
inheritance of the subsequent native orbit. At $k_i=k_{i+1}=2$,

$$
64\cdot343=81\cdot271+1,\qquad271\equiv343\equiv7\pmod8.
$$

The source $z=8\cdot271=2168$, equivalently $x=4331$, follows native
choices $0,1,0,1$ with endpoints $4331,4873,5483,6169,6941$.
Its proposed quotient $z'=271$, equivalently $x'=537$, follows only
one native block, of type one, to $605$. This is $5\pmod8$, outside
the allowed original starting residues $1,3$. The quotient does not
inherit even the next return. No infinite history is assumed.

The short residue repair also loses the long prefix. For a following
gap of at least two, the exact return equation gives
$h\equiv-9^{-k}\equiv8k-1\pmod{64}$. Starting at $h$, its next
integral-$z$ state is $k-1\pmod8$, so fails the next step unless
$k\equiv0,1\pmod8$. Multiplying by $9^r$ with
$r\equiv k-1\pmod8$, $0\le r<8$, repairs this first residue. Put
$b=k-1-r>0$. The difference from the actual pre-one state is

$$
9^{k-1}h-9^rh=9^r(9^b-1)h,\qquad
v_2(9^b-1)=3+v_2(b).
$$

For odd $b$ the geometric cofactor is odd. Doubling the exponent adds
one to the valuation because $9^b+1$ has valuation one, proving the
formula. The original $x$ difference has valuation $4+v_2(b)$.
Two shortcut starts share their first $n$ parity bits exactly when their
difference is divisible by $2^n$: along a common branch the difference
is divided by two and optionally multiplied by the odd unit three.
Hence this repair shares only $\lfloor(4+v_2(b))/3\rfloor$ full native
blocks. At $K=10,20,40,44$ these are $2,2,3,2$, compared with the
following zero runs $9,19,39,43$. The additive carry loses the removed
binary precision. The full original source cannot be replaced by this
quotient with a short shift.

## Ordered repair and the remaining boundary

[[theory/models_computation/pair_trace/L10723_sparse_gap_source_exchange/_index|L10723 retains the adjacent-gap commutator in original coordinates]].
It keeps $BD-A=tQ^H$ and the full endpoint difference
$tP^{H-u-K-1}$. The source pair $11131,21739$ at cut $11138$ shows
why a boundary of this exchange relation cannot be paid by an exit of
its included source. The 48 exact tests include both signs of source
and endpoint displacement. They prove no uniform asymptotic estimate.

The norm, quotient, short shift and local exit payment each fail at
the precise scopes above. A general estimate on complete source-cut
exchange terms remains unknown; no impossibility theorem for all
arithmetic correctors is claimed.
