---
name: theory/models_computation/tao_power_rate/L13902_powers_of_endpoint_weights
desc: |
  Counting returns lets a single sum recover the power sums
  of all component densities, including those of escaping
  paths. Subtracting the zeta function gives convergence
  through every derivative at exponent one. The first
  derivative gives a criterion by entropy.
  Whether the entropy vanishes remains open.
tags: []
sources: []
id: L13902
statement: |
  On positive integers use T(2x)=x, T(2x+1)=3x+2. Let p_C
  be the natural densities of the components under intersection
  of forward orbits, c=ln(4/3)/2, alpha_C=c p_C. For integers
  n>=1 put mu_n(y)=sum_(T^n x=y) 1/x,
  L_n(y)=sum_(0<=j<n) [T^j y=y]. For real s>0 put
  R_n(s)=(sum_(y>=1) mu_n(y)^(1+s)/L_n(y)^s-zeta(1+s))/n.
  For every real S>0 and integer k>=0 these functions extend
  to [0,S] and converge in C^k([0,S]) as n tends to infinity
  to sum_C alpha_C^(1+s), using right derivatives at zero.
  For each such k, sum_C p_C abs(ln p_C)^k is finite. Put
  H(p)=-sum_C p_C ln p_C. Then R_n'(0) tends to
  c ln c-c H(p), and (c^2 n)^(-1) sum_y mu_n(y)^2/L_n(y)
  tends to sum_C p_C^2. The first limit equals c ln c iff
  all positive starts reach one, equivalently the second
  limit equals one. With K_0=1,
  K_(j+1)(y)=K_j(2y)/2+(3/2)[y=2 mod 3]K_j((2y-1)/3)
  omitting the second term unless integral, put D_j equal
  to the mean of K_j ln K_j over 3^j consecutive sites.
  D_j tends to a finite D_infty and n R_n(0)=cn+D_n.
  For fixed real t>0, with gamma_E Euler's constant,
  sum_y mu_n(y)^(1+t/n) = n/t+cn+(t/n) sum_y mu_n(y) ln L_n(y)
  +gamma_E+D_infty+ct(ln c-H(p))+o(1).
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13901]
created: 2026-12-15T20:30:02Z
updated: 2026-12-15T20:30:02Z
---

# theory/models_computation/tao_power_rate/L13902_powers_of_endpoint_weights

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13902_powers_of_endpoint_weights/_proof|_proof]]: Subtract the periodic contribution to the pole on successive
ternary scales. Bound all derivatives of a signed source atom
by counting its visits. The return factor then gives the same
limit on cycles and on paths of distinct sites.

***

**Counting returns gives the same contribution from a
component of a given density whether its paths enter a
cycle or never repeat.**

## Statement

On positive integers use $T(2x)=x$, $T(2x+1)=3x+2$.
Two sites are in the same component if their forward
orbits intersect, allowing unequal times. Write $p_C$
for the natural density of component $C$, and put
$c=\tfrac12\ln(4/3)$ and $\alpha_C=cp_C$. Use natural
logarithms. Write $Af(y)=\sum_{Tx=y}f(x)$ and $h(y)=1/y$.
For integers $n\ge1$ put
$$
 \mu_n(y)=(A^nh)(y)=\sum_{T^n x=y}\frac1x,\qquad
 L_n(y)=\sum_{j=0}^{n-1}[T^j y=y].
$$
Thus $L_n(y)$ counts time zero. It equals one off the
cycles and $\lceil n/l\rceil$ on a cycle of length $l$.

For real $s>0$ define
$$
 R_n(s)=\frac1n\left(
     \sum_{y\ge1}\frac{\mu_n(y)^{1+s}}{L_n(y)^s}
           -\zeta(1+s)\right),\qquad
 \zeta(1+s)=\sum_{y\ge1}y^{-1-s}.
$$
For each real $S>0$ and integer $k\ge0$, the functions
extend to $[0,S]$ and as $n\to\infty$ satisfy
$$
        R_n(s)\longrightarrow\sum_C\alpha_C^{1+s}
                  \qquad\text{in } C^k([0,S]).                \tag{1}
$$
The convergence is uniform through derivative order $k$,
with right derivatives at zero. For all such $k$,
$\sum_C p_C|\ln p_C|^k<\infty$. Write
$\mathcal H(p)=-\sum_C p_C\ln p_C$. In particular
$$
 \begin{aligned}
   \lim_n R_n'(0)&=c\ln c-c\mathcal H(p),\\
   \lim_n\frac{1}{c^2n}\sum_{y\ge1}\frac{\mu_n(y)^2}{L_n(y)}
                  &=\sum_C p_C^2 .
 \end{aligned}                                                \tag{2}
$$
The first limit equals $c\ln c$ exactly when every positive
start reaches one. The same condition is equivalent to the
second limit being one.

For the constant at zero put
$$
 K_0=1,\qquad K_{j+1}(y)=\tfrac12 K_j(2y)
      +\tfrac32[y\equiv2\bmod3]K_j((2y-1)/3)
$$
for integers $j\ge0$, omitting the second term unless
its argument is integral. Let $D_j$ be the average of
$K_j\ln K_j$ over any $3^j$ consecutive positive sites.
The sequence $D_j$ has a finite limit $D_\infty$, and
$nR_n(0)=cn+D_n$.
For fixed real $t>0$ and Euler's constant $\gamma_{\rm E}$,
$$
 \begin{aligned}
 \sum_{y\ge1}\mu_n(y)^{1+t/n}
   &=\frac nt+cn+\frac tn\sum_{y\ge1}\mu_n(y)\ln L_n(y)\\
   &\quad+\gamma_{\rm E}+D_\infty
             +ct\big(\ln c-\mathcal H(p)\big)+o(1).
 \end{aligned}                                                \tag{3}
$$
The sum containing $\ln L_n$ has finite support at each $n$.

## What it says

Each limit in (2) is at most the value stated in its
criterion. A matching lower bound along any unbounded
subsequence would suffice. The sum of squares includes
the densities of components whose paths tend to infinity.
In (3) those components have no sites contributing to
the sum with $\ln L_n$, but their masses enter the entropy.

## What it does not give

The estimates give no lower bound forcing equality in (2).
Formula (3) retains the actual return counts. The proof
does not bound how long a path needs to reach a cycle.

## Comparison

The reciprocal endpoint law in
[[theory/models_computation/tao_power_rate/L13901_harmonic_endpoint_sources/_index|L13901]]
cuts the inputs at $e^{cn}$ for its total variation limit.
Here the power sums use every input. Subtraction of
$\zeta(1+s)$ accounts for the pole. The return count
compensates for the repetitions of an endpoint as the
length of a path grows.

## Standing

Proved, tier 0, recorded by Plasma AI. The card author
(GPT-6) wrote the working argument for (1)–(3) and
derived all estimates in the [proof](_proof.md)
from the stated input. A separate
reader (GPT-6) checked the working argument for (1)–(3),
including the estimates for signed partial sums and the
constant at the pole. No step rests on a reading alone.
No independent verification record is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13901_harmonic_endpoint_sources/_index|L13901]]
gives the positive component densities summing to one,
the periodic averages and bounds, and the decomposition
into signed masses with all logarithmic moments and
known component totals. The proof uses these estimates
directly. It needs no rate of convergence of the
truncated endpoint law.

## How to verify

Check the contribution of the mean in (6) of the proof
at zero. In (10) include partial circuits and count a
transient site only once. Check that (12) controls the
sum of absolute errors before passing to the infinite
list of signed masses. In (3) check the sign of the
return correction and the factor $1/n$ in its coefficient.

## Roadmap

The limits and equivalences are proved at tier 0.
Independent verification and the sharp lower bound
in either line of (2) remain.
