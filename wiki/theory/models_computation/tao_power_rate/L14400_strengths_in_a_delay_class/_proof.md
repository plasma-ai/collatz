---
name: theory/models_computation/tao_power_rate/L14400_strengths_in_a_delay_class/_proof
desc: |
  Order the predecessors by their odd count using the product
  bound. Apply the uniform inverse path count at each fixed
  fraction below the stopping-time threshold.
tags: []
sources:
  - "Eric Roosendaal, Class Records and 3x+1 strength and strength records"
  - "Nikzad et al., hexagonmath.org 2611.00033, Theorems 3.5 and 6.3, Lemma 6.2"
  - "Alex Skryl, Uniform inverse pressure from the carry argument, Section 5"
  - "Anthony Garcia-Labiad, Exact totals and moment spectra for Collatz inverse trees, version 1, Theorem 5.1"
created: 2026-12-23T03:05:53Z
updated: 2026-12-23T03:05:53Z
---

# theory/models_computation/tao_power_rate/L14400_strengths_in_a_delay_class/_proof

***

For [[theory/models_computation/tao_power_rate/L14400_strengths_in_a_delay_class/_index|L14400]]
use the ordinary first visit to an odd $y$ at date $D$. The
$k$ odd departures contribute one step each besides the
$H=D-k$ halvings. Shortcut time pairs each odd departure with
the next halving, missing no odd target. None of the odd inputs
is $1$, and they are distinct. By the product identity and
`conditional_product_bound` in the paper,
$$
          \frac{27}{40}<\frac{x6^k}{2^D y}\le1 .
$$
Thus the class is finite. It contains $2^D y$ and every
member with more odd steps is smaller.

When the first odd step comes after $h$ halvings at $z$, start
instead at $2^{h+1}(3z+1)$. The $h+1$ halvings go directly
to $3z+1$ with no visit to $y$. This deletes one odd step
at unchanged delay. Hence every odd count from $0$ to $K_D$
occurs. Doubling adds an initial halving. Removing the first
two steps loses at most one odd input. These operations give
the inequalities for the maxima.

For the uniform assertion take $B=\lceil\log_2 M(D)+\sqrt D\rceil$
and a fixed $0<\beta<p_*/(1+p_*)$. With $k=\lfloor\beta D\rfloor$
and $H=D-k$, `ph_slow_paths` in L14179's argument gives at least
$$
    2^{Hf(k/H)-o(D)},\qquad f(p)=H_2(p)-p\log_2 3,
$$
starts with this odd count and delay in every stated class.
The compact range for $k/H$ lies in $(0,p_*)$ and $B=o(H)$.
The least start has at least $k$ odd steps. Take the lower
limit and then let $\beta$ tend upwards to $p_*/(1+p_*)$.
For fixed strength $s$, take $k=(s+3D)/8$ at compatible dates.
Here $H=5D/8+O_s(1)$ and $k/H=3/5+O_s(1/D)$, so
$$
 Hf(k/H)=(D/8)\log_2(3125/2916)+O_s(1).
$$
In particular $p_*>3/5$.

For $y=1$ let $p=\limsup_D K_D/D$. As $x$ tends to infinity
over visitors, $D$ tends to infinity and conversely. By the
product estimate $\ln x=D\ln2-k\ln6+O(1)$. Hence $p\le\ln2/\ln6$
and the limit superior of $H/\ln x$ is
$(1-p)/(\ln2-p\ln6)$, understood as infinity at a zero
denominator. This is strictly increasing in $p$ and takes the
predicted value at $p=p_*/(1+p_*)$. All restricted minima have
strength bounded above by $8K_D-3D$ and equality holds for
modulus one. This proves both implications.
