---
name: theory/g2_divergence/L4529_changed_phase_pullback_boundary/_proof
title: "Changed-phase shadows and the last three inverse steps"
desc: "A uniform signed-product bound leaves 65 shadows; the depth-mismatch cases reduce to six explicit words."
tags: []
sources: []
created: 2026-10-27T11:45:00Z
updated: 2026-10-27T11:45:00Z
---

# Changed-phase shadows and the last three inverse steps

***

Put $A=4131/2048$, $R=9/8$, and $c=59/27$. Direct composition
of the stated positive branches gives

\[
y=AR^k(n+c)-35/8,\qquad d(n)=5,\qquad d(y)=3.
\tag{1}
\]

For $1\le k\le9$, the three-odd source of
[[theory/g2_divergence/L4526_profile_change_source_pullbacks/_proof|L4526]]
has the required strict height inequality. We prove nonexistence for
$k\ge10$. Let a literal word $w$ from $m$ to $y$ have length
$\ell$ and odd count $o\le2k+5$. Its inverse affine formula is

\[
m=a(n+c)-u=an+b,\qquad
a=AR^k2^\ell/3^o>0,\qquad b=ac-u.
\tag{2}
\]

Here $-u$ is the same inverse word evaluated at $-35/8$.
Both $a$ and $b$ are dyadic rationals: this holds for $a$ by
the odd allowance and for $b=m-an$ by ordinary integrality.

## The last three steps

Words of length below three will be checked separately. Otherwise write
$w=hc_0$, where $c_0$ has length three. At the target, the
first term of (1) has 3-adic valuation $2k+2$. During these
three inverse steps it therefore cannot alter the integral-branch
decisions given by the shadow. Exactly five connectors are possible:

| $c_0$ | Negative shadow after its inverse | $q$, its odd count |
| --- | --- | --- |
| $000$ | $-35$ | $0$ |
| $001$ | $-13$ | $1$ |
| $011$ | $-5$ | $2$ |
| $100$ | $-12$ | $1$ |
| $111$ | $-2$ | $3$ |

The other connectors give $-37/3,-14/3,-40/9$, respectively
for $010,101,110$, and are impossible integral inverse words here.

Let $v$ be the positive core in this table. Each further inverse
step keeps the negative shadow below $-1$. Thus $u>1$. Inverting
from the integer $-v$ introduces only powers of three in its
denominator. Equation (2) bounds the reduced denominator by $27$:

\[
u=1+\frac{2^r z}{3^s},\qquad
0\le s\le3,\quad r=v_2(u-1)\ge0,\quad z>0\text{ odd}.
\tag{3}
\]

If $s>0$, then $3\nmid z$. If $h$ contains an even bit,
its initial odd run fixes the depth on both the actual and shadow
sides, so $d(m)=r$. The case of an all-odd $h$ is deferred.

## A bound independent of length and delay

The signed rational map $U(x)=x/2$ on even inputs and
$U(x)=(3x-1)/2$ on odd inputs follows $h$ from $u$ to $v$.
Write its length and odd count as $L,O$. Exactly $s$ odd steps
precede its first integer state. That state and all its integer
successors before $v$ are at least two, since one cannot reach
any of the five cores from the fixed point one.

At reduced denominator $3^j$, every such ancestor is at least
$1+(2/3)^j$: inverse even steps increase a value above one, and
an inverse odd step contracts its distance from one by $2/3$.
The product of the first $s$ odd-step factors $1-1/(3x)$ is
therefore at least

\[
K_s=\frac{2(2/3)^s}{1+(2/3)^s}.
\]

For $v=12,13,35$, every odd integer state before the core is
at least nine: the states $1,3,5,7$ have explicit forward orbits
missing those cores. Its correction factor is at least $26/27$,
which exceeds $\sqrt{8/9}$. For $v=5$, the first-hit segment
has the same bound, apart from a possible state seven whose factor
$20/21$ also exceeds $\sqrt{8/9}$. Any further lap of the
cycle $5,7,10$ has correction $8/9$ for two odd steps. For
$v=2$, the state three may occur once; its factor is $8/9$,
and every other odd state is at least nine. Consequently the integer
segment's correction product is bounded below by

\[
\eta_v(8/9)^{(O-s)/2},\qquad
\eta_2=8/9,\quad\eta_v=1\ (v\ne2).
\]

The exact orbit equation gives

\[
\frac{2^L}{3^O}\ge
\frac{u}{v}K_s\eta_v(8/9)^{(O-s)/2}.
\]

Since $\ell=L+3$, $o=O+q\le2k+5$, equation (2) yields

\[
\frac au\ge
\frac{8A K_s\eta_v}{3^qv}
 R^{(q+s-5)/2}>\frac18.
\tag{4}
\]

The last comparison is checked by squaring all twenty explicit
rationals. Their minimum square is $2601/156800>1/64$.
No conjecture about signed rational orbits is used.

## The finite reduction when $h$ contains an even bit

Using $c>1$ and $n+1\ge32$ in (2) and (4) gives

\[
\frac{m+1}{n+1}>\frac u8-\frac{u-1}{n+1}
 >\frac{3u}{32}.
\]

Thus $J(m)<J(n)$ and $d(m)=r$ require

\[
\left(\frac{3u}{32}\right)^9 2^{8(5-r)}<1.
\tag{5}
\]

Since $u>2^r z/27$, this implies
$(z/288)^9 2^{r+40}<1$. The exact inequalities
$2^{74}>288^9$ and $15^9 2^{40}>288^9$ force
$r\le33$ and $z\le13$.

Enumerate (3) in this finite box, with reducedness,
$u\ge1+(2/3)^s$, and (5). There are 65 candidates; all
have $s>0$. The evidence follows every exact signed orbit until
a repeated rational state, with at most 245 steps. The complete
cycles reached are $\{1\}$, $\{5,7,10\}$, and
$\{17,25,37,55,82,41,61,91,136,68,34\}$. It records every
visit to a core, including ones preceding a terminal cycle.

Since $s>0$ and $b$ is dyadic, (2) forces
$v_3(a)=3-s$, hence $2k=O+q-2-s$. For a visit to five,
additional cycle laps raise $k$ by one and $(\ell,o)$ by
$(3,2)$, leaving $a$ and $b$ unchanged. No other core can
be revisited. Excluding all-odd prefixes $h$, the only visits
with the required parity of $2k$ give these rows:

| $u$ | Core $v$ | $a$ | $b$ |
| --- | --- | --- | --- |
| $17/9$ | $2$ | $51/128$ | $-391/384$ |
| $41/9$ | $5$ | $51/32$ | $-103/96$ |
| $67/27$ | $2$ | $17/32$ | $-1141/864$ |
| $43/27$ | $2$ | $17/64$ | $-583/576$ |
| $107/27$ | $2$ | $17/16$ | $-709/432$ |
| $91/27$ | $5$ | $17/16$ | $-151/144$ |
| $475/27$ | $2$ | $17/2$ | $53/54$ |
| $923/27$ | $2$ | $17$ | $80/27$ |

Every displayed $b$ is nondyadic, contradicting (2). This
eliminates the entire finite reduction at every possible delay.

## The depth-mismatch and short cases

If $h=1^j$, then $u=1+(2/3)^j(v-1)$, so
$j\le v_3(v-1)+3\le4$. At $k\ge10$ the input term in
(2) still has positive 3-adic valuation after all these inverse
steps. Therefore $u$ must be an integer, which sharpens this to
$j\le v_3(v-1)$. The only full words left are

\[
000,\quad001,\quad1001,\quad011,\quad100,\quad111.
\]

Their actual source depths are respectively $0,0,1,0,1,6$.
These are not silently replaced by the shadow depths.
The legal words of length below three are
$\varnothing,0,1,00,01,11$, of depths $3,0,4,0,0,5$.

For each of these twelve words the inverse expression is
$m=a_k n+b_k$, with $a_k=AR^k2^\ell/3^o$ and
$b_k=c a_k-u$, where the shadow $u$ is fixed by the word.
For each fixed $n\ge31$, $(m+1)/(n+1)$ increases with $k$.
At $k=10$ its infimum over $n\ge31$ is the smaller of
$a_{10}$ and $(31a_{10}+b_{10}+1)/32$. Direct exact
comparisons show that its ninth power times $2^{8(5-d(m))}$
exceeds one in all twelve cases. This completes the exclusion.

## Controls and scope

The signed cycles constrain auxiliary inverse words. They are not
claimed to descend: B fixes the positive signed cycle $5,7,10$.
For $5x+1$ the two/three-phase B slope is $-563/32$, so this
positive-output construction does not transport. Ordinary integrality
is essential in forcing $b$ dyadic. The proof imposes no ceiling on
an intermediate positive source or on its inverse-word length.
