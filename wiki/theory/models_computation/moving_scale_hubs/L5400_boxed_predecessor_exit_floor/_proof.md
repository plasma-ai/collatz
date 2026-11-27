---
name: theory/models_computation/moving_scale_hubs/L5400_boxed_predecessor_exit_floor/_proof
title: "A boxed predecessor floor supplies first-exit pressure: argument"
desc: "Exact argument and scope for the claim."
created: 2026-10-26T17:05:24Z
updated: 2026-10-26T17:05:24Z
---

# A boxed predecessor floor supplies first-exit pressure: argument

***

Write \(C(n)=n/2\) on even integers and \(C(n)=3n+1\) on odd
integers. In
[[theory/g2_divergence/b1/L149_kl_ladder_rung4/_proof|L149's box construction]],
Step A chooses a fertile odd non-cycle predecessor
\(u=(2^s b-1)/3<64b/3\), with \(s\le6\). The path
\(u,2^sb,2^{s-1}b,\ldots,b\) has maximum at most \(64b\).
This selection also works when \(b\) is on a cycle.

For \(x\ge64b\), append that path to each box predecessor of \(u\).
The class bound (4.1), with its min-normalized class vector, gives
\(P_u^{C,*}(x)\ge\Delta(x/u)^\theta\), where
\(\Delta=2^{-1107/32}78874533/403527065\).
Steps E--F certify \(c\le\Delta(3/64)^\theta\). Thus the concatenated
paths give \(P_b^{C,*}(x)\ge c(x/b)^\theta\).
Compression from \(C\) to \(T\) only removes intermediate vertices.
The removed vertices are \(1\pmod3\), so the target \(b\equiv2\pmod3\)
is retained. This proves the claimed \(T\)-box bound.

If \(b\) exits height \(A\) at \(a_A\), every boxed predecessor with
box \(A-1\) reaches \(b\) before exiting and then has the same first
exit. This gives \(\Phi_A(a_A)\ge c((A-1)/b)^\theta\).
On an unbounded orbit fix \(b\) just after an odd step; arbitrarily long
halving alone cannot give an unbounded orbit. For every integer \(A>b\)
the first crossing satisfies \(A\le a_A\le(3A-2)/2\).
The lower bound at this one fixed \(b\) contradicts any stated upper
exponent \(\rho<\theta\) on unbounded heights.

Finally, each first-exit fibre is a union of halving rays within
\([1,A)\). Its odd representatives are counted by \(R_A\), and every
ray has at most \(1+\lfloor\log_2(A-1)\rfloor\) members. Hence

\[
R_A(a)\le\Phi_A(a)\le
(1+\lfloor\log_2(A-1)\rfloor)R_A(a).
\]

The same fixed-root lower bound divided by this logarithmic factor
still contradicts an odd-cohort upper exponent below \(\theta\).
This uses actual integer predecessors, not paths counted with multiplicity.

Unrestricted ancestors cannot replace boxed ancestors: at \(A=64\),
\(23\) first exits at \(80\), whereas \(27\) first exits at \(71\)
and later reaches \(23\). The finite evidence reconstructs both paths.
