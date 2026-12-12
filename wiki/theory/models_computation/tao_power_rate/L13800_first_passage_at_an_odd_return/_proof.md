---
name: theory/models_computation/tao_power_rate/L13800_first_passage_at_an_odd_return/_proof
desc: |
  Remove the barriers on the independent part of the
  transport. Each actual continuation from a fixed site
  can reach each level for the first time at most once.
tags: []
sources: []
created: 2026-12-12T15:01:44Z
updated: 2026-12-12T15:01:44Z
---

# theory/models_computation/tao_power_rate/L13800_first_passage_at_an_odd_return/_proof

[[theory/models_computation/tao_power_rate/L13800_first_passage_at_an_odd_return/_index|..]]

***

Use the notation of the statement, binary logarithms
and $G_i(x)=2i-D_i(x)$. Every path either enters a
cycle or tends to infinity, since a repeat gives a
cycle and bounded sets are finite. Components use
meetings at arbitrary time offsets.

## 1. First passage from a fixed site

An increment of $D$ is at most one. On a path missing
one all odd sites are at least seven, since three and
five reach one. Thus $3x+1\le (22/7)x$ at each step
and
$$
 D_t(z)\ge \beta t+\log(S^t z/z),\qquad
                 \beta=2-\log(22/7)>1/3.                       \tag{4}
$$
Every positive integer height $h$ is first reached at
some time $\tau_z(h)$. Write $R_z(h)=S^{\tau_z(h)}z$.
Even for a path visiting one, any positive height reached
has first arrival time at most $4(h+\log z)$. Indeed
before reaching one we can use $2-\log(10/3)>1/4$
in (4), and after arrival the height is constant.

We first impose a terminal cutoff $S^n x\le Y$ without
any input cutoff. We will use $Y=2^m$ and $Y=2^{2n}$.
Keep the upper barrier $D_i<m$ for $i<n$ and require
$D_n=m$. We may also impose $D_i>-m$ for all $i<n$.
Denote the resulting measure with weights $1/x$ by $W$.
All lists are finite because $G_n=2n-m$ and each step
divides by at most the power of two charged to its gap.

## 2. Transport up to first passage

Use the arrays of
[[theory/models_computation/tao_power_rate/L13797_positive_sampling_of_ternary_densities/_proof|L13797, Section 1]].
An array carries mass on a positive odd site $y$ and a
nonnegative total $v$. The operator $P$ sends this mass
to $(Sy,v+g(y))$. The operator $A$ does the same after
multiplication by $3y/(3y+1)$. The operator $C$ adds an
independent gap to the total without moving the site.
It commutes with both operators. Put
$$
 \begin{aligned}
 U_0(y,v)&=[v=0]/y,\qquad U_j=A^j U_0,\qquad V_0=U_0,\\
 V_{i+1}(y,v)&=[y>3^i]\,(U_{i+1}-CU_i)(y,v),\\
 \sigma_i&=PV_i-V_{i+1}-[i=0]CU_0 .
 \end{aligned}
$$
By [[theory/models_computation/tao_power_rate/L13783_one_more_parity_bit/_proof|L13783, Sections 2 and 3]]
and [[theory/models_computation/tao_power_rate/L13784_balanced_first_visits/_proof|L13784 (4)]],
for every invariant set $E$ on the positive odds and
every $a>0$,
$$
 \begin{aligned}
  \sum_{i,z,v}[z\in E]\sigma_i(z,v)&=c\rho_E,\\
  \sum_{i,z,v}(1+i+v+\log z)^a|\sigma_i(z,v)|&<\infty .
 \end{aligned}                                                  \tag{5}
$$
Here $\rho_E$ is the relative natural density among odds.
The same formulas apply to unions of components. In
particular the sum of the individual component densities
over any union gives its density by absolute convergence.

Separate out the part evolved by independent gaps,
$$
 F_j=\sum_{i=0}^j C^{j-i}V_i,\qquad
 PF_j-F_{j+1}=\sum_{i=0}^j C^{j-i}\sigma_i .                    \tag{6}
$$
The second identity follows by substitution. At time
$j$ with $1\le j<n$, let $K_j$ retain $2j-v<m$, also
requiring $2j-v>-m$ if using the lower barrier. At time
$n$ let $K_n$ retain $2n-v=m$. Define
$W_0=U_0$, $W_j=K_j P W_{j-1}$. Restricting $W_n$ to
$y\le Y$ and summing over totals gives $W$. We have
$$
 W_j-F_j=K_jP(W_{j-1}-F_{j-1})
       +K_j\sum_{i=0}^{j-1}C^{j-1-i}\sigma_i-(1-K_j)F_j .      \tag{7}
$$

The terms $(1-K_j)F_j$ for $j<n$, propagated to the
final test, have combined absolute mass $o(1)$. At
$j=n$ the surviving term $K_n F_n$ also costs $o(1)$.
To prove these assertions it suffices to count sites
at most $2^{4n}$ at every intermediate time. Indeed
the terminal site is at most $2^{2n}$ and the remaining
gap total is at most $2n$ on any contributing path. We
have
$$
       \sum_{y\le 2^{4n}} |F_j(y,v)|
                       \ll n(j+1)\Pr(H_j=v).                   \tag{8}
$$
At $V_i$ with $i\ge1$ bound the two terms separately.
Before the site cutoff, the numerators $yU_i(y,w)$ and
$y(CU_{i-1})(y,w)$ are periodic on the odd sites with
period dividing $3^i$ in their enumeration. Each has
mean $\Pr(H_i=w)$ by L13797 (2). Only dyadic shells
with upper end above $3^{i-1}$ occur. Covering each by
whole periods costs at most a constant times the mean
after dividing by the site. At $i=0$ use the harmonic
sum. Convolve with the remaining independent gaps and
sum over $i$ to obtain (8).

The exponential moment of a gap is finite near zero.
Applying the exponential bound with parameter a small
constant times $m/n$ of either sign gives, uniformly
for $0\le j\le n$,
$$
             \Pr(|2j-H_j|\ge m/4)\ll e^{-c_0m^2/n}
$$
for some $c_0>0$. By (8) the combined boundary error is
$O(n^3 e^{-c_0m^2/n})$, smaller than every inverse
power of $n$. Since $W_0=F_0$,
only the terms with $\sigma_i$ in (7) remain to
within $o(1)$ in absolute sum.

## 3. A kernel with a varying number of gaps

For $r\ge1$ the negative binomial formula gives
$$
 p_r(s)=\binom{2r-s-1}{r-1}2^{-(2r-s)}\quad(s\le r),
$$
with zero above $r$. Thus for $r\ge2$ and $s\le r+1$,
$$
 p_{r+1}(s)-p_r(s)=p_{r+1}(s)
                 \frac{s^2-s-2r}{(2r+1-s)(2r-s)} .
$$
The denominator is at least $r(r-1)$. The variable
with law $p_{r+1}$ has mean zero and variance $2(r+1)$.
Since $s^2-s\ge0$ on integers,
$$
 \|p_{r+1}-p_r\|_1\le\frac{4r+2}{r(r-1)},\qquad
 \sum_s\sup_{n-C_0m\le r\le n}|p_r(s)-p_n(s)|
                     =O_{C_0}(m/n)                             \tag{9}
$$
for every fixed $C_0>0$. For the second estimate
telescope before summing over $s$.

Also $\max_s p_n(s)\ll n^{-1/2}$ by the fair binomial
peak bound, since there are at least $n-1$ trials in
the formula. The ratio of successive probabilities gives
unimodality. Hence shifting $p_n$ by one costs twice its
peak in absolute sum, and any fixed integer shift costs
$o(1)$.

## 4. The contribution of one source

A unit at $(z,v)$ in $\sigma_i$ enters (7) after $r$
independent gaps at time $j=i+1+r$, for each
$0\le r\le n-i-1$. At entry it is at site $z$ and height
$$
           b+s,\qquad b=2(i+1)-v,\qquad s=2r-H_r .
$$
It takes $t=n-i-1-r$ actual steps from $z$. Its contribution
over all entry times is bounded by $n$. By (5) discard
$i+v+\log z>m/100$ at cost $O_B(nm^{-B})$ for every
$B>0$. Discard
$|s|>m/4$ at cost $o(1)$ by the same exponential estimate
as in Section 2, summed over entry times.

Now the height at entry is strictly inside both barriers,
so the final mask rejects any such entry at time $n$.
The actual path must reach
$$
             h=m-b-s\in[m/2,1.26m]
$$
for the first time at time $t$. This requires
$0<t\le4(h+\log z)=O(m)$ by Section 1. For each $s$ there
is at most one admissible $r=n-i-1-\tau_z(h)$, and it is
at least $n-O(m)$.

Neither the lower barrier nor the smaller terminal cutoff
discards a retained first passage. Indeed up to and including
that passage the height from $z$ stays above or at $-\log z$
by Section 1, and $b+s-\log z\ge-0.27m$. The path cannot
visit one strictly before
that first passage. Since $t\ge h$, the same estimate yields
$$
       \log S^t z\le\log z+h-t/4
               \le m/100+3(1.26m)/4<m .
$$
Thus the two outer tests with these different restrictions
have identical retained contributions. The costs before
this point from (5) and Section 2 are $O_a(n^{-a})$ for
every fixed $a>0$.

By (9) we may replace the
probability $p_r(s)$ of each retained term by $p_n(s)$ at
combined cost $O(m/n)$ per source. In particular the
retained measure per unit has norm at most $1+O(m/n)$.

Fix the source. If $z$ reaches one its height is bounded
above, so it eventually contributes nothing. On a miss
every $|s|\le m/4$ contributes for large $n$. Indeed
every $h$ is reached by (4), and $r=n-i-1-\tau_z(h)$
is then nonnegative with $s\le r$.
The omitted kernel tail tends to zero by variance
$2n=o(m^2)$. The resulting measure for this source is
therefore within $o(1)$ in absolute sum of
$$
                  \sum_{h\ge1}p_n(m-b-h)\delta_{R_z(h)} .
$$

Suppose $z\in E$ and $S^u z=S^w z_E$. For all sufficiently
large $h$,
$$
             R_z(h)=R_E(h+D_w(z_E)-D_u(z)).
$$
Both levels exceed their prefix maxima and have identical
remaining height at the meeting. The bounded levels cost
$o(1)$ by the peak bound. Absorb this fixed translation
and $b$ into the kernel by Section 3. Thus every fixed
source in $E$ has the same approximation. By the uniform
norm bound and (5), dominated convergence proves (3)
with $W$ in place of $W_{n,m}$.

To return to the input cutoff use
$$
  x\le 2^{2n-m}3^{-n} S^n x .
$$
For $S^n x\le2^m$ this gives $x\le(4/3)^n$.
Conversely $x\le2^n$ implies $S^n x\le2^{2n}$ since
$Sx\le2x$.
Thus $W_{n,m}$ lies between the measure with the smaller
terminal cutoff and both barriers and that with the
larger cutoff and only the upper barrier. This holds
also for both variants in the statement. Before the
replacement in (9) the two outer measures differ by
$O_a(n^{-a})$ in absolute sum for every fixed $a>0$.
By positivity the same estimate holds between the
intermediate tests, proving the comparison and (3).

## 5. Terminal size

The inner measure in (3) has mass tending to one by
variance $2n=o(m^2)$. A nontrivial cycle has positive
net gain $d$ by (4) over one lap. For large $h$, raising
the record level by $d$ adds one lap to its first arrival.
Indeed delete one lap after entering the cycle, above
the maximum reached in the initial segment and that lap.
Two equal sites at distinct high record levels require
a whole number of laps between them. Hence the high
record sites repeat with period $d$ and are distinct
within one period. The kernel becomes uniform modulo
$d$ by the fixed shift bound, proving the assertion
about their limiting masses.

On an escaping path the record sites are distinct, giving
the claimed maximum by the kernel peak. By
[[theory/g2_divergence/L13799_occupation_at_future_minima/_index|L13799]]
at most $O_s(n^{as})$ of these sites are at most $n^a$
for any $s>\gamma$, by applying the uniform bound to
finite shortcut segments containing the odd returns.
Choose $as<1/2$. The mass on those
sites tends to zero by the peak bound. In particular
$(11/20)\cdot0.9083<1/2$. On each fixed cyclic component
all sites of the chosen path are bounded. Summing by
dominated convergence proves (2). The components have
disjoint supports. Keeping finitely many with arbitrarily
small omitted density therefore gives the asserted limit
of the largest atom by (3).

Finally any nonempty exceptional component contains an
odd site prime to three, by taking one odd step.
[[theory/models_computation/tao_power_rate/L13782_first_visits_in_ternary_classes/_index|L13782]]
gives a positive density of inputs reaching that site.
Removing initial powers of two shows that convergence on
all odd inputs is equivalent to convergence on all positive
integers. This proves the zero lower limit tests.
