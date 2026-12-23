---
name: theory/g0_cycles/L14412_odd_cycle_sites_outside_a_widened_octave/_proof
desc: |
  A count on the rotation by log_2 3 forces two widely
  separated convergent denominators. Sparse changes on
  the odd clock give a rank bound after subdivision.
  A polynomial estimate and the rational Subspace Theorem
  exclude the resulting approximation.
tags: []
sources: []
created: 2026-12-23T03:01:32Z
updated: 2026-12-23T03:01:32Z
---

# theory/g0_cycles/L14412_odd_cycle_sites_outside_a_widened_octave/_proof

***

We prove [[theory/g0_cycles/L14412_odd_cycle_sites_outside_a_widened_octave/_index|L14412]].
Write $\log=\log_2$, $\theta=\log 3$, and $\|u\|$ for distance
to the nearest integer. We use the bound
$$
                  \|k\theta\|\gg_\nu k^{-\nu}\quad(k\ge1).       \tag{1}
$$
Take $\nu=13.3$ by
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]],
multiplying its rational approximation bound by $k$.
Alternatively take any fixed $4.1163051<\nu<5$. In
[[../library/wu_wang_2014_irrationality_measure_log3/theorem_1|Wu and Wang, Theorem 1]],
use coefficients $0,-b,k$ for $1,\ln 2,\ln 3$, with $b$
nearest to $k\theta$ and slack $\nu-4.1163051$. The height is
$\max(|b|,k)\asymp k$. Divide by $\ln 2$ and absorb finitely
many exceptions using irrationality.

Suppose that $p\to\infty$ along cycles with $e=O(\sqrt p)$,
$M>0$ and $0\le\epsilon\le Cp^{-\alpha}$ for fixed $C$ and
$\alpha>1/2$. Sections 1 and 2 use the initial height bound
of L14151 to give a necessary inequality for $\epsilon$.
Sections 3 to 8 sharpen it using Matveev's bound and the
finite-place rational Subspace Theorem. All estimates refer to
this sequence, and fixed parameters may enter the constants.

## 1. Visits near the upper edge

Set $B=\log M$. There are $p-e$ distinct positive odd integers
in the band, so $B\to\infty$. With the origin chosen anywhere
on the cycle write
$$
 g_i=g(y_i),\quad G_j=\sum_{0\le i<j}g_i,\quad
 w_j=\log(y_j/M),\quad
 E_j=\sum_{0\le i<j}\log(1+1/(3y_i)).
$$
Then
$$
                 w_j=w_0+j\theta-G_j+E_j.                         \tag{2}
$$
The cycle minimum $y_*$ satisfies
$0<G_p-p\theta=E_p\le p/(3y_*\ln 2)$, hence $y_*\ll p^{1+\nu}$
by (1). From the minimum to the first site in the band there
are at most $e$ departures, each with $y_{i+1}\le2y_i$. Thus
$$
                    B\le e+O(\log p)=O(\sqrt p).
$$

Call $1\le w_i<1+\epsilon$ the upper strip. For every fixed
$D$, only $o(p)$ of the circular windows of $h=\lceil4B\rceil$
odd transitions contain at most $D$ visits to this strip.
We count both endpoints. Otherwise, on a subsequence, a positive
fraction of windows have that property. At most $2e$ have an
endpoint outside the band, and the sum of all counts outside
the band is $(h+1)e=O(p)$. So one such window has both endpoints
inside and only boundedly many sites outside. Restart (2) there.

All its log heights are $B+O(1)$ by the upward step bound,
applied from the preceding inside site and toward the next
one. Thus $g_i=O(1)$, $E_h=O(B2^{-B})$ and $G_h=\theta h+O(1)$.
Only boundedly many sites are outside $0\le w_i<1$. At each
of the other sites $G_i=\lfloor w_0+i\theta+E_i\rfloor$.
The phases $w_0+i\theta$ have mutual circular distances
$\gg h^{-\nu}$ by (1). Hence at most one of these floors
changes on omitting $E_i$. Except at boundedly many indices,
$$
            g_i=\lfloor w_0+(i+1)\theta\rfloor
                       -\lfloor w_0+i\theta\rfloor .              \tag{3}
$$

Take the shortcut map $T$ which halves even inputs and sends
odd $x$ to $(3x+1)/2$. Its $G_h$ parities from $y_0$ are the
concatenation of a one and $g_i-1$ zeros for each $i<h$.
The $G_h$ inputs are distinct since $h<p$ and the shortcut
cycle has least period $G_p$. An earlier return to $y_0$
would also be an earlier odd return to it.

For each length $u\ge1$, only $O(u)$ factors can touch the
boundedly many exceptional gap words, each of bounded length.
All others occur in the infinite encoding of the right side
of (3), with gaps one or two. There are at most $u+1$ lists
of $u$ consecutive such gaps, since the floors at offsets
$1,\ldots,u$ cut the initial fractional phase at most $u$
times. A list and one of at most two starting offsets in its
first gap determine a length-$u$ binary factor. This gives
a common bound $cu$ at every length with fixed $c$.
By [[theory/g2_divergence/L14151_complexity_and_initial_height_of_a_segment/_index|L14151 (1)]]
with $n=G_h$ and loss $1/2$, we would have
$B+O(1)=\log y_0\ge G_h/2=2\theta B+O(1)$, impossible.
This proves the strip assertion for every real $M$.

## 2. A count on the full lap

A positive fraction of the windows have endpoints inside and
only a bounded number of sites outside, by the same averaging.
In these windows (1) and (2) separate the phases modulo one
by $\gg B^{-\nu}$ even after the errors $O(B2^{-B})$.
Therefore $\epsilon B^\nu\to\infty$, since a bounded subsequence
would bound their strip counts. In particular $B/\log p\to\infty$.

Let $a/q$ be the last continued fraction convergent of $\theta$
with $q\le B$, and $Q$ the next denominator. Write
$\sigma=1/|q\theta-a|$. The convergent inequalities give
$$
                 Q<\sigma<Q+q,\qquad \sigma\ll q^\nu.
$$
For any large convergent denominator $v$, the first $v$
multiples of $\theta$ have mutual separation greater than
$1/(2v)$ modulo one, by best approximation at the preceding
convergent. If $q\gg B$ on a subsequence, partition the windows
above into boundedly many blocks of at most $q$ sites. Each
block has bounded strip count since $B\epsilon=O(1)$ and
the phase errors are $O(B2^{-B})$. If $Q=O(B)$ use $Q$ in
the same way. Thus $q=o(B)$ and $B=o(Q)$.

Delete every maximal circular run outside the band containing
a site below $p^{20}$. At least one such run exists by the
bound on $y_*$ and $B/\log p\to\infty$. Each costs at least
$B-20\log p$ outside sites by the climb back. If there are
$s_0$ such runs, then $1\le s_0\ll\sqrt p/B$. At most $e+s_0h=o(p)$
windows meet them. On each of the $s_0$ retained intervals the
error in (2), restarted at its beginning, is $O(p^{-19})$
throughout, including visits outside the band.

A window starting at position $j$ within that interval and
contained in it can hit the strip only if
$q w_0+j(q\theta-a)$ modulo one lies in an arc of length
$$
            \ell=q\epsilon+h/\sigma+O(qp^{-19})=o(1).
$$
Indeed multiply (2) at the hit by $q$ and allow up to $h$
steps back in the one direction of drift. For an interval of
$n$ sites the number of such starts is at most
$n\ell+\sigma\ell+n/\sigma+2$. On the line the progression
of spacing $1/\sigma$ spans at most $n/\sigma$ units, where
the periodic target has length at most $(n/\sigma+1)\ell$
in at most $n/\sigma+2$ pieces.

By Section 1 all but $o(p)$ starts must hit the strip.
Summing, including the partial turn at every restart, gives
$$
 p-o(p)\le p\ell+s_0\sigma\ell+p/\sigma+2s_0
            =s_0\sigma q\epsilon+o(p).
$$
Here $s_0h=O(\sqrt p)$ and $s_0\sigma q p^{-19}=o(1)$ since
$q\le B=O(\sqrt p)$ and $\nu\le13.3$. As $s_0q\epsilon=o(1)$
and $\sigma\sim Q$, this proves
$$
 q=o(B),\qquad Q/p\to\infty,\qquad
 qQ\epsilon\gg\sqrt p\,B.                                         \tag{4}
$$
In particular
$$
 \epsilon p^{(\nu-1)/2}\gg
       (\sqrt p/B)^\nu(B/q)^{1+\nu}\longrightarrow\infty.
$$
This proves part (1).
For $\nu=13.3$ the exponent is $6.15$. In the other case
choose $\nu$ above $4.1163051$ but below $2\alpha+1$.

## 3. The possible dates of changes

For part (2) choose $\nu$ so that
$$
                      2\alpha+2>3(1+\nu)/4.
$$
With $\nu=13.3$ this requires $\alpha>349/80$. With the
alternative input the condition is possible for
$\alpha>3(1+4.1163051)/8-1=0.9186144125$.
By (4),
$$
 q^{1+\nu}\gg p^{\alpha+1/2}B\gg B^{2\alpha+2}.
$$
For some fixed $0<\delta<1/8$ we thus have
$$
                          B/q\le B^{1/4-\delta}.                  \tag{5}
$$

Take a circular window of $\lceil100B\rceil$ odd transitions
with endpoints in the band, a bounded number of exterior sites
and a strip hit. Such a window exists by counting incidences
as in Section 1 and applying its strip assertion to the first
$h$ transitions. Restart (2) at its beginning. Again
$G_i=\theta i+O(1)$ and $E_i=O(B2^{-B})$ throughout. The hit
gives, for some integer $k$ common to the window,
$$
             w_i=(k+ia)/q-G_i+o(1/q).
$$
Indeed the error is at most $\epsilon+O(B/(qQ)+B2^{-B})$.
At an inside site with $k+ia\not\equiv0\pmod q$ the integer
$G_i$ must equal $\lfloor(k+ia)/q\rfloor$, since the distance
to an integer is at least $1/q$ and $q\epsilon=o(1)$.
Thus $G_{i+q}-G_i=a$ away from one residue class
$\tau\bmod q$, except where either site is exterior.

Put $\beta=3^q/2^a$, $Z_i=2^{G_i}3^{-i}y_i$ and
$F_i=Z_i-\beta Z_{i+q}$ when the indices are available.
Then $Z_{i+1}-Z_i=2^{G_i}3^{-i-1}$, so
$$
 c_i=F_{i+1}-F_i=3^{-i-1}(2^{G_i}-2^{G_{i+q}-a}).                 \tag{6}
$$
The nonzero changes are supported on $\tau\bmod q$ and at
most a fixed $R$ other dates, two per exterior site.
Throughout $10B\le i,j\le80B$ we have
$$
 \log|F_i|=B+O(\log B),\qquad |F_i-F_j|\ll B,\qquad
 v_2(F_i)\ge\theta i-O(1),\qquad 3^i F_i\in\mathbb Z .             \tag{7}
$$
Indeed $Z_i=y_0+O(B)$ and $|1-\beta|\gg q^{-\nu}$ by (1).
Also $3^iF_i=2^{G_i}y_i-2^{G_{i+q}-a}y_{i+q}$ with both
binary exponents $\theta i+O(1)$, positive on this interval.

## 4. Subdivision and rank

Choose a fixed integer $D$ with $1/(D+1)<\delta$ and fix
$0<\eta<10^{-5}/(D+1)$. For the at most $R$ exceptional
dates $i$ put $\xi_i=(i-\tau)/q$. Simultaneous approximation
gives a bounded positive integer $h_0$ with
$\|h_0\xi_i\|\le\eta$ for all of them. In fact among
$1+\lceil1/\eta\rceil^R$ consecutive multiples two lie in
the same box of side at most $\eta$ modulo one. Use $h_0=1$
for the empty list. Pass to a subsequence with $h_0$ fixed.

Write
$$
 T=q/h_0,\quad t=\theta T,\quad m=B/t,\quad H=T^{1/(D+1)}.
$$
Here $m\to\infty$ by (4), $m=O(B^{1/4-\delta})$ by (5),
and $H=O(B^\delta)$ with $H/\log^2 B\to\infty$.
For $l=1,\ldots,D$ choose successively $h_l\asymp H$ with
$\|h_0\cdots h_l\xi_i\|\le\eta$ at all exceptional dates.
Use the same box argument on multiples of $\lceil H\rceil$
times the preceding vector. Put
$$
 T_l=T/(h_1\cdots h_l),\qquad h_*=\prod_{l=1}^D h_l,\qquad
 d=T_D=T/h_*\asymp H .
$$

At any nonzero change let $n_l$ be the nearest integer to
$h_0\cdots h_l(i-\tau)/q$, including $l=0$. Define
$z_l=n_l-h_l n_{l-1}$ for $l\ge1$. Then
$$
 |z_l|\le\eta(h_l+1),\qquad
 \left|i-\tau-n_0T-\sum_l z_lT_l\right|\le\eta d .
$$
On the regular class all $z_l$ vanish. Set
$b_l=\lceil2\eta h_l\rceil$, $w_l^*=2b_l$,
$r_l=z_l+b_l$ and $I(r)=\sum_l r_l\prod_{a'>l}h_{a'}$.
For all sufficiently large $B$,
$$
            0\le r_l\le w_l^*<h_l,\qquad
            \prod_l(1-w_l^*/h_l)>0.98                            \tag{8}
$$
by the bound on $\eta$ and fixed $D$.

Choose an integer $k_0$ so that
$$
 s=\tau+k_0T-\sum_l b_lT_l-(1-2\eta)d
 \quad\text{satisfies}\quad |s-30B/\theta|\le T.
$$
Sample $F$ at
$v_f=\lfloor s+fd\rfloor$. Put $A_f=F_{v_f}$,
$C_f=A_{f+1}-A_f$ and $L=\lfloor(70B/\theta-s)/T\rfloor$.
Then $Lt\ge39B$ eventually as $T=o(B)$. The $L$ blocks of
$h_*$ cells each, with a spare block on either side, lie
inside the interval of (7).

A change at date $i$ belongs to the cell
$[v_f,v_{f+1})$ of index $f=h_*(n_0-k_0)+I(r)$. Indeed
the unrounded right boundary is
$\tau+n_0T+\sum_l z_lT_l+2\eta d$. Thus it exceeds $i$
by between $\eta d$ and $3\eta d$. Flooring keeps $i$ in
the last $4\eta d$ positions since $\eta d\to\infty$.
In particular cells outside the digit box in (8) have zero
increments, including in the spare blocks.

Consider a Hankel matrix with entries $A_{a+b}$ whose indices
and following cells are in this range. By constancy before
the first possible change, (7) gives
$$
 v_2(A_f)\ge\theta(s+fd+(1-4\eta)d)-O(1).
$$
The denominator divides $3^{v_f}$ using the left sample.
In an order-$l$ minor, the sum $Z$ of the unrounded dates
in each permutation term is independent of the permutation.
The determinant has binary order at least
$\theta Z+l\theta(1-4\eta)d-O(l)$ and denominator dividing
a power of three of log at most $\theta Z+O(l)$. If nonzero,
its log magnitude is at least $l\theta(1-4\eta)d-O(l)$.
Subtracting the first row from the others and using (7)
bounds that log by $B+O(l\log B)$, including the factorial
since the index range has length $O(B)$. Thus the rank is
at most $1.5B/(\theta d)$ for large $B$. Column differencing
gives the same bound for the matrix of $C_{a+b}$ with
$-h_*+1\le a+b\le h_*L-1$, using the extra sample at $h_*L$
and its following cell.

Set $M_0=\lceil6m\rceil$. Form the polynomial matrix
$$
 {\cal A}(X)_{uv}=\sum_{0\le r_l\le w_l^*}
             C_{h_*(u+v)+I(r)}X^r,\qquad
 0\le u<M_0,\quad 0\le v\le L-M_0,
$$
where $X^r=\prod_l X_l^{r_l}$. If its rank over
$\mathbb Q(X_1,\ldots,X_D)$ is $r_*$, choose $r_*$
independent columns. Multiply each by every $X^j$ with
$0\le j_l<h_l-w_l^*$. The resulting columns are independent
over $\mathbb Q$, by collecting any relation into polynomial
coefficients on the chosen columns.

Their coefficient matrix is a submatrix of the matrix of
fine increments. Use rows $h_*u+I(i)$ for all digit vectors
$0\le i_l<h_l$, and columns $h_*v-I(j)$. The sums of these
indices lie in the range above. With no borrow, subtraction
gives the coefficient at $i-j$, zero outside the box.
If some $i_l<j_l$, the least significant such digit has no
borrow coming in. Its resulting digit is at least
$h_l-j_l>w_l^*$. The cell is empty even if the subtraction
reaches the preceding block. This proves
$$
 r_*\prod_l(h_l-w_l^*)\le1.5B/(\theta d),\qquad
 r_*\le1.6m                                                       \tag{9}
$$
by (8). This rank bound persists under specialization since
the larger minors vanish identically.

## 5. A relation with small coefficients

Use rational weights for the digits and an exact algebraic
scale for the blocks. Set
$$
 \rho_l=3^{\lfloor T_l\rfloor}2^{-\lfloor\theta T_l\rfloor},
 \qquad \gamma=(3^q/2^a)^{1/h_0}>0.
$$
Write $W_j=A_{h_*j}$ for $0\le j\le L$, and for $0\le j<L$ put
$$
 V_j=\sum_{0\le r_l\le w_l^*}
 C_{h_*j+I(r)}\prod_l\rho_l^{r_l-b_l}.
$$
Then $(\gamma^{u+v}V_{u+v})$ has rank at most $1.6m$ by
(9), after scaling the rows, columns and whole matrix.
Write
$$
                   W_{j+1}-W_j=V_j+e_j\qquad(0\le j<L).
$$
All the $e_j$ together are sums of at most $4R$ signed
rational units $\pm2^u3^v$ with integer exponents. Indeed
the regular changes have weight one. Each exception contributes
the two terms in (6) and their negatives times the digit
weight. Each unit has log magnitude $O(H)$ since
$\log\rho_l=O(1)$ and $\sum_l h_l=O(H)$, and its two
exponents are $O(B)$.

Work in the fixed field $K=\mathbb Q(2^{1/h_0},3^{1/h_0})$
with both roots positive. The entries $\gamma^jV_j$ become
algebraic integers with all conjugates bounded by $2^{O(H)}$
under one common scaling. To see this let
$s_*=s+\sum_l b_lT_l$ and multiply first by
$3^{\lfloor s_*\rfloor}2^{-\lfloor\theta s_*\rfloor}$.
A contributing date satisfies
$$
                 i=s_*+jT+\sum_l(r_l-b_l)T_l+O(d+1).
$$
Its exponent of three in a scaled term is
$$
   -i-1+\lfloor s_*\rfloor+jT+
                  \sum_l(r_l-b_l)\lfloor T_l\rfloor=O(H).
$$
The exponent of two is likewise $O(H)$ by (6), since
$j|a-q\theta|/h_0=O(m/Q)=o(1)$. The exponents have
denominators dividing $h_0$. Multiplication by
$6^{\lceil c_1 H\rceil}$ for a sufficiently large fixed
$c_1$ makes both nonnegative. Every embedding, including
each complex embedding, preserves the moduli of these
individual powers. Summing $O(B)$ terms still gives the
claimed bound since $\log B=o(H)$.

Use an integral basis of $K$, of size $f=[K:\mathbb Q]$.
The entries now have integer coordinates of size $2^{O(H)}$
by the fixed inverse embedding matrix. Choose a maximal
independent set of columns over $K$ and take vectors of
length $M_0$ with all basis coordinates in
$\{0,\ldots,2^b-1\}$, where $b=\lceil c_2H\rceil$.
There are $2^{fM_0 b}$ vectors. By the fixed multiplication
table their lists of scalar products against these columns
have at most $2^{f(1.6m)(b+O(H))}$ possible values. Taking
$c_2$ large and subtracting two vectors with equal lists
gives a nonzero $P(X)=\sum_{i<M_0}p_iX^i\in\mathcal O_K[X]$
with $\max_\sigma\sum_i|\sigma(p_i)|\le2^{O(H)}$, over all
embeddings $\sigma$. Dividing out the common scale and
column factors gives
$$
             \sum_{i<M_0}p_i\gamma^iV_{j+i}=0
                         \qquad(0\le j\le L-M_0).               \tag{10}
$$

## 6. Evaluation at the block scale

We claim
$$
                       \log|P(\gamma)|=o(B).                       \tag{11}
$$
The upper bound follows from the coefficient sizes and
$m|\log\gamma|=O(m/Q)=o(1)$. Take the product
$N(X)=\prod_\sigma P^\sigma(X)$ over coefficient embeddings.
This is a nonzero integer polynomial by integrality and
invariance under conjugation. Its degree is $O(m)$ and the
log of its absolute coefficient sum is $O(H)$. All factors
will be evaluated at the same $\gamma$.

Write $\mathcal M(g)$ for the Mahler measure of a polynomial,
the absolute leading coefficient times the product of
$\max(1,|\xi|)$ over all roots with multiplicities. It is
multiplicative and at most the absolute coefficient sum,
by averaging $\ln|g|$ on the unit circle. In particular
every nonzero root of $N$ has absolute logarithmic height
$O(H)$, since for a root $\xi$ of a primitive irreducible
factor $g$ of degree $r$ this height is
$h(\xi)=\ln\mathcal M(g)/r$. But
$$
 h(\gamma)=h(3^q/2^a)/h_0=\ln\max(3^q,2^a)/h_0\gg T,
$$
using the power law for height, and $H=o(T)$. Hence
$N(\gamma)\ne0$.

If $|P(\gamma)|\le2^{-\kappa B}$ for fixed $\kappa>0$
on a subsequence, then $0<|N(\gamma)|\le2^{-\kappa B+o(B)}$
by the same upper bound for every other factor. This excludes
a constant $N$. Distinct roots of $N$ are separated by at
least $2^{-O(m^2+mH)}$. Indeed take the product of its
distinct primitive irreducible factors. Its measure is at
most $\mathcal M(N)$ and its nonzero integral discriminant
has modulus at least one. In the discriminant, bound all
differences except the chosen pair by twice the product of
the two root factors $\max(1,|\xi|)$. The powers of two cost
$O(m^2)$ bits and all root factors and the leading coefficient
together cost $O(mH)$ bits.

Let $\xi$ be a nearest root to $\gamma$, of multiplicity $u$.
Every other distinct root is at least half this separation
from $\gamma$. Since $m^3+m^2H=o(B)$ by (5), factorization
gives
$$
               u\log|\xi-\gamma|\le-\kappa B+o(B).               \tag{12}
$$
The distance is smaller than half the separation, so $\xi$
is real by conjugation. It tends to one and is positive.
It cannot equal one for large $B$, since
$|1-\gamma|\gg q^{-\nu}$ by (1) and $B/u\gg B/m\gg\log B$.
For its primitive irreducible polynomial $g$ of degree $r$,
$$
                ur=O(m),\qquad u\ln\mathcal M(g)=O(H).
$$

Apply [[../library/matveev_2000_linear_forms/_index|Matveev's real Corollary 2.3]]
in $\mathbb Q(\xi)$ to the nonzero form
$\Lambda=q\ln3-a\ln2-h_0\ln\xi=h_0(\ln\gamma-\ln\xi)$.
For three logarithms in degree $r$ the corollary gives
$$
 -\ln|\Lambda|\ll
 r^2 A_1A_2A_3(1+\ln r)(1+\ln B_*),
 \qquad B_*=\max(q,a,h_0),
$$
where we use the unscaled coefficient parameter.
The $A_i$ must dominate the degree times the absolute
logarithmic height, the absolute value of the chosen
logarithm and $0.16$. Use $A_1=A_2=2r$ and
$A_3=2+\ln\mathcal M(g)$, valid since $\xi\to1$.
The coefficient parameter $B_*$ is $O(B)$. No independence
of the three logarithms is required. By (12) and comparability
of $|\Lambda|$ with $|\gamma-\xi|$,
$$
 B\ll -u\ln|\Lambda|
 \ll ur^4(1+\ln\mathcal M(g))\log^2 B
 \ll m^4(1+H)\log^2 B=o(B).
$$
Here $ur^4\le(ur)^4$ covers the constant in $A_3$, and
$m^4H=O(B^{1-3\delta})$. This contradiction proves (11).

## 7. A single rational congruence

Set $J=L-M_0+1$, $b'=P(\gamma)$ and
$Z'_j=\sum_{i<M_0}p_i\gamma^iW_{j+i}$ for $0\le j\le J$.
Equation (10) gives
$$
          Z'_{j+1}-Z'_j=\sum_{i<M_0}p_i\gamma^i e_{j+i}
                             \quad(0\le j<J).
$$
Summing, the coefficient of $e_l$ is
$B_l=\sum_{0\le i<M_0,\ 0\le l-i<J}p_i\gamma^i$.
It equals $b'$ for $M_0-1\le l<J$ since $J>M_0$ eventually.
Keep the two partial sums separate. With
$$
 X=Z'_0+\sum_{0\le l<M_0-1}B_l e_l,\qquad
 Y=Z'_J-\sum_{J\le l<L}B_l e_l
$$
we get
$$
                      Y=X+b'\sum_{M_0-1\le l<J} e_l.             \tag{13}
$$
Every $B_l$ has all conjugates bounded by $2^{O(H)}$.
By (7), $X=b'W_0+O(2^{o(B)})$ at the chosen embedding.
Hence $\log|X|=B+o(B)$ by (11). At every embedding
$|X|$ is bounded above by $2^{B+o(B)}$.

Put $\lambda=3^{\lfloor s\rfloor}2^{-\lfloor\theta s\rfloor}$
and, for a sufficiently large fixed $c_3$, use the integer
$$
 D_0=2^{\lceil(M_0+5)t+c_3 H\rceil}
     3^{\lceil(M_0+5)T+c_3 H\rceil}.
$$
We show that $A'=D_0\lambda X$ and $C'=D_0 b'$ are algebraic
integers and that $D_0\lambda Y$ has binary order at least
$\lfloor30B\rfloor$ after clearing powers of three.

Normalize the orders at every prime above two and three by
giving the rational prime order one. The two orders of
$\lambda W_l$ are at least $lt-O(1)$ and $-lT-O(1)$ by (7).
For each signed unit of $\lambda e_l$ they are at least
$(l-2)t-O(H)$ and $-(l+3)T-O(H)$. Indeed the date lies
between $s+lT-1$ and $s+(l+1)T$, and in the weights
$\sum_j(h_j-1)T_j=T-d$ bounds the total displacement.
Rounding costs $O(H)$ at either prime. The multiplier
$p_i\gamma^i$ adds at least $-it-o(1)$ and $iT$ to the
respective orders. There are no denominators away from
these two primes.

For $X$ the early indices satisfy $l<M_0-1$ and $i<M_0$,
so the two clearing powers suffice. They also suffice for
$b'$ itself. For a late term in $Y$, $l\ge J$, $i<M_0$
and $l-i<J$. Its binary order after clearing is at least
$(J+4)t-O(H)$, and the ternary order before clearing is
at least $-(J+3)T-O(H)$ after multiplying by $\lambda$.
The $Z'_J$ terms satisfy the same bounds. Since $Lt\ge39B$,
$M_0t=6B+o(B)$ and $t=o(B)$, the binary order exceeds
$30B$. A further power of three clears any remaining
denominators without affecting this order.

In the fixed integral basis choose a coordinate of $A'$ of
largest modulus. Denote its value by $A$ and the value of
the same coordinate of $C'$ by $C_*$. The fixed embedding matrix
and its inverse, together with $\log D_0=12B+o(B)$, give
$$
                   \log|A|=13B+o(B),\qquad |C_*|\le2^{12B+o(B)}.
$$
After clearing at three, the binary bound at all primes
above two means membership in $2^{\lfloor30B\rfloor}\mathcal O_K$,
hence divisibility of every basis coordinate.
The error units are rational, so projection of (13) gives
$$
 v_2\left(A+C_*\sum_{b=1}^{r'} U_b\right)
               \ge\lfloor30B\rfloor,\qquad r'\le4R.              \tag{14}
$$
The $U_b$ are the signed units from the interior errors
multiplied by $\lambda$. Their exponents are $O(B)$ and
their log magnitudes $o(B)$. The cases $C_*=0$ or $r'=0$
already contradict the size of $A$.

## 8. Fixed dimension at the last step

We use the [[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|finite-place Subspace Theorem]]
over $\mathbb Q$ at $\infty,2,3$, with $|p|_p=p^{-1}$.
In fixed dimension $n\ge2$ take a basis of rational linear
forms at each place. If the product of all local form norms
is at most $2^{-cB}$ for fixed $c>0$ and the vectors can
be made integral by common powers of two and three with
sup norm $\le2^{O(B)}$, they lie in finitely many proper
rational subspaces. Indeed clearing preserves the product.
For integer vectors the product of the three local sup norms
is at least the projective height, itself at most the real
sup norm. After normalization this gives the hypothesis of
the theorem with some fixed positive slack.

Pass to a subsequence with $r'$ fixed. Take a fixed $k$
so large that $1.1^k>\binom{k+r'}{r'}$. Form the list
of all monomials through degree $k$ in the $U_b$,
including one. Choose a rational subspace of least dimension
containing infinitely many list vectors and restrict to
those vectors. No proper rational subspace of the chosen
space contains infinitely many of them.

Let $d_j$ be the dimension of the span of the coordinate
functions through degree $j$ restricted to this space.
Then $d_0=1$ and $d_k<1.1^k$, so $d_j\le1.1d_{j-1}$ for
some $1\le j\le k$. Choose bases of monomials $v_i$ and $w_l'$
for the two spans of degrees through $j-1$ and $j$, respectively.

Every fixed nontrivial rational linear combination of either
basis is eventually nonzero and has log magnitude $o(B)$.
Nonvanishing follows by minimality and the upper bound follows
from the unit sizes. For the lower bound suppose a combination
is exponentially small on a subsequence. In that basis use
coordinate forms at two and three and replace one coordinate
at infinity having nonzero coefficient by the combination.
The product of all form norms is the real modulus of the
combination divided by that of the replaced monomial, since
each monomial is a signed unit at two and three. This is
exponentially small. Clearing costs $O_k(B)$ bits. The
theorem gives a fixed relation infinitely often, contrary
to minimality and independence on the chosen space. In
dimension one the lower bound follows from the unit size.

Finally take the coordinates $(Av_i,C_*w_l')$, using
coordinate forms at infinity and at three. At two replace
each first coordinate by
$$
                        Av_i+C_*\sum_b U_b v_i .
$$
Each $U_b v_i$ is a fixed rational combination of the
$w_l'$ on the chosen space. Thus these are fixed forms with
identity diagonal blocks. By (14) the log product of all
form norms is at most
$$
 (13-30+o(1))B d_{j-1}+(12+o(1))B d_j
                         \le -3B d_{j-1}.
$$
Indeed all monomial factors cancel, and the remaining
finite norms of the integer coefficients are at most one.
Clearing still costs $O_k(B)$ bits. The theorem gives a
fixed nonzero rational relation on a subsequence. Within
one group this contradicts minimality. Between groups the
two nonzero combinations could cancel only if
$\log|A/C_*|=o(B)$, whereas $\log|A/C_*|\ge B-o(B)$.
This proves part (2) and completes the proof.
