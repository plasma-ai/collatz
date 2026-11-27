---
name: theory/g1_tower/L3323_specialized_thue_shift_independence/_proof
desc: |
  Quadratic supports split into collision classes; any nontrivial twisted
  class would make the finite-valued Thue sequence eventually periodic.
created: 2026-10-28T10:00:00Z
updated: 2026-10-28T10:00:00Z
---

# theory/g1_tower/L3323_specialized_thue_shift_independence/_proof

Clear a common rational-function denominator, including any power of $Z$,
so all coefficients and the right-hand side are polynomials. A monomial
$Z^hF_b$ or $Z^h\Theta_b$ has support $2n^2+bn+h$.

If two such supports meet at unbounded indices, their index difference is
bounded. This follows by comparing their equal leading quadratic terms:
the finitely many linear and constant coefficients bound that difference.
For a fixed integer difference $s$, equality becomes a linear equation in
the large index. It has at most one solution unless its linear and constant
terms both vanish. Hence, after finitely many exceptions, the monomial
supports split into disjoint classes labelled by

$$
b\pmod4,\qquad 8h-b^2.
$$

Take a representative $(b_0,h_0)$. A term in its class has unique integer
$s$ with $b=b_0-4s$ and $h=h_0-b_0s+2s^2$. Its source index is $n+s$
at the exponent of the representative's index $n$. For all sufficiently
large $n$ all these indices are nonnegative. Divide the coefficient
equation by $4^n$. It has the form

$$
\sum_s a_s4^s\epsilon_{n+s}+C=0,
$$

where $C$ contains the untwisted contributions. If a twisted polynomial
coefficient is nonzero, some class has $a_s$ not all zero: the class
and $s$ uniquely determine $b,h$, so another monomial cannot cancel
that coefficient before the recurrence is formed.

Subtract consecutive equations. This gives a nontrivial homogeneous
constant-coefficient recurrence: its coefficient Laurent polynomial is
the nonzero polynomial $\sum_s a_s4^sX^s$ multiplied by $X-1$.
Any finite-valued sequence satisfying such an eventual recurrence is
eventually periodic. Shift the first nonzero coefficient to index zero
and solve for the last nonzero term; each finite window uniquely
determines its successor, and there are only finitely many windows.

The sequence $\epsilon$ is not eventually periodic. If $p>0$ were an
eventual period, for all sufficiently large $m$ one would have
$\epsilon_{2^m-p}=\epsilon_{2^m}=-1$. But complementing the $m$ binary
digits of $p-1$ gives

$$
\epsilon_{2^m-p}=(-1)^{m-\operatorname{digit\_sum}(p-1)},
$$

which alternates with $m$. This contradiction forces every twisted
polynomial, and therefore every original $P_b$, to vanish.
