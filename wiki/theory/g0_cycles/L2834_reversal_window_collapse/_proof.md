---
name: theory/g0_cycles/L2834_reversal_window_collapse/_proof
desc: "A sufficiently small difference numerator makes every ordinary complementary reversal a closed cycle."
tags: []
sources: []
created: 2026-10-27T13:00:00Z
updated: 2026-10-27T13:00:00Z
---

# theory/g0_cycles/L2834_reversal_window_collapse/_proof

[[theory/g0_cycles/L2834_reversal_window_collapse/_index|..]]

***

Put $n=2x-S$, $L=2^{a+h+1}$. The path equations and $DS=d(B+C)$ give

$$
U_t=\frac{An+dG}{2^a},\qquad Mn+dG=-L\delta.
$$

A reversal means that $n$ lies strictly between $0$ and $\Gamma/A$.
If $\Gamma>0$, substitute $n=(\Gamma-L\delta)/M$ to obtain

$$
\delta<\Gamma/L,\qquad
\delta>-\Gamma/(2^{h+1}A).
$$

Changing the sign of $\Gamma$ reflects the interval. If $\Gamma=0$,
$nU_t=An^2/2^a$ cannot be negative. Both $y$ and $X$ are odd, so
$\delta$ is even. Under $|dG|\le2^{h+2}A$, both strict bounds lie
between $-2$ and $2$, inclusive only at an excluded endpoint:
$2A/2^a<2$. Thus $\delta=0$. Now $X=y$ and sum closure gives $Y=x$.
Conversely a closed pair has $U_t=-U_0$, and reverses exactly when
$x\ne2^hy$. This proves the collapse statement, including its boundary.

For any $u>0$, the positive even integers strictly below $u$ number
$\lceil u/2\rceil-1$. Apply this to both sides of the open window to
obtain the stated number of nonzero even defects. The word's actual
congruence may reduce it further. With the fixed convention $G=B-C$,
that congruence is

$$
\delta\equiv-dG L^{-1}
\equiv+dG(2^{h+1}A)^{-1}\pmod M.
$$

The second sign is positive because $2^a\equiv-A\pmod M$.
At forcing 187 and $e=(1,1,3),f=(1,3,1)$ one has
$G=-12,M=59,\delta=24$, which checks this sign directly.
Evenness must also be retained, giving a single class modulo $2M$.

The exact evidence checks all ordinary-sum words in the specified small
cells against literal forward paths. It also checks the nonclosed
forcing-187 reversal, which is outside the collapsed window. No
literal-unit source is excluded by this theorem.
