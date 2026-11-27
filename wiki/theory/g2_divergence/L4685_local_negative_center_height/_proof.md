---
name: theory/g2_divergence/L4685_local_negative_center_height/_proof
title: Local negative-center height in its valid precision regime proof
desc: The sharp contact estimate needs precision large relative to both shadow coordinates; an integer family refutes the unqualified version.
tags: []
sources: []
created: 2026-10-27T23:40:00Z
updated: 2026-10-27T23:40:00Z
---

# Local negative-center height in its valid precision regime proof

***

The positive integer $Pv+Qu$ is at most $M(u+v)$ and is a
positive multiple of $N$. This gives $u+v\ge N/M$.

For the upper bound solve $Qu+Pv=N$ in integers. Since $(P,Q)=1$
and $Q$ is odd, its solutions form
$(u,v)=(u_0+Pj,v_0-Qj)$; changing $j$ changes the parity of $v$.

If $P\ge Q$, choose the unique representative with $v$ odd and
$1\le u\le2P$. Then $Qu\le2PQ\le2M^2<N$, so $v>0$, and

$$
u+v=N/P+(1-Q/P)u\le N/M+2M.
$$

If $Q>P$, choose instead the odd representative $1\le v\le2Q$.
Then $Pv\le2PQ<N$, $u>0$, and

$$
u+v=N/Q+(1-P/Q)v\le N/M+2M.
$$

These representatives exist because the relevant classes have period
$2P$ in the first case and period $2Q$ in the second. A common
divisor of $u,v$ would divide $N$, and $v$ is odd, so the pair is
primitive. Finally $N\ge2M^2+M$ implies $2M\le N/M$.

For the counterexample take $P=N+1,Q=1$. The contact condition is
$N\mid u+v$. Thus every positive center has height at least $N$;
$(u,v)=(N-1,1)$ attains it. Meanwhile
$K-\log_2M=-\log_2(1+2^{-K})$ stays bounded and tends to zero.
The proposed equivalence without a precision threshold is false.

This is a theorem about auxiliary rational centers, not an existence
theorem for a paid positive source. The positive sign ensures a
nonzero contact numerator; beyond that it does not exclude the
signed or quinary controls. A dynamic estimate may use information
not present in $K$ and the local shadow height.
