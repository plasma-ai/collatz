---
name: theory/models_computation/tao_power_rate/L14009_variable_inversion_density/segments
title: "Averaging costs over the segments of one path"
desc: |
  A weighted sum over possible segment starts bounds the cost on the
  actual partition. More than .16 of the mass meets both tree bounds.
tags: []
sources: []
created: 2026-12-20T16:57:45Z
updated: 2026-12-20T19:20:03Z
---

# Averaging costs over the segments of one path

[[theory/models_computation/tao_power_rate/L14009_variable_inversion_density/_index|..]]

***

With the [paired depth-20 tree](paired.md), take
$319\le H\le12000$. There are pairwise incomparable digit-two
crossings $2^H\le u<2^{H+6}$, with a probability measure under
which a subset of mass greater than $.16$ satisfies
$$
  J(u)\le6000+\tfrac83 H,\qquad m_u\le2^{61.403}u^{-.945}.
$$
For $319\le H\le9000$ the same argument gives the smaller
factor $2^{59.995}$ in place of $2^{61.403}$.
The [crossing sum](paired.md) is unchanged. The
[rational check](evidence/util/segments.py) uses the same
two depth-20 vectors as the paired proof.

Use the notation and probability processes of the [paired
proof](paired.md). The improvement here is
to limit the **sum** of suitable weights along the path. The proof
then uses the weighted arithmetic–geometric mean inequality to charge
for the segments that occur together.

## Keeping enough mass

Take $(U,L)=(12006,270)$ or $(9006,271)$ with $H+6\le U$. Use the
direct count split to reach $x_0$, the first crossing of $2^L$.
Use paired rows thereafter to first cross $2^H$ at a row endpoint.
Write
$$
 A=1.585,\quad A_-=1.584,\quad
 D_0=.0852(L+2)+8.125,\quad G=L-D_0-4,\quad
 a=L-w(D_0+4)-64 .
$$
The [direct split](band.md) gives $d_{x_0}\le D_0$ since
$\log(64\cdot 5^{.9148})<8.125$. It also gives
$$
 .484\,\mathbb E J(x_0)\le 3.5(L+2)-2.5(L-\log 5)+25.423<L+40.
$$
Discard paths with $J(x_0)>6000$. Use the time process with
threshold $64$, which costs $1.8\cdot 2^{-64/32}=.45$. Then at all
endpoints $y$ starting at $x_0$,
$$
        h_y\ge \max(G+g_y,a+w g_y+\beta J_{x_0y}).
$$
The first bound follows from $m_y\le m_{x_0}$ and $\ell_y\ge-4$.
At $x_0$ impose $W^{16}\le2^{D_0+6}$ through its initial trit budget.
There are at most three groups $[3^s,3^{s+1})$ of initial crossings
because their heights lie in $[L,L+2)$. Their evenness gives at
most one initial crossing per residue modulo $3^s$ per group.
Thus this costs at most $3/(3\cdot2^6)=1/64$.

Put
$$
           s_{\min}=1+\lfloor(G-18-6)/A\rfloor,
           \qquad s_{\max}=\lceil U/A_-\rceil.
$$
Require $g_y\ge-18$ whenever $y\ge3^{20}$ along the path
from $x_0$. As in the paired proof, this costs at most $s_{\max}/2^{19}$.
Hence every retained endpoint above the cutoff has height at least
$G-18>60$. This persists throughout the path since one row decreases
height by at most one. In particular
$$
         J(u)\le6000+(H+6-a+18w)/\beta\le6000+\tfrac83 H.
$$

### Which predecessors can occur

For a segment starting at $x$ after $x_0$ with $s-20$ sides,
put $M=3^s$. In the backward partition the predecessor of $x$
was below $M$ for a principal row or below $3M$ for a side row.
With $x=v+kM$, $0\le v<M$ and $1\le k<64$, the row formulas give

| Previous row | Range | Congruence |
| --- | --- | --- |
| $L$ | $k<4$ | $x\equiv2\bmod4$ |
| $PS$ | $k<8$ | $x\equiv5\bmod8$ |
| $S$ | $k<2$ | $x$ odd |
| $P$ | $k<4$ | $4\mid x$ |
| $PP$ | $k<16$ | $16\mid x$ |
| $PPP$ | $k<64$ | $64\mid x$ |

For any $v,M$ the sum of $1/k$ over $1\le k<64$ satisfying at
least one condition is less than $3\cdot.712$. This uses just
$v\bmod64$ and the 16 possible powers of three modulo 64.


On each path, sum over all visited row endpoints $x$ strictly after
$x_0$ and $s_{\min}\le s\le s_{\max}$. For $M=3^s$ require $M\le x<64M$
and the preceding congruence and range test
for $x=v+kM$ with $0\le v<M$. If the path still has $s-20$ sides
to come, let $y$ be the endpoint just after that many sides. Include
the following quantity in the sum $Z$, skipping pairs failing any of
these tests.
$$
                       2^{-g_x}W_{xy}^{16}/s .
$$
Use the original probability measure for this sum, before any
discards. At one $x,s$ the expected contribution is at most
$$
            m_x 2^{-g_x}U_{s-20}(x)/s=
                   \frac{U_{s-20}(x)c(x)}{x c_* s}.
$$
The unrestricted expectation defining $U$ dominates the stopped one
since paths with too few sides contribute zero. The numerator is
periodic modulo $M$. For a fixed $v$ the congruence test gives
$\sum 1/k<3\cdot.712$, checked on the residues modulo 64. Thus
$1/x\le1/(kM)$ and the [weighted estimate (4)](paired.md)
give
$$
             \mathbb E Z\le .712\sum_{s=s_{\min}}^{s_{\max}}1/s.
$$
Require $Z\le B$ with $B=11.39$ or $10.42$, respectively. The
combined discard is at most
$$
 \frac{L+40}{.484\cdot6000}+.45+\frac1{64}+\frac{s_{\max}}{2^{19}}
                 +\frac{.712}B\sum_{s=s_{\min}}^{s_{\max}}1/s < .84 .
$$

## Charging the actual partition

Use the [backward partition](paired.md)
$x_0,\dots,x_N=u$. Write $J_i$ for the number of sides from
$x_i$ to $x_{i+1}$, $s_i=20+J_i$ and abbreviate $h_i,g_i$ as usual.
For $1\le i<N$, the predecessor failed the test, so the congruence
and range conditions hold and $3^{s_i}\le x_i<64\cdot 3^{s_i}$.
In particular $s_{\min}\le s_i\le s_{\max}$ and
$J_i>h_i/A-23.79$. Trailing principal rows only decrease $W$, so
$$
      B_i=2^{-g_i} W_{x_i x_{i+1}}^{16}/s_i,\qquad
      \sum_{i=1}^{N-1} B_i\le Z\le B.
$$
Each side multiplies $W^{16}$ by at most three. For a given
trit, the same upper bound from (1) in the [paired proof](paired.md)
applies to either side. The three upper bounds have mean at most
one. Principal rows cannot increase $W$. For the first segment,
$$
 \log W_{x_0x_1}-bJ_0\le\lambda\min(AJ_0,D_0+6)-bJ_0
 \le(\lambda-b/A)(D_0+6).
$$
All logarithms are binary. Use
$$
 F_1=D_0-eL+4+(\lambda-b/A)(D_0+6),\qquad z_1=0.
$$
For $1\le i<N$, set
$$
 F_{i+1}=F_i+\lambda\big(g_i+\log B_i+\log(h_i/A_-)\big)
                         -b(h_i/A-23.79),
 \qquad z_{i+1}=z_i+\beta(h_i/A-23.79).
$$
Indeed $s_i\le h_i/A_-$ and $g_{i+1}-g_i\le
e(h_{i+1}-h_i)-bJ_i+\log W_{x_i x_{i+1}}$.
Summing gives, for all $1\le i\le N$,
$$
  -18\le g_i\le F_i+e h_i,\qquad
  h_i\ge\max(G+g_i,a+z_i+w g_i).
$$
Iterating $z_{i+1}\ge z_i+\beta(\max(G-18,a+z_i-18w)/A-23.79)$
while $a+z_i-18w\le U$ leaves at most 25 segments in the first case and 24 in the second.

## Eliminating intermediate heights

Use the [earlier elimination](tree.md)
starting with
$$
 (1-w\delta)(g_N-e h_N)
 \le F_N-\delta z_N+\delta((1-ew)U-a)
$$
for $0\le\delta<1/w$. At stage $i$ the expression is
$m F_{i+1}-p z_{i+1}+t$ plus logarithmic terms in later $B_j$.
Write $m_i=m$ at this stage. For
$f=\max(245,\lfloor .83 U\cdot 1.29^{1+i-N}\rfloor)$ the tangent gives
$$
      \log(h_i/A_-)\le \log(f/A_-)-1.442+1.443\,h_i/f .
$$
Thus the substitution adds
$23.79(mb+p\beta)+m\lambda(\log(f/A_-)-1.442)$ to $t$ and
leaves the term $m\lambda\log B_i$ aside. Apply the earlier
elimination to $m\lambda g_i-X h_i$ with
$$
             X=(mb+p\beta)/A-m\lambda\cdot1.443/f .
$$
The replay checks $X\ge m\lambda e$. For each $q=1,2,3$ it uses
$h_i\ge G+g_i$ when $i\le q$, otherwise
$h_i\ge a+z_i+w g_i$.

Finally with $S=\sum_{i=1}^{N-1} m_i>0$, weighted arithmetic–geometric
mean gives
$$
      \sum_i m_i\log B_i\le S\log(B/S)+\sum_i m_i\log m_i .
$$
For $N=1$ there are no such terms. The replay combines $\log m_i$
with $\log(f/A_-)$ and computes each upper logarithm by rounding
its argument up to a multiple of $2^{-50}$ and taking the bit length
of the numerator raised to the 512th power. It tries the listed
rational choices of $\delta$ and the three choices of $q$ for each
possible $N$. This bounds $d_u-e h_u\le g_N-e h_N+33/8$ by the
claimed constant.
