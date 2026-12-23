---
name: theory/g1_tower/L14384_even_departures_above_a_floor/_proof
desc: |
  Average a bounded function of log height to absorb the extra
  term in the odd step. Realize the limiting coefficient with
  binary lifts and enumerate possible mantissa returns in an
  integer basis of determinant one up to sign.
tags: []
sources: []
created: 2026-12-23T00:40:05Z
updated: 2026-12-23T00:40:05Z
---

# theory/g1_tower/L14384_even_departures_above_a_floor/_proof

***

For [[theory/g1_tower/L14384_even_departures_above_a_floor/_index|L14384]]
the rotation argument uses only elementary estimates. Section 4
uses the mantissa identities of L377 and the bounded range of
L376. Section 5 gives the reduction for the finite computation.

## 1. A rotation on the unit circle

Let $b=\log_2(3/2)$ and let $\tau u=\{u+b\}$ denote rotation
modulo one. For $0\le u<1$ put
$$
 f(u)=\frac23\,2^{-u}\mathbf 1_{\{u\ge1-b\}},\qquad
 C=\int_0^1 f(u)\,du=\frac{1}{6\ln 2}.
$$
The jump to $1/2$, the decrease to $1/3$ and the jump back to zero give
circular total variation $1$.

Suppose $\gcd(p,q)=1$ and $|b-p/q|<1/q^2$. These conditions
hold for every continued fraction convergent. For $1\le j\le q$
the grid points $\{u+jp/q\}$ are distinct. Their displacements
to $\tau^j u$ all have the same sign and absolute value less than
$1/q$. Start a cell of length $1/q$ at each grid point in this
direction. Each cell contains its corresponding orbit point.
The error of sampling $f$ there in place of the cell mean is at
most the variation on the closed cell. Adding over the partition,
$$
 \left|A_q(u)-C\right|\le\frac1q,\qquad
 A_q(u)=\frac1q\sum_{j=1}^q f(\tau^j u).                       \tag{2}
$$
This also treats a cut of $f$ at a cell endpoint.

Set
$$
 v(u)=-\frac1q\sum_{j=0}^{q-1}(q-j)(f(\tau^j u)-C).
$$
Subtracting successive translates gives
$v(u)-v(\tau u)=A_q(u)-f(u)$. Since $0\le f\le1/2$, the difference
between any two values of $v$ is at most $(q+1)/4$.

## 2. From the rotation to actual steps

For $z=m+u\ge0$ with $m=\lfloor z\rfloor$, define
$$
 P(z)=v(u)-2^{-u}(1-2^{-m}).
$$
Its oscillation is at most $(q+1)/4+1\le B$. If $z\ge1$,
then $P(z-1)-P(z)=2^{-z}$. For all $z\ge0$,
$$
 P(z)-P(z+b)=A_q(u)-\tfrac13(1-2^{-m})2^{-u}
 \le C+1/q.                                                    \tag{3}
$$
Indeed when $u+b<1$, the fractional factor $2^{-u}$ changes
by a factor $2/3$ and $f(u)=0$. When $u+b\ge1$, it changes
by a factor $4/3$ and $m$ increases by one. The change of the
second term in the difference is then $(1+2^{-m})2^{-u}/3$.
Subtracting $f(u)=(2/3)2^{-u}$ gives the same expression in (3).

Smooth by setting $P_w(z)=w^{-1}\int_0^w P(z+t)\,dt$.
It has oscillation at most $B$ and Lipschitz constant at most
$B/w$. Indeed for $h\ge0$ the difference of integrals is the
integral of $P(z+w+t)-P(z+t)$ over $0\le t\le h$.
Averaging preserves the upper bound (3) and gives, for $z\ge1$,
$$
 P_w(z-1)-P_w(z)
 =\frac{2^{-z}}w\int_0^w 2^{-t}\,dt
 \ge (1-w\ln 2/2)2^{-z}.
$$

Take $z_i=\log_2(x_i/X)$. Every even departure has $z_i\ge1$
since $x_{i+1}\ge X$. Its contribution to the increase of $P_w$
is at least $(1-w\ln 2/2)X/x_i$. An odd departure gives
$$
 z_{i+1}=z_i+b+\log_2(1+1/(3x_i)),
$$
so the decrease is at most $C+1/q+B/(3wX\ln 2)$.
The total increase is at most $B$. This proves the upper bound
in (1), and the strict inequality follows term by term from
$\ln(1+1/(x_i+1))<1/x_i$ at the nonempty set of even departures.

## 3. Sharpness as the floor and the odd count grow

First keep $q,w$ fixed in (1) and let $X,K\to\infty$.
The limsup of $XR/K$ is at most $(C+1/q)/(1-w\ln 2/2)$.
The number $b$ is irrational by unique factorization.
Its convergent denominators
are unbounded, so taking $q\to\infty$ and $w\to0$ gives $C$.

For the reverse bound start a real height at 1. Multiply by
$3/2$ exactly $K$ times, halving immediately after a multiplication
whenever the height reaches or exceeds 2. Include the final halving
if called for. The height before multiplication $j+1$ is
$2^{\{jb\}}$. A halving occurs precisely when $\{jb\}\ge1-b$,
and the reciprocal height at this halving is $f(\{jb\})$.
There is at least one halving for $K\ge2$.

Read the multiplications and halvings as odd and even departures
of a word of length $N$. Append one odd bit to specify the parity
of the endpoint. This word of $N+1$ bits determines one residue
$r\bmod 2^{N+1}$ of integer starts. Indeed a word of length $j$
with $h$ odd steps gives $2^j T^j x=3^h x+A$ for an integer
$A$ fixed by the word. Thus at most one class modulo $2^j$
realizes it. The $2^j$ starts from 1 to $2^j$ therefore realize
all words, and adding $2^j$ preserves the word by iteration.

Take the representative $x_0\in[X,X+2^{N+1})$ of this class.
Each integer height dominates $X$ times the corresponding real
height by induction, since the additive terms are nonnegative.
For fixed $K$, the ratios $x_i/X$ tend to the real heights as
$X\to\infty$. Consequently
$$
 \lim_{X\to\infty}\frac{X\Lambda}{K}
 =\lim_{X\to\infty}\frac{XR}{K}
 =\frac1K\sum_{j=0}^{K-1}f(\{jb\}).
$$
For the first limit use $x\ln(1+1/(x+1))\to1$.
Split the last sum into blocks of any fixed convergent length
$q$ and a remainder. Equation (2) bounds the absolute error
in the mean by $1/q+O(q/K)$. The means tend to $C$.
Choosing a sufficiently large floor at each $K$ gives the
claimed limsups with integer orbits.

## 4. Mantissa returns

Write $d_i=v_2(x_i+1)$ at the endpoints and suppose their
mantissas $(x_i+1)/2^{d_i}$ agree. Use
[[theory/g1_tower/L377_u1_residual_collapse/_index|L377, drift and even-count ceiling]]
with $K$ in place of its $O$. The identities follow by working
with $x_i+1$. An odd departure multiplies this by $3/2$, and
an even departure multiplies it by $(1+1/(x_i+1))/2$. Hence
$$
 \Lambda=(N+d_N-d_0)\ln 2-K\ln 3=D+s\ln 2,
 \qquad s=N+d_N-d_0-H\ge0.
$$
Indeed $\Lambda>0$ and $H=\lceil K\log_2 3\rceil$. The first
$d_0$ steps must be odd before any even step, so $d_0\le K$.
Since $d_N\ge1$, the number of even departures satisfies
$$
 E=H-K+s+d_0-d_N\le H+s-1,\qquad \Lambda\le EL.
$$
At $X=2^{71}$ and $K\le M=10^{12}$, one has
$(M\log_2 3+1)L<\ln 2$. If $s\ge1$, division by $s$ gives
$\ln 2\le ((H-1)/s+1)L\le HL$, a contradiction. Therefore
$s=0$, $D\le(H-1)L$ and $XD<U(K)$ by (1).
When $D>(H-K)L$ the lower bound on $E$ forces $d_0>d_N$.
This explains the middle row.

For the separate quadratic comparison use
[[theory/g1_tower/L376_no_u1_return_pw/_index|L376, Lemma PW]]
within $K\le M<q_{217}$ for $\log_2 3$.
It gives $D>\ln 2/(57K)$. Thus $57K U(K)\le X\ln 2$
excludes a return. The left side increases strictly with $K$.
The computation below checks the last excluded count and its
successor, including the additive $B$ in (1).

## 5. Exact census at the stated floor

For $q=79335$ take $p=46408$. The
[[theory/g1_tower/L14384_even_departures_above_a_floor/evidence/_index|calculation]]
checks coprimality and $|q b-p|<1/q$ directly, as required
in Section 1. Take $w=10^{-7}$. For the first test write
$\theta=\log_2 3$ and $\gamma=H-K\theta$. Every qualifying
pair satisfies
$$
 0<\gamma\le (H-1)L/\ln 2<3M/X,
$$
since $H-1<K\theta$, $L<1/X$ and $\theta<3\ln 2$.
Use the columns
$$
 (p_1,q_1)=(217976794617,137528045312),\qquad
 (p_2,q_2)=(1193652440098,753110839881).
$$
Their determinant has absolute value one. Write
$(H,K)=u(p_1,q_1)+v(p_2,q_2)$. Then
$$
 |v|=|p_1 K-q_1 H|
 \le M|p_1-q_1\theta|+3q_1M/X.
$$
The floor of the upper enclosure of the right side is at most
177. For each such $v$ use exactly the integers $u$ with
$1\le u q_1+v q_2\le M$. In this range $q_1 H\ge p_1 K-|v|>0$.
Keep $0<D<\ln 2$ to select the true ceiling. The representation
is unique, so each count has at most one such pair.

For $x=2,3$ and $t=(x-1)/(x+1)$ use the rational enclosure
$$
 0<\ln x-2\sum_{j=0}^{79}\frac{t^{2j+1}}{2j+1}
 \le\frac{2t^{161}}{161(1-t^2)}.
$$
For $z=1/(X+1)$ use $z-z^2/2<L<z$. Enclose $D$ by interval
subtraction. To bound $U(K)$ above, take the lower endpoint for
$\ln 2$ in its numerator and the upper endpoint in its denominator.
Reverse both for a lower bound. Every comparison separates.
The enumeration gives 485 initial counts, 178 with $D\le(H-K)L$
and 73 passing (1) as well as the initial test. All 73 are in the
178 and the smallest is $72\,057\,431\,991$. The quadratic
comparison holds at $10\,927\,363\,979$ and fails at the next
integer.
