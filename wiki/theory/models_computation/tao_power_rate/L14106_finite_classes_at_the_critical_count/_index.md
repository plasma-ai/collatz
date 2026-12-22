---
name: theory/models_computation/tao_power_rate/L14106_finite_classes_at_the_critical_count
desc: |
  At the critical odd fraction a random forward word
  almost surely gains its last equivalent source in finite
  time. A short prefix approximates the entire class,
  including for layers approaching from below.
tags: []
sources: []
id: L14106
statement: |
  For a forward shortcut parity word of length n and count h
  write 2^n y=3^h x+B. Let C_n be the set of (B-B')/3^h
  over words of the same length and count giving integral
  differences. Set b=log_3 2. For independent bits of mean
  b<=p<=p_*<1 these sets increase to a finite set a.s.
  The chance of any change after m is O(exp(-c ln^2 m)).
  For each D>0 and some A>0, both under independent bits
  and on the uniform layer of h=np ones when integral,
  b-exp(-A sqrt(ln n))<=p<=p_* gives probability O_D(m^-D)
  of any change after m through n. At fixed count with
  p=h/n tending to b in this range the entire set law
  tends in total variation to the limiting law at b.
  The number of occupied residues B mod 3^h divided by
  binom(n,h) tends to c_b=E_b[1/|C_infty|] in (0,1).
  For b<=h/n=p<=p_* the layer law has total variation
  distance of order 1/n from the limiting law at p.
  For the complete maximum sum of L7782 and v tending
  to v_0=3b/(1-b) with v/(3+v)>=b-exp(-A sqrt(ln n)),
  R_n(v)/(3+v)^n tends to (1-1/v_0)c_b.
  [map: positive shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-19T02:48:08Z
updated: 2026-12-19T22:09:17Z
---

# theory/models_computation/tao_power_rate/L14106_finite_classes_at_the_critical_count

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14106_finite_classes_at_the_critical_count/_proof|_proof]]: Detect a new partner by a different last letter.
Use two precisions to pass from a small chance of error
to a bound covering every member of a class.

***

**A finite initial segment determines all the competing source
differences with high probability.** At the critical count this
holds even though the mean size of the class grows exponentially.

## Classes

Use $T(2x)=x$, $T(2x+1)=3x+2$ on positive integers. Write
$e_i$ for the parity at date $i$, $J_i$ for the preceding
number of ones and $h=J_n$. For a length-$n$ word $w$ put
$$
 B(w)=\sum_{i<n}e_i2^i3^{h-J_{i+1}},\qquad
                  2^n T^n x=3^h x+B(w).
$$
The class records $h$ and $B(w)\bmod 3^h$. Its members
can reach one common terminal at date $n$. Put
$$
 C_n(w)=\{(B(w)-B(w'))/3^h:w'\text{ in the class of }w\}.
$$
These are signed differences of initial integers, including
zero. Use $C_0=\{0\}$. The sets increase by inclusion on
a forward sequence.

## Approximation by a finite prefix

Write $b=\log_3 2$ and fix $b<p_*<1$. Let $\mu_m(p)$
be the law of $C_m$ for independent bits with probability
$p$ of a one. For $b\le p\le p_*$ the set is eventually a
fixed finite set $C_\infty$ almost surely. Uniformly,
$$
 \Pr_p(C_m\ne C_\infty)\ll\exp(-c\ln^2 m) \quad(m\ge2)
$$
for some $c>0$. Write $\mu(p)$ for this limiting law.

For each $D>0$ there is $A>0$ such that for $1\le m\le n$
and
$$
             b-\exp(-A\sqrt{\ln n})\le p\le p_*,               \tag{1}
$$
one has $\Pr(C_m\ne C_n)\ll_D m^{-D}$ both under independent
bits and on the uniform layer of $h=np$ ones when $h$ is
integral. Constants may depend on $p_*$. On this layer
$$
 d_{\rm TV}(\mathcal L(C_n),\mu_m(p))
               \ll_D m^{-D}+m^2/n .                            \tag{2}
$$
In particular the layer law tends to $\mu(b)$ in total
variation whenever $p\to b$ in (1), including
$h=bn+O(\sqrt n)$. For $b\le h/n=p\le p_*$ the layer law is
$$
        \mu(p)-\frac{p(1-p)}{2n}\mu''(p)+O(n^{-2})
$$
in total variation norm. The distance to $\mu(p)$ has
order $1/n$. Use right derivatives at $b$.

## Occupied classes and the maximum

Let $D(n,h)$ count the occupied classes at count $h$ and
$c_p=\mathbb E_p(1/|C_\infty|)$ for $b\le p\le p_*$. On
the layers tending to $b$ in (1),
$$
          D(n,h)/\binom nh\longrightarrow c_b\in(0,1).
$$
For $v>1$ let $h_n(y)$ be the maximum odd count on any
$n$-step arrival at $y$ and put $R_n(v)=\sum_{y=1}^{3^n}v^{h_n(y)}$
as in [[theory/models_computation/pair_trace/L7782_coalesced_period_pressure/_index|L7782]].
If $v\to v_0=3b/(1-b)$ with $p=v/(3+v)$ in (1), then
$$
          R_n(v)/(3+v)^n\longrightarrow (1-1/v_0)c_b .
$$
The proof gives $(1-1/v)c_p$ with rapid convergence for
fixed $v$ with $b\le p\le p_*$. It uses no estimates on
the orbit of a prescribed integer.

For comparison let $N_u$ be the size of class $u$ at count
$h$. Under uniform sampling at that count the mean size is
$\sum N_u^2/\binom nh$. At $h/n\to b$,
[[theory/models_computation/tao_power_rate/L14046_power_sums_of_ternary_offsets/_index|L14046]]
at order two gives $2^{(1-H_2(b))n+o(n)}$ for this mean,
where $H_2$ is binary entropy. In contrast, the proportion
of occupied classes averages the reciprocal size. The proof
below is independent of that moment estimate. Compare the
rates in [[theory/models_computation/tao_power_rate/L14051_moments_and_deviations_of_inverse_levels/_index|L14051]].

## Roadmap

At $v=5$ the fixed bias $5/8$ is outside (1) for all
sufficiently large $n$. The [[theory/models_computation/tao_power_rate/L14108_finite_classes_below_the_critical_count/_index|fixed interval below the critical count]]
gives a positive limit at five.
