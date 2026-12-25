---
name: theory/g2_divergence/L14543_duration_near_the_centered_arc_threshold/_proof
desc: |
  Align the defects of one lag difference on two rounded
  grids. Bound the initial periodic pieces jointly, then use
  a finite Hankel determinant test on the remaining blocks.
  Below the threshold count covering intervals on disjoint
  geometric windows.
tags: []
sources: []
created: 2026-12-24T05:46:32Z
updated: 2026-12-24T05:46:32Z
---

# theory/g2_divergence/L14543_duration_near_the_centered_arc_threshold/_proof

***

Use the [notation of L14543](_index.md). We first give a
bound on the support of signed defects. The finite comparisons
of L14404 identify periodic pieces and signed blocks. We
apply the support bound to the pieces and L13753(a1) to the
blocks. The final application uses only the observed parities.

## 1. A sparse defect estimate

Consider integers $Y_0,\ldots,Y_P$ with
$$
 Y_j=Z\rho^j+O(1),\qquad Z\ge1.
$$
The error bound is fixed. For each $0\le\gamma<1$ there exist
$c_0,c_1>0$ such that for all large $P$, if $\ln Z\le c_0P$,
then the support of $qY_{j+1}-pY_j$, indexed by $0\le j<P$, needs
at least $c_1\ln P$ intervals of length $P^\gamma$. The estimate permits signed defects.

Choose an integer $R$ large and $\nu$ so that
$$
          g<\nu<l-4\ln(p)/R.
$$
Choose $0<\alpha<1/2$ so small that $g/2>\alpha l$, then take
$c_0<\alpha(\nu-g)$, positive. Suppose there are $k<c_1\ln P$
covering intervals, all meeting the support. Pick one defect date
per interval. Put $Q=\lceil(\ln P)^2\rceil$. Take the vector
of chosen dates times $Q/P$ and reduce its multiples from zero
to $R^k$ modulo one in every coordinate. Two fall in the same
box of side $1/R$ in the unit cube. Take $u$ equal to $Q$ times
the positive difference of their indices. Then
$$
 Q\le u\le QR^k,\quad M=P/u,\quad
              \|j/M\|\le 1/R+o(1)
$$
at every defect. Indeed, take $c_1\ln R<1-\gamma$, so
$P^\gamma+\ln P=o(M)$ and $M=o(P)$. Moving within an interval
costs at most $P^\gamma/M$ in grid coordinates. With empty
support take $u=Q$.

Set $n=\lfloor\alpha u\rfloor,\ K=\lfloor u/2\rfloor$,
$$
 \begin{aligned}
 s_i&=\lfloor(i+1)M\rfloor-\lfloor2M/R\rfloor &&(0\le i<n),\\
 a_j&=\lfloor jM\rfloor &&(0\le j\le K).
 \end{aligned}
$$
All $s_i+a_j$ lie within the segment. A shift
$D=a_{j+1}-a_j=M+O(1)$ has defects only in its first
$r=\lceil4M/R\rceil$ steps. Indeed its start precedes the
corresponding grid point by $2M/R+O(1)$, and the end precedes
the next one by the same amount up to $O(1)$. Therefore
$$
 q^D Y_{s_i+a_{j+1}}=p^D Y_{s_i+a_j}+p^{D-r}b_{ij},
 \qquad b_{ij}\in\mathbb Z,\quad |b_{ij}|\ll p^r .
$$
Indeed the defects are bounded, and after factoring out
$p^{D-r}$ their coefficients have sum
$\sum_{h<r}q^hp^{r-1-h}=O(p^r)$ since $q<p$.

Use integer digits $0\le v_i<V=\lfloor\exp(\nu M)\rfloor$.
There are $\exp((\nu\alpha+o(1))P)$ lists and at most
$\exp((c_0+\alpha g+o(1))P)$ values of
$\sum_i v_iY_{s_i}$. Two distinct lists agree. Their equality
propagates at every shift, since the difference of the two sums
of $v_i b_{ij}$ must be divisible by $q^D$ by coprimality.
Its magnitude is
$O(nVp^r)=o(q^D)$. But after clearing $q^{s_{n-1}-s_0}$
the sums $\sum_i v_i\rho^{s_i-s_0}$ give distinct integers.
Reduce modulo $q^{s_{n-1}-s_{n-2}}>V$ to recover the last
digit, remove it and repeat, using coprimality. At the last shift
the main terms differ by at least
$$
 Z\rho^{s_0+a_K}q^{-(s_{n-1}-s_0)}
 \ge \exp((g/2-\alpha l+o(1))P),
$$
whereas the errors are $O(nV)=\exp(o(P))$. This proves the estimate.

## 2. Decoding the observations

Reflect to $\eta>0$. Write $\eta\rho^i=M_i+\theta_i$
with a nearest integer $M_i$. Put $v_i=1$ if $\theta_i\ge0$
and $-1$ otherwise, $X_i=2qM_i+v_i$.
Put $F_i=X_i-2q\eta\rho^i$, so $|F_i|\le q+1$ everywhere.
On adjacent dates with
$A_i,A_{i+1}<1$ the sign identity of
[[theory/g2_divergence/L14404_sharp_duration_in_a_centered_arc/_proof|L14404, proof §2]]
gives $qM_{i+1}-pM_i=(v_i-v_{i+1})/2$. Hence
$$
 \begin{aligned}
 q X_{i+1}&=p X_i-(p-q)v_i,\\
 F_i-sF_{i+1}&=(1-s)v_i,\qquad v_i F_i=1-2s A_i.
 \end{aligned}
 \tag{4}
$$
The last equality holds even at the last observation.

Let $w_j=(-1)^{t_j}$ and $T_j=(1-s)\sum_{r\ge0}w_{j+r}s^r$.
Then $H<1$, $T_0=m_0>0$ and $w_jT_j\ge m_0$ by L14404 proof §1.
If $A_i\le H+\delta<1$ on a segment, with
$2s\delta<m_0/2$, normalize a suffix starting at $i$ by giving
sign $v_{i+j}$ the bit $(1-v_i v_{i+j})/2$.
At a first lexicographic excess of the corresponding bits over
the Thue-Morse bits, at offset $k$, we have $w_k=1$ and
$v_i v_{i+k}=-1$. Iterating only through the matching letters gives
$$
 -2s\delta\le v_iF_i-m_0
 =s^k(v_iF_{i+k}-T_k)\le-\tfrac32 m_0 s^k.                    \tag{5}
$$
Thus no such excess through $3m$ is possible when
$\delta=o(s^{3m})$.

For dyadic $m=2^b$ this last exclusion suffices for $b$ levels
of the L14404 proof §3 decomposition. At every scale $2^j<m$
the only required forbidden normalized patterns are
$0111,011011,0110101$. Their first excess lifts to offset at
most $6\cdot 2^j\le3m$ since the two substituted words differ
at the first bit. The substitution $0\mapsto01$, $1\mapsto10$
commutes with complement and fixes the Thue-Morse word.
In detail, trim a constant initial run up to
its final bit. After the first change no triple is possible,
and successive starts of equal pairs differ by two or four,
since gaps three and at least five give the other forbidden
patterns. One further initial trim and at most one final bit
therefore leave pairs $01,10$. Decode and repeat. A constant
word may be removed entirely. Thus the original segment is

* a prefix of at most $b$ pieces, each periodic with period
  dividing $m$,
* a concatenation of blocks $\pm(w_0,\ldots,w_{m-1})$,
* final trimmings of total length less than $m$.

The prefix pieces can be arbitrarily long. Bounding these pieces
jointly is important for the deadline.

## 3. Duration above the threshold

If (1) fails for every constant, take a sequence with
$N\to\infty$, $\eta\ge1$, $\ln\eta=o(N)$,
and every $A_i\le H+N^{-\tau}$. Choose
$$
            1/(2w)<c<\tau/(6g)
$$
and let $m$ be the least dyadic integer at least $c\ln N$.
Then $m<2c\ln N$, so $N^{-\tau}=o(s^{3m})$.
Apply the decomposition. If its prefix length $U$ is at least
$\epsilon N$ on a subsequence for some fixed $\epsilon>0$, take
$$
       Y_i=X_{i+m}-X_i,\quad 0\le i\le P=U-1-m.
$$
Here $Z=2q\eta(\rho^m-1)$ has $\ln Z=o(P)$. By (4) all
defects lie within distance $m$ of the at most $b$ joins.
This is $O(\ln\ln N)$ intervals of length $P^{1/2}$, impossible
by the sparse estimate. Hence $U=o(N)$.

There remain $(1-o(1))N/m$ whole signed blocks. Sample $X$
at their starts with spacing $m$, retaining only available
observations. For the resulting $H_j=X_{U+jm}$,
$$
 \begin{aligned}
 q^m H_{j+1}&=p^m H_j+C_m b_j,\qquad b_j\in\{-1,1\},\\
 C_m&=-(p-q)\sum_{i=0}^{m-1}p^{m-1-i}q^i w_i .
 \end{aligned}
$$
In particular $C_m\equiv-p^m\bmod q$, a unit.
$H_j=Z'\rho^{mj}+O_q(1)$ with $Z'=2q\eta\rho^U\ge1$,
$\ln Z'=o(N)$ and $H_0>0$.

Apply the finite Hankel certificate in
[[theory/g2_divergence/L13753_near_linear_dubickas_89pct_hankel_and_depth2_periodic_ceiling/_index|L13753(a1)]]
with $L=p^m,Q=q^m,B=1,X=Z',E=q+1$,
identity columns, $T=\lfloor N/(3m)\rfloor$,
$D=\lfloor T/A\rfloor$ for a sufficiently large fixed $A$.
The $2T+1$ samples exist. Use row norm bound $\sqrt d$
and cofactor bound $D(\sqrt D)^{D-1}$. To check all four
inequalities put
$h=1/(2c)<w$. We have $\ln\sqrt T\le hm$, so the
logarithm of the left side of the first inequality for
$D\le d\le T$ is bounded by
$$
 \begin{aligned}
 &\ln(\sqrt d(Z'+q+1))+(d-1)(\ln\sqrt d-wm)\\
 &\qquad\le o(N)-(w-h)m(d-1)<0 .
 \end{aligned}
$$
The logarithm of the cofactor bound is at most
$hmD+o(N)$. Thus inequalities two and three hold if
$h+g<Al$, and the fourth if $l+h<Ag$, with strict slack
absorbing $o(N)$ because $mT\sim N/3$. The certificate excludes
the sampled sequence. This proves (1).

For fixed nonzero $\eta$, choose $3g/w<\tau'<\tau$
and integer $B>2+C(p,q,\tau')g$. Use (1) from
$\eta\rho^n$ for $(B-1)n$ observations with exponent
$\tau'$. For large $n$ the translated height is at least
one, the duration condition holds, and
$((B-1)n)^{-\tau'}>n^{-\tau}$.

## 4. Covering below the threshold

Call a date good if $A_i\le a$. For $a<H$ use L14404 proof §§2 and 3 with dyadic $m=2^b$, $b\ge1$,
large enough that $4s^m<2s(H-a)$ and $\rho^m>2$.
No entire signed block of length $m$ can remain by the matching
estimate there, including a match ending exactly at the last date.
Each good interval therefore splits into at most $2b$ periodic
pieces with periods dividing $m$. We may take $m$ fixed for
fixed $a\ge0$, and $m=O(1+(\ln N)^d)$ for the moving $a$.
Negative fixed $a$ is immediate.

Take $\beta<v<1$ and $\beta/v<\gamma<1$. Use disjoint
geometric windows $[S,BS)$ starting at $S=\lceil N^v\rceil$
with integer ratio $B$ so large that $g/(B-1)<c_0$.
Keep full windows through $N$. On each take
$Y_i=X_{S+i+m}-X_{S+i}$, $P=(B-1)S-1-m$.
Its main coefficient has logarithm $gS+O_\eta(m+1)$,
so the sparse estimate applies. Let $k$ count the original
covering intervals meeting the window. Remove their union
from the window.
At most $k+1$ good intervals remain. Defects lie in the original
cover enlarged by $m+1$ on each side, or within $m+1$ of
periodic joins. Enlarge each original interval separately
even if some overlap.
Thus at most $k+2b(k+1)$ intervals of length $P^\gamma$
suffice since $N^\beta+m=o(P^\gamma)$. Hence
$(k+1)b\gg\ln N$. There are $\gg\ln N$ windows and each
original interval meets at most two since $N^\beta=o(N^v)$.
Now $b$ is fixed or $O_d(1+\ln\ln N)$, respectively,
so the additive one can be absorbed. Summing proves (2).

## 5. Disagreement on finite three-step words

Use $p=9,q=8$ and the labels in (3). At the start of block
$i$ put $x_i=T^{3i}x$ and $V_i=(x_i+5)/2$. Direct
composition gives
$$
 8x_{i+1}=9x_i+5+2e_i,\qquad 8V_{i+1}=9V_i+e_i .
$$
Every $x_i$ for $0\le i<N$ is odd. No parity assumption on
$x_N$ is needed. Thus $V_i$ is integral for $i<N$, and
$u_i=(V_i+e_i)/8=V_{i+1}-V_i$ is integral for $i\le N-2$.
For $0\le i\le N-3$,
$$
                8u_{i+1}-9u_i=e_{i+1}-e_i .
$$

Pad only the label word with zeros after its last observation.
Write
$$
 W_i=(1-s)\sum_{j\ge1}s^{j-1}e_{i+j},\qquad
 \eta=u_0+(W_0-e_0)/9 .
$$
Using $W_i=(1-s)e_{i+1}+sW_{i+1}$ and the recurrence for
$u_i$, induction gives
$$
 \eta\rho^i=u_i+(W_i-e_i)/9,\qquad 0\le i\le N-2 .
$$
Since $0\le W_i\le1$, the nearest integer is $u_i$.
Thus $A_i=|W_i-e_i|$ equals the weighted disagreement
including the padding, whether $e_i=0$ or $e_i=1$.

We may take $N$ large by increasing $C_\tau$. Since
$u_0\ge1$, we have $1\le\rho\eta\ll x+1$.
Apply (1) at $\rho\eta$ for $\lfloor N/3\rfloor$
observations with a fixed exponent $3g/w<\tau'<\tau$.
Taking $C_\tau$ sufficiently large ensures the duration
condition. We obtain some $1\le i\le\lfloor N/3\rfloor$
with $A_i>H+\lfloor N/3\rfloor^{-\tau'}$. The cutoff
$J=\lceil(\tau+1)\ln N/g\rceil$ fits within $N-1-i$
and loses at most $s^J\le N^{-(\tau+1)}$. This leaves
more than $H+N^{-\tau}$, proving (3) with either cutoff.
