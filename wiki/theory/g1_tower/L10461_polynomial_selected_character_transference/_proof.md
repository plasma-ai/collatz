---
name: theory/g1_tower/L10461_polynomial_selected_character_transference/_proof
title: Gaussian proof for one specified character
desc: Dual Gaussian identities and two tail estimates give a polynomial transference factor without a whole-dual minimum hypothesis.
created: 2026-10-29T03:15:00Z
updated: 2026-10-29T03:15:00Z
---

# Gaussian proof for one specified character

This proves [[theory/g1_tower/L10461_polynomial_selected_character_transference/_index|L10461]]
at author standing. All logarithms in the constant are natural.

Let $V$ be the real span of $\Lambda$. Choose a lattice basis and its
Euclidean dual basis. Assigning the prescribed pairings $h(b_i)/m$
constructs a representative $a\in V$ of the nontrivial coset
$D_h=a+\Lambda^*$. This coset is discrete and misses zero. Both minima
in the statement are attained and positive. Pairing a nonzero-head vector
with any vector of $D_h$ gives a noninteger multiple of $1/m$, so
Cauchy--Schwarz proves $\mu\delta\geq1/m$.

Write

$$
 \theta_L(s)=\sum_{x\in L}\exp(-\pi\|x\|^2/s^2).
$$

Periodizing the Gaussian over a fundamental domain and computing its
Fourier coefficients gives

$$
 \theta_L(s)=\frac{s^r}{\det L}\theta_{L^*}(1/s).
$$

Indeed the coefficient at $y\in L^*$ is
$s^r\exp(-\pi s^2\|y\|^2)/\det L$. The Gaussian and its Fourier series
are absolutely convergent. The same formula with a translation, followed
by the triangle inequality, gives

$$
 \theta_{a+L}(s)\leq\theta_L(s),\qquad
 \theta_L(\sqrt2s)\leq2^{r/2}\theta_L(s).                 \tag{1}
$$

The second inequality follows because the dual theta sum decreases when
$s$ increases in the Poisson expression.

The normalized character sum

$$
 R(s)=\frac{\sum_{x\in\Lambda}e^{-\pi\|x\|^2/s^2}
              e^{2\pi i\langle a,x\rangle}}{\theta_\Lambda(s)}
     =\frac{\theta_{D_h}(1/s)}{\theta_{\Lambda^*}(1/s)}>0              \tag{2}
$$

is real; changing the sign of the coset does not change its theta sum.
Every vector of norm less than $\mu$ has trivial character. Splitting
the remaining Gaussian exponents in half and using (1) yields

$$
 R(s)\geq1-2T(s),\qquad
 T(s)\leq2^{r/2}e^{-\pi\mu^2/(2s^2)}.                   \tag{3}
$$

Here $T(s)$ is the Gaussian mass outside the open ball of radius $\mu$,
divided by the entire mass. This estimate uses no minimum of the whole
lattice. On the dual side every point of $D_h$ has norm at least $\delta$.
Another split, then both inequalities in (1), gives

$$
 R(s)\leq e^{-\pi s^2\delta^2/2}
       \frac{\theta_{D_h}(\sqrt2/s)}{\theta_{\Lambda^*}(1/s)}
       \leq2^{r/2}e^{-\pi s^2\delta^2/2}.               \tag{4}
$$

Take $s^2=\mu/\delta$ and set
$t=2^{r/2}e^{-\pi\mu\delta/2}$. Equations (3)--(4) imply
$1-2t\leq R(s)\leq t$, hence $t\geq1/3$. Taking logarithms proves
the stated upper bound. For $m=3$ the real part of a nontrivial character
is $-1/2$, so (3) has $3/2$ in place of $2$. Then $t\geq2/5$, giving
the sharper constant. The character need not be surjective for the
general bound.

Finally $\|v\|_2\leq\|v\|_1\leq\sqrt U\|v\|_2$. Apply the first
inequality to a selected $l^1$ minimizer and the second to a selected
Euclidean minimizer. This proves the last assertion. The argument never
replaces the selected coset by an arbitrary short dual vector.
