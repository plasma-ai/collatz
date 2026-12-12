---
name: theory/models_computation/tao_power_rate/L13790_critical_odd_count/_proof
desc: |
  Couple a count path with a stopped fair walk. The time
  shift is determined by its endpoint. Exact agreement of
  states after the stop distinguishes escape at the center.
tags: []
sources: []
created: 2026-12-12T08:27:29Z
updated: 2026-12-12T08:27:29Z
---

# theory/models_computation/tao_power_rate/L13790_critical_odd_count/_proof

[[theory/models_computation/tao_power_rate/L13790_critical_odd_count/_index|..]]

***

Use $T(2x)=x$, $T(2x+1)=3x+2$. Let $J_n$ count odd states
at times $0,\ldots,n-1$ and $D_n=2J_n-n$. Interpolate counts
linearly. Put
$$
 \theta=\log_2 3,\quad \gamma=1-\theta/2,\quad
 \sigma=\theta/(2\gamma),\quad N=\lfloor b/\gamma\rfloor .
$$
Say a start escapes if it never repeats a state. In that
case $T^n x\to\infty$ since every bounded set is finite.

## 1. A local change retaining the count

At real height $v$ a uniform start means one drawn uniformly
from the integers in $(0,2^v]$. For large $v$ compare two
experiments.

- Run the actual map on a uniform start at $v$.
- Count one fair bit $e$ as the first departure, take a fresh
  uniform start at $v-1+\theta e$ and run the actual map.

Put $d=\lfloor v^{1/8}\rfloor$. We can couple the experiments
so that the state and the total count agree at time $1+d$,
except with probability $O_L(v^{-L})$ for every $L>0$.
They then agree at every later time.

Indeed the first parity costs $O(2^{-v})$ to match. For even
starts the next state is exactly uniform at $v-1$. For odd
starts it is uniform in class $2\bmod 3$ up to $2^w+1/2$,
where $w=v-1+\theta$. Dropping the half unit costs $O(2^{-v})$.
Use the calculation in Section 1 of
[[theory/models_computation/tao_power_rate/L13789_terminal_bits/_proof|L13789]]
with this $d$, retaining the count jointly with the state.
Here are the details of why that is possible.

From any class $r\bmod3$ at height $w$, a word of length $d$
selects one residue modulo $3\cdot2^d$, by parity lifting.
Replacing the word law by fair bits costs $O(2^{d-w})$ in
total variation. For a word with $a$ ones let $H_1,\ldots,H_a$
be their positions in reverse reading order numbered from one.
Write $U=\sum_{i=1}^a3^{i-1}2^{-H_i}$. Given the word the
endpoint is uniform on the progression
$$
      \{y\in(U,U+L]\cap\mathbb Z:
        y\equiv U+3^a2^{-d}r\pmod {3^{a+1}}\},
        \qquad L=3^a2^{w-d}.
$$
The congruence uses inverses of two. This follows by composing
the affine maps and increasing the input by $3\cdot2^d$.
Dropping the translation of the real interval costs
$O((U+3^{a+1})/L)=O(2^{d-w})$ since $0\le U\le(3/2)^a$.
Keep the congruence.

Discard $a<d/4$ at exponentially small cost in $d$. The sublaw
of a fair reverse word with exactly $a$ ones is obtained from
independent gaps of masses $2^{-g}$ at positive integers $g$,
with cumulative sums $H_i$, by weighting by
$[H_a\le d]2^{H_a-d}$. By (E2) of
[[theory/models_computation/tao_power_rate/L13756_uniform_absolute_continuity_physical_entrance_laws/_index|L13756]]
with length and retained precision both $a$ and one extra
trit, replacing the last trit of $U\bmod3^{a+1}$ by a fresh
uniform trit costs $O_K(a^{-K})$ for every $K$. This keeps
the lower trits and $H_a$ jointly, so the same bound holds
under the weight, which is at most one. Now the class shift
by $3^a2^{-d}r$ has no effect. Summing over the disjoint
counts costs $O_K(d^{1-K})$ for $K>1$. The law from the
full interval is a mixture of the three laws. This proves
the required estimate by maximal coupling of the joint laws
and drawing the paths conditionally.

## 2. Coupling the entire path

Let $X$ be uniform at integer height $b$ and fix a large
$R<b$. For independent fair bits $\xi_i$ set
$$
 H'_n=\sum_{i=1}^n\xi_i,\quad B_n=2H'_n-n,\quad
 V_n=b-\gamma n+(\theta/2)B_n,\quad
 \tau=\min\{n:V_n\le R\}.
$$
The walk drops at most one per step, so $R-1<V_\tau\le R$.
Given the bits let $Y$ be uniform at $V_\tau$. Define
$$
                   K_n=H'_{n\wedge\tau}+J_{(n-\tau)_+}(Y).
$$
There is a coupling with $X$ such that outside an event of
probability $O_L(R^{-L})$, uniformly in $b>R$ for every
$L>0$, the following hold simultaneously at integer times.
For an absolute constant $C$,
$$
 \begin{aligned}
 |J_n(X)-K_n|&\le C(1+V_{n\wedge\tau})^{1/4}
                                     &&(n\ge0),\\
 (T^n X,J_n(X))&=(T^{n-\tau}Y,K_n)
                              &&(n\ge\tau+C R^{1/8}).             \tag{3}
 \end{aligned}
$$

At stage $k$ take fair bits through $k\wedge\tau$ and run
the actual map from a uniform start at that height, carrying
the cumulative count. Stage zero is the experiment with $X$.
Couple consecutive stages preserving the exposed bits. If
already stopped keep the experiment unchanged. Otherwise
apply Section 1 at $v=V_k$. Sample the stages in order using
the conditional law of each next stage given the shared stage
in its pair. This preserves each stage marginal. The fair
prefix persists and the construction stabilizes almost surely
by the strong law for the walk of drift $-\gamma$. The final
experiment has the stated law by restriction to each finite
stopping prefix. Continue with independent unused bits.

The expected number of visits to any unit interval is bounded
absolutely. Restart at its first visit and sum
$\Pr(j-\theta H'_j\le1)$, exponentially small for large $j$
by the binomial bound. Apply Section 1 with exponent $L+2$
given the exposed prefix in each pair marginal. Summing the
failure probabilities by unit intervals above $R$ gives the
stated error.

On simultaneous success a change of stage from $k$ to $k+1$
can affect the count at $n$ only if
$$
              k<\tau,\qquad k<n\le k+\lfloor V_k^{1/8}\rfloor .
$$
Its cost is then at most $n-k$. Put $m=n\wedge\tau$. Since
$V_k\le V_m+n-k$ we have $n-k\le(V_m+n-k)^{1/8}$, hence
$n-k\ll(1+V_m)^{1/8}$ by considering $n-k\le V_m$ and its
opposite. Summing the costs gives the first bound in (3).
For $n\ge\tau+C R^{1/8}$ with $C$ large, all changes are
past their comparison times, so actual states agree as well.

## 3. The limiting process

A component $A$ consists of all starts meeting a given orbit,
allowing arbitrary time offsets. Component densities $\delta_A$
exist and sum to one. Indeed apply Section 3 of
[[theory/models_computation/tao_power_rate/L13783_one_more_parity_bit/_proof|L13783]]
to their indicators on odd starts. The representation there
by an absolutely summable signed source allows summing over
this countable partition, giving the density of the constant
one. Adjoining initial powers of two preserves each density
by geometric summation.

Fix a representative $x_A$ in each component. The functions
$D_{\sigma u\sqrt N}(x_A)/\sqrt N$ vanish at zero and have
common Lipschitz constant $\sigma$. Compactness and diagonal
extraction give locally uniform limits $h_A$ on $u\ge0$ for
every $A$ along a subsequence of any sequence $b\to\infty$.
For another fixed start in $A$ the unscaled difference is
bounded by a constant depending on the two meeting times,
so its limit is the same.

We prove (2) of the statement along any such extraction.
At fixed $R$,
$$
 \frac{\tau-N}{\sigma\sqrt N}
       =\frac{B_\tau}{\sqrt N}+O_R(N^{-1/2}),\qquad
                    \tau/N\longrightarrow1
$$
in probability by $R-1<V_\tau\le R$ and the strong law at
first passage. Also $B_N/\sqrt N\Rightarrow Z$ for a standard
normal $Z$. Uniformly on compact intervals of $s$,
$$
    (B_{(N+\sigma s\sqrt N)\wedge\tau}-B_N)/\sqrt N
                                  \longrightarrow0
$$
in probability, and likewise for $(B_\tau-B_N)/\sqrt N$.
Indeed on $|\tau-N|\le\eta N$ use the maximum over times
within $2\eta N$ of $N$. The maximal inequality for the sums
on either side of $N$ bounds the probability of exceeding
$\lambda\sqrt N$ by $4\eta/\lambda^2+o(1)$. Let $\eta$ decrease
to zero.

The first bound in (3) costs $o(1)$ after division by $\sqrt N$
on the tested window, since all relevant heights are $O(N)$.
This holds with interpolation and outside the stated failure
event. In $2K_n-n$ the stopped fair contribution is
$B_{n\wedge\tau}$. At $n=N+\sigma s\sqrt N$ the time for
the remaining contribution $D_{(n-\tau)_+}(Y)$ divided by
$\sigma\sqrt N$ equals
$$
               (s-B_N/\sqrt N)_++o_{\Pr}(1)
$$
uniformly there. This argument is bounded in probability.
At fixed $R$ the possible $Y$ form a finite set, so local
uniform convergence and the Lipschitz bound permit replacing
the normalized remaining count by the profile of its component
at that argument.

Given the fair bits, the component probabilities of $Y$ differ
from $(\delta_A)_A$ by a total variation error uniformly
tending to zero as $R\to\infty$. Indeed the cutoff is at least
$\lfloor2^{R-1}\rfloor$, and finitely many components carry
arbitrarily nearly all the limiting mass. Thus we may use an
independent draw of $A$ at this cost. First let $b\to\infty$
at fixed $R$, then $R\to\infty$ to remove both errors.
This proves the claimed convergence in distribution to
$Z+h_A((s-Z)_+)$ on every compact interval.

## 4. The lower tail and the tie

On a cyclic component with cycle $C$,
$$
 h_A(u)=\sigma(2p_C-1)u=(1-a_C)u,\qquad
 a_C=(1-\theta p_C)/\gamma .
$$
The cycle through 1 has $a_C=1$. Every other cycle has
$1/2<p_C<1/\theta$, since its odd states are at least 3 and the
product of all step ratios is one. Indeed at an odd state $x$
the ratio is $(3+1/x)/2$ and at an even one it is $1/2$.
Hence $0<a_C<1$ for every other cycle.

On any escaping orbit,
$$
 \log_2 T^n x=\log_2 x-\gamma n+(\theta/2)D_n(x)+L_n(x),\quad
 L_n(x)=\sum_{\substack{0\le i<n\\ T^i x\ {\rm odd}}}
                    \log_2(1+1/(3T^i x)).
$$
Here $0\le L_n(x)\le64$ by the distinct-state estimate in
Section 1 of
[[theory/models_computation/tao_power_rate/L13785_shorter_congruences/_proof|L13785]].
Its shell argument uses just distinctness, discarding at most
the last $i$ states when testing a shell with $i$ further steps.
Since $T^n x\ge1$, we get $h_A(u)\ge u$.

At $s=0$ the limit is $Z$ on $Z>0$. On $Z<0$ it is $a_C Z$
in a cyclic component and nonnegative in an escaping one.
This proves (1) at every $z>0$ by continuity at $-z$. For
$z=0$ an escaping profile could give an atom at zero, so we
use the exact agreement in (3).

Fix $\eta>0$ and $R$ large. Outside $|B_N|\le\eta\sqrt N$
and errors of probability $o(1)+O_L(R^{-L})$, the positive
side $B_N>\eta\sqrt N$ gives $\tau>N$ and $D_N(X)$ above
every fixed threshold for large $b$. On the negative side
$\tau<N-\sigma\eta\sqrt N/2$. For cyclic $Y$ the normalized
count is $a_C B_N/\sqrt N+o_{\Pr}(1)$ there, with finitely
many possible $C$ at fixed $R$ and all $a_C>0$. For escaping
$Y$, (3) gives an escaping $X$ with $T^N X=T^{N-\tau}Y$
tending to infinity uniformly over the finitely many such $Y$.
But
$$
 \log_2 T^N X\le b-\gamma N+(\theta/2)D_N(X)+64 ,
$$
so $D_N(X)$ again exceeds every fixed threshold eventually.
Replacing the component by its independent draw as before,
and sending $b$, then $R$, to infinity and $\eta$ to zero,
gives precisely half the total cyclic mass. This also proves
insensitivity to any bounded change of threshold.

Every extraction gives the same lower tails, proving (1)
on the full sequence. By
[[theory/models_computation/tao_power_rate/L13782_first_visits_in_ternary_classes/_index|L13782]]
a single escaping start gives positive escaping density, and
a single start missing 1 gives positive density missing 1.
Thus at zero equality to $1/2$ excludes exactly escape.
At any $z>0$ each other cycle has $\Phi(-z/a_C)<\Phi(-z)$,
and escape contributes zero. Hence equality to $\Phi(-z)$
is equivalent to full convergence.
