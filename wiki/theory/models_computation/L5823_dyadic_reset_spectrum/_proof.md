---
name: theory/models_computation/L5823_dyadic_reset_spectrum/_proof
desc: Exact denominator descent, independent forward descriptions, and persistent holes in the attainable reset costs.
tags: []
sources: []
created: 2026-10-27T10:24:30Z
updated: 2026-10-27T10:24:30Z
---

# theory/models_computation/L5823_dyadic_reset_spectrum/_proof

***

## Definition and finite recursion

Work in $\mathbb Z[1/2]$, with congruences taken modulo $3$. For a
reduced $z=a/2^b$, $b>0$, the integer $a$ is odd. A head is a guarded
word in $P,U,V$ ending at $-1$, stopped at its first integer value. Its
weight is the number of $U,V$ letters; its binary cost counts two for
$P,U$ and one for $V$.

Put $D(-1)=\{0\}$ and $D(a)=\varnothing$ for other integers. At a
noninteger the first-letter decomposition is

$$
D(z)=D(P(z))\;\cup\!!\bigcup_{\substack{L\in\{U,V\}\\L\text{ legal at }z}}
\{1+j:j\in D(L(z))\}.
$$

For $b>2$, $P,U$ reduce the denominator exponent by exactly two;
for $b>1$, $V$ reduces it by exactly one. At the boundary the result
is an integer. For example, the numerator of $P(z)$ is
$4a+2^{b+1}$, whose exact power of $2$ is $4$ when $b>2$.
The division by $3$ in a legal $U,V$ branch does not change its power
of $2$. Thus every child has strictly smaller denominator exponent.
The finitely branching recursion terminates and is complete by induction
on $b$.

The integer terminal rule loses no head to $-1$. At an integer, these
guarded inverse maps are precisely preimages under the literal extension
of $S$ to the integers. An inverse path from an integer $a$ to $-1$
would give $a=S^j(-1)=-1$. The only integer loop at $-1$ is $V$;
such loops belong to a subsequent variable tail, not a first-integer head.

## Exact cost and forward bounds

Reverse a successful head using the formal affine maps

$$
o(z)=\frac{3z+1}{2},\qquad u(z)=\frac{3z}{4},\qquad
p(z)=\frac{z-2}{4}.
$$

Starting at $-1$, the first non-loop step is either $u$ or $p$ and
ends at $-3/4$. Thereafter odd reduced numerators remain odd, so $o$
increases the denominator exponent by one and $u,p$ by two.
Every successful head therefore has binary cost exactly $b$ and weight
at most $b-1$. Conversely every such formal forward word reverses to
a guarded dyadic head. This supplies an independent description of $D$.

All formal images other than the root lie in $[-3/4,\infty)$, an
interval preserved by all three maps. Also, at denominator exponent
$b\geq2$, every numerator is at most $3^{b-2}-2^b$.
Indeed $o^2(z)\geq u(z),p(z)$ for $z\geq-3/4$, so replacing
each two-bit step after the first departure by $oo$ maximizes the
endpoint. These bounds are exact rejection filters, not membership tests.

A more precise forward description writes $z+1=d/2^b$. The initial
states are $(d,b,j)=(1,2,0),(1,2,1)$; subsequent productions are

$$
\begin{aligned}
o:(d,b,j)&\mapsto(3d,b+1,j+1),\\
u:(d,b,j)&\mapsto(3d+2^b,b+2,j+1),\\
p:(d,b,j)&\mapsto(d+2^b,b+2,j).
\end{aligned}
$$

Taking the minimum or maximum at each predecessor is exact because each
map is increasing. For $1\leq j\leq b-1$ the maximum is

$$d_{\max}(b,j)=3^{j-1}(2^{b-j}-1).$$

For $j=0$ only even $b$ occur and $d=(2^b-1)/3$.
One verifies the upper bound by induction in the displayed recurrence.
It is attained by $p^{(b-j)/2}o^j$ when $b-j$ is even, and by
$p^{(b-j-1)/2}uo^{j-1}$ when it is odd, starting at $-1$.
The minimum over all weights, also obtained from that recurrence, is

$$z_{\min}(b)=-\frac23-\frac{(-1)^b}{3\,2^b},\qquad b\geq2.$$

It is attained by $p^{b/2}$ for even $b$, and by
$po p^{(b-3)/2}$ for odd $b$. These extremal bounds do not assert
that every intervening numerator or weight is attained.

## Noninterval spectra and necessary expanding branches

The finite recurrence gives

$$D(-8193/16384)=\{1,2,5,6\}.$$

Witness words for these four weights are respectively

```text
UPPPPPP
UPPPPPU
PVVPUVVPP
PVVPUVVPU
```

The complete recurrence, and independently all formal forward words of
binary cost $14$, exclude weights $3,4$ and every other weight. The
evidence retains both directions of this finite check.

Let $z_0=-8193/16384$ and $z_t=p^t(z_0)$. For every $t\geq1$,

$$-\frac23<z_t<-\frac58.$$

On this interval, both $U(z_t)$ and $V(z_t)$, whenever legal, are
strictly less than $-3/4$ and are not $-1$. They cannot be formal
images of $-1$. Hence $P$ is the only productive first letter and
$P(z_t)=z_{t-1}$, so $D(z_t)=D(z_0)$ for all $t$. The missing
weights persist at unbounded denominator exponents.

At $z=-21/32$, the legal $U$ child is $-7/8$, whose spectrum is
empty. The words $PVP$ and $PVU$ do reach $-1$, at weights $1,2$.
Thus choosing a legal division branch while discarding $P$ can lose
every successful head. The independent positive-integer version of this
failure is recorded in
[[theory/models_computation/L5822_ranked_inverse_budget/_proof|the literal query proof]].

## Actual packet witnesses and integrality

Dyadic reachability alone is not a capture certificate. The following
finite witnesses keep the original $n=12\,8^r-3$ unchanged, begin
at its literal packet exit $X=12\,9^r-3$, and check every actual
integer branch:

| $r$ | Forward word after $X$ | Inverse head | Subsequent $V$ count |
| --- | --- | --- | ---: |
| 63 | `opoooooooououpooopopopooo` | `PPUPPVVPVVVVUUPPUU` | 136 |
| 1023 | `opoooooooooooouoppooppupou` | `PVVUPPUUPVVUPVPPPUU` | 2056 |

Each head sends the propagated formal reference $-3$ to $-1$ and
the actual state to $3^K-1$. The tail ends at $m=2^K-1<n$.
Replaying the inverse word forward from $m$ verifies the common future.
These are finite tests of the optional production; no statement for all
$r=2^h-1$ follows from them.

The formal denominator argument is generic and does not remove native
control basins. The integer identities use the literal plus-map inverse
coefficients. For example $6\xrightarrow{UV}5$ identifies section
values $20$ and $17$ for the plus map, whereas their complete native
$3x-1$ trajectories have cycle minima $5,17$, and their native $5x+1$
trajectories have cycle minima $13,17$. The evidence computes these
trajectories before assigning the labels. No unknown native trajectory,
rational endpoint, or formal head is called a smaller-owner capture.
