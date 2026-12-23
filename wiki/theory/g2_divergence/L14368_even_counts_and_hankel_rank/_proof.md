---
name: theory/g2_divergence/L14368_even_counts_and_hankel_rank/_proof
desc: |
  A divisibility test removes a linear factor from a relation.
  Complementary minors bound a shortest relation for arbitrary
  starts. Under regular growth, control both ends of the window
  and count images of small coefficient vectors.
tags: []
sources: []
created: 2026-12-23T00:36:09Z
updated: 2026-12-23T00:36:09Z
---

# theory/g2_divergence/L14368_even_counts_and_hankel_rank/_proof

***

Use the notation of
[[theory/g2_divergence/L14368_even_counts_and_hankel_rank/_index|L14368]].
We derive the bounds from the shortcut equations and elementary
linear algebra. Write $\log=\log_2$, $\rho=3/2$ and
$\beta=\log\rho$. In particular $\log 3<8/5$ and $\beta<3/5$
since $3^5<2^8$.

## 1. Divisibility and a root at the growth factor

Put $X_i=4x_i+1$, $Z_i=g_i X_i$ and let $D$ be the forward shift.
At an odd departure $g_{i+1}=g_i$ and $X_{i+1}=6x_i+3$.
At an even departure $g_{i+1}=3g_i$ and $X_{i+1}=2x_i+1$.
Thus
$$
 (2D-3)Z=3g,\qquad Z_i=\rho^i Z_0+e_i,\qquad
 e_0=0,\qquad e_{i+1}=\rho(e_i+g_i).                          \tag{1}
$$
Since $g_i\le3^i$, induction gives $0\le e_i\le3^i$ even for
signed starts.

Call $P(z)=\sum_i a_i z^i$ a relation on $h$ rows if
$(P(D)g)_r=0$ for $0\le r<h$. For any such polynomial over
$\mathbb Q$, set $S=P(D)Z$. By (1),
$$
 2S_{r+1}=3S_r\quad(0\le r<h),\qquad 2^h S_h=3^h S_0.        \tag{2}
$$
Whenever $S_0,S_h$ are integral and $|S_0|<2^h$, divisibility
by $2^h$ forces $S_0=0$. All $S_r$ then vanish through $r=h$.

For part (1) suppose a nonzero integral relation has degree $d<K$
and $|a_i|\le B$. Write $N_b(P)=\sum_i |a_i|b^i$ for $b>0$.
Here $N_3(P)\le3^K B$ by summing the geometric series. Thus
$$
 |S_0|\le (|Z_0|+1)N_3(P)<2^h.
$$
Now $S_0=0$ gives
$$
 |Z_0 P(\rho)|\le N_3(P),\qquad
 2^d N_3(P)\le K6^K B<|Z_0|.
$$
Since $2^d P(\rho)$ is integral, $P(\rho)=0$. This already
excludes a nonzero constant. Otherwise $P=(2z-3)Q$ with
$Q$ integral by primitivity of $2z-3$. Indeed, a prime in the
least common denominator of $Q$ would give a product of two
nonzero polynomials equal to zero modulo that prime after clearing
denominators. The coefficients $b_i$ of $Q$ satisfy
$3b_i=2b_{i-1}-a_i$ starting at $b_{-1}=0$, so $|b_i|\le B$.
By (1), $S=3Q(D)g$. Thus $Q$ is a relation on the same $h$ rows.
Descent in degree proves part (1).

## 2. The coefficients of a shortest relation

For part (2) put $h=2m$. Suppose the first $K$ columns are
dependent, with $K$ one of the two proposed widths. Choose a
nonzero relation of least degree $d<K$ on these $h$ rows.
Clear denominators and divide by the gcd of the coefficients
to obtain a primitive integral $P$. Since $g_0=1$, $d\ge1$.
Put $L=h-d>0$.

Make two integer matrices with columns $0\le j<h$. Matrix $U$
has $d$ rows, with $U_{sj}=g_{s+j}/g_s$ for $0\le s<d$.
Matrix $A$ has $L$ rows, the coefficient vectors of $z^tP(z)$
for $0\le t<L$. The ratios in $U$ are integers because $E_i$
is nondecreasing. A dependence of its rows would give a relation
of degree below $d$ on the original $h$ rows after dividing the
coefficients by $g_s$. Thus $U$ has rank $d$. The rows of $A$
are independent by degree. The two row spaces are orthogonal
since each pairing is $(P(D)g)_{s+t}/g_s$ with $s+t\le h-2$.

For every set $I$ of $L$ columns,
$$
                         |\det A_I|\le|\det U_{I^c}|.            \tag{3}
$$
Indeed, after a common column permutation and separate changes of
row basis over $\mathbb Q$, the two matrices take the forms
$[I_d\mid F]$ and $[-F^\top\mid I_L]$, respectively for $U,A$.
Expansion along identity columns gives the same complementary
minors up to sign in these bases. In the original bases,
$|\det U_{I^c}|$ is therefore a fixed positive rational multiple
of $|\det A_I|$. For every prime the reduction of $P$ is nonzero
and its $L$ shifts stay independent, even if its degree drops.
Thus the maximal minors of $A$ have gcd one. Integrality of the
minors of $U$ makes the multiple an integer, proving (3).

For a real matrix $C$ write $V(C)=\sqrt{\det(CC^\top)}$.
Fix $b>0$ and let $W$ be diagonal with entries $b^{-j}$.
By the sum of squared minors formula and (3),
$$
 V(AW^{-1})\le b^{h(h-1)/2}V(UW).                             \tag{4}
$$
Indeed the weight $b^{\sum_{j\in I} j}$ of an $A$ minor is
$b^{h(h-1)/2}$ times the weight of its complementary $U$ minor.

Factor $P(bz)=c\prod_{\nu=1}^d(z-\alpha_\nu)$ and put
$M=|c|\prod_\nu\max(1,|\alpha_\nu|)$. Row $t$ of $AW^{-1}$
represents $b^t z^tP(bz)$. Subtracting any linear combination
of preceding rows leaves $b^t R(z)P(bz)$ with $R$ monic of
degree $t$. Replace every factor $z-\alpha_\nu$ with
$|\alpha_\nu|>1$ by $1-\overline{\alpha_\nu}z$. This preserves
the modulus on the unit circle and hence the Euclidean norm
of the coefficients by orthogonality of the monomials. The new
leading coefficient has magnitude $b^t M$. Each row therefore
has distance at least $b^t M$ from the preceding span, giving
$$
 b^{L(L-1)/2}M^L\le V(AW^{-1}),\qquad
 N_b(P)\le |c|\prod_\nu(1+|\alpha_\nu|)\le 2^d M .
$$
Combining with (4) and using $h=L+d$ yields
$$
 d+\log N_b(P)\le
 2d+\left(d+\frac{d(d-1)}{2L}\right)\log b+
 \frac{\log V(UW)}{L}.                                         \tag{5}
$$

## 3. The two widths

For $K=\lfloor4m/15\rfloor$ choose $b=3$. We have
$g_{s+j}/g_s\le3^j$, so each row of $UW$ has norm at most
$\sqrt h$. Its volume is at most $h^{d/2}$. Since $d/L\le2/13$,
(5) gives
$$
 d+\log N_3(P)
 \le \frac{4m}{15}\left(2+\frac85\frac{14}{13}\right)
       +\frac{\log h}{13}
 =\frac{968}{975}m+\frac{\log h}{13}.                          \tag{6}
$$

For $K=\lfloor4m/11\rfloor$ assume $x_i\ge x$ through $3m$
and take $b=\rho$. To bound $g_i$ put $L_i=\rho^i/g_i$.
Equation (1) gives the identities
$$
 \frac{X_{i+1}}{L_{i+1}}=\frac{X_i+1}{L_i},\qquad
 X_i=L_i X_0\prod_{j<i}(1+1/X_j).                              \tag{7}
$$
Hence for $i\le3m$,
$$
 g_i=\rho^i\frac{X_0}{X_i}\prod_{j<i}(1+1/X_j)
 \le \rho^i(1+1/X_0)^{3m}\le2\rho^i
$$
for large $m$. Also $e_i/\rho^i=\sum_{j<i}g_j/\rho^j\le2i$.
All indices $s+j$ in $U$ are below $3m$. Since $g_s\ge1$,
row $s$ of $UW$ has norm at most $2\sqrt h\,\rho^s$.
Thus $V(UW)\le(2\sqrt h)^d\rho^{d(d-1)/2}$. Now $d/L\le2/9$,
so (5) gives
$$
 d+\log N_\rho(P)
 \le \frac{4m}{11}\left(2+\frac35\frac{11}{9}\right)
       +\frac29\log(2\sqrt h)
 =\frac{164}{165}m+\frac29\log(2\sqrt h).                      \tag{8}
$$

In either case $d+\log N_b(P)\le(1-\delta)m$ for some absolute
$\delta>0$ and all sufficiently large $m$. With $C=1$ in (6)
and $C=2d$ in (8), the respective error bounds give
$$
 |S_0|\le (Z_0+C)N_b(P)<2^{2m},\qquad
 2^d C N_b(P)<Z_0,
$$
since $\log Z_0=m+O(1)$ and $C=O(m)$. By (2), $S_0=0$.
Thus $|Z_0P(\rho)|\le C N_b(P)$ forces $P(\rho)=0$ again.
Division as in Section 1 contradicts the minimal degree of $P$.
This proves part (2).

## 4. Both ends of a window with regular growth

Assume the height hypothesis of part (3). By (7) and
$X_j\ge2^{m-o(m)}$ throughout the window, the logarithm of the
product in (7) is $O(m\,2^{-m+o(m)})=o(1)$. Hence uniformly
through $6m$,
$$
 \log L_i=\gamma i+o(m),\qquad
 \log g_i=(\beta-\gamma)i+o(m).                              \tag{9}
$$
Fix $\eta>0$. For now work with any $h,K\ge1$ satisfying
$$
 h+K\le6m,\qquad h-m-\gamma K\ge\eta m,\qquad
 m+\gamma h-K\ge\eta m.                                      \tag{10}
$$
All errors below are uniform over these choices.

Divide column $i$ by $g_i$, obtaining the integral matrix
$C_{ri}=g_{r+i}/g_i$. Suppose $C\lambda=0$ with nonzero integral
$\lambda$ and $\|\lambda\|_\infty\le2^{\eta m/2}$. Put
$$
 P(z)=\sum_{i<K}\lambda_i z^i/g_i,\qquad S=P(D)Z .
$$
The $S_r$ are integral since $g_i\mid g_{r+i}$ for all $r\ge0$.
The first height margin in (10) gives
$$
 |S_0|=\left|\sum_{i<K}\lambda_i X_i\right|
 \le 2^{m+\gamma K+\eta m/2+o(m)}<2^h.
$$
Thus (2) gives $S_r=0$ through $r=h$.

Use the same terminal value for every column,
$$
 Q_h=\frac{L_h X_{h+K}}{L_{h+K}}
     = X_h+\sum_{j=0}^{K-1}\frac{L_h}{L_{h+j}}\ge X_h .
$$
Indeed (7) telescopes, and for $0\le i<K$ yields
$$
 \frac{Z_{h+i}}{g_h g_i}
 =\frac{L_i L_h X_{h+i}}{L_{h+i}}
 =L_i Q_h-\sum_{j=i}^{K-1}\frac{L_i L_h}{L_{h+j}}.             \tag{11}
$$
All the ratios in the sum are $2^{\gamma(i-j)+o(m)}\le2^{o(m)}$
by (9), since $j\ge i$ and $\gamma\ge0$. This direction of the
inequality on the indices is essential when $\gamma>0$.
Summing (11) against $\lambda_i$ and using $S_h/g_h=0$ gives
$$
 |Q_h P(\rho)|\le2^{\eta m/2+o(m)} .
$$
As $L_i=3^{i-E_i}/2^i$, the denominator of
$P(\rho)=\sum_i\lambda_i L_i$ divides $2^K$. If this value were
nonzero, the left side would be at least
$2^{-K}X_h=2^{m+\gamma h-K+o(m)}$, contradicting the second
height margin in (10). We have proved $P(\rho)=0$.

## 5. Repeated division in normalized columns

Write
$$
 P(z)=\frac{2z-3}{3}P_1(z),\qquad
 P_1(z)=\sum_{i<K}\nu_i z^i/g_i
$$
with rational coefficients $\nu_i$, padding by zeros. For
$d=\deg P$ we have $d\ge1$, $\nu_d=0$ and
$$
 \nu_0=-\lambda_0,\qquad
 \lambda_i=\frac{2g_i}{3g_{i-1}}\nu_{i-1}-\nu_i
 \quad(1\le i\le d).                                          \tag{12}
$$
Since $g_i/g_{i-1}$ equals one or three, iteration from the left
allows only powers of three in the denominators, while iteration
from the right allows only powers of two. Thus $\nu$ is integral.
Moreover $P_1(D)g=S$ by (1), so $C\nu=0$. At $i=d$, (12) gives
$v_2(\nu_{d-1})=v_2(\lambda_d)-1$ with $\nu_{d-1}\ne0$.

Choose a fixed $0<b<1$ so small that
$$
                   b(1+\log(7\mathrm e/b))<\eta/2,
$$
where $\mathrm e$ is the base of the natural logarithm. Suppose
the original coefficients satisfy $\|\lambda\|_\infty\le2^{bm}$.
The leading valuation allows at most $\lfloor bm\rfloor$
successive divisions. We check that every quotient up to this
limit still satisfies the test of Section 4.

Multiplying (12) by $L_i$ and summing gives
$$
                  L_i\nu_i=-\sum_{j=0}^i L_j\lambda_j .
$$
Thus the weighted coefficients undergo ordinary prefix summation
with a minus sign at each division. After $s\ge1$ divisions,
the absolute value of the unweighted coefficient at $i$ is at most
$$
 2^{bm}\max_{j\le i}\frac{L_j}{L_i}
          \sum_{j=0}^i\binom{i-j+s-1}{s-1}
 \le 2^{bm+o(m)}\binom{K+s}{s}.                               \tag{13}
$$
The binomial counts weakly increasing chains of indices from
$j$ to $i$ under the repeated sums. The ratio in (13) occurs
only once and is at most $2^{o(m)}$ by (9). For $s\le bm$,
$$
 \binom{K+s}{s}\le(7\mathrm e m/s)^s\le(7\mathrm e/b)^{bm}.
$$
The first inequality uses $K+s\le7m$ and
$s!\ge(s/\mathrm e)^s$, the latter by integrating $\ln t$ from
$1$ to $s$. The second uses monotonicity in $s$ up to $7m$.
The choice of $b$ keeps (13) below $2^{\eta m/2}$ for large $m$.
Consequently Section 4 forces another root after each division,
impossible for a nonzero constant or for a leading coefficient
of odd absolute value by (12). There is no nonzero integral
relation for $C$ of sup norm at most $2^{bm}$.

## 6. From bounded coefficients to full column rank

Each row of $C$ consists of powers of three with binary logarithms
$(\beta-\gamma)r+o(m)$ by (9). Divide the row by its smallest
entry. All resulting entries are integers at most $2^{o(m)}$.
The row scaling leaves the kernel unchanged.

Put $B=\lfloor2^{bm}\rfloor$ and let $R$ be the rank. On $R$
independent rows the images of all the vectors in
$\{0,\ldots,B\}^K$ are distinct. A collision would give a
nonzero relation of the size excluded in Section 5, since
these rows span every row. Counting the possible entries gives
$$
 (B+1)^K\le(1+KB\,2^{o(m)})^R,\qquad
 bm K\le(bm+o(m))R .
$$
As $R\le K\le6m$, the nullity $K-R$ is $o(m)$. The same holds
for $H(h,K)$ by invertibility of the column scaling.

If full rank failed along a subsequence, take a nonzero rational
relation $P$ on the original $g$ columns, of degree below $K$.
Put $u=\lfloor\eta m/4\rfloor$. The $u+1$ polynomials
$z^tP$ for $0\le t\le u$ are independent by degree and annihilate
the first $h-u$ rows in $K+u$ columns. Both height margins in
(10) decrease by $(1+\gamma)u\le\eta m/2$ and the sum of the
dimensions stays fixed. The nullity bound with margin $\eta/2$
applies to this new rectangle, contradicting $u+1$ independent
relations. This proves the simultaneous full rank assertion.

For $n=\lfloor m/(1-\gamma)\rfloor$ and
$q=\lceil\epsilon m\rceil$ with fixed $0<\epsilon<1/2$, take
$h=n+q$, $K=n-q$. Then $h+K=2n<5m$ by $\gamma\le\beta<3/5$,
and both margins are at least $(1+\gamma)q-1\ge\epsilon m/2$
for large $m$. Removing the extra $q$ rows costs at most $q$
in rank and adding columns cannot decrease rank. Thus the square
has rank at least $n-2q$. Taking arbitrarily small fixed $\epsilon$
proves part (3).

To check the applications on the card, restart at time $t$ with
$m=\lfloor\log x_t\rfloor$. If $\log x_t/t\to\gamma>0$, then
$m\sim\gamma t$. Every step satisfies $x_{t+1}+1\le\rho(x_t+1)$,
so $\gamma\le\beta$. The errors in
$\log x_{t+i}=\gamma(t+i)+o(t+i)$ are uniformly $o(m)$ for
$0\le i\le6m$ since $t+i=O(t)$. If $\log x_t\sim a\log t$,
$a>0$, then $m\sim a\log t$ and $\log(t+i)=\log t+o(1)$
uniformly on this window. This gives $\log x_{t+i}=m+o(m)$.
On a cycle with minimum $u$ and maximum $u^{1+o(1)}$ the same
estimate follows at once from the two extremal heights as
$u\to\infty$.
