---
name: theory/g1_tower/L10450_weighted_evaluation_factor_removal/_proof
title: Proof of weighted evaluation-factor removal
desc: Complete polynomial division is affordable even at the critical weight, but an integer-root pair can remain.
created: 2026-10-28T20:40:00Z
updated: 2026-10-28T20:40:00Z
---

# Proof of weighted evaluation-factor removal

[[theory/g1_tower/L10450_weighted_evaluation_factor_removal/_index|Claim and scope]]

Write $h(z)=3z-2$ and $\|Q\|_\beta=\max_j|q_j|2^{-\beta j}$.
This continuous norm differs by a factor less than two from the norm
using the integral weights $2^{\lfloor\beta j\rfloor}$.

## Integral division and total multiplicity

If an integer polynomial $Q$ vanishes at $2/3$, its quotient by $h$ is
integral. Indeed, for degree $s$, reduce $3^sQ(2/3)=0$ modulo three
to obtain $3\mid q_s$, remove its leading term by an integral multiple
of $h$, and continue. For $Q=hR$, backward division gives

$$
R_{j-1}=(q_j+2R_j)/3.
$$

Descending induction, using $\beta\geq0$, proves
$2^{\lfloor\beta(j+1)\rfloor}\mid R_j$. Repeating $r$ times gives

$$
2^{\lfloor\beta(j+r)\rfloor}\mid [z^j]\,(Q/h^r).     \tag{1}
$$

Take $r$ to be the full multiplicity of $h$ in $Q$, and let $e$ be the
first nonzero index of $Q/h^r$. Then $q_e=(-2)^r[z^e]\,(Q/h^r)$.
With $H=\log_2\max_j |q_j|/2^{\lfloor\beta j\rfloor}$, (1) implies

$$
H\geq r+\lfloor\beta(e+r)\rfloor-\lfloor\beta e\rfloor
 \geq(1+\beta)r-1.
$$

Thus $r=o(n)$. This estimate pays the whole multiplicity, including
the column weights at a nonzero initial index.

## Quotient height

When $\beta<\log_2(3/2)$, the backward recurrence and its geometric
sum give

$$
\|Q/h\|_\beta\leq
 \frac{2^\beta}{3-2^{1+\beta}}\|Q\|_\beta.
$$

When $\beta>\log_2(3/2)$, use the forward recurrence
$R_j=(3R_{j-1}-q_j)/2$ instead, obtaining

$$
\|Q/h\|_\beta\leq
 \frac{1}{2(1-3/2^{1+\beta})}\|Q\|_\beta.
$$

These fixed constants cost $O_\beta(r)=o(n)$ bits over $r$ divisions.
At the critical weight $2^\beta=3/2$, expand
$h^{-l}=(-2)^{-l}(1-3z/2)^{-l}$. The binomial coefficients and the
triangle inequality give, simultaneously for $1\leq l\leq r$,

$$
\|Q/h^l\|_\beta
 \leq 2^{-l}\binom{n+l}{l}\|Q\|_\beta.              \tag{2}
$$

Since $r=o(n)$, $\log_2\binom{n+r}{r}=o(n)$. In every case all
intermediate quotients have norm $2^{o(n)}$ uniformly. Their stronger
shifted grids in (1) imply the original integral grid as well.

## The entire gap survives division

If $Q(q)=P(q)=0$ at $q=2/3$, divide both polynomials by $h$.
Since $h(0)\ne0$, this preserves the formal order of $QF-P$.
The nontrivial point is that shortness forces $P(q)=0$ whenever
$Q(q)=0$, for all sufficiently large $n$.

Write $Q=hR$ and $t_k=[z^k]\,(RF)$. The cancelled coefficients say

$$
3t_{k-1}-2t_k=0\quad(n<k\leq N),\qquad
t_n=2^{N-n}t_N/3^{N-n}.                             \tag{3}
$$

The profile errors on nonzero coefficients through $N$ are uniformly
bounded by $\varepsilon_n n$ with $\varepsilon_n\to0$; fixed small
indices cause only a bounded error. Shifted integral grids and the
triangle inequality give, for $t_k\ne0$ and $k\leq N$,

$$
v_2(t_k)\geq\beta k-\varepsilon_n n-O(1),\qquad
\log_2|t_k|\leq\beta k+\log_2\|R\|_\beta
 +\varepsilon_n n+O(\log n).
$$

If $t_n\ne0$, (3) implies that its valuation exceeds its ordinary
height by at least

$$
(1+\beta)(N-n)-\log_2\|R\|_\beta
 -2\varepsilon_n n-O(\log n)>0,
$$

which is impossible for a nonzero integer. Hence $t_n=\cdots=t_N=0$,
and $P=h[RF]_{\leq n-1}$. Both polynomials can be divided, with the
entire gap retained. At the next stage replace the cut $n$ by $n-1$.
All intermediate cuts differ by at most $r=o(n)$, the quotient norms
remain uniformly subexponential, and the gap length only increases.
Thus the same argument removes all $r$ factors and proves the claim.

Division is performed on polynomials before evaluation. No numerical
form is divided by $h(2/3)=0$. The source identity and its tail estimate
are applied afresh to the final pair. Evaluating it with the original
degree cap only inserts a common factor $3^r$, which is included when
dividing the evaluated pair by its full gcd.

## Limits of the argument

Without the small-height hypothesis the denominator-only assertion is
false. The finite data $c_k=3^k2^{20-k}$ for $0\leq k\leq20$ and
$Q=3z-2$ give zero coefficients of $QF$ in degrees $1$ through $20$,
but at $n=10$ the numerator is $P=-2^{21}$. Thus $Q(2/3)=0$ and
$P(2/3)\ne0$. This is a finite control, not an asymptotic profile
counterexample to the theorem.

For $F=1/(1-2z)$, take $Q=h^r(1-2z)$ and $P=h^r$.
After removal the pair is $(P^*,Q^*)=(1,1-2z)$, with nonzero evaluations.
At source depth one its primitive integer pair is $(1,-1)$, exactly
rooted at $M=1$. Thus the theorem proves nonzero image, not escape from
an integer source. The factor and divisibility arguments extend to other
odd multipliers; the native source sign and closing margin must still
be checked separately when applying any exclusion argument.
