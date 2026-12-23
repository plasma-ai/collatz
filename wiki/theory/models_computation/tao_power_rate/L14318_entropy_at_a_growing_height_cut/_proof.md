---
name: theory/models_computation/tao_power_rate/L14318_entropy_at_a_growing_height_cut/_proof
desc: |
  Sum early exits through a growing parity length. Compare the
  other labels to the law of the first tilted minimum with a
  logarithmic weight on the errors. Inserting one height at a
  time identifies the remaining entropy losses.
tags: []
sources: []
created: 2026-12-23T00:38:24Z
updated: 2026-12-23T00:38:24Z
---

# theory/models_computation/tao_power_rate/L14318_entropy_at_a_growing_height_cut/_proof

[[theory/models_computation/tao_power_rate/L14318_entropy_at_a_growing_height_cut/_index|..]]

***

Use the notation of
[[theory/models_computation/tao_power_rate/L14318_entropy_at_a_growing_height_cut/_index|the statement]].
We use the tilted minimum law of L13778 and the strict arrival sum
of L13814. Write $\sigma=1/128$ and $\ell(x)=\lfloor\log_2 x\rfloor$.
Raw mass means the sum of $1/x$ before division by $Z_Y$.
We use $\epsilon$ for a positive absolute exponent that can
decrease between bounds.

## 1. Heads and strict arrivals

Let $\tau(x)$ be the first index minimizing $2^{\sigma i}T^i x$.
Since $T^i x\ge1$, comparison with date zero gives
$$
 \tau(x)\le128\log_2 x,\qquad P(x)\le x,\qquad
 \max_{0\le i\le\tau(x)} T^i x\le x^{129}.                    \tag{4}
$$
The last bound uses $Tu\le2u$. Halving strictly decreases the
tilted value. Thus $P(x)$ is odd and $P(2x)=P(x)$. Restarting at
any $i\le\tau(x)$ gives $\tau(T^i x)=\tau(x)-i$. In particular
$P(x)$ is a head, meaning $P(P(x))=P(x)$.

Write $D=\{z:P(z)=z\}$. A head is fertile if $3\nmid z$.
By [[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778 (a) and (b)]],
$\pi$ is supported exactly on the fertile heads, $\pi_z\asymp1/z$
there, and $p_C=\pi(C)$ for each full component $C$. Every such
component contains a fertile head. Take an odd site $x$ after any
initial halvings and use $P(Tx)$. The odd departure gives a unit
modulo three and subsequent steps preserve this property.

For odd $z$ let $M_z(U)$ be the raw mass of starts $x\le U$
admitting an $r\ge0$ with
$$
 T^r x=z,\qquad 2^{\sigma i}T^i x>2^{\sigma r}z
                       \quad(0\le i<r).
$$
For $z\in D$ this is exactly the mass with $P(x)=z$. For any odd
$z$ the test is unchanged by removing initial halvings, since $z$
cannot occur before they finish. By
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814 (2)]]
the sum restricted to odd starts is
$(b_z\ln(U/z)+O(1))/z$ for $U\ge z$, with $b_z=O(1)$ and
$2b_z=z\pi_z$ for heads. Sum at $U/2^a\ge z$ with weights
$2^{-a}$. Since $\sum_{a\ge0}2^{-a}=2$ and
$\sum_{a\ge0}a2^{-a}<\infty$, this gives uniformly
$$
 M_z(U)=\frac{2b_z}{z}\ln(U/z)+O(1/z)\qquad(U\ge z).           \tag{5}
$$
Indeed the missed tail of the coefficient costs
$O((z/U)\ln(U/z))=O(1)$ before division by $z$. For $U<z$ the
mass vanishes. Subtracting (5) at the ends of any octave gives
raw mass $O(1/z)$ there, including a truncated octave.

## 2. Parity estimates

Let $q_i(x)$ count odd departures up to date $i$, excluding the
departure at $i$. Write
$$
 T^i x=A_i(x)(x+d_i(x)),\qquad A_i(x)=3^{q_i(x)}2^{-i},
 \qquad d_i(x)=\sum_{\substack{0\le t<i\\T^t x\ {\rm odd}}}
                         \frac{2^t}{3^{q_{t+1}(x)}}<2^i.        \tag{6}
$$
The formula follows by adding one step. The first $i$ parities
are in bijection with residues modulo $2^i$. Indeed for the two
lifts differing by $2^i$ the states at date $i$ differ by
$3^{q_i}$, so the next bit distinguishes them. On a whole octave
$[2^\ell,2^{\ell+1})$ with $\ell\ge i$, the fraction having
$q_i\ge ai$ for fixed $a>1/2$ is at most
$((1+e^t)e^{-at}/2)^i$. For small fixed $t>0$ the base is below
one by its derivative at zero. On a truncated octave the same
bound holds for the count divided by $2^\ell$.

For $z\ge2^i$, if $T^i z\ge2^{-\sigma i}z$ then (6) gives
$$
 q_i(z)\ge\frac{(1-\sigma)i-1}{\log_2 3}.                     \tag{7}
$$
The coefficient of $i$ exceeds $1/2$. Apply this to heads with
$i=\ell(z)$. The exponential saving on each octave gives
$$
 \sum_{\substack{z\in D\\z>U}}\frac{(1+\ln z)^2}{z}
                    \ll U^{-\epsilon}\qquad(U\ge1).             \tag{8}
$$
In particular $H(\pi)<\infty$. On each octave of starts, (5)
and (8) bound the raw sum of $(1+\ln P(x))^2$ by an absolute
constant.

## 3. The entropy from early exits

Let $j(x)$ be the first date with $T^{j(x)}x>Y$, infinite if
there is no such date. Call $x\le Y$ early if $j(x)\le\ell(x)$,
and late otherwise. Write $E$ for the early starts and $W$ for
their raw mass.

An early exit at $j$ forces $T^j x>x$ and $x\ge2^j$. By (6),
$q_j(x)>(j-1)/\log_2 3$, exceeding $11j/20$ for large $j$.
Thus the raw mass on each possible octave is $O(e^{-c j})$
for some $c>0$. Also $Tu+1\le(3/2)(u+1)$, so
$$
 x+1>(2/3)^j(Y+1).                                             \tag{9}
$$
This leaves $O(1+j)$ octaves and gives $\ln(Y/x)=O(1+j)$.
The total raw mass at date $j$ therefore decays exponentially.

Set $m=\lfloor(\log_2 Y)/100\rfloor$. Every exit by $m$ is early
for large $Y$ by (9), and the later early dates cost
$O(Y^{-\epsilon})$. In a fixed $m$-bit word (6) makes the test
for exit by $m$ exactly
$$
 x>\min_{0\le i\le m}(Y/A_i-d_i).
$$
Writing $A=\max_{0\le i\le m}A_i$ on that word, the threshold is
between $Y/A-2^m$ and $Y/A$. Here $Y/A\ge Y(2/3)^m$ and
$2^m=o(Y(2/3)^m)$. Moving the threshold to $Y/A$ costs at most
one term of the progression modulo $2^m$. Comparing its sum of
$1/x$ through $Y$ with the integral divided by $2^m$ costs
$O(A/Y)$ by monotonicity. Thus its raw mass is
$2^{-m}\ln A+O((3/2)^m/Y)$, with total error $O(3^m/Y)$.

The average of $\ln A$ over the words is the fair expectation
through date $m$. For $B_i=3^{J_i}/2^i$ from the statement,
$$
 \mathbb E\sqrt{B_i}=\left(\frac{1+\sqrt3}{2\sqrt2}\right)^i,
 \qquad \ln^+ B_i\le2\sqrt{B_i}.
$$
Summing over $i>m$ bounds the truncation error geometrically.
The first bit gives $b>0$. We have proved
$$
 W=b+O(Y^{-\epsilon}).                                         \tag{10}
$$

Let $W_C$ be the raw early mass in each cut component $C$.
A component with an exit has exactly one last site before exit.
Indeed following the arrows until exit or repetition gives the
same last site or cycle across each retained edge. Given $C$ and
exit date $j$ there are at most $2^{j-1}$ possible starts since
each site has at most two parents. Under the law conditioned on
$E$, the mean date is bounded by the exponential tail and (10).
The entropy of that date is bounded by its mean times $\ln 2$,
by comparison with the probability weights $2^{-j}$ for $j\ge1$.
Thus $H(X_Y\mid L_Y(X_Y),X_Y\in E)=O(1)$. Expanding it gives
$$
 \sum_{C:W_C>0}W_C\ln(YW_C)
 =\sum_{x\in E}\frac{\ln(Y/x)}x
       +W H(X_Y\mid L_Y(X_Y),X_Y\in E)=O(1).
$$
With $\psi(t)=-t\ln t$ and $\psi(0)=0$, the contribution from
early labels kept separate is therefore
$$
 \sum_C\psi(W_C/Z_Y)
 =\frac{W}{Z_Y}(\ln Y+\ln Z_Y)+O(1/Z_Y)
 =b+b\frac{\ln\ln Y}{\ln Y}+O(1/\ln Y),                        \tag{11}
$$
since $Z_Y=\ln Y+O(1)$.

## 4. Late paths that exit before the head

We bound the raw mass of late starts with $j=j(x)<\tau(x)$.
By (4), $x>Y^{1/129}$. Apart from raw mass $O(Y^{-\epsilon})$,
we have $q_\ell(x)\le11\ell/20$ at $\ell=\ell(x)$, by summing
the exponential estimate over these octaves. Hence
$$
 2^{\sigma\ell}T^\ell x
 \le 4\cdot 2^{\sigma\ell}3^{11\ell/20}\le Y^{91/100}
$$
for large $Y$, using $\log_2 3<8/5$.

Take the first minimum of $2^{\sigma i}T^i x$ through date $j$,
at index $r$ with site $u=T^r x$. As $\ell<j$, we have
$u\le Y^{91/100}$ and $r<j$. Thus $u$ is odd and
$j-r\ge(9/100)\log_2 Y$ by the growth bound. Since
$\tau(u)=\tau(x)-r>j-r$, (4) applied from $u$ gives
$u>Y^{1/129}$. Take $s=\lfloor(3/1000)\log_2 Y\rfloor$. Then
$s\le\ell(u)$ and $s\le j-r$, so $T^s u\ge2^{-\sigma s}u$.
By (7) only an exponentially small fraction in $s$ of each
whole octave of $u$ qualifies. Each $u$ costs at most
$M_u(Y)\ll(1+\ln Y)/u$ by (5), since the minimum at $r$ gives
a strict arrival. Summing over $O(1+\ln Y)$ octaves gives raw
mass $O(Y^{-\epsilon})$ as claimed.

## 5. The late labels and the cost of grouping

Retain late starts reaching $P(x)$ before exit with
$P(x)\le Y^{1/300}$. They have the same cut label as $P(x)$.
An exit cannot occur at the minimizing date by (4). The other
late starts have raw mass $O(Y^{-\epsilon})$ by Section 4 and
by summing (5) over the large heads using (8).

For $z\in D$ let $r_z$ be the probability of a retained late
start with head $z$, using the original normalizer $Z_Y$.
We claim
$$
 \sum_{z\in D}(1+\ln z)|r_z-\pi_z|\ll1/Z_Y.                    \tag{12}
$$
Before deletions the probability is $M_z(Y)/Z_Y$. For $z\le Y$
the raw error against $Z_Y\pi_z$ is $O((1+\ln z)/z)$ by (5).
For $z>Y$ use (8) and $\pi_z\ll1/z$. This proves the estimate
before deletions. The discarded late starts cost a negative
power of $Y$ even with the extra weight. For early starts of
date $j$ on a fixed octave, Cauchy-Schwarz bounds the raw sum
of $1+\ln P(x)$ by $O(e^{-cj/2})$ using Section 3 and the
octave second moment after (8). Sum over $O(1+j)$ octaves
and then over $j$. The raw cost is bounded, proving (12).

Group $r$ and the entire law $\pi$ by the cut labels, obtaining
masses $a_C$ and $b_C$, respectively. In particular the reference
law keeps the singleton heads above $Y$. Each head $z$ contributing
positive mass to either vector has $b_{C(z)}\gg1/z$, where $C(z)$
is its cut class. This follows at once for fertile heads. If
$3\mid z$ and $r_z>0$, then $z\le Y^{1/300}$. The site $P(Tz)$
is fertile, is at most $2z$, and belongs to $C(z)$ since
$(2z)^{129}<Y$ for large $Y$ by (4). Its mass proves the bound.

For $0\le u\le1$ and $0<v\le1$,
$$
 |\psi(u)-\psi(v)|\le(1+|\ln v|)|u-v|.
$$
Indeed the secant slope for $t\ln t$ is between $\ln v$ and
$1$ by convexity, including the endpoint $u=0$. Apply this
with $v=b_C$ on every class carrying either mass. By (12),
$$
 \left|\sum_C\psi(a_C)-h_Y\right|
 \ll\sum_{z\in D}(1+\ln z)|r_z-\pi_z|\ll1/Z_Y.                 \tag{13}
$$

Finally give each start one of three labels in addition to $L_Y$,
according as it is early, retained late or discarded late. The
last group has probability $\delta=O(Y^{-\epsilon})$ and contributes
at most $\delta\ln(Y/\delta)$ to the joint entropy, with value zero
at zero. To recover the extra label, predict retained late on the
cut classes carrying such starts and early elsewhere. There are
at most $Y^{1/300}$ classes carrying retained late starts. In any
one class the raw early mass through date $m$ is $O(3^m/Y)$
by (9) and the bound $\sum_{j=1}^m2^{j-1}<2^m$ on the number of
starts. The later early dates and the discarded late starts cost
a negative power of $Y$. Thus the prediction error probability
$e$ is $O(Y^{-\epsilon})$. Given the cut label, recording the
error indicator and then which of two alternatives occurred on
error costs at most $\psi(e)+\psi(1-e)+e\ln2=o(1/Z_Y)$ in
conditional entropy. Removing the extra label from the joint
entropy therefore gives (1) by (11) and (13).

## 6. The remaining joins

The cut partitions coarsen as $Y$ increases. For each $z$ with
$\pi_z>0$ the mass of its class increases to the full component
mass, since every finite connecting path eventually fits in a cut.
The contribution $-\pi_z\ln b_{C(z)}$ is dominated by
$-\pi_z\ln\pi_z$. Thus $h_Y\downarrow H(p)$ by (8).

Insert site $j$ into the cut at $j-1$. Its even parent $2j$ lies
outside. The only possible old parent is $(2j-1)/3$ when
$j\equiv2\bmod3$. If $j$ is odd it has no outgoing edge inside
the cut, so any loss merges its singleton mass $\pi_j$ with the
parent class. Adding mass $v$ to $u$ with $u+v\le1$ gives loss
$$
 \psi(u)+\psi(v)-\psi(u+v)\le\psi(v)+v
$$
by the upper derivative bound for $t\ln t$. The sum of these
odd-site losses above $Y$ is $O(Y^{-\epsilon})$ by (8) and
the fertile head bounds.

If $j$ is even it carries no head mass and has successor $j/2$.
It can join two old classes only at $j=6k+2$, precisely the
classes in $\Delta_k$. They coincide exactly when insertion
closes a cycle, since $4k+1$ is the last site before exit for
its old class and $3k+1$ reaches it inside that class if they
coincide. This includes $k=0$. Telescoping the losses gives (2).
Subtract (1) at the two cuts in (3) and use monotonicity of
$h_Y$. The change in the explicit correction is
$b(1-1/a)\ln\ln Y/\ln Y+O_a(1/\ln Y)$, proving (3).

## 7. Maximum height

Suppose first that $h_Y=O((\ln Y)^{-\delta})$ for some
$\delta>0$. Then $H(p)=0$. Every full component has positive
mass by Section 1, so there is only one. Every start reaches
one because the full component of one consists of starts whose
paths reach its cycle.

Let $x$ be large and odd. If $Y\ge(2x)^{129}$ and $x$ is still
separated from one at this cut, its class contains $P(Tx)$ by
(4). Its mass is at least $c_0/x$ for an absolute $c_0>0$ and
at most $1-\pi_1<1$. Concavity of $\psi$ gives
$h_Y\gg(\ln x)/x$ by comparison at the two endpoints. Choose
$$
 Y=\left\lceil\exp\left(C(x/\ln x)^{1/\delta}\right)\right\rceil
$$
with $C$ sufficiently large. The bound on $h_Y$ precludes the
separation. In the cut class of one every path reaches one
without leaving, so this $Y$ bounds the peak. Removing initial
halvings gives the same order for the logarithm of the peak for
all large starts, since $x/\ln x$ increases for $x>e$ and the
initial height itself fits this bound.

By (1), condition 1 of the statement implies this hypothesis
on $h_Y$ after decreasing $\delta$ below one if necessary.
The sharper upper bound in the statement gives it directly
with $\delta=1$.

Conversely assume condition 2. All heads through
$U=c_1(\ln Y)^{1/A}$ belong to the cut class of one for a
sufficiently small fixed $c_1>0$ and all large $Y$. By (8) the
remaining head mass and its entropy are $O(U^{-\epsilon})$.
Grouping the heads outside the class of one cannot increase
their entropy. The contribution of the class of one is at
most the mass outside it by
$\psi(t)\le1-t$. Thus $h_Y=O(U^{-\epsilon})$. Substitution
in (1) gives condition 1 for some $\delta>0$.
