---
name: theory/models_computation/tao_power_rate/L13801_second_binary_digit_at_an_odd_return/_proof
desc: |
  Use the phase of the product along an escaping orbit.
  Concentration of a random series in the real and ternary
  metrics forces the periodic profile to vary.
tags: []
sources: []
created: 2026-12-12T15:37:36Z
updated: 2026-12-12T15:37:36Z
---

# theory/models_computation/tao_power_rate/L13801_second_binary_digit_at_an_odd_return/_proof

[[theory/models_computation/tao_power_rate/L13801_second_binary_digit_at_an_odd_return/_index|..]]

***

Use the notation of the statement and the shortcut
$T(2x)=x$, $T(2x+1)=3x+2$. Let $J_t$ count odd
departures in $t$ shortcut steps. Put $\nu=2-\theta$.

Every orbit either enters a cycle or tends to infinity.
The count of odd sites up to $X$ on any escaping ray is
$O(X^{1-\epsilon})$ for an absolute $\epsilon>0$, by
[[theory/models_computation/tao_power_rate/L13783_one_more_parity_bit/_proof|L13783, Section 6]].
Summing reciprocals over dyadic shells gives $Q\ge\kappa$
on escape for an absolute $\kappa>0$. Repetition of a cycle
gives $Q=0$.

## 1. Means of functions with a small change in one step

Suppose $f$ is bounded on the positive odds with
$$
      f(Sx)=\zeta f(x)+O(1/x),\qquad \zeta^q=1
$$
for a positive integer $q$. Its natural mean on the odds
exists and is zero for $\zeta\ne1$.

Extend $f$ to all positive integers by their odd parts and
let $A(w)$ be its ordinary mean through $2^w$. The coupling in
[[theory/models_computation/tao_power_rate/L13790_critical_odd_count/_proof|L13790, Section 1]]
gives for every $D>0$
$$
 A(w)=\tfrac12 A(w-1)+\tfrac12\zeta^{-1}A(w-1+\theta)
                               +O_D(w^{-D}).                    \tag{4}
$$
Indeed compare a uniform start and a fair bit $e$ followed
by a fresh uniform start at height $w-1+\theta e$. After
$1+\lfloor w^{1/8}\rfloor$ steps the states and the counts
of odd departures agree outside the stated error. In the
second experiment the fair bit counts as the first step.
Drop starts below $2^{w/2}$ in either sample at exponentially
small cost. Since a step reduces size by at most a factor
two, the errors in transporting $f$ on each actual path
are exponentially small in sum. Undoing the matched powers
of $\zeta$ leaves the factor $\zeta^{-e}$ on the second
start. This proves (4).

Iterate (4) a fixed $n$ times. The terms with $j$ odd bits
have argument $w-n+j\theta$ and factor $\zeta^{-j}$.
Shifting $j$ by one for the comparison at $w+\theta$ gives
$$
             A(w+\theta)-\zeta A(w)=O(n^{-1/2})+o_{w\to\infty}(1),
$$
by twice the peak of the fair binomial law. Send $n$ to
infinity. By (4), $A(w)-A(w-1)\to0$. The group generated
by $1,q\theta$ is dense and a small shift $h$ changes the
mean by $O(|h|+2^{-w})$ from the end interval. Hence the
means are asymptotically invariant uniformly on bounded
shifts. For $\zeta\ne1$ this implies $A(w)\to0$.

For $\zeta=1$, let $V_t$ start at $w>R$ and take independent
steps $-1,-1+\theta$ with equal probabilities. Stop at the
first time $\tau$ at or below $R$, so $R-1<V_\tau\le R$.
The negative drift gives almost sure stopping and a uniform
bound on expected visits to each unit interval. Indeed start
again on its first visit and sum the exponentially decreasing
probabilities of displacement at least $-1$. Iterating (4)
to the stop with $D=3$ thus gives
$$
                  A(w)=\mathbb E A(V_\tau)+O(R^{-2})
$$
uniformly in $w>R$. One can truncate the stopping time and
pass to the limit by bounded convergence. Bounded-shift
invariance implies $\sup_{w>R}|A(w)-A(R)|\to0$. So $A(w)$
has a limit. The odd mean is $2A(w)-A(w-1)+o(1)$, with
the same limit.

Apply this result on escaping starts to $f(x)=F(Q(x))$,
zero elsewhere, for every Lipschitz $F$ on $[0,1]$. The
error on one step is $O_F(1/x)$ by
$Q(x)=3xQ(Sx)/(3x+1)$. Approximation of continuous tests
proves existence of $\mathcal D$. The mass is the relative
density of escape. The cycle densities sum to the remaining
mass by the absolutely summable formula for invariant sets
in L13783, Section 3.

## 2. Late odd returns

Under sampling through $2^b$ the following hold at time
$mb$ under $S$. The proportion on cycling paths that have
yet to enter their cycles, with the whole sample as
denominator, tends to zero. On escape the partial product
$Q_{mb}$ through $mb$ factors satisfies
$\log Q_{mb}-\log Q\to0$ in probability.

To see both, first sample all integers. Use L13790 (3) in
its proof, with fixed large $R$ and $w=b$ as in Section 1
above. The actual trajectory and its odd count agree with
the stopped experiment by $\tau+O(R^{1/8})$, except on
probability $O_D(R^{-D})$. The stopped experiment uses a
uniform restart through $2^{V_\tau}$, so the agreement
site lies in a finite set depending only on $R$. The strong
law gives $\tau/b\to2/\nu$ and the count through agreement
divided by $b$ tends to $1/\nu<3$ on the experiment with
fair bits. The matched count therefore leaves a number of
odd steps tending to infinity in probability on success.
If the agreement site is even, take its odd part to locate
the next odd departure. Each cycling restart enters its
cycle after finitely many odd returns. On each escaping
restart the product remaining after an increasing number
of odd returns tends to one. These conclusions are uniform
over the finite set. Restricting to odd starts costs at most
twice the error. Let $R$ grow last.

With $k(y)=\lfloor\log y\rfloor$ one has
$$
                 L(Sy)=2-g(y)+k(y)-k(Sy).
$$
Indeed $3y+1$ lies in $[3\cdot2^{k(y)},6\cdot2^{k(y)})$
and begins with two ones exactly below $4\cdot2^{k(y)}$.
Removing trailing zeros preserves the test. Thus the cycle
mean of $L$ is $2-p_C/q_C$. It is zero on one. On any other
cycle every odd site is at least seven, since three and five
reach one. By multiplying around the cycle,
$\theta<p_C/q_C\le\log(22/7)<5/3$, so the mean lies strictly
between $1/3$ and $1/2$.

For each $q_C$-th root of unity $\zeta$ assign the successive
powers of $\zeta$ to successive cycle sites and extend to
the basin by $f(Sx)=\zeta f(x)$, with zero elsewhere.
Section 1 for $\zeta\ne1$ gives asymptotic uniformity of
the phases at time $mb$, since the exceptional mass yet to
enter the cycle vanishes. Sum first over finitely many
cycles and use countable additivity for the tail.

On escape use the exact identity
$$
    \log S^{mb}x\equiv \log(x/2^b)+mb\theta-\log Q_{mb}(x)
                                                        \pmod1 .
$$
The limiting joint measure of $x/2^b$ and $Q(x)$ on these
inputs is uniform measure on $(0,1]$ times $\mathcal D$,
by taking each fixed upper threshold for $x/2^b$ separately.
We can replace $Q_{mb}$ by $Q$ in the limit. Indeed on
each subsequence on which $mb\theta$ has a limiting phase,
the arc $[\beta,1)$ has boundary of measure zero in the
resulting phase law. For uniform $U$ on $(0,1]$ the
probability that $\log U+u$ falls in this arc modulo one
is $G(u)$ by summing lengths of the dilates of $[3/2,2)$
by powers of two through $2^u$. This proves (2).

## 3. A real and ternary series

Take independent positive gaps $g_i$ of masses $2^{-a}$ at
$a\ge1$, with partial sums $H_i$. Set
$$
        U_n=\sum_{i=1}^n3^{i-1}2^{-H_i},\qquad
        r_n=3^n2^{-H_n}.
$$
Let $(U,Z)$ be the limit of $U_n$ in the real and ternary
metrics. Existence and $r_n\to0$ almost surely follow from
$H_i/i\to2$ and ternary divisibility. By
[[theory/models_computation/tao_power_rate/L13787_sparse_unit_classes/_proof|L13787, Section 1]]
the joint law is singular relative to Lebesgue measure
times ternary Haar probability.

## 4. Concentration near an escaping unit

There are absolute $a_0,B>0$ such that for each odd unit
$z$ and all sufficiently large $X$, at least $a_0 X/z$
positive odd starts through $X$ visit $z$ with real affine
offset $V\le B$. Here the offset on a path of $j$ odd
steps and total gap $h$ from $x$ is $z-3^j2^{-h}x$.
Indeed use [[theory/models_computation/tao_power_rate/L13795_explicit_first_visit_bound/_proof|L13795]]
with no prescribed input trits. Its
[[theory/models_computation/tao_power_rate/L13795_explicit_first_visit_bound/counting|counting proof, Section 10]]
bounds the offset at the intermediate site $t$ by one.
The path from $t$ to $z$ has absolutely bounded length
and each step takes an offset $V$ to at most $(3V+1)/2$.

Fix $K>0$. By Section 3 some bounded open interval
$I\subset(0,\infty)$ of length $d>0$ and some residue
$a\bmod3^l$, $l\ge1$, satisfy
$$
          \Pr(U\in I,\ Z\equiv a\bmod3^l)>2Kd\,3^{-l}.
$$
Otherwise the joint law would be dominated by $2K$ times
product measure, by extension from rectangles. Take $n\ge l$
large. By almost sure convergence we can select finitely
many lists of $n$ gaps with
$$
 U_n\in I,\qquad U_n\equiv a\bmod3^l,\qquad Br_n\le d,
        \qquad \sum_{\rm lists} 2^{-H_n}>Kd\,3^{-l}.
$$

Choose a uniform lift $y$ of $a$ modulo $3^{n+1}$. For
each list, the probability that $z=(y-U_n)/r_n$ is integral
at three and a unit there is $(2/3)3^{l-n}$. Integrality
requires just $y\equiv U_n\bmod3^n$ and the next trit
excludes multiples of three. For some lift, keeping only
such lists, we therefore have
$$
                         \sum r_n>\tfrac23 Kd .                 \tag{5}
$$
Given the escaping odd unit $v$ of (3), take an arbitrarily
large $y=(2^g v-1)/3$ in this lift. Indeed 2 generates the
units modulo $3^{n+2}$ since $v_3(4^{3^j}-1)=j+1$ by
successive cubing. Then $Sy=v$ and $Q(y)$ approaches $Q(v)$
from below.

For each retained list the resulting $z$ is a positive
odd unit reaching $y$ in $n$ odd steps. The congruence
holds at every shorter inverse depth and gives integral
inverse states by the same formula. Each inverse step
$w\mapsto(2^g w-1)/3$ then preserves positivity and oddness.
Different lists give distinct $z$ since a start determines
its gaps. No path visits two of the selected sites, as
this would give a repeat at $y$.

For every start $x$ counted at $z$ with offset $V\le B$
the offset on arrival at $y$ is $U_n+r_n V$. Thus
$$
              Q(x)=Q(y)\big(1-(U_n+r_nV)/y\big).
$$
These values lie in a single closed interval $J$, the image
of $\overline I+[0,d]$ under $u\mapsto Q(y)(1-u/y)$.
Its length is positive and at most $2d/y$. For large $y$
it lies inside the given neighborhood and strictly below
$Q(v)$. By disjointness and the weak limit on a closed set,
$$
 \mathcal D(J)\ge2a_0\sum 1/z
           \ge 2a_0\sum r_n/y>\tfrac43 a_0 Kd/y
$$
by (5). Since $K$ was arbitrary this proves (3).
For fixed $K$ the chosen lift permits all sufficiently
large $g$ on one arithmetic progression. Along it the
length of $J$ and its distance from $Q(v)$ are both
comparable to $2^{-g}$, since $Q(v)-Q(y)=Q(v)/(2^gv)$.

## 5. The tests

Under escape choose an escaping odd unit by advancing once.
The measure $\mu$ cannot be a multiple of Haar probability
by (3), since $-\log$ has bounded derivative near $Q(v)>0$.
All Fourier coefficients of $G$ are nonzero. Indeed the
arc in Section 2 has irrational length and its indicator
is averaged against the law of the logarithm of a uniform
variable. The latter has nonzero Fourier coefficients
$\int_0^1 t^{-2\pi i k/\ln 2}\,dt$. By uniqueness of
Fourier coefficients of finite measures, $H$ is therefore
nonconstant. The phase increment on every fixed progression
is irrational modulo one. By compactness it visits two open
arcs with separated $H$ values with bounded gaps. The
$o(1)$ in (2) preserves a fixed positive separation
eventually. Without escape $H$ is constant.

Finally $1/3\le G\le1/2$, the cycle of one contributes
zero and every other cycle has coefficient in $(1/3,1/2)$.
This proves the bounds in (1). Any exceptional component
contains an odd unit. All visitors to that site are in the
component, so its density is positive by Section 4. Removing initial
powers of two gives the assertion for all positive starts.
