---
name: theory/models_computation/tao_power_rate/L15052_level_counts_for_two_clocks/_proof
desc: |
  Keep elapsed time when replacing one trit. Iterate the
  binomial recurrence and condition on a prescribed total
  using centered products without replacement.
tags: []
sources: []
created: 2026-12-24T21:52:55Z
updated: 2026-12-24T21:52:55Z
---

# theory/models_computation/tao_power_rate/L15052_level_counts_for_two_clocks/_proof

***

For [[theory/models_computation/tao_power_rate/L15052_level_counts_for_two_clocks/_index|L15052]]
we use the notation of the statement.

## A difference at one letter

Use the full count, $D_{0,0}=1$ and zero entries at impossible
indices. Write $\Delta_{0,0}=1$ and for $m\ge1$ put

$$
 \Delta_{m,i}=D_{m,i}-(1-i/m)D_{m-1,i}-(i/m)D_{m-1,i-1}.
$$

Sample a uniform word of the indicated count followed
by a uniform legal root. Its density is $D_{m,i}$ because
each word imposes one ternary cylinder of depth $i$.
For an inverse doubling the last letter leaves this test
unchanged. For a final inverse odd move the gaps compose
$m$ uniformly. Replacing trit $i$ by a uniform one leaves
the test for the preceding letters. Thus
$\|\Delta_{m,i}\|_1=(i/m)E_i(i,m)$ with the error of
L14506 for $i>0$. For $i=0$ the difference vanishes.

Let $R$ be the pruned density minus the full one.
Condition on the date $s$ of the last one. Except with
exponentially small probability $s\ge(1-\epsilon)m$
when $i/m$ stays in an interior compact interval.
For the uniform composition of $s$ with offset $Y_i$,
the two allowed lifts are $Y_i+3^i2^{-m}u$, $u=1,2$,
modulo $3^{i+1}$. The cost of replacing this trit by a
uniform one is at most $E_{i+1}(i,s)$. Thus both changes
have norms saving every power of $m$ if $i/m$ stays in
a compact interval in $(0,p_*)$.

## A common majorant

For $V=\Delta,R$ and every $A>0$,

$$
    \sum_m(1+m)^A\sum_i \sup_{p\in I} b_{m,i}(p)|V_{m,i}|
                       \le G .
$$

The integrated bound follows by using the previous estimates
on a slightly larger interval and binomial tails elsewhere.
In second and higher norms, $b_{m,i}D_{m,i}$ for the full
count is bounded by the cylinder average of $f_p$ at
depth $i$. This term restricts the independent trials to
$i$ successes by time $m$, still retaining those $i$ trits.
Pruning costs at most a factor $3/2$. For the two preceding
terms use the binomial identities
$(i/m)b_{m,i}=p b_{m-1,i-1}$ and
$(1-i/m)b_{m,i}=q b_{m-1,i}$. Evaluate each term at the
parameter maximizing the original scalar weight. Compactness
and L14506 give uniform bounds in $L^{r+2\eta}$ for small
$\eta>0$. Interpolation proves summability in $L^{r+\eta}$.
Differentiating a fixed number of times costs a polynomial
in $m$.

## Two clocks

Iterating the recurrence gives

$$
     b_{H,j}D_{H,j}=\sum_{m\le H,i} b_{H-m,j-i} b_{m,i}\Delta_{m,i}.
$$

Summing for fixed $H$ and taking the limit gives
$f_p=\sum_{m,i} b_{m,i}\Delta_{m,i}$, since on every
cylinder the full word experiment converges to the infinite
law. The majorant supplies the smooth version. For cost $K$
the multiplier of each summand is the probability of hitting
$K-m-ai$ with independent costs $1+aB$ for bits of bias $p$.
At nonnegative argument $k$ this is one for $a=0$ and
$(1-(-p)^{k+1})/(1+p)$ for $a=1$ by the first step recurrence.
For $m\le K/4$ the difference from $1/(1+ap)$ is exponentially
small even after fixed derivatives. The majorant handles
the other terms, including all pruning errors since $H\ge K/2$.

## A fixed count

For a given pattern on $m\le H$ positions with $i$ ones put
$u=p^i q^{m-i}$. Expanding each letter indicator around
its mean and using exchangeability gives

$$
       u b_{H-m,j-i}/b_{H,j}
            =\sum_{d=0}^m M_d(p;H,j)u^{(d)}/d! .
$$

At $p=x$ one has $M_1=0$. Multiply the identity that the
centered sum is zero by the first $d$ centered factors.
Squares of a centered bit reduce to a constant and a linear
term. Thus $(H-d)M_{d+1}=-d((1-2x)M_d+x(1-x)M_{d-1})$.
In particular $M_2=-x(1-x)/(H-1)$ and $M_3=O(H^{-2})$.
For $d\le m\le H^{1/4}$ induction gives
$|M_d|\le(3\sqrt{m/H})^d$. The relative derivative term
$|u^{(d)}|/(d!u)$ costs at most $\binom md C_I^d$ by the
product rule. The tail from $2L$ thus costs
$O_{I,L}(m^{3L}H^{-L})$ relative to $u$. For larger $m$
the exact binomial ratio costs $O_I(\sqrt H)$ by Stirling
and the low derivatives only polynomial factors. Use the
majorant in the iterated recurrence to obtain the expansion,
including the pruning correction.
