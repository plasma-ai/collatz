---
name: theory/models_computation/tao_power_rate/L14533_matching_word_numerators/_proof
desc: |
  The real size of the exact difference localizes the count
  of ones. Long runs of agreement give the small difference
  estimate. A residue modulo a power of three on the last
  ones gives the sharp exponential factors.
tags: []
sources: []
created: 2026-12-24T04:45:00Z
updated: 2026-12-24T04:45:00Z
---

# theory/models_computation/tao_power_rate/L14533_matching_word_numerators/_proof

***

We prove the [[theory/models_computation/tao_power_rate/L14533_matching_word_numerators/_index|matching bounds of L14533]].
The only claim input is the exponential tail for translations
in [[theory/models_computation/tao_power_rate/L14389_biased_affine_overlaps/_index|L14389 (b)]].
All positive constants $C,c$ below are absolute and may change
from one occurrence to the next.

## 1. The two projections

Use $T(x)=(3^e x+e)/2$ with $e=x\bmod 2$. For a word
$w=(e_i)_{0\le i<t}$ of departure bits put $J_i=\sum_{l<i}e_l$,
$a=J_t$ and $2^tT^t x=3^a x+B$ on the word. Write
$$
 H(w)=3^{-a}B=\sum_{i<t}2^i e_i 3^{-J_{i+1}},\qquad
 H(uv)=H(u)+2^{|u|}3^{-J_{|u|}(u)}H(v).
$$
A word determines $x=-H(w)\bmod 2^t$ and conversely. Indeed the
two lifts to the next precision differ at the next departure,
since the multiplier numerator is odd. In particular length,
count and numerator determine the word. If $w$ has $q$ zeros,
its $l$th one contributes at most $2^{q+l-1}3^{-l}$ for $l\ge1$.
Thus $0\le H(w)<2^q$.

Match $w,w'$ of lengths $t,t'$ when $a'=a+s$ and $B'=3^sB+b$.
Here $s\ge0$ and $b\ne0$ are integers. Each full word fixes its
partner if one exists. Put $p=3/4$ and $P(w)=3^a4^{-t}$, the
product probability at bias $p$. The coefficient $N$ is the sum
of $\sqrt{P(w)P(w')}$ over the matches. Write
$$
 \tau=t'-t,\quad D=|\tau|,\quad r=\min(t,t'),\quad
 k=|s-\tau|,\quad L=\min(t,t'-s),\quad
 \alpha=\sqrt3/2,\quad\beta=1/\sqrt3,\quad W=\alpha^s2^{-k}.
$$
There are no matches for $L<0$. If $t'=0$ then both counts
would vanish and $b=0$. Thus for $r=0$ a match requires
$t=0$, $t'=D>0$, $1\le s\le D$ and $B'=b$. Its weight is
$\alpha^D\beta^{D-s}=W$. If $r>0$ and $b$ is even the first
bits agree since $B$ has the parity of the first bit.
Removing both first bits gives the same matching problem at
$t-1,t'-1,s,b/2$. Either common bit can be restored, with
weight factors $1/4$ and $3/4$. Thus $N$ is unchanged.

## 2. The common length

Suppose $r>0$ and $b$ odd. Fix the count $j$ on the shorter
word (left in a tie) and the number $q$ of zeros among the
extra $D$ letters. Write $Q_{j,q}$ for this part of $N/\alpha^D$.
Then $a'=j+\eta$ with $\eta=s$ for $\tau\ge0$ and $\eta=0$
otherwise. Exact matching gives
$$
 H(w')-H(w)=b3^{-a'},\qquad Y=X-b3^{-a'}\pmod{2^r},           \tag{4}
$$
where $X,Y$ are the two input residues. The translation is fixed once $j$ is fixed.
At length $r$ both counts are prescribed. Their difference, right less left, is
$\Delta=s-\tau+q$ for $\tau\ge0$ and $\Delta=s-\tau-q$
otherwise. Each pair of length $r$ has at most one completion
since the shorter word fixes its partner. Its contribution to
$Q_{j,q}$ is $\beta^q$ times the geometric mean of the two
length $r$ probabilities.

For $h\ge0$ the binomial mass $P_h(i)$ at $i$ with parameters
$h,p$ satisfies
$$
 P_h(i)\le C(h+1)^{-1/2}\exp(-c(i-ph)^2/(h+1)).
$$
Indeed Stirling's bounds on a fixed interior interval of $i/h$
about $p$ give the prefactor and the relative entropy exponent,
bounded above in the exponential by $-c(i-ph)^2/h$ by convexity.
Off the interval the exponential binomial tail absorbs the
prefactor. The case $h=0$ is direct.

For a test on the first $l\le r/2$ letters retain the sum of
the geometric means on the allowed prefixes related by (4).
Multiply by $C\beta^q/\sqrt{r+1}$ to bound its contribution to
$Q_{j,q}$. Indeed the translation is a bijection of the remaining
lifts of each prefix. Their remaining parity words run
bijectively through all words of length $r-l$ on each side.
Cauchy's inequality on the lifts bounds
the remaining sum by the geometric mean of two prescribed
binomial masses. Also the prefix sum for a test on just one
prefix is at most the square root of its probability, by Cauchy's
inequality on the translated prefixes.

On all $r$ letters the geometric mean equals the probability on
the side with more ones times $\beta^{|\Delta|}$. Alternatively
use Cauchy's inequality on both prescribed counts. This gives
$$
 Q_{j,q}\le\frac C{\sqrt{r+1}}
   \min\{\beta^{q+|\Delta|},\exp(-c(j-pr)^2/(r+1))\}.          \tag{5}
$$
Here $q+|\Delta|\ge\max(q,k)$.

## 3. Localizing the count by the size of the difference

Put $\ell=\log_3|b|$ and $m=\min(r,|a'-\ell|)$. We show
$$
 Q_{j,q}\le\frac C{\sqrt{r+1}}\exp(-c\ln^2(2+m)).             \tag{6}
$$
Bounded $m$ follows from (5). Fix $\log_3 2<p_0<p$ once and
put $\lambda=p_0\log_2 3-1>0$. Take $0<\epsilon<\min(1,\lambda/2)$.
By (5) we may suppose $q<\epsilon m$.

For either word the probability of $J_i<p_0 i-u$, $u\ge0$,
under its own product law is at most $e^{-c(i+u)}$. Indeed
$\mathbb E\exp(-h(J_1-p_0))<1$ for small fixed $h>0$ by the
derivative at zero. The contribution of this failure at any
fixed $1\le i\le r$ is at most
$Ce^{-c(i+u)}/\sqrt{r+1}$. Up to $r/2$ use the prefix test
above. Beyond $r/2$ use Cauchy's inequality on the whole
length $r$, bounding the sum by the square root of the
failure probability on the tested side. Absorb the prefactor
by decreasing $c$.

If $\ell>a'$, require $J_i\ge p_0i-\epsilon m$ on both
words for $1\le i\le r$. The failures cost at most
$Ce^{-cm}/\sqrt{r+1}$ in total. Each common part now has $H$
at most $C3^{\epsilon m}$ by summing a geometric series. The
extra suffix contributes at most $2^{-\lambda r+q}3^{\epsilon m}$
by section 1, where $q<\lambda r/2$. For large $m$ this
contradicts (4), whose absolute difference is at least $3^m$.

If $a'>\ell$, put $n=\lfloor m/2\rfloor$ and require
$J_i\ge p_0 i$ on both words for $\sqrt n\le i\le r$.
The failures cost at most $Ce^{-c\sqrt m}/\sqrt{r+1}$.
Call a date balanced if both counts before it agree and both
bits agree there. Fix an integer $A\ge4$ with
$\lambda A>4\log_2 3$. Take disjoint blocks $[u,Au)$ starting
at $\lceil\sqrt n\rceil$, each new start the preceding endpoint,
while $Au\le n/2$. There are at least $c\ln n$ for large $n$.

Each block has an unbalanced date in $[2u,Au)$. Otherwise the
difference of the two $H$ values up to $2u$ persists through
$Au$. It has odd numerator over a denominator dividing $3^{2u}$,
since the first bits differ and later terms have even numerator
over odd denominator. Its size is at least $3^{-2u}$. All
remaining contributions have total size at most
$$
 C2^{-\lambda Au}+2^{-\lambda r+q}<3^{-2u}/2
$$
for large $n$, since $Au\le n/2\le r/4$ and $q<\lambda r/2$.
The resulting difference exceeds $3^{-m}$, contrary to (4).

Apply L14389 (b) at $d=0$ on the first $n$ dates. Its cost
$U$ counts each unbalanced date at least once. If
$U\ge n^{1/12}$ we already have $U\ge c\ln^2 n$. Otherwise
each $[u,2u)$ contains a balanced stretch of length at least
$n^{1/3}$ for large $n$, by deleting at most $n^{1/12}$ dates.
The maximal balanced run containing this stretch ends in a
mismatch inside $[u,Au)$, since equal counts persist through
agreement. The run starts at an entrance to equal counts.
Indeed if the counts were already equal one date earlier,
a mismatch there would separate them and agreement would
extend the run backwards. Its length is the full agreement
length charged at that entrance. At least $n/2$ dates remain
at its end. Its charge in $U$ is
therefore at least $(2/3)\log_2 n$. Different blocks give
different endings. This proves $U\ge c\ln^2 n$ in both cases.
The exponential tail in L14389 (b) bounds the prefix sum at
this translation by $Ce^{-c\ln^2 n}$. The prefix test applies
since $n\le r/2$. This proves (6).

## 4. The first bound and summability

Taking geometric means of (5) and (6), with changed constants,
gives
$$
 Q_{j,q}\le\frac C{\sqrt{r+1}}
 e^{-c(q+k+(j-pr)^2/(r+1))}\phi(m),\qquad
 \phi(x)=e^{-c\ln^2(2+x)}.                                  \tag{7}
$$
Since $j\le r$, we have
$\phi(m)\le\phi(j)+\phi(|j+\eta-\ell|)$. This is summable in
$j\ge0$ uniformly in the translate since $\phi$ decreases
faster than any inverse power. Summing in $j,q$ gives
$N\le C\alpha^D e^{-ck}/\sqrt{r+1}$, including $r=0$ by
section 1. Removing common bits as in that section gives the
first bound of the card for all $b\ne0$.

We will also use
$$
 \sum_{h\ge i}\frac1{\sqrt{h+1}}e^{-c(i-ph)^2/(h+1)}\le C,
 \qquad i\ge0.                                               \tag{8}
$$
For $i\ge1$ and $i\le h\le2i/p$ sum a Gaussian of width
$O(\sqrt i)$ centered at $i/p$ with prefactor $O(1/\sqrt i)$.
The rest is exponentially small in $h$, also for $i=0$.

## 5. Separating the two exponential factors

Write $N_a$ for the contribution to $N$ at fixed left count $a$.
By the two injective projections in section 1 it equals both
$$
 2^{-\tau}3^{s/2}\Pr_{\rm left}(\text{matched},J_t=a)
 \quad\text{and}\quad
 2^\tau3^{-s/2}\Pr_{\rm right}(\text{matched},J_{t'}=a+s).
$$
For $\tau\ge s$ the first prefactor equals $W$ and $L=t$.
For $\tau<s$ use the right projection. The last $s$ ones
start a suffix with some $z$ zeros, taking an empty suffix
if $s=0$. The prefix has length $L-z$ and count $a$. Since
$$
 B'=3^s B_{\rm prefix}+2^{L-z}B_{\rm suffix}\equiv b\pmod{3^s},
$$
the suffix numerator lies in one prescribed residue class
modulo $3^s$. By section 1 it belongs to $[0,2^z3^s)$ so
there are at most $2^z$ possible suffixes. Each has probability
$p^s4^{-z}$ and $2^\tau3^{-s/2}p^s=W$. Thus in either case
$$
 N_a\le W\sum_{z=0}^L2^{-z}P_{L-z}(a),\qquad N\le2W.
$$
For $z>L/2$ the weights sum to an exponentially small
quantity in $L$, enough since $(a-pL)^2/(L+1)\le L$ for
$0\le a\le L$.
For $z\le L/2$ apply the binomial bound with
$$
 \frac{(a-pL)^2}{L+1}\le
 2\frac{(a-p(L-z))^2}{L-z+1}+2z .
$$
Taking $c$ small enough to sum the remaining geometric series gives
$$
 N_a\le\frac{CW}{\sqrt{L+1}}e^{-c(a-pL)^2/(L+1)}.             \tag{9}
$$

Now let $b$ be odd. At fixed $a$ the shorter count is fixed,
$a\le L\le r$, and $a'=a+s$. In (7) sum over $q$, drop the
Gaussian and use $\alpha^D/W\le e^{Ck}$ since $|D-s|\le k$.
This gives
$$
 N_a\le\frac{CW}{\sqrt{L+1}}
  e^{Ck}\big(\phi(a)+\phi(|a+s-\ell|)\big).
$$
For $r=0$ the term $\phi(0)$ suffices. Write $A$ for the
right side of (9) and $F$ for the bound just displayed.
Use $N_a\le\sqrt{A\min(A,F)}$, keeping the Gaussian from
the first factor. After taking out the common prefactor,
the second factor is capped by one. With changed constants,
$$
 N_a\le\frac{CW}{\sqrt{L+1}}e^{-c(a-pL)^2/(L+1)}
 \big(\psi_k(a)+\psi_k(|a+s-\ell|)\big),\qquad
 \psi_k(x)=\min(1,e^{Ck-c\ln^2(2+x)}).
$$
On any translate of the integers the sum of $\psi_k$ at
absolute distances is at most $Ce^{C'\sqrt k}$. Beyond
$e^{C'\sqrt k}$ half the negative exponent absorbs $Ck$ for
$C'$ large, leaving a summable bound independent of $k$.
Summing in $a$ gives the second pointwise bound of the card.

At fixed $\tau,s$ the admissible $L$ are distinct as $t$ varies.
Sum first over $L$ using (8) with $i=a$, then over $a$.
This gives $\sum_{t'-t=\tau}N\le CWe^{C\sqrt k}$ for odd $b$.

For $v=v_2(b)>0$ the terms with $r>v$ reduce to distinct
positive lengths at the same odd offset $b/2^v$. When
$r\le v$, section 1 requires $\tau=D>0$, $1\le s\le D$
and a length $D$ word of count $s$ with numerator $b/2^r$.
Its first one has index $v-r$ since that summand has uniquely
smallest two-adic valuation. The index cannot exceed the
number $D-s$ of zeros. This leaves at most $D-s+1=k+1$
choices of $r$, each contributing $W$. This proves the sum
bound for all $b\ne0$. Finally $\sum_{s\ge0}\alpha^s$ and
$\sum_{k\ge0}2^{-k}e^{C\sqrt k}$ converge, with at most two
$\tau$ at fixed $k,s$.

## 6. Lower bounds

For $L\ge2$ take $a-1$ a mode of the binomial law at length
$L-2$. Let $u$ run through words of length $L-2$ and count
$a-1$. Use the pairs
$$
 w=10u\,0^{t-L},\qquad w'=01u\,1^s\,0^{t'-s-L}.
$$
The first two letters have numerators one and two. Appending
the common part multiplies their difference by $3^{a-1}$,
and the $s$ ones have numerator $3^s-2^s$. Thus
$b=3^{a+s-1}+2^L(3^s-2^s)$ is odd and independent of $u$.
Since $t+t'=2L+s+k$, the sum from these pairs is
$$
 W\frac3{16}P_{L-2}(a-1)\ge\frac{cW}{\sqrt{L+1}}
$$
by Stirling's bounds. At $\tau=s$ this gives the two factors
$\alpha^D$ and $1/\sqrt{r+1}$ together.

For $s=0$ hold any $a\ge1$ fixed and sum this same construction
over $L\ge a+1$, keeping $b=3^{a-1}$. Now
$\sum_{L\ge a+1}P_{L-2}(a-1)=1/p$, since multiplication by
$p$ gives the probabilities of successive possible dates of
the $a$th one. The sum at fixed $\tau$ is therefore at least
$2^{-|\tau|}/4$.
