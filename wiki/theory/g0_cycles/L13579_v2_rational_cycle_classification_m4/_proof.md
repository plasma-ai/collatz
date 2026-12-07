---
name: theory/g0_cycles/L13579_v2_rational_cycle_classification_m4/_proof
desc: |
  Proof of L13579: derivation of the Lambda and Simons-de Weger bounds on
  (V2) rational cycles, L328 upper bounds on K for m = 1..4, sound
  recursive head pruning, and exact finite integer enumeration.
tags: []
sources: []
created: 2026-12-07T08:23:06Z
updated: 2026-12-07T08:23:06Z
---

# theory/g0_cycles/L13579_v2_rational_cycle_classification_m4/_proof

[[theory/g0_cycles/L13579_v2_rational_cycle_classification_m4/_index|..]]

***

## 1. Universal inequalities on `(V2)` rational cycles

Let $C$ be a positive rational cycle of $T$ with parity word
$O^{k_1}E^{l_1}\cdots O^{k_m}E^{l_m}$ ($k_i,l_i\ge1$), total odd count
$K=\sum_{i=1}^m k_i$, period $n=K+\sum_{i=1}^m l_i$,
$\Delta=2^n-3^K>0$, and $\Lambda=n\ln 2-K\ln 3>0$. Suppose $C$
satisfies `(V2)`, so at every head $i$ ($1\le i\le m$),
$y_i=x_i+1=2^{k_i}a_i$ with $a_i\ge1$ and $v_2(a_i)=0$.

### 1.1 Upper bound on $\Lambda$

At every odd element $x\in C$, $T(x)=(3x+1)/2=\frac32 x(1+1/(3x))$, and
at every even element $T(x)=x/2$. Multiplying $T(x)/x$ around the cycle
gives

$$
1=\frac{3^K}{2^n}\prod_{\substack{x\in C\\ x\text{ odd}}}
\left(1+\frac{1}{3x}\right)
\implies
\Lambda=\sum_{i=1}^m\sum_{t=0}^{k_i-1}\ln\!\left(1+\frac{1}{3 x_{i,t}}\right),
$$

where $x_{i,t}$ ($0\le t<k_i$) are the $k_i$ odd elements of run $i$,
starting at head $x_{i,0}=x_i$. Because
$x_{i,t}+1=(3/2)^t(x_i+1)$, we have
$x_{i,t}=(3/2)^t x_i+(3/2)^t-1\ge(3/2)^t x_i$ for all $t\ge0$. Using
$\ln(1+u)<u$ for $u>0$,

$$
\Lambda<\sum_{i=1}^m\sum_{t=0}^{k_i-1}\frac{1}{3 x_{i,t}}
\le\sum_{i=1}^m\frac{1}{3 x_i}\sum_{t=0}^{k_i-1}\left(\frac23\right)^t
<\sum_{i=1}^m\frac{1}{x_i}.
$$

Since $a_i\ge1$ implies $x_i=2^{k_i}a_i-1\ge 2^{k_i}-1\ge1$, and since
$T$ increases along odd runs and decreases along even gaps (so the
cycle minimum $x_{\min}$ is attained at one of the $m$ heads), we
obtain

$$
0<\Lambda<\sum_{i=1}^m\frac{1}{x_i}
\le\min\!\left(\sum_{i=1}^m\frac{1}{2^{k_i}-1},\;\frac{m}{x_{\min}}\right)
\le m.
\tag{1}
$$

### 1.2 Simons–de Weger ceiling and `L328` cap on $K$

Rotate the cycle so that head $1$ attains $x_1=x_{\min}$, and put
$y_1=x_{\min}+1$. For every $1\le j\le m$, `(V2)` gives
$2^{k_j}\le y_j$, so $k_j\le\log_2 y_j$. For $1\le j<m$, $l_j\ge1$
gives

$$
y_{j+1}=1+\frac{(3/2)^{k_j}y_j-1}{2^{l_j}}
\le\frac{(3/2)^{k_j}y_j+1}{2}
<(3/2)^{k_j}y_j
\le(3/2)^{\log_2 y_j}y_j
=y_j^\alpha,
$$

where the strict inequality holds because
$(3/2)^{k_j}y_j\ge(3/2)\cdot 2=3>1$. By induction,
$\log_2 y_j\le\alpha^{j-1}\log_2 y_1$ for $1\le j\le m$, and summing
$k_j\le\log_2 y_j$ gives

$$
K\le S_m\log_2(x_{\min}+1).
\tag{2}
$$

Combining (1) ($x_{\min}<m/\Lambda$) with (2) yields the joint
$(K,n)$-pair filter

$$
0<\Lambda<m\qquad\text{and}\qquad
K<S_m\log_2\!\left(1+\frac{m}{\Lambda}\right).
\tag{3}
$$

By [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 (tier 1)]],
$\Lambda=(K\ln 2)|n/K-\log_2 3|>(\ln 2/360)K^{-133/10}$ for all $K\ge1$.
Substituting into (3) gives

$$
K<S_m\log_2\!\left(1+\frac{360}{\ln 2}\,m K^{133/10}\right).
\tag{4}
$$

Put $g_m(K):=K-S_m\log_2(1+(360/\ln 2)m K^{133/10})$. For every $K>0$,

$$
g'_m(K)=1-\frac{13.3\,S_m}{K\ln 2}\cdot
\frac{(360/\ln 2)m K^{133/10}}{1+(360/\ln 2)m K^{133/10}}
>1-\frac{13.3\,S_m}{K\ln 2}.
$$

Since $13.3/\ln 2<19.2$, we have $g'_m(K)>0$ for all $K\ge 20 S_m$.
Direct 100-digit evaluation (`evidence/main.py`) confirms
$20 S_m<K_m+1$ and $g_m(K_m+1)>0$ for $(m,K_m)\in\{(1,96),(2,310),(3,693),(4,1356)\}$.
Therefore every `(V2)` positive rational cycle satisfies
$K\le 96, 310, 693, 1356$ for $m=1,2,3,4$ respectively.

## 2. Sound recursive pruning from the minimal head

For each $m\in\{1,2,3,4\}$ and each $K\in[m,K_m]$, every integer $n$
with $0<\Lambda=n\ln 2-K\ln 3<m$ lies in
$[\lfloor K\alpha\rfloor+1,\,\lfloor(K\ln 3+m)/\ln 2\rfloor]$.
Applying the necessary condition (3) (with generous safety margin
$+10^{-9}$ in `evidence/main.py`, and cross-checked in 100-digit
`Decimal` arithmetic) retains exactly:

- $m=1$: $2$ pairs (`(1, 2)` and `(1, 3)`), max $K=1$;
- $m=2$: $11$ pairs, max $K=10$;
- $m=3$: $33$ pairs, max $K=29$;
- $m=4$: $84$ pairs, max $K=46$.

Fix a surviving pair $(K,n)$ with $E:=n-K\ge m$ and $\Delta=2^n-3^K>0$,
and rotate any candidate `(V2)` cycle so that head $1$ attains
$x_1=x_{\min}$. By (1), $y_1=x_{\min}+1<1+m/\Lambda$, so setting
$M:=\log_2(1+m/\Lambda)$ we have $\log_2 y_1<M$. By induction on
$j=1,\dots,m-1$:

1. $k_1\le\lfloor\log_2 y_1\rfloor\le\lfloor M\rfloor$, and given an upper
   bound $\log_2 y_j<U_j$, the value at the end of run $j$ satisfies
   $\log_2((3/2)^{k_j}y_j)<U'_j:=k_j(\alpha-1)+U_j$.
2. Because $y_{j+1}=1+((3/2)^{k_j}y_j-1)/2^{l_j}\ge 2^{k_{j+1}}$, we
   must have both $2^{k_{j+1}}\le(3/2)^{k_j}y_j$ (so $k_{j+1}<U'_j$)
   and $2^{l_j}(2^{k_{j+1}}-1)<(3/2)^{k_j}y_j$, yielding

   $$
   l_j<U'_j-\log_2(2^{k_{j+1}}-1).
   $$

3. Moreover $y_{j+1}<(3/2)^{k_j}y_j/2^{l_j}+1<2^{U'_j-l_j}+1$, giving a
   sound upper bound $U_{j+1}:=\log_2(2^{U'_j-l_j}+1)$ for the next
   head.
4. Finally, $\sum_{i=1}^m 1/(2^{k_i}-1)>\Lambda$ holds by (1).

Adding safety slack ($+10^{-7}$ on $M$, $+1$ on every integer loop
ceiling, and $-10^{-12}$ on the $\Lambda$ sum test) guarantees zero
floating-point pruning loss.

## 3. Exact integer verification and complete counts

For every surviving tuple $(k_1,\dots,k_m;l_1,\dots,l_m)$, `evidence/main.py`
computes the exact integer numerator $\Delta a_1$ from the closed form

$$
\Delta a_1=\sum_{j=1}^m 2^{\sum_{r=1}^{j-1}(l_r+k_{r+1})}\,
3^{\sum_{r=j+1}^m k_r}\,(2^{l_j}-1),
$$

iterates the exact integer recurrence
$2^{l_j+k_{j+1}}(\Delta a_{j+1})=3^{k_j}(\Delta a_j)+\Delta(2^{l_j}-1)$
verifying exact divisibility at each step, exact closure back to
$\Delta a_1$, oddness of every $\Delta a_j$, and $\Delta a_j\ge\Delta$
($a_j\ge1$), then canonicalizes modulo cyclic rotation and tests
primitivity.

Exhausting all surviving tuples in exact integer arithmetic yields:

- **$m=1$:** $1$ primitive cycle (`(1, 2)`, $\{1,2\}$), $0$
  non-primitive; `(1, 3)` has $\Delta a_1=3<5=\Delta$.
- **$m=2$:** $5$ primitive cycles (`(3, 5)`: $1$; `(5, 8)`: $4$) and
  $1$ non-primitive (`(2, 4)`), cross-checked over all $925$ pairs with
  $0<\Lambda<2.01$ up to $K\le320$ and unpruned up to $K\le100$.
- **$m=3$:** $35$ primitive cycles (all $n\le27$, $K\le17$; $500$
  tuples checked) and $1$ non-primitive (`(3, 6)`).
- **$m=4$:** $1{,}833$ primitive cycles across $9$ cells
  (`(6, 10): 1`, `(8, 13): 11`, `(10, 16): 83`, `(13, 21): 1`,
  `(15, 24): 26`, `(17, 27): 1435`, `(22, 35): 1`, `(29, 46): 219`,
  `(41, 65): 56`, of which $122$ have $n\le25$; $44{,}860$ tuples
  checked) and $6$ non-primitive cycles. $\square$
