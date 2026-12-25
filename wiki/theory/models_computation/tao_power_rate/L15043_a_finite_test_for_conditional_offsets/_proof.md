---
name: theory/models_computation/tao_power_rate/L15043_a_finite_test_for_conditional_offsets/_proof
desc: |
  Rescale the within-label differences in the path estimate.
  At equality, repeated labels force a divisibility test.
tags: []
sources: []
created: 2026-12-24T21:17:15Z
updated: 2026-12-24T21:17:15Z
---

# theory/models_computation/tao_power_rate/L15043_a_finite_test_for_conditional_offsets/_proof

***

For [[theory/models_computation/tao_power_rate/L15043_a_finite_test_for_conditional_offsets/_index|L15043]]
## The strict moment test

The union of possible residue balls after $n$ labels has
Haar measure at most $\prod_{i\le n}R_{D_i}^{-1}$. The strong
law and oscillation of a nonconstant centered walk give
singularity for positive mean logarithm and for mean zero
with nonzero variance. For negative mean let $Y$ be the
squared density norm. The first block gives $Y\ge R_{D_1}Y'$
by retaining only the diagonal terms, with $Y'$ the squared
norm for the tail. A finite moment of order $\alpha$ implies
$\mathbb E R_D^\alpha\le1$. Equality forces equality in the
diagonal estimate almost surely. Repeat a label with $R_D<1$
enough times before a tail with bounded $Y'$ to contradict
$Y\ge1$.

For sufficiency suppose $\mathbb E R_D^\alpha<1$. This holds
for small positive $\alpha$ when the log mean is negative.
We detail the changes to the proof of L15032 in the article.
Keep the same time $t$ and $P=2^t$ and use the iid pairs
$(D,r_D)$. Put

$$
 a(D)=t-r_D\log_2 3,\qquad
 d(D)=-\ln(3^{r_D}((1-\epsilon)/N_D+\epsilon)).
$$

The drift has positive mean since
$\mathbb E r_D\ln3<\mathbb E\ln N_D\le t\ln2$. Continuity
gives $\beta>\alpha$ and $\epsilon>0$ with
$\mathbb E e^{-\beta d(D)}<1$.

At fixed count and duration the numerator determines the
word by successively removing the lowest power of two with
its known coefficient. Minimize $\nu_3(C(u)-C(w))$ over
distinct words with the same label, then over labels. A
pair exists since some $N_D>3^{r_D}$. For minimum $e$ replace
the digits by $(C(w)-C_D^\circ)/3^e$ for one reference
numerator per label. At fixed labels the original law is a
translation of the resulting law scaled by $3^e$, multiplying
the squared density norm by $3^e$.

Let $M$ be the positive difference of the new digits in a
minimizing pair and $D_*$ its label. At that label the
squared Fourier average $w$ has $1-w(y)\ge16\|My\|^2/N_D^2$
from the two ordered terms. Use $v=(1-\epsilon)w+\epsilon$
with the full label at each date and the additional damping
at $D_*$ alone. The multiplication by $M$ is invertible on
all ternary quotients. Thus each carry still determines the
next lift. The label fixes the count, eliminating the cost
of changing the count conditionally.

The small-input and marking arguments use the bounded drift,
the two strict inequalities and the carry equation. In
`ph_causal_counts` take the exceptional set to be all labels
other than $D_*$. Its probability is strictly less than one.
In `ph_seen_energy` the good label controls the squared distance
of $Px_i$ to an integer by $3^{2t}|x_{i+1}|^2$. Vanishing good
energy on the recurrent part would allow only exceptional
labels and force positive relative entropy there, just as
in L15032. The real-variable argument after projection uses
only the drift, the carry equation, the entropy inequalities
and the fact that nonzero carries recur with asymptotic
frequency zero.

For the stationary estimate mix the uniform law at a label
with a uniformly chosen atom of mass $\sqrt\epsilon$. This
gives the same $v$ in expectation and squared masses summing
to $(1-\epsilon)/N_D+\epsilon$. At fixed labels collisions
of the new digits imply collisions of the original offsets
at the same total count. The L14301 bound still applies to
the latter grouped into fixed lengths. The nonnegative
Fourier coefficients of $v$ are unchanged in sign by the
use of signed digits. This proves the same path estimate
and the conditional moment bound by Fatou and martingale
convergence on the finite quotients.

## The finite test

At $N_D=3^{r_D}$, the first mask is $A_D(z)/N_D$ at a
primitive root of order $3^h$ and the next exponent is
$(h-r_D)_+$. Integer coefficients make the choice of root
irrelevant. A zero count has no effect on vanishing. Thus a
mark means some finite label sequence reduces the exponent
to zero with nonzero product. Above $H$ no cyclotomic factor
is possible by degree. If all the next $t$ indices are
unmarked the same holds forever. Then Fourier inversion
gives the density assertion, since the cumulative count
tends to infinity almost surely.

If $h>H$ is marked, fix a witnessing label string of total
count $b\ge h$. Starting with $l$ repetitions gives nonzero
coefficients at depths $h,h+b,\ldots,h+(l-1)b$: the extra
initial copies meet only exponents above $H$. For each fixed
$l$ their moduli are bounded away from zero by finiteness.
Almost surely such runs recur arbitrarily late for every $l$.

Suppose a nonzero absolutely continuous component exists.
At a differentiation point of positive finite density where
the singular component has derivative zero, use the balls
of depth equal to the cumulative count. The density ratio
counts compatible prefixes, so it eventually equals a fixed
integer $k>0$. Rescaling the conditional law on each ball
gives convergence to Haar on every fixed quotient by
differentiation on subballs. This law is the average of
$k$ translations of the remaining law multiplied by a common
ternary unit. Just before the runs above, the translation
average must tend to zero in Fourier transform at all $l$
orders simultaneously. It is eventually zero there by
finiteness on each quotient. Take the polynomial with the
$k$ translation residues as exponents modulo the highest
order. All $l$ distinct cyclotomic factors divide it and
therefore so does their product. Evaluating at one gives
$3^l\mid k$ for every $l$, impossible.
