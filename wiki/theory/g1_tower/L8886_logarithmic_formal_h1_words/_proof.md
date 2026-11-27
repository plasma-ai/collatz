---
name: theory/g1_tower/L8886_logarithmic_formal_h1_words/_proof
title: "Proof: Logarithmic complete words separate two H1 height tests"
desc: "Explicit formal H1 words with balanced or quadratic-decaying source scales separate pointwise size, ordinary packing, and the remaining bank problem."
tags: []
sources: []
created: 2026-10-28T02:39:35Z
updated: 2026-10-28T02:39:35Z
---

# Proof: Logarithmic complete words separate two H1 height tests

***

Set $\alpha=\log_2(3/2)$. The increment of the quantity whose floor
defines $G_j$ is

$$d_j\alpha-\beta\log_2\frac{j+2}{j+1}.$$

It exceeds $8\alpha-2>2$ and is less than $d_j$. Hence its floor
difference obeys $1\le g_j\le d_j$. Also $d_j$ is nondecreasing,
tends to infinity, and increases by at most one at each step. The floor
inequality gives the stated interval for $C_j$.

At an odd position of remaining depth $r\le d_j$, comparison with the
next run start of depth $d_{j+1}$ is necessary for pd. It gives

$$5r\ge3d_{j+1}-2g_j\ge d_j.$$

At an even position, the next start has strictly positive discounted
depth since the remaining even gap is at most $g_j\le d_j\le d_{j+1}$;
such a position is not pd. The run depths are logarithmic, whereas time
grows at least linearly, so discounted maxima are attained. All late
pd depths tend to infinity, proving formal H1 without an integer bank.

For $\beta=0$, every source deposit
$C_{j+1}(1-2^{-g_j})$ is greater than $1/4$ and at most one. Thus
$F_j$ diverges, and bounded $C_j$ makes $R_j$ bounded. The negative-bank
exclusion is exactly [[theory/g1_tower/L8883_h1_source_ratio_exclusion/_index|L8883]], not a conclusion from the real sum.
But

$$2^{d_j}C_j-F_j\le256\sqrt{j+1}-1-j/4\le262141/4.$$

The last bound follows by completing the square in $\sqrt{j+1}$.
Thus $x=65536$ satisfies every pointwise size inequality, although it
cannot realize this complete word. This is why distinct integer values
in the packing proof carry information absent from pointwise size.

For $\beta=2$, the deposits are at most $1/(j+2)^2$, so $F_j$ converges
to a finite value at least one. The displayed bounds on $C_j$ then give
$(x+F_j)/C_j=\Theta(j^2)$. Also $2^{d_j}C_j$ is bounded, so a fixed
large $x$ again meets the pointwise inequalities. The premise $y_j=O(j)$
of the packing contradiction is absent. No integrality of these positive
real reconstructions is asserted.

## Verification record

Author-recorded proof. Finite author checks supplement the derivation;
no independent verification or external value theorem is asserted.
