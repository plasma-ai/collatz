---
name: theory/models_computation/tao_power_rate/L13864_subsets_in_moving_intervals
desc: |
  A count of subsets in intervals of length 2n
  divided by n has limiting logarithmic mean one.
  Its minimum and almost every value tend to the
  density missing one. At fixed width the count
  eventually gives the exact number of odd misses
  in a finite range, off a compact null set.
tags: []
sources: []
id: L13864
statement: |
  On positive integers use T(2x)=x, T(2x+1)=3x+2.
  Let V be the set reaching one, rho its natural
  density, e_i the indicator that 2i+1 is outside V
  for i>=0 and M_m=sum_{0<=i<m} e_i. Put R=4/3
  and use the law lambda(dt)=dt/(t ln R) on [1,R].
  For n>=2 take all subsets 0=a_1<...<a_{2n+1}=h
  of {0,...,12n}. Put b equal to the least nonnegative
  residue of -sum_j 2^(a_j)3^(-j) modulo 2^(h+1). Count
  subsets with 0<b-t 2^h/12^n<=2m by N_n^(m)(t)
  and those with 2i<b-t 2^h/12^n<=2i+2 by N_{n,i}(t).
  For positive integer m=m_n tending to infinity
  with log m=o(n), put p=1-rho. For fixed m>=1
  put p=M_m/m. Then as n tends to infinity the mean
  of N_n^(m)/m tends to p+rho, its minimum and every
  median tend to p and it tends to p locally uniformly
  off one compact null set E. For fixed m and each
  compact H in [1,R] outside E, the unscaled minimum
  and all counts on H equal M_m for all sufficiently
  large n depending on m and H.
  Write D(x)=x 3^l 2^(-h_0) for x in V, where l and
  h_0 count odd departures and steps up to first
  arrival. Let nu be the weak limit of the sum of
  point masses at D(x) for x in V through X divided
  by X. Then (N_n^(m)/m) lambda converges weakly to
  p lambda plus the image of nu under the map sending
  D to its unique dilate R^j D in [1,R) for integer j.
  This image is atomless of mass rho. The
  same weak limit holds without the cap h<=12n.
  For fixed i the pair count N_{n,i} eventually
  equals e_i off the same set locally uniformly,
  and its mean A_{n,i} tends to rho+e_i. The mean
  over i<m of |A_{n,i}-rho-e_i| tends to zero.
  For growing m the empirical law of these means
  tends weakly to masses rho at rho and 1-rho at
  1+rho, and the mean of |A_{n,i}-1| tends to
  2 rho (1-rho). For growing m, every positive
  integer reaches one iff the minimum of N_n^(m)
  is o(m) on a subsequence. Equivalent tests use a
  median in place of the minimum, zero lower limit
  of the mean absolute deviation, zero lower limit
  of the fraction of i<m with A_{n,i}>1+epsilon for
  every epsilon>0, or limsup A_{n,0}=1.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13778, L13863]
created: 2026-12-14T10:58:20Z
updated: 2026-12-14T10:58:20Z
---

# theory/models_computation/tao_power_rate/L13864_subsets_in_moving_intervals

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13864_subsets_in_moving_intervals/_proof|_proof]]: Invert each subset to an odd input. Inputs still
away from one give a count independent of position.
The other inputs give short intervals at dilates
of the first-visit products. Integrate one interval
of length two at a time and use the odd row law.

***

**A finite count of subsets divided by $n$ has
limiting mean one. Its minimum and almost every
value tend to the density of integers missing one.**

## Statement

Let $T(2x)=x$, $T(2x+1)=3x+2$ on positive integers.
Write $V$ for the set reaching one, including one,
and $\rho$ for its natural density. Put $R=4/3$.
Use logarithmic probability
$\lambda(dt)=dt/(t\ln R)$ on $[1,R]$.

For each integer $n\ge2$ take all subsets of
$\{0,\ldots,12n\}$ of size $2n+1$ containing zero.
In increasing order write
$$
 0=a_1<\cdots<a_{2n+1}=h,\qquad
 b=\left[-\sum_{j=1}^{2n+1}2^{a_j}3^{-j}\right]_{2^{h+1}},
$$
using modular inverses and the least nonnegative
residue. Let $N_n^{(m)}(t)$ count the subsets with
$$
                   0<b-t\,2^h/12^n\le 2m .                    \tag{1}
$$
Use the same $t$ for every subset. In particular,
for $N_n=N_n^{(n)}$,
$$
 \begin{aligned}
 \lim_{n\to\infty}\frac{1}{\ln R}
     \int_1^R \frac{N_n(t)}{n}\frac{dt}{t}&=1,\\
 \lim_{n\to\infty}\min_{1\le t\le R}\frac{N_n(t)}n
   &=1-\rho,\\
 \lim_{n\to\infty}\frac{N_n(t)}n
   &=1-\rho\qquad\text{for almost every }t .
 \end{aligned}                                                 \tag{2}
$$

### Growing and fixed widths

Write $e_i=\mathbf1_{\{2i+1\notin V\}}$ for $i\ge0$
and $M_m=\sum_{0\le i<m}e_i$. Take positive integers
$m=m_n$ in either of the following ranges and put
$$
 p=\begin{cases}
    1-\rho & m\to\infty,\ \ln m=o(n),\\
    M_m/m & m\text{ fixed}.
   \end{cases}
$$
Then $N_n^{(m)}/m$ has limiting mean $p+\rho$.
Its minimum and every choice of median tend to $p$.
It tends to $p$ locally uniformly outside a single
compact set $E\subset[1,R]$ of Lebesgue measure zero.
For **fixed** $m$ let $H$ be any nonempty compact
subset of $[1,R]\setminus E$. Then
$$
 \begin{aligned}
 \min_{1\le u\le R} N_n^{(m)}(u)
     &=N_n^{(m)}(t)=M_m\quad(t\in H,\ n\text{ large}),\\
 \lim_{n\to\infty}\mathbb E_\lambda N_n^{(m)}&=M_m+m\rho .
 \end{aligned}                                                 \tag{3}
$$

For $x\in V$ let $h_0(x)$ be the first date at one
and $l(x)$ the number of odd departures before it.
Put $D(x)=x3^{l(x)}2^{-h_0(x)}$. With $\delta_y$
denoting unit mass at $y$, write
$$
 \nu=\lim_{X\to\infty}\frac1X
             \sum_{\substack{x\le X\\x\in V}}\delta_{D(x)},
 \qquad K_D=\overline{\{D(x):x\in V\}} .
$$
The weak limit uses all positive integers in the
denominator. The set $K_D$ is compact, null and bounded
away from zero. Take
$$
 E=[1,R]\cap\bigcup_{j\in\mathbb Z}R^j K_D,\qquad
 \Sigma=\left.\sum_{j\in\mathbb Z}
               (D\mapsto R^jD)_*\nu\right|_{[1,R]} .
$$
Only finitely many terms meet the interval.
The measure $\Sigma$ is atomless of mass $\rho$
and is carried by $E$. In both ranges of $m$,
weakly on $[1,R]$,
$$
 \frac{N_n^{(m)}(t)}m\,\frac{dt}t
      \ \Longrightarrow\ p\,\frac{dt}t+(\ln R)\Sigma .           \tag{4}
$$
The same weak limit holds on allowing every $h$
in the subset count, with no cutoff at $12n$.

### Adjacent intervals of length two

Let $N_{n,i}(t)$ count the same subsets with
$$
                   2i<b-t\,2^h/12^n\le2i+2,
 \qquad A_{n,i}=\mathbb E_\lambda N_{n,i} .
$$
For fixed $i$ the count eventually equals $e_i$
locally uniformly off $E$. Moreover
$$
 \begin{aligned}
 \lim_{n\to\infty}A_{n,i}&=\rho+e_i
                                       &&(i\text{ fixed}),\\
 \lim_{n\to\infty}\frac1m\sum_{i=0}^{m-1}
          |A_{n,i}-\rho-e_i|&=0 .
 \end{aligned}                                                 \tag{5}
$$
For growing $m$ this gives
$$
 \begin{aligned}
 \frac1m\sum_{i=0}^{m-1}\delta_{A_{n,i}}
   &\ \Longrightarrow\ \rho\delta_\rho+(1-\rho)\delta_{1+\rho},\\
 \lim_{n\to\infty}\frac1m\sum_{i=0}^{m-1}|A_{n,i}-1|
   &=2\rho(1-\rho).
 \end{aligned}                                                 \tag{6}
$$

## What it says

For any allowed growing $m$, each of the following
is equivalent to every positive integer reaching one.

- On a subsequence some $t_n\in[1,R]$ gives
  $N_n^{(m)}(t_n)=o(m)$. Equivalently the minimum
  is $o(m)$ there.
- On a subsequence a median of $N_n^{(m)}$ is $o(m)$.
- The lower limit of the mean absolute deviation
  in (6) is zero.
- For every $\epsilon>0$ the lower limit of the
  fraction of $i<m$ with $A_{n,i}>1+\epsilon$ is zero.
- $\limsup_n A_{n,0}=1$.

The last test uses width two alone. Its count
eventually vanishes for almost every $t$ regardless
of whether every integer reaches one.

## What it does not give

The mean in (2) gives no sublinear upper bound on
the minimum. The part of (4) carried by $E$ contributes
$\rho$ to the limiting mean under $\lambda$ even though
$E$ has length zero. The result does not determine
$\rho$.

## Comparison

[[theory/models_computation/tao_power_rate/L13863_first_visit_products_at_fixed_odd_count/_index|L13863]]
weights first visits at a prescribed odd count by
reciprocals of the inputs. Here the logarithmic
length of an interval from a large visiting input
gives that weight up to a constant in the limit.
The small inputs give the part present at every
location.

## Standing

Proved, tier 0, recorded by Plasma AI. A working
text on moving intervals gave the subset test,
the two parts of the limit and the adjacent means.
A separate reader (Astra), distinct from its writer
and the author of this card, checked the argument
and derived the minimum and the fixed-width result.
The proof here derives all the conclusions, including
the extension to $\ln m=o(n)$. A separate reader
(Sol) checked the draft, including this extension,
the minima and the limiting measures. No independent
verification record is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778 (a), (b)]]
gives tightness of the state at the tilted minimum,
the density of invariant sets and positive mass
at every fertile head.
[[theory/models_computation/tao_power_rate/L13863_first_visit_products_at_fixed_odd_count/_index|L13863]]
supplies $K_D$, $\nu$ and the joint limit of the product
and the logarithm of the input on odd first visits.

## How to verify

Check the last odd letter and both interval endpoints
in the inversion. Separate inputs by whether they
have reached one after $2n$ odd returns. Check the
mass below exponential size at fixed odd count and
the cost of both endpoints of $[1,R]$. Sum the errors
from small inputs over the partition before dividing
by $m$.

## Roadmap

- [x] Identify the mean, minimum, weak limit and adjacent means.
- [ ] Independent adversarial verification for tier 1.
- [ ] Decide whether the minimum in (2) is sublinear on a subsequence.
