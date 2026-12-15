---
name: theory/g2_divergence/div/L13872_threefold_residence/_proof
desc: |
  Round a phase in its parity class. For the upper bound
  use either adjacent order reversals or a partition
  counting repeated pieces once.
tags: []
sources: []
created: 2026-12-15T02:23:23Z
updated: 2026-12-15T02:23:23Z
---

# theory/g2_divergence/div/L13872_threefold_residence/_proof

[[theory/g2_divergence/div/L13872_threefold_residence/_index|..]]

***

Use the statement's notation. The lower bound is elementary.
Each upper proof uses the [[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
at the real place, two and three, always in fixed dimension.

## Fitting a parity word into the interval

Let $n=\lfloor B-\log_2 B-4\rfloor$, $\alpha=\log_3 2$.
Take $s$ at the midpoint of a longest arc cut out by the $n+1$
points $\{i\alpha\}$, $0\le i\le n$, on the unit circle.
Write $0\le s<1$. Every $s-i\alpha$ has distance at least
$1/(2(n+1))$ from an integer. The integers $J_i=-\lfloor s-i\alpha\rfloor$
start at zero and have successive differences zero or one.
Prescribe those differences as the first $n$ input parities.

The word fixes one class modulo $2^n$. Indeed, adding $2^j$
preserves the first $j$ parities and adds $3^{J_j}$ to the state
at date $j$, switching its parity. From the class choose $x$ nearest
to $M3^s$. Its distance is at most $2^{n-1}\le M/(32B)$,
so $|\log_3(x/M)-s|\le 1/(16B)$ for large $M$.

Write $x_i=T^i x$. Until and including a possible first exit,
$$
 \log_3(x_i/M)=\log_3(x/M)-i\alpha+J_i+
          \sum_{\substack{j<i\\x_j\ {\rm odd}}}
                \log_3(1+1/(3x_j)).
$$
The sum is at most $n/(3M\ln 3)$. Together the errors are smaller
than $1/(2(n+1))$, so every date through $n$ remains strictly
inside. In particular there is no exit on that range.

## First upper proof by ordering the survivors

Let $0<\delta<1$. Suppose there are survivors for
$N=\lceil(1+\delta)B\rceil$ along an unbounded sequence of $M$.

### Sparse divisibility

Fix $\epsilon>0$ and $C\ge1$. Put $m=\lceil(1+\epsilon)B\rceil$.
Along a sequence $B\to\infty$, let $J\in\{0,\ldots,m\}$ and let
$d$ be a positive integer with $d\to\infty$ and $d\le C2^B$.
Set $X_0=3^Jd$. Take a bounded number of nonzero signed integers
$X_i$ for $i>0$, each with prime factors only in $\{2,3\}$ and
$|X_i|\le C3^J$. Then

$$
2^m\mid X_0+\sum_{i>0}X_i
$$

holds only finitely often.

We use the [[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]. For fixed
$r\ge2$, at each $v\in\{\infty,2,3\}$ fix $r$ independent rational
linear forms $L_{i,v}$ in $r$ variables. For any fixed $\eta>0$ the
nonzero integer vectors $y$ satisfying

$$
\prod_{v\in\{\infty,2,3\}}\prod_{i=1}^r |L_{i,v}(y)|_v
<\|y\|_\infty^{-\eta}
$$

lie in finitely many proper rational linear subspaces. Here
$|p|_p=p^{-1}$ and $\|y\|_\infty=\max_i|y_i|$. The vectors need
not be primitive.

Suppose divisibility holds infinitely often. Pass to a fixed number
of corrections. With none, $2^m\mid d$ contradicts $d\le C2^B$ for
large $B$. Otherwise choose a rational linear subspace $V$ of least
dimension containing infinitely many of these vectors and restrict
to them. On $V$ the coordinate form $X_0$ is independent of the span
of the correction forms. A fixed linear combination representing
$X_0$ would bound $d$ after division by $3^J$.

Choose a basis of that span from the corrections. Together with
$X_0$ it gives a basis of $V^*$ of size $r\ge2$. The corresponding
projection identifies $V$ with $\mathbb Q^r$ and sends our vectors
to integer vectors $y$. Use these coordinates at infinity and at
three. At two replace $X_0$ by the full sum. Its coefficient on
$X_0$ is one because the omitted corrections use only selected
corrections. The forms are fixed and independent at each place.
Each selected correction contributes product one, so the product
in the theorem is at most

$$
3^Jd\,3^{-J}|d|_3\,2^{-m}\le C2^{-\epsilon B}.
$$

For $D=2+(1+\epsilon)\log_2 3$ we have
$\|y\|_\infty\le C3^m2^B\le 2^{DB}$ eventually. Take
$\eta=\epsilon/(2D)$. One of the theorem's proper subspaces contains
infinitely many projected vectors. Its inverse image contradicts
minimality of $V$.

### Counting surviving starts

We show that only $o(B)$ starts survive $m$ steps. For a start $u$
write $u_t=T^t(u)$ and let $J_u(t)$ count odd inputs before $t$.
For any two surviving starts $u<v$, put

$$
s_t=J_u(t)-J_v(t).
$$

At $t<m$ a surviving odd input $x$ satisfies $3x+1\le6M$, so it is
strictly below $2M$. A surviving even input is at least $2M$.
Every odd image exceeds $3M/2$ and every even image is at most
$3M/2$. Both branches increase strictly. Thus the paths stay distinct.
Equal parities preserve order. With unequal parities the smaller input
is odd and becomes larger, so $s_t$ increases by one on entering
reversed order and decreases by one on leaving it. Since $s_0=0$,

$$
s_t=\mathbf 1_{\{u_t>v_t\}}\qquad(0\le t\le m).
$$

List the starts in increasing order. At each date the sum of $s_t$
over adjacent pairs telescopes to the outer pair's count difference.
Hence at most one adjacent pair is reversed at that date.

Suppose $K\ge cB$ starts survive along a sequence $M\to\infty$, for
some fixed $c>0$. Discard pairs reversed at any of the first
$k=\lfloor\sqrt B\rfloor$ positive dates. At least $K-1-k$ adjacent
pairs remain, with at most $m$ reversed dates in total. Choose one
with at most $m/(K-1-k)=O_{\epsilon,c}(1)$ reversed dates. Its first
$k$ input parities agree, so for $d=v-u$,

$$
2^k(v_k-u_k)=3^{J_u(k)}d.
$$

Thus $2^k\mid d$, giving $d\to\infty$, and $d\le2M$.

Let $a_t,b_t$ be the parity bits of $u_t,v_t$ and put
$D_t=3^{s_t}v_t-u_t$. Since $s_{t+1}+b_t=s_t+a_t$,

$$
2D_{t+1}=3^{a_t}D_t+e_t,\qquad e_t=3^{s_{t+1}}b_t-a_t.
$$

Entry into reversal gives $-1$, exit gives $1$, and a common odd
step while reversed gives $2$. All other corrections vanish. Each
reversed date touches at most two steps, so only boundedly many
corrections occur. With $J=J_u(m)$, iteration gives

$$
2^mD_m=3^Jd+\sum_{t=0}^{m-1}e_t2^t3^{J-J_u(t+1)}.
$$

Each nonzero correction $e_t2^t3^{J-J_u(t+1)}$ has prime factors
only in $\{2,3\}$. Its
absolute value is at most $6e^{m/(3M)}3^J$, since

$$
\frac{2^t}{3^{J_u(t)}}=
\frac{u}{u_t}\prod_{\substack{i<t\\a_i=1}}
\left(1+\frac1{3u_i}\right)
\le3e^{m/(3M)}.
$$

The left side of the iterated identity is divisible by $2^m$.
This contradicts sparse divisibility and proves the count.

### Short lags and the longest stay

Choose $0<\epsilon<\min(1,\delta/2)$. A path surviving
$\lceil(1+\delta)B\rceil$ steps supplies an $m$-step start at every
date from zero through $\lfloor\epsilon B\rfloor$. These starts are
distinct for large $M$. Indeed a repeat at lag $h$ in this range
requires at least one odd step, since even steps strictly decrease.
If there are $j$ odd steps between the equal states, the same product
formula gives $1<2^h/3^j\le e^{h/(3M)}$. By integrality,

$$
M^{-\epsilon}\le2^{-h}<3^{-j}
\le\frac{2^h}{3^j}-1
\le e^{h/(3M)}-1=O(B/M)=o(M^{-\epsilon}).
$$

This is impossible. The resulting $\lfloor\epsilon B\rfloor+1$
distinct starts contradict the $o(B)$ count, proving the upper bound.

## Second upper proof by repeated factors

Suppose the positive integers $x_t=T^t(x)$ lie in $[M,RM]$ for
$0\le t\le N$, with $R>1$ fixed and $N\asymp\log M$. Write $P(n,N)$
for the number of distinct length $n$ factors in the word of parities
at dates $0,\ldots,N-1$. For fixed $0<u<1$ and $n=\lfloor uN\rfloor$,

$$
 P(n,N)\ \ge\ \min\{N-n+1,\ N-\log_2 x\}-o(N).                 \tag{1}
$$

The error is uniform for fixed $R,u$ and fixed comparison constants
in $N\asymp\log M$. The proof first bounds the cost of any partition
into a bounded number of pieces, counting the length of each distinct
piece just once.

### The product estimate for units

Use $S=\{\infty,2,3\}$ and $|p|_p=p^{-1}$. We use the rational
Subspace Theorem in the following form. At each place take a fixed
basis of rational linear forms in $d\ge2$ variables. For any fixed
$\delta>0$, the nonzero integral vectors $z$ with

$$
 \prod_{v\in S}\prod_{i=1}^d |L_{v,i}(z)|_v
 < \|z\|_\infty^{-\delta}
$$

lie in finitely many proper rational linear subspaces.

In particular, a sequence of nonzero vectors in $\mathbb Z[1/6]^d$
cannot have all three properties below as $N\to\infty$.

* For each vector a common multiplier $2^a3^b$ makes its coordinates
  integral with maximum absolute value at most $\exp(O(N))$.
* No proper rational linear subspace contains infinitely many terms.
* The displayed product is at most $\exp(-cN)$ for a fixed $c>0$.

Indeed the multiplier leaves the product unchanged, and a small fixed
$\delta$ suffices. In dimension one the product is bounded below by
a positive constant, by clearing denominators and using the product
formula for a nonzero integer.

We will also use the following consequence. Suppose $h_1,\ldots,h_k$
are a fixed number of positive units $2^a3^b$ with integral exponents
of size $O(N)$ and real values bounded above and away from zero.
Any fixed rational linear combination $L(h)$ satisfying
$|L(h)|\le\exp(-cN)$ must vanish eventually.

Otherwise take a rational subspace of least dimension containing
infinitely many of the vectors with $L(h)\ne0$. Keep those vectors.
Project to a basis of coordinate forms on that subspace. This is a
rational isomorphism, so the projected sequence satisfies the first
two properties above. At infinity replace a basis form with nonzero
coefficient in $L$ by $L$. Keep the coordinate forms at two and three.
Every selected unit has product of absolute values one. Thus the
new product is $|L(h)|/h_i$ for the replaced coordinate $h_i$, giving
the forbidden third property with a slightly smaller $c$.

### The cost of the distinct pieces

Fix $K$. Partition the parity word in order into at most $K$ nonempty
pieces. Let $\mathcal B$ be the set of distinct words among them and
put $D=\sum_{B\in\mathcal B}|B|$. We claim that

$$
                         D\ge N-\log_2 x-o(N).                \tag{2}
$$

Write $J_t$ for the odd count before date $t$ and set $g_t=2^t/3^{J_t}$.
The orbit product gives

$$
 g_t=\frac{x}{x_t}\prod_{j<t,\ x_j\ {\rm odd}}
                  \left(1+\frac{1}{3x_j}\right).
$$

Thus $1/R\le g_t\le R\exp(N/(3M))$. For a piece $B$ of length $\ell$
and odd count $j$, write the affine iterate on that word as
$2^\ell y'=3^j y+A_B$ and set $d_B=A_B/3^j$. Here $A_B$ is a
nonnegative integer. For any occurrence starting at $t$,

$$
 d_B=\sum_{0\le i<\ell,\ x_{t+i}\ {\rm odd}}
              \frac{g_{t+i}}{3g_t}=O(\ell),\qquad
 3^j=2^\ell g_t/g_{t+\ell}.
$$

In particular $A_B\le C N2^\ell$ for a fixed $C$. If the successive
pieces are $B_i$ at dates $t_i$, then telescoping gives

$$
               x+\sum_i g_{t_i}d_{B_i}=g_Nx_N.                \tag{3}
$$

Suppose along an infinite sequence that
$N\ln2-\ln x-D\ln2\ge cN$ for some $c>0$. Fix the number of pieces
and their equality pattern on a subsequence. We will multiply (3)
by several monomials in the units $g_{t_i}$. This gives many equations
while increasing the number of coordinates needed for each distinct
$d_B$ by only a small proportion.

Take $\tau>0$ with $\tau\ln2<c/2$. Let $\mathcal H_j$ list all
monomials of total degree at most $j$ in these units, including $1$.
Use formal monomials as indices even if some values agree. Choose
a fixed $L$ large enough that $(1+\tau)^L>(L+1)^K$.
Form the vector of coordinates

$$
       xh,\quad d_B h
       \qquad(h\in\mathcal H_L,\ B\in\mathcal B).
$$

Take a rational subspace $V$ of least dimension containing infinitely
many of these vectors, and restrict to them. Any rational relation
holding on infinitely many retained vectors holds on $V$.

On $V$ the span of the $xh$ forms meets the span of the $d_B h$ forms
only in zero. Indeed a relation between the two makes the corresponding
linear combination of the units $h$ have size $O(N/x)$, since $L$ is
fixed. This is exponentially small in $N$. The unit argument above
makes that combination zero eventually, so the combination of $xh$
forms vanishes on $V$.

Let $r_j$ be the rank on $V$ of the $xh$ forms for
$h\in\mathcal H_j$. For each $B$ the corresponding $d_B h$ forms
have rank at most $r_j$. Every relation on the first family transfers
to the second by multiplication by $d_B/x$ at each vector, hence holds
on $V$. Since $r_0=1$ and $r_L\le(L+1)^K$, some $j<L$ satisfies
$r_{j+1}\le(1+\tau)r_j$.

Select a basis of $r_j$ coordinates $xh$ of degree at most $j$.
Adjoin a basis selected from **all** the $d_B h$ of degree at most
$j+1$. This uses at most $r_{j+1}$ coordinates for each $B$. The
combined forms are independent on $V$. The projection to these
coordinates is therefore onto, so no proper rational subspace of the
projection contains infinitely many projected vectors. Their common
denominator divides $3^{(L+1)N}$, and clearing it gives integral
vectors of size $\exp(O(N))$.

Use these coordinate forms at infinity and three. At two replace each
selected $xh$ by

$$
             xh+\sum_i d_{B_i}(g_{t_i}h)=g_Nx_N h.
$$

Each added term lies in the span of the selected second family, since
the degree is at most $j+1$. Its coefficients are fixed rationals on $V$.
The replacements thus preserve independence. Each replaced coordinate
contributes at most $x2^{-N}$ to the product over $S$, since
$|g_N|_2=2^{-N}$, $x_N$ is integral, and $h$ is a unit. Each selected
$d_B h$ contributes at most $A_B$, since its denominator and $h$ are
units. Discard finitely many terms where any selected coordinate
vanishes, using minimality of $V$. The logarithm of the product is
at most

$$
 \begin{aligned}
 &r_j(\ln x-N\ln2)+r_{j+1}\big(D\ln2+K\ln(CN)\big)\\
 &\qquad\le r_j\big(-cN+\tau N\ln2+O(\ln N)\big).
 \end{aligned}
$$

This is the forbidden exponential saving. It proves (2) uniformly for
every fixed $K$.

### Cutting the first occurrences

If every length $n$ factor is different, (1) holds. Otherwise mark
each start $s$ whose length $n$ factor has an earlier occurrence.
There are $q=N-n+1-P(n,N)>0$ marked starts.

Fix $0<\eta<u/3$ and put $m=\lfloor\eta N\rfloor$. Tile the word by
consecutive pieces of length $m$ and a possible shorter final piece.
For each tile choose its first occurrence anywhere in the word.
None of these chosen intervals can meet

$$
                       [s+m-1,s+n-m+1)
$$

for any marked $s$. Indeed an interval of at most $m$ letters meeting
this middle interval is contained in $[s,s+n)$. Translating it to
the earlier copy gives a strictly earlier occurrence, even if the
copies overlap.

The $q$ middle intervals have distinct integer starts and common length
$n-2m+2$. In increasing order each adds at least one letter to the
union. They cover at least $n-2m+2+q-1=N-P(n,N)-2m+2$ letters.
Thus the chosen first occurrences have union length at most
$P(n,N)+2m-2$.

Cut the chosen intervals at all their endpoints, including endpoints
of other chosen intervals in their interiors. Transfer each subdivision
back to its original tile. There are $O_\eta(1)$ pieces in the resulting
partition, since the number of tiles is bounded in terms of $\eta$.
Every piece is a copy of a cell of the subdivided union. Those cells
are disjoint, so $D\le P(n,N)+2m-2$. Apply (2) for fixed $\eta$,
then let $\eta$ tend to zero. This proves (1).

In fact if $U$ is the union length of the marked length $n$ intervals,
then $D\le N-U+(2m-2)U/n$. To see this, for intervals of common
length $a$ on the marked starts, the union length is $a$ plus the sum
of $\min\{a,b\}$ over successive gaps $b$ between starts. Replacing
$a=n$ by $n-2m+2$ preserves at least the fraction $(n-2m+2)/n$
of each summand and of the initial term. The middle intervals are
a common translate of these shorter intervals.

### From parity factors to a contradiction

For $R=3$ one can bound the factor count by using only the phase.
On a confined window of $N=\lceil(1+\delta)B\rceil$ steps let
$s=\log_3(x/M)$. The logarithmic identity of the lower proof,
now with the actual odd counts, gives $J_i=-\lfloor s-i\alpha\rfloor$
except where $\|s-i\alpha\|\ll N/M$. Here the norm denotes distance to
an integer and $\alpha=\log_3 2$. This includes both possible boundary
conventions. Two exceptional dates at distance $1\le h\le B/2$
would give $\|h\alpha\|\ll N/M$. For $v$ nearest to $h\alpha$,
$|2^h-3^v|\ge1$ gives $\|h\alpha\|\gg2^{-h}$, a contradiction.
Thus there are $O_\delta(1)$ exceptional dates.

Differencing the floor sequence gives at most $n+1$ length-$n$
words. As the starting phase varies, the $n+1$ floor breakpoints cut
the circle into $n+1$ arcs with consistent half-open endpoints.
Each exceptional count date affects at most two bits, each in at
most $n$ factors. Thus $P(n,N)\le C_\delta(n+1)$ with a constant
independent of $u$. In (1) take $u>0$ sufficiently small that
$C_\delta u<\min(1-u,\delta/(1+\delta))$. Since $x\le3M$,
this contradicts (1) for all sufficiently large $M$.
Neither proof gives an effective threshold.
