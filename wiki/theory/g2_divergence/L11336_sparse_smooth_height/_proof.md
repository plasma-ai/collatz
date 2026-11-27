---
name: theory/g2_divergence/L11336_sparse_smooth_height/_proof
title: Counting integers admitting small smooth-value height — proof
desc: "An elementary dyadic upper bound for cheap primitive local rows; it supplies no distribution theorem for a fixed orbit."
tags: []
sources: []
created: 2026-10-29T12:00:00Z
updated: 2026-10-29T12:00:00Z
---

# Counting integers admitting small smooth-value height — proof

***

For a witnessing row put $P=\max(a,|b|)$ and $H=M/K$.
Then $K\le M$, $a\le H$ and $|b|\le H\le Y/4$.
In particular $Z=aX+b>0$. Write $Z=SK$, $S=2^u3^v$.
For $X\in[Y,2Y]$,

$$\frac{3aY}{4K}\le S\le\frac{9aY}{4K}\le\frac{9MY}{4}.$$

For each $v$ the allowed interval has ratio 3, and so contains at most
two powers of 2. The number of $S$ for fixed $a,K$ is at most
$L=2(1+\lfloor\log_3(9MY/4)\rfloor)$.
For fixed $a,K,S$, at most $2M/(Ka)+1$ integers $X$ satisfy
$|SK-aX|\le M/K$. Omitting coprimality and prime-removal restrictions
only enlarges the count. Since $\sum_{a\le H}1/a\le1+\log H$,

$$\begin{aligned}
\#\{X\}&\le L\sum_{K\le M}\frac{M}{K}
       \left(3+2\log\frac{M}{K}\right)\\
&\le LM(3+2\log M)(1+\log M).
\end{aligned}$$

For $M=D(2Y)^\gamma$, the range $M\le Y/4$ holds eventually. The
bound is $O_{D,\gamma}(Y^\gamma\log^3 Y)$. Summing dyadic intervals
gives density zero.

**Scope.** A single ordinary orbit may lie in this exceptional set.
This count proves no orbit equidistribution and cannot exclude a uniform
paid schedule without a further fixed-source arithmetic input.
It is compatible with all native-five and signed-three cycle controls.

**Verification record.** Author proof, tier 0; no independent review.
The retained replay compares a direct $(a,K,S)$ enumeration with the
complete local-row census on the 16 domains
$Y\in\{32,64,128,256\}$, $M\in\{1,2,4,8\}$.
Those checks are finite corroboration, not the proof of the bound.
