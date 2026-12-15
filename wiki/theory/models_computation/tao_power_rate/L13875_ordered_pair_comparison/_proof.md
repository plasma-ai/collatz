---
name: theory/models_computation/tao_power_rate/L13875_ordered_pair_comparison/_proof
desc: |
  Read fair low bits up to a large gap in odd counts. Remove
  a residue condition, compare shifted intervals and use
  the two equally likely exit signs.
tags: []
sources: []
created: 2026-12-15T04:29:29Z
updated: 2026-12-15T04:29:29Z
---

# theory/models_computation/tao_power_rate/L13875_ordered_pair_comparison/_proof

[[theory/models_computation/tao_power_rate/L13875_ordered_pair_comparison/_index|..]]

***

Use $T(2x)=x$, $T(2x+1)=3x+2$ and binary logarithms.
[[theory/models_computation/tao_power_rate/L13744_one_edge_component_mass_and_pair_fusion_equivalence/_index|L13744(b1)]]
supplies the fair pair absorption bound and its translation estimate.
We first remove a residue condition on the input. This gives a recursion
for averages over scaled intervals. Stopping that recursion at a large
odd-count gap compares all fixed spacings and both orders.

Write $J_t$ for the odd count in $t$ departures. For integer $p>0$
put
$$
b(p)=\lim_{t\to\infty}2^{-t}\sum_{x=1}^{2^t}|J_t(x+p)-J_t(x)|.
$$
We justify the limit below. For $x$ uniform on the integers in
$[2^k,2^{k+1})$, let $\nu_{p,h}$ be the law of $(T^h x,T^h(x+p))$
restricted to unequal coordinates without renormalizing. Write $\top$ for reversal. Fix $p$ and $c>0$.
It suffices to prove
$$
\sqrt k\,\|b(1)\nu_{p,h}-b(p)\nu_{1,h}\|_1\to0,\qquad
\sqrt k\,\|\nu_{p,h}-\nu_{p,h}^{\top}\|_1\to0
\tag{1}
$$
at $h=h_0=\lfloor\alpha k\rfloor$ for one $0<\alpha<\min(c,1/3)$.
Advancing both states and deleting newly equal pairs contracts the
sum of absolute masses and commutes with reversal. This gives (1)
uniformly for $h\ge ck$.

## The pair driven by fair bits

Start with $3^dy+e,y$ in either order, $d\ge0$ integral and $e$ integral.
Read independent fair low bits of $y$. Any finite prefix admits
arbitrarily large positive representatives. After $t$ steps both
states are affine in the unread quotient with slopes powers of three.
Indeed substituting $2v+i$ for the quotient doubles the slopes.
Applying $T$ then halves both and multiplies each odd branch by three.
Write $U=3^{d_t}V+e_t$ with $U$ the state of larger slope, retaining
the previous order at a tie. Keep track of which coordinate is $U$.
Thus $d_t$ is the absolute difference of slope exponents.

Both next parities are individually fair given the past. They differ
exactly when $e_t$ is odd. The signed exponent difference in the
original order is a martingale. The conditional drift of $d_t$ is
$1_{\{d_t=0,\ e_t\ {\rm odd}\}}$. Fusion means $d_t=e_t=0$ and is
absorbing. Write $B_t$ for nonfusion by $t$ and put
$g_t=|e_t|/3^{d_t}$. In original order write the two states as $X,Y$
with slopes $3^a,3^b$ in the unread quotient. For $D=a-b$ the offset
$I=3^{\max(-D,0)}X-3^{\max(D,0)}Y$ equals $e_t$ when $U=X$ and
$-e_t$ otherwise. The initial slope exponents are included in $D$.
Fusion means equality as affine functions of the unread quotient.
The signed pair transitions of L13744(b1)
apply because either fixed coordinate has independent fair parities.
The absolute gap is $d_t$ and the offset term in its bound is
$\sqrt{|e_t|/(1+3^{d_t})}\le\sqrt{g_t}$. Hence for $t\ge1$
$$
\sqrt t\,\Pr(B_t)\ll 1+d+\sqrt{g_0},\qquad
\sqrt t\,\Pr(B_t)\ll 1+d+\sqrt{\log(2+|e|)}.
\tag{2}
$$
For the second bound join $3^dy+e$ to $3^dy$ by the translation
estimate at distance $|e|$, then $3^dy$ to $y$ by the first bound
with zero offset.
Both fusions at time $t$ imply equality of the two outer affine
functions. Multiplication by an odd number preserves uniform low bits.

If the parities of $U,V$ are $i,j$, the new exponent difference
before reordering is $D=d_t+i-j$ and the offset is
$(3^i e_t+i-3^D j)/2$. If $D=-1$ multiply this offset by $-3$
when reversing. In all cases $g_{t+1}\le 3^j g_t/2+1$. Thus
$$
\mathbb E\sqrt{g_{t+1}}\le
\frac{1+\sqrt3}{2\sqrt2}\mathbb E\sqrt{g_t}+1.
$$
The coefficient is below one, so $Z_t=\log(2+g_t)$ has
$\Pr(Z_t>z)\ll_{d,e}2^{-z/2}$ uniformly in $t$.

## Two estimates for a positive gap

Until reaching zero, the successive moves of the gap form a simple
symmetric walk. Whether a move occurs is known before its sign is
drawn. At level $\ell>0$, holding for $m$ steps requires identical
parities for those steps, equivalently
$(3^\ell-1)V+e_t\equiv0\pmod{2^m}$. Each common step divides the
difference by two and multiplies it by an odd number. Since $V$ has
odd slope, the probability is at most
$\min(1,2^{v_2(3^\ell-1)-m})$. Factoring successive differences of
squares gives $v_2(3^\ell-1)\le2+v_2(\ell)$. The mean time through
the next move is therefore $O(1+v_2(\ell))$ at every entry.

From gap $x>0$ the chance of avoiding zero for $n$ bits is
$\gg\min(1,x/\sqrt n)$. Indeed at most $n$ moves occur. By reflection,
the probability for $n$ moves is $\Pr(-x<S_n\le x)$ for the walk
from zero, giving the bound by the central binomial estimates.

For fixed $A\ge1$, from $0<x<H=\lceil A\sqrt{2s}\rceil$ the chance
of reaching $H$ before zero within $s$ bits is $\gg_A x/\sqrt s$
for large $s$. Choose a large fixed $L$ and $R=\lceil H/L\rceil$.
Aim successively for the multiples $b$ of $R$ above $x$ through $LR$,
each time requiring exit at $b$ before $\max(0,b-2R)$.
In one such interval translated to $[0,N]$, from $i$ the upper exit
probability is $i/N$. The mean number of moves from each interior
level $j$ is at most $2i$, by the drift $-1/2$ of the position capped
at $j$ on moves from $j$, with zero drift elsewhere. Summing the
waiting bounds at entries gives mean duration
$O(i(R+\log(2H)))$, since counting multiples of each power of two
bounds the sum of valuations on the interval by $O(R+\log(2H))$.
Thus the probability of taking more than $s/L$ bits is at most
$i/(2N)$ for $L$ large in terms of $A$ and then $s$ large, since
$N\le2R$ and $LR^2/s\to 2A^2/L$. Each stage succeeds within its
budget with conditional probability at least $i/(2N)$, at least
$1/4$ unless $x<R$ on the first stage. Their product is at least
$4^{-L}\min(1,x/R)$, proving the estimate.

## Removing a residue condition

Fix any sequence of tests $G_k$ on ordered pairs, bounded by one in
absolute value and zero on equal states. Use the same tests throughout.
For fixed $u\in\mathbb R$ and integer $a$, put $Y=2^{k+u}$ and
$h'=h_0+a$. Write $F(y)$ for the test on the two states at $h'$
from our fixed affine pair in the chosen order. For each $r$ we prove
$$
\frac{\sqrt k}{Y}\sum_{Y\le y<2Y}
 (3\,1_{\{y\equiv r\bmod 3\}}-1)F(y)\longrightarrow0.
\tag{3}
$$

Take $n=\lfloor\alpha k/2\rfloor$, $K=\lfloor n/3\rfloor$.
For any event $E$ known at $1\le s\le n/128$, apply the second
estimate in (2) from time $s$ on $E\cap B_s$. Since
$\log(2+|e_s|)\le d_s\log 3+Z_s$, we get
$$
\sqrt n\,\Pr(E\cap B_K)
\ll \mathbb E[1_E d_s]+O_{d,e}(s^{-1/4}).
\tag{4}
$$
Indeed $\mathbb E[1_{B_s}(1+\sqrt{Z_s})]\ll_{d,e}\Pr(B_s)^{1/2}$
by the moment bound.

Fix $A\ge1$ and an integer $J\ge1$. Put
$s_j=2^j\lfloor n/(128A^2 2^J)\rfloor$ for $0\le j\le J$.
Stop at the first $t\in[s_0,s_J]$ with $d_t\ge A\sqrt t$, taking
$t=\infty$ if absent. From a stop, avoiding zero through $K$ has
probability $\gg A\sqrt{t/n}$ and forces $B_K$. Hence (2) gives
$$
\mathbb E[1_{\{t<\infty\}}\sqrt t]\ll_{d,e}1/A
\tag{5}
$$
with integrand zero off the stopped set. For $s=s_j$, $j<J$, on
$t>s$ the second walk estimate gives
$$
\mathbb E[1_{\{t>s\}}d_s]\ll_A\sqrt s\,\Pr(s<t\le2s).
$$
Reaching $\lceil A\sqrt{2s}\rceil$ suffices, and zero gap contributes
nothing on the left. Sum (4) for $E=\{t>s\}$ over these $J$ blocks.
Their stopping events are disjoint, so (5) yields
$$
\limsup_{k\to\infty}\sqrt n\,\Pr(t=\infty,B_K)\ll_{A,d,e}1/J.
$$

Without a stop the test vanishes unless $B_K$ holds. Counting this
exception in the interval costs at most $O(2^K)$ starts beyond its
fair proportion. On each stopped prefix $w$ write
$y=2^t(3v+i)+w$, $0\le i<3$. Exactly one $i$ gives the selected
residue. Call it $i_*$. At time $t$ each coordinate is of the form
$3^a(3v+i)+b$ with $0\le a\le d+t$ and $a,b$ fixed by the prefix.
Compare the same coordinate for $i$ and $i_*$ at the same $v$.
The distance is $3^a|i-i_*|$ and each slope $3^{a+1}$ is odd.
There is no error if $i=i_*$. On full periods of $2^m$ values of $v$,
$m=\lfloor n/32\rfloor$, (2) bounds the fraction failing either
fusion within $m$ further steps by $O(\sqrt{t/n})$ for large $k$.
Here $d$ is fixed and $t\ge s_0\to\infty$. On success both ordered
outputs coincide across the comparison since $t+m<h'$. Failure
costs at most two per test difference.

There are at most $2^{s_J}$ disjoint stopped prefixes. Partial triples
and periods cost $O(2^{s_J+m})$ starts in total. Each prefix has
$Y2^{-t}+O(1)$ starts, so (5) bounds the scaled main error by
$O_{\alpha,d,e}(1/A)$. Both rounding errors vanish after scaling.
Letting $k$, then $J$, then $A$ tend to infinity proves (3).

## Changing the interval

Put $\theta=\log 3$. Use $u=a+j\theta$ for integers $a,j$, uniquely
determined since no positive powers of two and three agree. Use time
$h_0+a$ on this interval. Along any sequence of $k$, pass to a common
subsequence on which
$$
U_u^\epsilon(d,e)=\lim\frac{\sqrt k}{Y}\sum_{Y\le y<2Y}F(y)
$$
exists for all these countably many choices. The order $\epsilon$ is
$+$ if $3^dy+e$ comes first and $-$ otherwise. Indeed (2) at $K$
bounds each limit by
$O_\alpha(1+d+\sqrt{\log(2+|e|)})$ independently of $u$, since
$O(2^K)$ rounding is negligible. All limits vanish at fusion.

Expose one bit $y=2v+i$. If the smaller new slope is $3^l$, then
$l=0$ or $1$ and the corresponding state runs through a progression
of step $3^l$ in the interval shifted by $-1+l\theta$, up to bounded
endpoint errors. Its time is $h_0+a-1$. By (3) each branch has
weight $(3^l/2)3^{-l}=1/2$. With updated order $\epsilon_1$ this gives
$$
U_u^\epsilon(d,e)=\mathbb E\,U_{u-1+l\theta}^{\epsilon_1}(d_1,e_1).
\tag{6}
$$

Dropping $e$ costs $O_\alpha(\sqrt{\log(2+|e|)})$ by translation
in (2) applied to $3^dy$. At zero offset,
$$
|U_{u+v}^\epsilon(d,0)-U_u^\epsilon(d,0)|\ll_{\alpha,v}\sqrt{1+d}
\tag{7}
$$
for each fixed $v$ in the same group. For $v=1$ the even half of the
larger interval gives the original pair after its extra step. Compare
the odd half with the even half by shifts $1,3^d$ in (2), conditioning
on even inputs at cost at most two. For $v=\theta$ use (3) to sample
multiples of three. The time is unchanged. For $z=y$ or $3^dy$,
as $y$ runs through a complete period modulo $2^K$, $2z$ runs
through the even classes modulo $2^{K+1}$. Apply the adjacent
translation estimate for $K+1$ steps at cost at most twice the
unrestricted error. Outside a fraction $O(K^{-1/2})$,
$T^K z=T^{K+1}(2z)=T^{K+1}(2z+1)=T^K(3z+2)$.
Since $3z$ runs through a complete period modulo $2^K$, translation
by two gives $T^K(3z+2)=T^K(3z)$ with the same error bound.
Agreement persists through the common test time $h_0+a$.
Reverse and concatenate the two shifts to obtain (7).

## Stopping at a fixed gap

Stop (6) at fusion or the first gap $M>d$. Write $\sigma$ for the
stopping time and $E_M$ for the gap exit. By (2) the stop is finite
almost surely and $\Pr(E_M)\ll_{d,e}1/M$. Indeed an exit after $M^2$
requires $B_{M^2}$ and an earlier gap exit has a fixed positive
chance of avoiding zero through $M^2$ by reflection. Also
$$
\Pr(E_M,Z_\sigma>z)\ll_{d,e}2^{-z/8}.
$$
Use the deterministic tail bound through $\lfloor2^{z/4}\rfloor$
by a union bound and (2) thereafter. First cap the recursion at a
deterministic time $t$. At fixed $M$ the uncompleted part tends to
zero since its absolute contribution is
$O_\alpha(\mathbb E[1_{B_t}(1+M+\sqrt{Z_t})])$. The exit tail gives
integrability on $E_M$, justifying removal of the cap.

Run (6) from $u$ and $u+v$ with the same bits. The shifts at exit
still differ by $v$. By dropping both offsets and applying (7), the
cost on $E_M$ is $O_{\alpha,v}(\sqrt{1+M+Z_\sigma})$. The bounds above give
$$
\mathbb E[1_{E_M}\sqrt{1+M+Z_\sigma}]
\le \sqrt{1+M}\Pr(E_M)
 +\sqrt{\Pr(E_M)\mathbb E[1_{E_M}Z_\sigma]}
\ll_{d,e}M^{-1/2}.
$$
All fixed shifts were included before stopping, so these
estimates apply at every exit interval. Let $M\to\infty$. The limits
are independent of $u$ and we write them as $U^\epsilon(d,e)$.

Start now with $x,x+p$. Here $d_t=|J_t(x+p)-J_t(x)|$.
For $P_p(M)=\Pr(E_M)$,
summing the absolute gap drift up to the stop gives
$$
M P_p(M)=\mathbb E\sum_{t<\sigma}1_{\{d_t=0,\ e_t\ {\rm odd}\}}
\ \uparrow\ b(p)=\lim_{t\to\infty}\mathbb E d_t .
$$
First remove a deterministic cap using the bounded stopped gap,
then use monotone convergence of the drift sums. The expectations
at time $t$ are complete-period averages over $2^t$ starts. The
exit bound gives finiteness. The first differing parities occur
after $v_2(p)$ common steps, so $b(p)\ge1$.

The signed gap stopped at $\sigma$ is a bounded martingale from zero.
Thus the two exit signs have probability $P_p(M)/2$ each. They select
opposite orders. Dropping the exit offset as above gives, for either
initial order,
$$
U^\epsilon(0,p)=M P_p(M)\frac{U^+(M,0)+U^-(M,0)}{2M}
             +O_{\alpha,p}(M^{-1/2}).
$$
The fraction is bounded independently of $M$. Reversing the initial
order leaves the main term unchanged. Using the same fraction at
spacing one and letting $M$ grow proves both comparisons in every
subsequential limit. Choosing $G_k$ to be the pointwise sign of each
signed measure in (1) in turn, zero on the diagonal, proves (1).

## Binary disagreement

For any binary function $f$ put
$D_{p,h}(f)=\Pr(f(T^h x)\ne f(T^h(x+p)))$. Taking the test
$|f(z)-f(w)|$ gives
$$
b(1)D_{p,h}(f)-b(p)D_{1,h}(f)=o(k^{-1/2})
$$
uniformly in $f$ and $h\ge ck$. If $f(Tz)=f(z)$ above a fixed bound,
apply (1) at $h_0$ to obtain the same comparison on the starts
themselves. Both paths stay above that bound through $h_0$ since
$Tz\ge z/2$.
Deleting the last $p$ starts to keep both arguments inside the
interval costs $O(p2^{-k})$. The comparison leaves the size of the
adjacent disagreement probability undetermined.
