---
name: theory/g0_cycles/unit_support/L7851_adjacent_completion_classification/_proof
desc: |
  Self-contained author proof with its exact scope and limitations.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/g0_cycles/unit_support/L7851_adjacent_completion_classification/_proof

***

Let $u=\min(n,y)$, $v=\max(n,y)$ and $d=v-u$. Any common divisor of
$n,y$ divides $3n+1-2^e y=1$, so $\gcd(u,d)=1$. The completion is
$u(3v+1)/d$, hence it is integral exactly when $d\mid3u+1$.
Reducing the ordinary equation modulo $d$ gives $3u+1\equiv2^e u$.
Thus integrality is equivalent to $d\mid2^e$. Since the states are distinct
and odd, $d=2^b$ for $1\le b\le e$.

For $e=1$ one has $y>n$ and $y-n=(n+1)/2=2^b$ with $b=1$.
This forces $n=3$, excluded by hypothesis. For $e\ge2$, the distinctness
assumption forces $n>y$, and substitution of $n=y+2^b$ gives

\[
 (2^e-3)y=3\cdot2^b+1.
\]

If $e\ge5$, the condition $b\le e$ implies
$y\le3+10/(2^e-3)<4$. Positivity, oddness and $3\nmid y$ force $y=1$.
Then $2^e-4=3\cdot2^b$ has $b=2$ by its $2$-adic valuation and forces
$e=4$, a contradiction. For $e=2,3,4$, checking $1\le b\le e$
leaves respectively $(n,y)=(17,13),(13,5),(5,1)$; the other integral
case $(9,7)$ has $3\mid n$ and is excluded. Substitution verifies the
three retained edges and yields completed parameters $169,25,4$.
All three edges lie on the path to $1$, proving the cycle consequence.

For the last assertion write $x<y$ and
$t=x(3y+1)/(y-x)$. If integral, $3\nmid(y-x)$, as its numerator is
prime to $3$. Thus $y\equiv-x\pmod3$, whence
$y-x\equiv x\pmod3$ and $t\equiv1\pmod3$.
Neither $t$ nor $t+1$ is divisible by $3$. One direct completion cannot be
a multiplier-$3$ literal pair, but repeated completion can pass this restriction.
