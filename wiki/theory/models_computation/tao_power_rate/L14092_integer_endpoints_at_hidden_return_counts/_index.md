---
name: theory/models_computation/tao_power_rate/L14092_integer_endpoints_at_hidden_return_counts
desc: |
  A test for loss of the initial ternary residue in a positive
  integer endpoint when the number of odd returns is hidden.
tags: []
sources: []
id: L14092
statement: |
  Let c=log_2 3, c(t+e)=2t+s sqrt(2t)+o(sqrt(t)) and
  L=M-ce-2t with L/sqrt(t) tending to positive infinity.
  Sample odd integers in [2^M,2^(M+1)), uniformly or uniformly
  in one row mod 3^e. Observe the integer after an independent
  number n of odd returns with law pi on |n-t|<=C sqrt(t),
  and a common randomized report of n and the total halvings.
  The mean squared Hellinger distance over rows, less the
  short mass p=Pr(H_n<=c(n+e)) for the geometric gap clock,
  is comparable up to additive o(1) to the posterior cost (1).
  With at most B labels the total variation distance differs
  from p in root mean square by
  O(t^(1/8) sqrt(B sum pi_n^2)+t^(-1/4)+t/L^2).
  With no report and w consecutive uniform dates within
  o(sqrt(t)) of t, w tending to infinity, even the minimum
  distance tends to Phi(s) iff the mean does, iff the long
  mass in (5) tends to zero for every fixed positive threshold.
  [map: positive odd Syracuse]
status: proved
tier: 0
depends_on: [L13756, L14031]
created: 2026-12-18T00:56:38Z
updated: 2026-12-19T22:09:17Z
---

# theory/models_computation/tao_power_rate/L14092_integer_endpoints_at_hidden_return_counts

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14092_integer_endpoints_at_hidden_return_counts/_proof|_proof]]: Separate short words by support. Compare the long words by
two filtrations of the ternary digits and invert the real
averaging kernel on Lipschitz tests.

***

**How much does an integer endpoint reveal about the starting
residue?** A short duration makes the row visible. For longer
durations a second effect is possible. A few gap words can
concentrate enough probability to survive the uncertainty about
the number of returns. The test below measures exactly when this
second contribution vanishes.

## Experiment

Let $Sx$ be the odd part of $3x+1$ on positive odd integers.
Write $c=\log_2 3$. Let $t\to\infty$ through positive integers.
Take integers $M,e\ge1$ such that
$$
 c(t+e)=2t+s\sqrt{2t}+o(\sqrt t),\qquad
 L=M-ce-2t,\qquad L/\sqrt t\longrightarrow+\infty
$$
for fixed real $s$. Draw $n$ independently with any law
$\pi$ supported on $|n-t|\le C\sqrt t$, with fixed $C$.
Sample $x$ uniformly among the odd integers in
$[2^M,2^{M+1})$, or uniformly among those also satisfying
$x\equiv r\bmod 3^e$. Observe $S^n x$ and a countable label
$a$ drawn by the same kernel $K(a\mid n,h)$ in both experiments,
where $h$ is the total number of halvings. The observation
includes $n$ only to the extent that the endpoint and label
reveal it.

Let $\delta_r$ be the total variation distance of the two laws
(half the first norm). Let $\mathcal H_r$ be their squared
Hellinger distance (half the squared second norm of the
difference of square roots). Average uniformly over all $r$.

## A test using one word at a time

Use independent gaps $g_i$ of mass $2^{-j}$ at $j\ge1$. Write
$$
 H_i=\sum_{k=1}^i g_k,\qquad Z_n=\sum_{i=1}^n3^{i-1}2^{-H_i}.
$$
Let $\mu_n$ be the law of $(H_n,Z_n\bmod 3^{n+e})$. Let
$\nu_n$ keep the total and the first $n$ low trits, filling
the other $e$ trits uniformly and independently. Set
$R_n=d\mu_n/d\nu_n$, equal to one on null fibers.

In an auxiliary experiment draw $n$ as above, $h=H_n$ and
$a$ by the report kernel. Independently take $U$ with density
$k(u)=(\ln 2)2^u 1_{[0,1)}(u)$. Set
$$
 z=c(n+e)-h+U,\qquad q_i=\Pr(n=i\mid z,a),\qquad
 p=\Pr(H_n\le c(n+e)).
$$
The posterior uses only $z,a$, with no ternary digits. Define
$$
 D_{nh}(b)=\mathbb E_{\nu_n\mid h}
 \frac{b(R_n-1)^2}{1+b|R_n-1|},\qquad
 J_*=\mathbb E[1_{z<0}D_{nh}(q_n)].                         \tag{1}
$$
For absolute positive constants $c_0,C_0$,
$$
 \begin{aligned}
 c_0J_*-o(1)&\le\mathbb E_r\mathcal H_r-p\le C_0J_*+o(1),\\
 c_0J_*-o(1)&\le\mathbb E_r\delta_r-p\le C_0\sqrt{J_*}+o(1).
 \end{aligned}                                             \tag{2}
$$
The errors are uniform in the date law and the report.
If there are at most $B$ labels, then
$$
 \|\delta_r-p\|_{L^2(r)}
 \ll_{s,C} t^{1/8}\Big(B\sum_n\pi_n^2\Big)^{1/2}
              +t^{-1/4}+t/L^2.                            \tag{3}
$$

## A prescribed window without a report

Suppose all dates are within $o(\sqrt t)$ of $t$ and the label
is constant. Then $p\to\Phi(s)$, where $\Phi$ is the standard
normal distribution function. In (2) one may replace $J_*$
by
$$
 J=\sum_n\int_{h>c(n+e)}
     g(\pi_n(R_n-1))\,d\nu_n,\qquad g(v)=\frac{v^2}{1+|v|}, \tag{4}
$$
adjusting the absolute constants. This includes atoms of any
size. If $\max_n\pi_n\to0$, then $J\to0$ exactly when
$$
 \sum_n\pi_n\mu_n\{h>c(n+e),\ \pi_n R_n>\eta\}\to0
 \quad\text{for every fixed }\eta>0.                        \tag{5}
$$
If the phase law of $\{cn\}$ gives every circular arc $I$
mass at most $D|I|+o(1)$ uniformly, for some fixed $D\ge1$,
then even
$$
 \min_r\delta_r\ge\Phi(s)+
 \frac{J}{32D(1+1/\ln2)}-o(1).                             \tag{6}
$$
For $w\to\infty$ consecutive equiprobable dates in this
window the arc condition holds with $D=1$ by irrational
rotation, uniformly over the initial date. Thus the minimum
tends to $\Phi(s)$ iff the mean does, iff (5) holds on that
same window, at thresholds $R_n>\eta w$. Equation (3) gives
the limit unconditionally when $w/t^{1/4}\to\infty$.

## Roadmap

[[theory/models_computation/tao_power_rate/L14091_partially_revealed_syracuse_clock/_index|L14091]]
observes residues after a fixed number of returns. Here the
integer itself conveys information about the total. With one
date $n$, the distance in every row is
$D(n+e,n)/2+O_C(t/L^2+2^{-L/3})$ in the notation of
[[theory/models_computation/tao_power_rate/L13793_extra_ternary_digits/_index|L13793]].
Indeed in (7) of the proof, $z$ specifies $h$ at fixed $n$.
The label then adds no information, and each translation
preserves the reference on that slice. L13793 (2) gives
a lower limit at the transition. A matching upper bound for
one date remains open. Nor do the estimates give an upper
bound at a prescribed row from the mean alone, or a conclusion
about a fixed starting integer.
