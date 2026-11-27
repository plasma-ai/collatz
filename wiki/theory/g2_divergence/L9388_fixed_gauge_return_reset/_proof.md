---
name: theory/g2_divergence/L9388_fixed_gauge_return_reset/_proof
title: "Fixed-gauge return resets — proof"
desc: "Exact branch budgets yield a moving cone and a strip escape bound; three rational recurrences remove the depth hypothesis for gauge seven."
tags: []
sources: []
created: 2026-10-28T06:45:00Z
updated: 2026-10-28T06:45:00Z
---

# Fixed-gauge return resets — proof

***

Write $e=x\bmod2$, $\delta=y\bmod2$. Direct substitution in
$E=q(y+1)-K(x+1)$ gives

| $(e,\delta)$ | $q'$ | $E'$ |
| --- | --- | --- |
| $00$ | $q$ | $(E+q-K)/2$ |
| $11$ | $q$ | $3E/2$ |
| $10$ | $3q$ | $(3E+3q)/2$ |
| $01$ | $q/3$ | $(E-K)/2$ |

These are identities on the same actual pair. The integer $j_0$ is
fixed initially and never reset at a return.

## Moving cone and exact poles

Suppose $q\ge K$, $E\ge(q-K)/2$, and $q'\ge K$. The lower bounds for
$E'-(q'-K)/2$ on the four branches are respectively

$$
\frac{q-K}{4},\quad \frac{q-K}{4},\quad
\frac{3q-K}{4},\quad \frac{q-3K}{12}.
$$

The last branch has $q/3\ge K$, so all four are nonnegative.

At a pole $E=0$ with $q>K$, both $q$ and $K$ are odd integers.
The equality $q(y+1)=K(x+1)$ gives the same finite valuation for
$x+1$ and $y+1$. Common odd steps keep $E=0$ until their first common
zero. This zero enters the cone at $E'=(q-K)/2$.
If $K$ is not a power of three, every $q\ge K$ is strictly greater
than $K$, so the cone excludes subsequent poles until $q<K$.

If $q<K$ only finitely often, an eventual pole would therefore be the
last pole after its finite common-odd wait. This contradicts cofinal
poles. Thus $q<K$ cofinally. For $K=7$, powers of three below seven
have $j\le1$.

Positivity and ordinary integrality ensure that the common-odd wait
terminates: its length is $v_2(x+1)<\infty$. The negative state $-1$
shows why an all-odd formal wait cannot replace this premise. If $K$
is a power of three, $q=K,E=0$ is value identity and is intentionally
excluded from the pole conclusion.

## Strip crossings with short insertions

Set $A=K/q$ and $\beta=E/q$. The cone

$$
A\le\tfrac14,\qquad \beta\ge\tfrac14                \tag{1}
$$

is invariant as long as $A'\le1/4$. The four updates for $\beta$ are

$$
\frac{\beta+1-A}{2},\qquad \frac{3\beta}{2},\qquad
\frac{\beta+1}{2},\qquad \frac{3\beta-A'}{2},
$$

which prove (1) by inspection.

Let $M=K(3/2)^H$, and suppose, toward a contradiction, that the whole
sufficiently late tail has $q\ge4M$. In particular $j\ge0$, so $q$
is odd and $E$ is an integer. A positive-to-negative crossing can occur
only on an insertion and must start at

$$
E=r\in\{1,3,\ldots,K-2\}.                            \tag{2}
$$

At such a crossing the output odd run has length $h\le H$. During
this run only $11$ and $01$ occur. Starting from $|E|<K$, the budget
updates give $|E|\le K(3/2)^H=M$ throughout the run.
At its first output zero, therefore, $\beta\ge-1/4$ and $A\le1/4$.
The next branch is $00$ or $10$, and the corresponding update sends
$\beta$ to at least $1/4$. The invariant cone then gives
$E=q\beta\ge M\ge K$ forever. Another crossing (2) is impossible.
This contradicts cofinal crossings and proves $q<4M$ cofinally.

## Gauge seven without a depth premise

Still argue by contradiction from a tail with $q\ge108$. At a
crossing $r$ is one of $1,3,5$. While the output remains odd, its
shifted value $y+1$ is even and $q,K$ are odd. Consequently $E$ is
odd exactly when $x$ is even. The entire following output odd run
therefore follows the scalar recurrence

$$
E\longmapsto
\begin{cases}
3E/2,& E\text{ even},\\
(E-7)/2,& E\text{ odd}.
\end{cases}                                             \tag{3}
$$

The exact prefixes from $r=1,3,5$ are

$$
\begin{aligned}
&1,-3,-5,-6,-9,-8,\\
&3,-2,-3,-5,-6,-9,-8,\\
&5,-1,-4,-6,-9,-8.
\end{aligned}
$$

Each next enters the cycle $-12,-18,-27,-17,-12$. Thus $|E|\le27$
for every length of the output odd run. The preceding argument with
$M=27$ applies: the first output zero enters (1), precluding further
crossings. Hence $q<108$ cofinally, equivalently $j\le4$ cofinally.
Only the displayed finite recurrences are used; no general theorem
about rational Collatz orbits is assumed.

## Controls and scope

Cofinal strip crossings are possible with resets. The ordinary pair
$(x_0,y_0,K,j_0)=(33,32,5,0)$ reaches
$(x,y,j,E)=(2,1,2,3)$ at clock 17. It alternates with
$(1,2,1,-1)$ forever, returning below $q=K$. Both orbits converge.

The cone uses the positive carry. For the signed $3x-1$ map, the
shifted budget is $E=q(y-1)-K(x-1)$. At $(x,y,q,K)=(40,6,9,1)$ it
is 6, above $(q-K)/2=4$, while the following common zero makes it
$-1$. Exporting the positive cone unchanged is false. With shift
$h=1/(Q-2)$, the analogous cone $E\ge h(q-K)/2$ also works for
positive $5x+1$. Indeed, for general positive odd $Q\ge3$ its four
boundary differences are

$$
\frac{h(q-K)}4,\quad \frac{h(Q-2)(q-K)}4,\quad
\frac{h(Qq-QK+2K)}4,\quad
\frac{h((Q-2)q-QK)}{4Q}.
$$

The last branch requires $q/Q\ge K$, making its numerator
nonnegative too. A necessary reset condition alone supplies no proper
source for either positive map.
