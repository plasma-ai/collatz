---
name: research/g2_divergence/positive_density_constant/entropy_route/s15_time_restriction
desc: |
  Under a clock theorem of Leen that is not an input to the two lower bounds,
  the starts reaching 1 within c log n steps have density 0, h/2 or h as c is
  below, at or above 3/log(4/3), so the deadline 10.46 log n loses nothing in
  the limit.
tags: []
sources: []
created: 2026-12-02T22:38:09Z
updated: 2026-12-02T23:24:47Z
---

# research/g2_divergence/positive_density_constant/entropy_route/s15_time_restriction

[[research/g2_divergence/positive_density_constant/entropy_route/_index|..]]

***

**Section 15: What removing the time restriction changes.** This is one section of
[[research/g2_divergence/positive_density_constant/entropy_route/_index|the entropy route to an explicit density constant]]. The
index page states the standing of the whole argument, author-recorded and not
independently reviewed, and says which page holds each numbered equation and
theorem.

This section alone uses
[[../library/leen_2026_gaussian_law_collatz_total_stopping_times/_index|Leen's
2026 preprint on the clock law, which is unread here]] (Leen, clock law). It
states that the basin $\mathcal B$ has a natural density $h$ and gives its
conditional Gaussian clock law. It is not an input to either lower-bound theorem above. Put
$L=\log(4/3)$.

Let $C(n)$ be the first number of ordinary Collatz steps needed to reach one,
with value $\infty$ off $\mathcal B$. Leen's odd-step law and the exact clock
conversion imply the ordinary-clock central limit law

$$
\lim_{X\to\infty}\frac1X
 \#\left\{2\le n<X:n\in\mathcal B,
 \frac{C(n)-(3/L)\log n}
      {\sqrt{\sigma_C^2\log n}}\le z\right\}
 =h\Phi(z),
 \qquad \sigma_C^2=\frac{2(\log6)^2}{L^3}.
\tag{93}
$$

Here $\Phi$ is the standard normal distribution function. To check the
convention, for an odd convergent source $v$ the shortcut clock is the total
valuation $A$, whereas the ordinary clock is $A+J$. The exact orbit product
gives

$$
A=(\log_2 3)J+\log_2 v+O(\log(J+1)).
$$

The error estimate follows by summing the logarithmic correction over distinct
odd states before the first hit. Thus

$$
C(v)=(1+\log_2 3)J(v)+\log_2 v+O(\log(J(v)+1)).
$$

The odd-step mean coefficient $1/L$ becomes $3/L$, and its variance
$2(\log2)^2/L^3$ becomes $\sigma_C^2$ above. The exceptional clock-error event
has density zero by tightness of the odd-step law. Fixed initial powers of two
change the clocks by bounded amounts; truncating those powers and summing their
densities extends the odd law to all positive starts, exactly as in (Leen, clock
law, Section 8).

Consequently, for every fixed real $c$,

$$
\operatorname{dens}\{n\ge2:C(n)\le c\log n\}
 =\begin{cases}
 0,&c<3/L,\\
 h/2,&c=3/L,\\
 h,&c>3/L.
 \end{cases}
\tag{94}
$$

Indeed, above or below the critical coefficient the normalized threshold in (93)
tends respectively to plus or minus infinity; fixed Gaussian cutoffs followed by
a limit establish the two outer cases. The middle case is (93) at zero, with
continuity removing any distinction between strict and non-strict inequalities.

The coefficient $10.46$ exceeds $3/L=10.428178\ldots$. Accordingly, under this
preprint clock theorem, the integers reaching one within $10.46\log n$ ordinary
steps already have the full eventual basin density $h$. Removing that deadline
does not enlarge the limiting density. It can nevertheless simplify a proof,
improve an explicit lower coefficient, or change a finite cutoff. The stronger
coefficient in Theorem 1.2 was proved without this additional input. The clock
theorem is used here to identify the actual limiting densities, rather than only
lower bounds for them. No effective natural-density onset is claimed from the
qualitative Gaussian theorem.
