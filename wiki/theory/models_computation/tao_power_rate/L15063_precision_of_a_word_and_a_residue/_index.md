---
name: theory/models_computation/tao_power_rate/L15063_precision_of_a_word_and_a_residue
desc: |
  The precision of a parity word and a residue depends
  on their common ternary information. The resulting
  error law allows a modulus chosen by the word.
tags: []
sources: []
id: L15063
statement: |
  Sample x uniformly up to X or by 1/x on (X,3X].
  For t comparable to log X observe the h parities of
  T^t x and T^(t+h)x modulo positive m(w) chosen by it.
  Let theta=log_2 3, gamma=1-theta/2 and K(w)=h+log_2 m
  minus theta times min(v_3(m),count(w)). Half the first
  norm error of R defined below is E f(K(W))-f(0)
  plus o(1), for W a fair word, f(u)=Phi((gamma t-log_2 X
  +u)/(theta sqrt(t)/2)), uniformly in h and m.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L14158]
created: 2026-12-25T00:23:32Z
updated: 2026-12-25T00:23:32Z
---

# theory/models_computation/tao_power_rate/L15063_precision_of_a_word_and_a_residue

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15063_precision_of_a_word_and_a_residue/_proof|_proof]]: Subtract the visits with their phases. On the remaining
paths use the height at a restart and count the short
representatives of every observation in a common modulus.

***

**At the central date the error vanishes exactly when the
precision in bits divided by $\sqrt t$ tends to zero in
probability under the fair word.**

## Statement

Use $T(2x)=x,T(2x+1)=3x+2$. Let $\theta=\log_2 3$,
$\gamma=1-\theta/2$, $L=\log_2 X$, $t\asymp L$, with
$X\to\infty$. Give $x$ equal weight on $[1,X]$ or weight
$1/x$ on $(X,3X]$, normalized to probability. At $y=T^t x$
read the word $w$ of the next $h\ge0$ parities beginning at
$y$, and $T^h y$ modulo any positive $m=m(w)$. Write $O(y)$
for this observation and $q$ for the count of ones in $w$.
Put
$$
 M_w=2^h m/\gcd(m,3^q),\qquad K(w)=\log_2 M_w.
$$

For a positive integer $M$ with $a=v_3(M)$ let $\lambda_M$
be uniform modulo $M/3^a$ and independently have the law
of $\sum_{i=1}^a3^{i-1}2^{-s_i}$ modulo $3^a$. The $s_i$
are partial sums of independent gaps of mass $2^{-j}$ at
$j\ge1$. Let $\mathcal U$ be the law of $O$ under
$\lambda_M$ for a common multiple of all $M_w$. Its word
$W$ is uniform. The observation only uses a residue modulo
$M_w$ on the class of $w$, by the affine formula.

Take components $C$ under meeting at possibly unequal dates,
of densities $d_C$. Fix $u_C$ in each, on its cycle if
present. Put $a_C(z)=d_C$ except for escaping components
under uniform sampling. There put
$$
 a_C(z)=\int \frac{\ln3}2 3^{\{(z+\log_2(u_C r/D_\infty(u_C)))/\theta\}}
       \,d\sigma_C(r).
$$
Here $D_\infty(x)$ is the product of $3u/(3u+1)$ at all
odd departures $u$ of $x$. The measure $\sigma_C$ of
mass $d_C$ is the weak limit of the atoms at these products
for $x\in C$ up to $X$, divided by $X$.

For the normal density $\varphi$ and distribution $\Phi$ set
$$
 B=\frac\theta{2\gamma}\sqrt{L/\gamma},\quad
 g(j)=B^{-1}\varphi((j-L/\gamma)/B),\quad
 f(s)=\Phi((\gamma t-L+s)/(\theta\sqrt t/2)).
$$
Use the model
$$
 R=(1-f(0))\mathcal U+
   \sum_C\sum_{j=0}^t g(j)a_C(j-L)\delta_{O(T^{t-j}u_C)}.
$$
Uniformly in $h,m(w)$, including unbounded precision,
$$
 \tfrac12\|\mathcal L(O(T^t x))-R\|_1
            =\mathbb E f(K(W))-f(0)+o(1).
$$

## What it says

Take even $t$, $h=t$, $m=3^{t/2}$ and $L=(1+\gamma)t$.
The error tends to $5/8$. Replacing $q$ by $t/2$ gives
$1/2$. The count fluctuation can change the limiting error.

## Standing

[[../library/freund_2026_delayed_parity/sampling|Freund's sampling formulas]]
keep a short word ending at the prescribed date and a
residue. They also give relative precision before the
central date in part of that range. Here $t$ is the date
of the first letter and we estimate absolute error.

## How to verify

See `terminal_resolution` in
`paper/parts/p04_backward_tree/inverse_mass.tex`.
Use [[theory/models_computation/tao_power_rate/L14158_first_visit_at_an_exact_time/_index|L14158]]
for visits, `odd_component_law` in `odd_first_visits.tex`
for $\sigma_C$, `landing_law` (e) for $\sum_C d_C=1$,
`fair_walk_coupling` for the restart and
`eng_digit_lemma` and `lem_gap_word` for the trits.

## Roadmap

Averaging the log cutoff keeps the separation of the two
signs of the error.
