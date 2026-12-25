---
name: theory/g2_divergence/L14513_bilateral_hankel_determinants/evidence
desc: |
  Enclose the one-point series constant and verify three supporting
  lines. Test the bilateral recurrence and column powers, then
  minimize the Taylor costs over all permutations through order six.
tags: []
sources: []
created: 2026-12-24T01:19:52Z
updated: 2026-12-24T01:20:01Z
---

# theory/g2_divergence/L14513_bilateral_hankel_determinants/evidence

[[theory/g2_divergence/L14513_bilateral_hankel_determinants/_index|..]]

[[theory/g2_divergence/L14513_bilateral_hankel_determinants/evidence/main.py|main.py]]: ...

***

Run from the repository root.

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L14513_bilateral_hankel_determinants/evidence/main.py
~~~

Allow a few seconds. Both modes use integers and fractions,
the standard library and the repository checker. The program
contains all inputs. The optional `--quick` flag reduces the
order limit $N$ from six to three and keeps all scalar checks.

## Strict margins

For $\sum_{j\ge0}(aj+b)^{-2}$ sum 256 terms and put
$x=256+b/a-1/2$. Bound the remaining sum by $A(x)/a^2$
and $B(x)/a^2$, where
$$
 A(x)=1/x-1/(12x^3),\qquad B(x)=A(x)+7/(240x^5).
$$
Indeed with $D=x(x+1)$ the differences at $x,x+1$ minus
$(x+1/2)^{-2}$ are respectively
$$
 \frac{-(7D+1)}{48D^3(D+1/4)},\qquad
 \frac{155D^2+63D+7}{960D^5(D+1/4)} .
$$
Telescope and use opposite endpoints for the two series in $Z$.
The program keeps the exact fractions through the last comparison.

Use $S=F'(u)$ and $E=F(u)+(1-u)S$ in the
[proof](../_proof.md). The right branch is convex since
$F''(v)=7v-3\tau-c$ is nonnegative at $\tau+c$ and increasing.
The program checks this endpoint, $S>0$, a negative line value
at $\tau+c$ and a positive lower bound on $R$. With $R_+$ the
upper endpoint, it checks the following strict inequalities.

| $(\tau,c,u)$ | Test |
| --- | --- |
| $(0.287,0.052,1)$ | $E/R_+>3.05471925$ and $E/R_+>3\cdot1.01823$ |
| $(0.275,0.056,0.995)$ | $E>3R_+$. For $v=S/(E-3R_+)$ check $3v<580$, $v+1<195$ and $v+2<196$. |
| $(0,0.115,0.815)$ | $3^{306}<2^{485}$ and $0<S<5.380005(E-(485/306)R_+)$ |

## Finite determinant checks

For $(q,\alpha)=(2,-2),(3/2,2)$ solve the recurrence both
ways from index $-1$ on both coordinate vectors. Apply each
filter directly and check the recurrence for $0\le L\le N$
and $-N\le k\le 2N-2$. At $(3/2,2)$ also apply the row and
column filters to individual tail terms for $M=N-1$, $L=1$,
$1\le s\le N+1$ and all $N^2$ entries. This tests vanishing
for $s\le j$ and retains the power $\alpha^{i+j-M+s}$.

For $1\le n\le N$ and $0\le M+L\le m\le n$ with
$M,L\ge0$, minimize the tail cost over $j+1\le s\le n+1$.
The cost increases thereafter since $M+L\le n$. Enumerate both
shift counts for the derivative cost. For each permutation start
with all derivative rows and take the $m$ cheapest changes to
tail rows. Compare the minimum over permutations to the formula
in the proof for all 209 tuples, or 34 in quick mode.

These finite checks test steps of the proof. They do not
establish the determinant bounds at arbitrary order, the
height estimates or any asymptotic approximation statement.
