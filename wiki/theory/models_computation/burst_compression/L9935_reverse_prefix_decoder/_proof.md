---
name: theory/models_computation/burst_compression/L9935_reverse_prefix_decoder/_proof
title: "Exact reverse decoding of a three-integral prefix \u2014 proof"
desc: "A fixed rational tail admits at most two binary prefixes making the finite quotient integral at three."
tags: []
sources: []
created: 2026-10-28T05:03:04Z
updated: 2026-10-28T05:03:04Z
---

# Exact reverse decoding of a three-integral prefix — proof

***

The last summand of $S_j$ is its unique three-adic minimum. Therefore
$v_3(T_j)=-H_j$, and direct division of the partial-sum recurrence gives

$$T_j=q^{-\epsilon_{j-1}}T_{j-1}+u_j.$$

The desired three-integrality is precisely
$v_3(G_l-T_l)\ge2C_l$ for $G_l=-R$. Suppose at a stage $j\ge2$ that
$v_3(G_j-T_j)\ge2C_j$. The value

$$v_3(q^{-\epsilon_{j-1}}T_{j-1})
=-H_{j-1}+2\epsilon_{j-1}$$

is negative and the two possibilities are distinct. The error has
nonnegative valuation and cannot change that value. This proves the
forced bit test. Multiplication by $q^{\epsilon_{j-1}}$ leaves the
next error with valuation at least $2C_{j-1}$.

At $j=1$, $T_0=1$ and the two displayed endpoint tests are exactly the
remaining condition. Reversing the recurrence increases the error
precision by $2\epsilon_{j-1}$ at each step, proving sufficiency as well.
Only the first bit can remain ambiguous.

For the rectangular application, expand

$$P(z)-S_lQ(z)=\sum_k r_kt^k\sum_{i=l+1}^{M-k}
q^{\binom i2+C_i}z^i.$$

After dividing by $q^{C_l}$, every coefficient uses only $C_i-C_l$.
The claimed independence of earlier bits follows. None of these finite
identities supplies a three-adic value for the infinite series.
