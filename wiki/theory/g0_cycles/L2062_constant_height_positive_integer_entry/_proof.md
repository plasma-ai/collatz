---
name: theory/g0_cycles/L2062_constant_height_positive_integer_entry/_proof
desc: "Proof of L2062: Terminal shadow residues and a unique positive difference entry are necessary for a constant-height integer source."
tags: []
sources: []
created: 2026-10-26T13:00:00Z
updated: 2026-10-26T13:00:00Z
---

# theory/g0_cycles/L2062_constant_height_positive_integer_entry/_proof

***

## Terminal reference and exact residue

The positive rational $p_i/d_i$ is the absolute value of the negative
preimage of $-1$ through $P_i$. Its denominator is a power of three,
and its numerator and denominator are odd. With $N_i=3^{n_i}$,

$$N_i\frac{p_i}{d_i}=R_i+2^{E_i+1}. \tag{1}$$

At the end of $P_i$, the $X$ branch's next exponent is
$\rho_i+H\ge2$, so $v_2(X_{\rm end}+1)=1$, while the companion
has valuation at least one. Pulling back through $P_i$ shows that
$d_iX+p_i$ has valuation $E_i+1$ and $d_iY+p_i$ has valuation at
least $E_i+1$. Since

$$V_i=B(d_iY_i+p_i)-(d_iX_i+p_i),$$

the $H$ additional bits on the first term prove $v_2(V_i)=E_i+1$.
Integrality of $U_i$ also gives $V_i\equiv cp_i\pmod {d_i}$.

Insert $U_i=(cp_i-V_i)/d_i$ into the block recurrence and use (1).
This yields

$$V_{i+1}=c\left(p_{i+1}+d_{i+1}2^{1-\rho_i}\right)
 -\frac{d_{i+1}}{d_i}\frac{3^{n_i}}{2^{A_i}}V_i. \tag{2}$$

Every offset is positive. Odd sign parity supplies a positive-to-positive
edge, whose endpoint is strictly less than its offset, and
$2^{1-\rho_i}\le1/B$. Thus some index satisfies

$$0<V_i<c(p_i+d_i/B). \tag{3}$$

Put $L_i=2^{E_i+1}$. The least possible positive integer in (3) is
$L_i z_i$, where $z_i$ is the least positive odd solution of
$L_i z_i\equiv cp_i\pmod {d_i}$. This is one residue modulo
$2d_i$ and is directly computable; it is not merely the magnitude
bound $V_i\ge L_i$. If all these least representatives exceed or
equal their respective bounds, (3) is impossible.

The bound does not otherwise depend on the final reversal exponent.
It may therefore reject every odd cyclic ordering over a fixed finite
alphabet of normal prefixes, with arbitrary legal reversal exponents.
The evidence checks this for the six-prefix alphabets described in the
[[research/g0_cycles/global_large_reversal_returns/arithmetic_obstructions|large rational-source construction]]
at $H=5,11,21,37$. This finite set of heights is not a uniform theorem
over arbitrary prefixes or all heights.

## Unique positive integer entry

The uncentred rule $U'=(cR-3^nU)/2^A$ has positive offset.
The $U_i$ of an ordinary source are nonzero odd integers, so some
edge has positive odd input $u$ and output $v$. Write
$C=cR,N=3^n,q=2^A$. Then

$$C=Nu+qv. \tag{4}$$

L2057 gives $C/N<q/2^n<q$. Hence $0<u<C/N<q$.
Since $N$ is a unit modulo $q$, there is at most one candidate,
$u=CN^{-1}\bmod q$. The resulting $v$ must be positive and odd.

Neither test universally rejects local entries. A prefix $1^{H-2}$
at $H\ge3$ has $p=d=1$ and permits the terminal candidate
$V=2^{H-1}<c(1+1/B)$. More strongly, the height-31 difference
loop in L1083 passes (4) with $u=v=1$ and $C=N+q$; its reconstructed
ordinary sum is not integral. These examples leave the complete
ordinary return essential. They do not refute the ordinary-source target.
