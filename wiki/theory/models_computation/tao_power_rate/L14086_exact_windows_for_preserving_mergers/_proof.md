---
name: theory/models_computation/tao_power_rate/L14086_exact_windows_for_preserving_mergers/_proof
desc: |
  Exchange two inverse trees and locate the largest
  input in a failed test. Stop both maps at their first common
  visit to a sparse set.
tags: []
sources: []
created: 2026-12-17T22:48:32Z
updated: 2026-12-17T22:53:44Z
---

# theory/models_computation/tao_power_rate/L14086_exact_windows_for_preserving_mergers/_proof

[[theory/models_computation/tao_power_rate/L14086_exact_windows_for_preserving_mergers/_index|..]]

***

Use the [[theory/models_computation/tao_power_rate/L14086_exact_windows_for_preserving_mergers/_index|statement's notation]].
Write $J_h(u)$ for the number of odd inputs in $h$ shortcut steps
from $u$. Use binary logs for sizes.

## An escaping chain

Choose an odd $z_0>\max(V,16)$ prime to three with $16\mid z_0+1$
that reaches one. This follows from
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814]]
(1) at target one with $d=3,e=1$. Set $h_0=2$. For $i\ge1$ use
$$
 b_i=\log_2 z_i,\qquad h_i=\lfloor b_i-3\log_2 b_i\rfloor .
$$
Choose $z_1$ arbitrarily large with $z_1\equiv Tz_0\bmod 3^D$
and $2^{h_1+2}\mid z_1+1$. In a sufficiently large octave the
combined modulus even at the largest required depth is smaller
than the octave length. For $i\ge1$ take the least $z_{i+1}>Tz_i$
with
$$
 z_{i+1}\equiv Tz_i\bmod 3^D,\qquad 2^{h_i+3}\mid z_{i+1}+1.
$$
Write $\Delta_i=z_{i+1}-Tz_i$. For $i\ge1$,
$0<\Delta_i\le 8\cdot3^D2^{h_i}\ll_D z_i/b_i^3$.
Thus $3z_i/2<z_{i+1}<2z_i$ and consecutive depths from index
one increase by zero or one. In particular $2^{h_i+2}\mid z_i+1$
and $2^{h_i+1}3^D\mid\Delta_i$ for all $i\ge0$.

For pair $i$ put $h=h_i$ and use the two odd roots
$$
 r_i=T^{h+1}z_i,\qquad s_i=T^h z_{i+1},\qquad
 r_i+1=(3/2)^{h+1}(z_i+1),\qquad
 s_i+1=(3/2)^h(z_{i+1}+1).
$$
These formulas use consecutive odd inputs. In particular $r_i<s_i$.
The depth-$h_i$ inverse images of all these roots are disjoint.
Indeed $Tv+1\le(3/2)(v+1)$, whereas for $l>i$,
$$
             r_l+1>(3/2)^{h_l-h_i}(s_i+1).                       \tag{5}
$$
On the inverse image of $r_i$ translate each $u$ by
$3^{h-J_h(u)}\Delta_i$ and on that of $s_i$ subtract the same
expression evaluated at $u$. Fix the remaining points.
This gives an involution $\sigma$. The displacement preserves
$h$ parity bits, so the affine formula takes one root to the
other. Subtraction stays positive since no nonpositive integer
reaches a positive target. The same rule in reverse recovers $u$.

Set $F=\sigma T$. Then $Fz_i=z_{i+1}$.
The involution preserves residues modulo $2\cdot3^D$. Thus
each output still has one even parent and an odd parent exactly
in residue two modulo three.

## The changed inputs

If $u=Tx$ belongs to pair $i$, then $T^{h+1}x\ge r_i$, so $x\ge z_i$
by maximal growth. Also $x\le2^{h+1}s_i$. The additive term of
$T^hu$ is at most $(3/2)^h-1$, so with $p=J_h(u)$,
$$
        3^p2^{-h}u\ge(3/2)^h Tz_i,\qquad u\ge3^{h-p}z_i.         \tag{6}
$$
For $i\ge1$, $\log_2 x=O(b_i)$, proving the relative bound by
division into the displacement.

Charge inverse odd steps cost 2 and even steps cost 6.
For each root $y$, let $P_h(y)$ be the sum over length-$h$ inverse
paths of the product of their costs to the power $-s$, $s=23/100$.
We claim $\sum_h\sup_y P_h(y)<\infty$.

Here is a small integer certificate. Define $w(y)$ by the first
applicable row, using residues in the indicated order.
$$
\begin{array}{c|r|r}
 \text{modulus}&\text{residues}&\text{weights}\\ \hline
 81&2,41,71&7150,3150,10000\\
 27&2,8,11,17,20,23,26&8200,5700,6900,10000,10000,3040,9870\\
 9&5&4400\\
 3&0,1&1,10000
\end{array}
$$
For $y\equiv2\bmod3$ put $o=(2y-1)/3$. The even parent then
forces another even step, and so does the odd parent precisely
when $y\equiv2\bmod9$ or $o$ is divisible by three. We only
combine the odd branch with its next step in the former case.
The four factors $2^{-s},6^{-s},36^{-s},12^{-s}$ are bounded
above by $853,663,439,565$ respectively divided by 1000,
by taking hundredth powers. The following calculation checks
all inequalities since the arguments of $w$ depend only on
$y\bmod243$.

```
for y from 1 to 243
    if y mod 3 != 2
        c = 663 w(2y)
    else
        o = (2y-1)/3
        c = 439 w(4y)
        if y mod 9 == 2
            c = c + 565 w(2o)
        else
            c = c + 853 w(o)
    check c < 1000 w(y)
```

The maximum ratio is $9864560/9870000$ at $26\bmod81$.
Thus for $h\ge2$, $\sup_y P_h(y)/w(y)$ is at most a fixed
factor below one times the larger of the two preceding suprema,
proving the claim.

For $i\ge1$ and $x\le X$, (6) bounds the cost of the $h$ steps
back to $u$ by
$$
             2^h3^{h-p}\le 2X\,2^h/z_i\le 2X/b_i^3.
$$
There are boundedly many pairs per depth since $b_i$ increases
by at least $\theta-1$ and $b-3\log_2 b$ has derivative at least
$1/2$ eventually. Count both roots and at most two parents per $u$.
Depths below $(\log_2 X)/5$ cost $O(X^{1/5})$ inputs by binary
branching. At all other depths $b_i\ge h$ and the total is
$O((X/(\log_2 X)^3)^s)$ by summability of the suprema. Pair zero
adds at most sixteen inputs. The bound is uniform in $z_1$.

## Exact last failure

For each large $j$, let $i$ be the last index with $h_i=j-2$ and put
$$
                   B_j=2^j Ts_i .                              \tag{7}
$$
This increases with $j$. With $f_i=b_i-3\log_2 b_i-h_i\in[0,1)$,
the formulas for the roots give
$$
 \log_2 B_j=(1+\theta)j+3\log_2 j-2+f_i+o(1).
$$
In particular $B_j3^{-j}\to\infty$.

Take a pair of inputs with maximum $n\ge B_j$. Compare the
equalities at date $j$ as the first $k$ steps use $F$ and the rest
use $T$, successively for $k=0,\ldots,j$. At step $k<j$ compare
the two arguments $TF^k x,TF^k y$ with their images under $\sigma$,
leaving $d=j-k-1$ steps of $T$. Suppose equality holds on either side.

If every active depth is at least $d$, equality persists. Indeed
if one argument is active then both on that side belong to the same
fiber, since they have the same continuation after $d$ steps.
With active depth $a=h_l$ and $p'$ odds on the common remaining
$a-d$ steps, both date-$d$ displacements are
$\pm3^{a-p'}\Delta_l/2^d$. The reverse follows by involutivity.

Suppose instead that some active pair $l$ has $h_l<d$.
The common endpoint plus one is at most $(3/2)^d(z_{l+1}+1)$.
On either side the larger input gives an endpoint at least
$n3^{-k-1}2^{-d}$, since $Fv\ge v/3$ at large sites and
$n3^{-j}\to\infty$. Thus $n<3^j(z_{l+1}+1)$. But
$$
 B_j=3^j(z_i+1)+6\cdot3^{j-2}\Delta_i-2^j>3^j(z_i+1)
$$
for large $j$. Hence $l=i$, $k=0$, $d=j-1$. The endpoint is at
most $Ts_i$. If the larger input takes its ordinary first step
this implies $n\le B_j$. Otherwise its active pair cannot have
index above $i$. Indeed a root at depth $a\ge j-1$ would be reached
from the common endpoint in $a-j+1$ steps, contradicting (5).
Thus $n\le2^{j-1}s_i<B_j$ in that case.

This proves (1) above $B_j$. At $n=B_j$ only the first substitution
can change equality. Take $x=2^{j-1}s_i$, $y=B_j$.
Then $Fx=2^{j-2}r_i$ and $Fy=Ty$. In fact the path from $Ty$
is even through date $j-2$ and its later images are below all
roots of the corresponding depths by (5). The ordinary endpoints
are both $Ts_i$ and after the first substitution they are $Tr_i$
and $Ts_i$, distinct since both roots are odd. This proves (7).

At any fixed earlier date a failed equality can involve only finitely
many inputs. A shallow active pair bounds the endpoint on the equal
side, and both maps have finite inverse branching. For $L$ large and $H$ from (2),
$$
 \log_2 B_H\le L-3\log_2(1+\theta)-1+o(1)<L .
$$
Monotonicity and the finite earlier exceptions give (1) through $H$. Conversely at the witnesses
in (7), replacing three by any smaller coefficient eventually includes
the failing date.

## The two paths

If the pair meets by $H$ then it meets at $H$. Every substitution
there preserves equality, and each active depth at step $k<H$
is at least $H-k-1$. Each perturbation is therefore divisible by
$2^{H-k}3^D$. Induction along the common parity branches proves
the congruence in (3).

Both $F$ paths end at a site at least $2^L3^{-H}$. Since
$Fv\le(7/4)v+C$ for a fixed $C$, all earlier sites are at least
$2^L(21/4)^{-H}-O(1)$, exponential in $L$ as $21/4<6$.
Each ordinary branch with its nonnegative offset can only reduce
relative error. The $F$ perturbation at each date costs a factor
$1+O(L^{-3})$. Multiplying proves (3).

## Visits before the tilted minimum

For $T$ let $M$ be the first minimum date of $2^{j/128}T^jx$,
and $\mathcal D$ the set on which $M=0$. For any set $A$ with
$\#(A\cap[1,X])\le C X^{1-\eta}$, $0<\eta<1$, the probability
for uniform starts through $X$ of visiting a member of $A$ of size
at least $U$ by $M$ is $O_{C,\eta}(U^{-\kappa})$ for some
$\kappa>0$ depending only on $\eta$.

Indeed visits after only initial halvings cost $O(X^{1-\eta})$
starts by summing over dates, and require $X\ge U$. Otherwise,
through the visit to $y\ge U$, choose the earliest minimum of
the tilted value among odd sites. Write $w$ for this odd site,
$k$ steps before $y$. After stripping initial halvings the
arrival at $w$ is strict in the sense of L13814. Earlier even
sites have larger tilted values than the next odd site.
Thus each $w$ costs $O(X/w)$ starts by L13814 (1), enlarging
the cutoff to a large fixed multiple of $w$ where necessary,
then summing the initial halving weights. Comparison with the
tilted value at $M$ gives $k\le128\log_2 w$, so $U\le y\le w^{129}$.

In octave $[2^j,2^{j+1})$ put $l=\lfloor\eta j/4\rfloor$.
For $k<l$ there are $O(2^{l+(1-\eta)(j+l)})$ choices for $w$
by inverse branching from $A$ below $2^{j+1+l}$. Otherwise
either the last half of the first $l$ bits are all even or there
is an odd site at some $\lfloor l/2\rfloor\le t<l$. In the latter
case all sites through $t$ are at least $2^{-t/128}w$, using
the next odd site for even dates. The sum of the logarithmic
corrections $\log_2(1+1/(3T^a w))$ at those odd steps is bounded.
Consequently $J_t(w)\ge127t/(128\theta)-O(1)$.
Parity words of length $t$ correspond bijectively to residues
modulo $2^t$ by successive lifting. As the binary entropy at
$127/(128\theta)$ is below $.96$, summing the binomial bound
over $t$ costs a fraction $O(2^{-.02l})$ of the octave, including
the all-even case. Summing the geometric bounds over
$j+1\ge(\log_2 U)/129$ proves the assertion.

## Positive density

For any $G$ as in (4), take $A=\{x:Gx\ne Tx\}$ and let
$(Z,\ell)$ be the first site and date in $S=A\cup\mathcal D$.
The paths agree through $\ell\le M$. In octave $j$ the same
entropy estimate at $t=j$ bounds the head count by $O(2^{.96j})$
since every head stays above $2^{127j/128}$ through that date.
Thus $S$ also satisfies a power saving. By
[[theory/models_computation/tao_power_rate/L13817_local_times_at_sparse_targets/_index|L13817]],
the uniform-start law of $Z$ tends in total variation to a probability
$\pi$ on $S$. For either rule the escape event is determined by
continuing from $Z$ under that rule. This proves existence of
$\xi_G=\pi\{w:G^iw\to\infty\}$.

Now take $G=F$. Strict odd arrivals at $z_0$ have positive density
$b_{z_0}/z_0$ by L13814 (1) and arrive by $M$. An earlier visit
to an input with $T^3x=r_0$ would give two visits to $r_0$ on
the original trajectory. This is impossible since $r_0>2$
reaches one. Every other changed input is at least $z_1/2$,
by (6) for later pairs and by $Tx\ge z_1$ for the $s_0$ fiber.
The preceding visit estimate costs $O(z_1^{-\kappa})$ uniformly
in $z_1$ by the uniform count above. Choose $z_1$ large enough
to retain at least half the strict arrival density. Those starts
follow the chain under $F$.

## Transfer to the modified endpoint

Use the sample in
[[theory/models_computation/tao_power_rate/L14084_endpoint_information_and_moving_powers/_index|L14084]].
The visit estimate applies by constant domination, so $Z$ has
a uniform power tail and therefore bounded entropy by grouping
into octaves. By L13817 (1) at $S$, the joint law of $(Z,\ell)$
differs from $\pi(w)\phi((m-N)/R)/R$ in summed absolute error
$O(R^{-3/4})$. The model delays vanish since $\pi$ is supported
on $S$. The harmonic normalization costs $O(2^{-b})$.

Write $B=\{\ell\le t\}$, $E$ for escape under $G$, and
$p_y=\Pr(G^tX=y)$, $W=-\ln p_{G^tX}/\ln R$. Uniformly in $t$,
$$
                 \mathbb E[1_B|W-1_E|]=o(1).                   \tag{8}
$$
To see convergence in probability, retain finitely many sites
and $|\ell-N|\le C'R$ at arbitrarily small loss. They give a
finite range of outputs on $B\setminus E$ and $O(R)$ outputs
on $B\cap E$. Counting gives the upper tails of $W$. For the
lower tail on $B\cap E$, each endpoint receives model mass
$O(1/R)$ since an escaping site allows at most one arrival date
there. There are at most $R^{1-\epsilon}$ outputs of mass
above $R^{-1+\epsilon}$, and the summed error is $o(1)$.
For any subevent of $B$ of probability $w>0$, its contribution
to unscaled information is at most
$H(Z)+w\ln((128(b+2)+1)/w)$, with entropy in nats. Indeed
the endpoint is determined by the pair there, $\ell\le128(b+2)$,
and one can bound using the subevent's pair masses and condition
on $Z$. This gives uniform integrability after division by $\ln R$,
proving (8).

Put $v=\delta\ln R$ and $D_b=\min(1,v)+1/(R\delta)$.
For bounded $v$, use (8) with the Lipschitz constant $v$ of
$e^{-vW}$ on $W\ge0$. The Gaussian mesh and its error cost
$O(R^{-3/4}+R^{-1})=o(D_b)$. This yields
$$
         \sum_y\Pr(B,G^tX=y)p_y^\delta
           =\Phi(z)[1-\xi_G(1-e^{-v})]+o(D_b).
$$
For $v\to\infty$ the same follows since the escape contribution
vanishes by (8), and a finite range covers all but arbitrarily
small nonescape mass on $B$. Each such output loses at most
$-\delta p_y\ln p_y$. The arguments apply also to $T$ at the
same stop.

On $B^c$ the submasses $q_y$ are identical under both rules.
For either rule concavity bounds the cost of replacing $p_y$
by $q_y$ there by
$$
  0\le\sum_y q_y(p_y^\delta-q_y^\delta)
     \le\delta\sum_y q_y^\delta(p_y-q_y)\le\delta=o(D_b).
$$
Subtracting the two formulas and using L14084 (2) proves (4).
