---
name: adamczewski_bell_smertnig_2023_height_gap/theorems_1_1_1_2
desc: |
  Exact height-growth alternatives, with the source’s infinitely-often lower bound.
tags: []
sources: []
created: 2026-09-05T00:00:00Z
updated: 2026-10-07T08:11:02Z
---

# adamczewski_bell_smertnig_2023_height_gap/theorems_1_1_1_2

***

Source: [[adamczewski_bell_smertnig_2023_height_gap/_index|Adamczewski–Bell–Smertnig (2023)]],
pp. 2526–2528, especially Theorems 1.1–1.2 and Section 1.1.2.
Read status: **claims checked**; proofs not verified.

Let $f(z)=\sum_{n\ge0}a_nz^n\in\overline{\mathbb Q}[\![z]\!]$ satisfy a Mahler
equation for some integer $k\ge2$:

$$
\sum_{i=0}^{d}p_i(z)f(z^{k^i})=0,\qquad
p_i\in\overline{\mathbb Q}[z],\quad p_0p_d\ne0.
$$

Write $h$ for logarithmic absolute Weil height. For coprime integers $u,v$
with $v\ne0$, $h(u/v)=\log\max(|u|,|v|)$; this is not merely the logarithm of
one chosen absolute value.

**Theorem 1.1.** One of the following alternatives holds:

$$
\begin{split}
h(a_n)&\in O\cap\Omega(n),\\
h(a_n)&\in O\cap\Omega((\log n)^2),\\
h(a_n)&\in O\cap\Omega(\log n),\\
h(a_n)&\in O\cap\Omega(\log\log n),\\
h(a_n)&\in O(1).
\end{split}
$$

Here the source defines $x_n\in\Omega(y_n)$ as $x_n\notin o(y_n)$: some
positive constant $c$ satisfies $x_n>cy_n$ for infinitely many $n$.
It does **not** assert an eventual lower bound, or a uniform two-sided
asymptotic estimate.

**Theorem 1.2.** For a fixed $k$-Mahler series as above:

- $f$ is $k$-automatic if and only if $h(a_n)\in O(1)$, equivalently the
  coefficient sequence takes only finitely many values.
- $f$ is $k$-regular if and only if $h(a_n)\in O(\log n)$.

Automatic means the $k$-kernel of the coefficient sequence is finite;
regular means its span over the coefficient field is finite dimensional
(Section 3.2 and Definition 3.3, pp. 2533–2534). The $k$-kernel consists
of subsequences $(a_{k^en+r})_{n\ge0}$ for $e\ge0$ and $0\le r<k^e$.

The assumption of a Mahler equation is essential to both statements.
A bounded sequence alone need not be automatic. These results classify
coefficients; they do not directly classify a value of $f$ or a Collatz seed.
The paper develops structural characterizations behind the five cases;
those arguments have not been audited here.
