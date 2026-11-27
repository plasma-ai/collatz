---
name: theory/g0_cycles/L12162_stationary_minus_one_obstruction/_proof
desc: "Ordinary slope denominators and three valuation ranges reduce every stationary minus-one target to a retained negative spectrum."
tags: []
sources: []
created: 2026-10-29T09:05:00Z
updated: 2026-10-29T09:05:00Z
---

# theory/g0_cycles/L12162_stationary_minus_one_obstruction/_proof

***

Write $L_f=\sum_j l_j$. The recurrence implies $v_2(N_j)=l_j$,
since its odd forcing makes the two summands on the right have the same
valuation before their sum is divisible by $2^{36+l_j}$.

Suppose the proposed target exists. Positivity gives $\Gamma>0$.
Its ordinary boundary values imply $\Gamma N_j\in\mathbb Z$ for all j.
Every odd prime power in the reduced denominator of $\Gamma$ divides
every $N_j$, hence divides g by the recurrence. The hypothesis
$\gcd(N_j,g)=1$ excludes it. Thus $\Gamma\in\mathbb Z[1/2]$;
write $\Gamma=2^s\alpha$, with $s\in\mathbb Z$ and $\alpha$ a
positive odd integer. Boundary oddness requires $l_j+s\ge1$.

For a positive word w, let $\rho(w)=\sum_i3^{n-1-i}2^{w_0+\cdots+w_{i-1}}$.
The boundary target identity is

$$
\rho(w)=\Gamma2^l g-2^{36+l}+3^{21+l}.                 \tag{1}
$$

The initial $l+s-1$ exponents are one: starting at
$-1+\Gamma N$, the perturbation from -1 has valuation $l+s$, and
an exponent-one step decreases that valuation by one. This is an exact
valuation statement about the same ordinary boundary, not a choice of word.

If $s\ge1$, remove the first l ones from w. The remaining positive
word u has totals $(21,36)$, and (1) becomes

$$
\rho(u)+2^{36}-3^{21}=\Gamma g.
$$

Here $\Gamma$ is integral, contradicting L11060's complete negative
box-free spectrum for modulus g.

If $-3\le s\le0$, remove $l+s-1$ ones. The remaining u has
length $22-s$, clock $37-s$, and

$$
\rho(u)+2^{37-s}-3^{22-s}=2\alpha g.
$$

Prefixing $3+s$ ones produces a positive $(25,40)$ word v with

$$
\rho(v)=\bigl(2^{4+s}\alpha-251\bigr)g,
$$

because $2^{40}-3^{25}=251g$. L11060's restored-control search
excludes every positive $(25,40)$ word with numerator divisible by g,
not merely words with a chosen initial prefix.

Finally, if $s\le-4$, boundary oddness requires every $l_j\ge5$.
But $D>0$ implies

$$
L_f<J\frac{36\log2-21\log3}{\log3-\log2}<5J;
$$

the last inequality is $2^{41}<3^{26}$. This is impossible.

Every case is excluded. Ordinary target membership is used before the
denominator reduction; rational targets do not meet that premise. The
argument is specific to this literal coefficient and its two negative
spectra. It does not exclude changing coefficients or corrections, and
does not use primitive-period leastness.
