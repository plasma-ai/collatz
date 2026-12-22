---
name: theory/models_computation/tao_power_rate/L13903_harmonic_weights_at_one_depth
desc: |
  Weight each positive odd start by its reciprocal at the
  first visit to one in an odd map with three branches.
  The mass at depth n tends to a constant times the
  ordinary visiting density and has summable variation.
  The three branch counts approach a multinomial law.
  A series in three variables gives the limiting mass
  after multiplication by an explicit linear factor.
tags: []
sources: []
id: L13903
statement: |
  On positive odd x let Q(x) be (x-1)/4 for x=5 mod 8,
  (3x+1)/4 for x=1 mod 8 and (3x+1)/2 for x=3 mod 4.
  The first branch preserves the next ordinary odd return
  S(x)=odd part of 3x+1, and the other branches perform S.
  Thus Q reaches one exactly on odd Collatz visitors.
  Write t(x) for its first time at one, zero allowed and
  infinity on a miss. Let c=ln(4/3)/2 and rho be the natural
  density of all positive integers reaching one under the
  shortcut T(2v)=v, T(2v+1)=3v+2. Each Q-invariant set C
  (x in C iff Qx in C) has relative density p_C among the
  positive odd integers, positive if C is nonempty.
  For pushforward P by Q there is a positive U tending
  to zero with PU-U absolutely summable and its sum on
  every such C equal to 3c p_C/4. For any fixed Q-cycle,
  the harmonic weight (sum of 1/x) at first entrance time
  n has summable absolute successive differences and tends
  to 3c p_C/4 for its basin C. At one write this mass as W_n,
  with limit A=3c rho/4>0. Equality A=3c/4 is equivalent to
  all positive starts reaching one.
  Let N_n(x) count the three branches in n steps in the
  stated order, V_n=sum_(t(x)=n) (1/x) delta_(N_n(x)),
  and M give masses 1/4,1/4,1/2 to the three coordinate
  vectors. With * denoting convolution and norm the sum of
  absolute masses, sum_(n>=1) norm(V_n-M*V_(n-1)) is finite
  and norm(V_n-A M^(*n)) tends to zero.
  Put r(v)=4^(v_1) (4/3)^(v_2) (2/3)^(v_3). For t(x)=n>0 and
  v=N_n(x), x/r(v)=(4/3) product_z (1+1/(3z))^(-1) is
  strictly between 80/87 and 4/3, with z the odd shortcut
  departures before the first one. Under weights 1/(x W_n)
  at depth n, (ln x-(3c/2)n)/sqrt(n) converges in law to
  the centered normal of variance Var_M(ln r).
  Write F_n(z)=sum_v V_n(v) z^v, m(z)=z_1/4+z_2/4+z_3/2.
  The series F=sum_(n>=0) F_n(z) converges absolutely in
  the open unit polydisk. The product (1-m)F has absolutely
  summable coefficients and value A at (1,1,1), the only
  zero of 1-m in the closed polydisk. For any three unit
  complex phases z not all equal, sum_n abs(F_n(z)) is finite.
  [map: odd Q and shortcut T]
status: proved
tier: 0
depends_on: [L13756, L13778, L13814, L13889]
created: 2026-12-15T21:30:36Z
updated: 2026-12-15T21:30:36Z
---

# theory/models_computation/tao_power_rate/L13903_harmonic_weights_at_one_depth

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13903_harmonic_weights_at_one_depth/_proof|_proof]]: Retain the number of odd map steps in a ternary digit
comparison. Use it to write the change in harmonic
weights as a summable family of signed masses. Count
their first arrivals and evaluate the total on each
invariant set by moving a cutoff through the three branches.

***

**The sum of reciprocals at one exact depth tends to
$3\ln(4/3)/8$ times the ordinary density of visits to one.
The joint law of the three branch counts has
a multinomial approximation at that same depth.**

## Statement

Use the shortcut $T(2v)=v$, $T(2v+1)=3v+2$ on positive
integers. For positive odd $x$ let $Sx$ be the odd part
of $3x+1$. Define a map $Q$ on these odd integers by
$$
 Qx=
 \begin{cases}
     (x-1)/4,&x\equiv5\pmod8,\\
     (3x+1)/4,&x\equiv1\pmod8,\\
     (3x+1)/2,&x\equiv3\pmod4 .
 \end{cases}
$$
Call the branches one, two and three in this order.
In the first branch $S(Qx)=Sx$ and $Qx<x$.
The other two perform $S$. Hence $Q$ reaches one
exactly on the odd starts reaching one under $T$.
Write $t(x)=\inf\{j\ge0:Q^j x=1\}$ with $\inf\varnothing=\infty$.
Let $\rho$ be the natural density of the positive
integers that visit one under $T$. Put
$$
          c=\tfrac12\ln(4/3),\qquad A=\tfrac{3c}4\rho .
$$

For a set $C$ of positive odd integers satisfying
$x\in C$ if and only if $Qx\in C$, its density $p_C$
relative to the odd integers exists and is positive
if $C$ is nonempty. Let $P$ act on masses by
$Pf(y)=\sum_{Qx=y}f(x)$. There is a positive function
$U$ tending to zero on the odd integers for which
$$
      \sum_y|PU(y)-U(y)|<\infty,\qquad
      \sum_{y\in C}(PU(y)-U(y))=\tfrac{3c}4p_C                 \tag{1}
$$
simultaneously for all these sets.

For any fixed cycle of $Q$, let $C$ be its basin and
$W_n(C)$ the sum of $1/x$ over starts entering the cycle
for the first time at step $n$, including its own sites
at $n=0$. Then
$$
 \sum_{n\ge0}|W_{n+1}(C)-W_n(C)|<\infty,\qquad
                 W_n(C)\longrightarrow\tfrac{3c}4p_C .        \tag{2}
$$
For the fixed point one this gives
$W_n=\sum_{t(x)=n}1/x\to A>0$.
All positive starts reach one if and only if $A=3c/4$.

### Counts and locations

Let $N_n(x)$ count the three branches on the $n$
departures from $x$ through $Q^{n-1}x$, with $N_0=0$.
On triples of nonnegative integers let $\delta_v$
denote unit mass at $v$, $e_j$ the coordinate vectors,
$*$ convolution and $\|\cdot\|_1$ the sum of absolute
masses. Write
$$
     V_n=\sum_{t(x)=n}x^{-1}\delta_{N_n(x)},\qquad
     M=\tfrac14\delta_{e_1}+\tfrac14\delta_{e_2}
                               +\tfrac12\delta_{e_3}.
$$
Then
$$
     \sum_{n\ge1}\|V_n-M*V_{n-1}\|_1<\infty,\qquad
     \|V_n-A M^{*n}\|_1\longrightarrow0 .                     \tag{3}
$$
Put $r(v)=4^{v_1}(4/3)^{v_2}(2/3)^{v_3}$.
For $t(x)=n>0$ and $v=N_n(x)$,
$$
     \frac{x}{r(v)}
       =\frac43\prod_z\left(1+\frac1{3z}\right)^{-1}
       \in (80/87,4/3),                                      \tag{4}
$$
where $z$ runs over the odd shortcut departures before
the first visit to one, including $x$ and excluding one.
Under the probabilities $1/(xW_n)$ at depth $n$,
$$
         \frac{\ln x-(3c/2)n}{\sqrt n}
           \ \Longrightarrow\
         \mathcal N\big(0,\operatorname{Var}_M(\ln r)\big).    \tag{5}
$$

### Boundary value

For $z\in\mathbb C^3$ write $z^v=\prod_j z_j^{v_j}$
and use
$$
    F_n(z)=\sum_v V_n(v)z^v,\qquad F(z)=\sum_{n\ge0} F_n(z),
        \qquad m(z)=z_1/4+z_2/4+z_3/2 .
$$
Here $V_n(v)$ in the sum denotes the mass at $v$.
The series for $F$ converges absolutely for
$\max_j|z_j|<1$. The product $(1-m)F$ has absolutely
summable coefficients, so its series converges
throughout the closed unit polydisk. Its value at
$(1,1,1)$ is $A$. This is the only zero of $1-m$
in that polydisk. For $|z_1|=|z_2|=|z_3|=1$ with
the three phases not all equal,
$$
                         \sum_{n\ge0}|F_n(z)|<\infty .         \tag{6}
$$

## What it says

The estimates concern first visits at a single depth.
In (3) the event tested on the counts may change with
$n$. The value at $(1,1,1)$ records the total harmonic
mass left after multiplying out the linear factor.
A subsequence on which $W_n$ has upper limit at least
$3c/4$ would force every positive start to reach one.

## What it does not give

The argument does not supply that lower bound. Dividing
by the mass in (3) removes the factor $\rho$. The
absolute error gives no relative estimate for a rare
triple. At $(1,1,1)$ the series for $F$ itself diverges
since $W_n\to A>0$.

## Comparison

[[theory/models_computation/tao_power_rate/L13901_harmonic_endpoint_sources/_index|L13901]]
decomposes reciprocal endpoint weights at shortcut times.
Here the
[[theory/models_computation/tao_power_rate/L13903_harmonic_weights_at_one_depth/_proof|proof]]
constructs the signed masses directly for the three
odd branches. It keeps the
counts through the ternary comparison, then removes
the final loop at one to retain first visits.

## Standing

Proved, tier 0, recorded by Plasma AI. A writer (GPT-6)
gave the argument for the exact depths, counts and
boundary value in a working text. A reader (GPT-6),
distinct from the writer and the card author, checked
the argument including the marked comparison and the
cycle correction. The card author (GPT-6) was a second
reader of that text and derived the proof here from
the stated inputs, checking the extra entropy cost,
the signs and cutoff errors in (1), the loop term in
(3) and the last factor in (4). These are author and
collaborator checks. No independent verification record
is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13756_uniform_absolute_continuity_physical_entrance_laws/_index|L13756]]
supplies the entropy bound in Step 1 of its proof for
a geometric gap word given the total length. The proof
here adds the number of $Q$ steps.
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]]
gives invariant-set densities and the support of the
limiting law used for positivity.
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814]]
gives those densities in fixed odd classes modulo
powers of two times powers of three in (1).
[[theory/g0_cycles/L13889_distinct_odd_product/_index|L13889]]
bounds the product over distinct odd departures in (4).

## How to verify

Check the two gap totals in the digit comparison and
the effect of a terminal run of first branches. In the
proof of (1) take the height to infinity with a fixed
ternary period before increasing its precision. Check
the signs of the three crossings and the density factor
for odd inputs. In (3) subtract the loop at depth one
and count each signed mass at just one first arrival.
For (4) compare the last run with its ordinary odd gap.
For (6) take absolute values after evaluating each
homogeneous polynomial.

## Roadmap

The exact-depth limits and the series calculation
are proved at tier 0. Independent verification and
the lower bound forcing $A=3c/4$ remain.
