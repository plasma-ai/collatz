---
name: theory/g0_cycles/L12169_total_closure_denominator_descent/_proof
desc: "Large-label shadowing and the label-zero identity descend rational coefficients before the retained finite classification."
tags: []
sources: []
created: 2026-10-29T12:15:27Z
updated: 2026-10-29T12:15:27Z
---

# theory/g0_cycles/L12169_total_closure_denominator_descent/_proof

***

Let $g=1004872583$ and use the statement's word numerator. Write the
total-closure identity as

$$
\rho(w)=\gamma2^lg+2^{36+l}\delta'-3^{21+l}\delta.       \tag{1}
$$

All corrections are odd 2-adic rationals. Every positive exponent word
has odd numerator, since only the first summand in its definition is odd.

## Legality and the large-label shadow

A positive exponent word carrying an odd 2-adic start to an odd 2-adic
endpoint must use the exact valuations throughout. At a first mismatch,
too many divisions give negative valuation, which later positive divisions
cannot repair. Too few give an even value; the next division gives negative
valuation, or the final endpoint is even. Both contradict endpoint oddness.

Suppose first that $\gamma\ne0$. At $l=0$, negative $v_2(\gamma)$
would be the unique negative valuation on the right of (1), whereas
the left side is an integer. Valuation zero also fails: the first and
last terms on the right would both be odd, making their sum even.
Thus $v=v_2(\gamma)\ge1$.

For each label choose an integer $N$ satisfying

$$
N\equiv-2^lg\,(3^{21+l})^{-1}\pmod{2^{36+l}},\qquad
N'=\frac{3^{21+l}N+2^lg}{2^{36+l}}\in\mathbb Z.
$$

The residue has $v_2(N)=l$, because $g$ is odd. Put
$z=\gamma N+\delta$ and $z'=\gamma N'+\delta'$.
Both are odd 2-adic rationals, and (1) gives
$2^{36+l}z'=3^{21+l}z+\rho(w)$. The preceding legality argument
therefore applies. As $l$ grows, $v_2(z-\delta)=l+v$ tends to infinity,
so these target words follow every fixed finite nonzero prefix of the
odd orbit of $\delta$. Each word has excess
$\sum_i(e_i-1)=15$, independent of $l$.

An orbit step with $3x+1=0$ is impossible in this shadow: sufficiently
close targets would require arbitrarily many halvings, exceeding the
excess budget. Otherwise every finite prefix has excess at most 15.
If the orbit did not hit $-1$, only finitely many of its exponents could
exceed one. Its eventual exponent-one tail would satisfy
$x+1\mapsto3(x+1)/2$. A finite nonzero valuation of $x+1$ decreases
by one at each such step and eventually prevents another exponent-one
step. Hence the tail must have $x=-1$ after all.

Thus every correction reaches $-1$ after a finite prefix $p$ with
length $o$ and clock $c$. The empty prefix is allowed when
$\delta=-1$. The word equation gives

$$
\delta=-\frac{2^c+\rho(p)}{3^o}\in\mathbb Z[1/3].    \tag{2}
$$

If $\gamma=0$, equation (1) directly gives an exact word from
$\delta$ to $\delta'$. The same bounded-excess argument forces a hit
on $-1$. For a sufficiently long word the successor is therefore $-1$,
so $-1\in S$. But the odd orbit of $-1$ uses only exponent one and
cannot support the label-zero word of length 21 and clock 36. This
rules out $\gamma=0$ and completes the argument for (2).

## Descent of the coefficient

Both corrections in (1) belong to $\mathbb Z[1/3]$. At label zero,

$$
\gamma g=\rho(w)-2^{36}\delta'+3^{21}\delta
\in\mathbb Z[1/3].                                  \tag{3}
$$

Thus the part of the reduced denominator of $\gamma$ coprime to
three divides $g$. If that denominator is coprime to $g$, no prime
other than three remains. Then $\gamma\in\mathbb Z[1/3]$, so
[[theory/g0_cycles/L12163_fixed_coefficient_total_closure/_index|the retained total-closure classification applies]]:

$$
\gamma=\frac{53\cdot2^{26}}{3^{13}},\qquad
-\frac{50264659}{3^{13}},\ -\frac{40698721}{3^{13}}\in S.
$$

This final classification consumes L12163 at its recorded author standing.
The argument through (3) uses no finite enumeration.

## Primes excluded from the resonant conductor

For $R=1398020$, odd $J$, and the retained resonant totals, set

$$
D=2^{40J+Rk}-3^{25J+Rk},\qquad
\theta=2^{40}/3^{25}\pmod p.
$$

If $p\ne2,3$ and $\operatorname{ord}_p(3/2)\mid R$, division by
$3^{25J+Rk}$ shows that $p\mid D$ precisely when $\theta^J=1$.
An even order of $\theta$ therefore excludes $p\mid D$ for odd $J$.
But

$$
2^{40}-3^{25}=251g,
$$

so every prime divisor of $g$ has $\theta=1$, of order one. None
belongs to this excluded-prime class. Allowing coefficient denominators
supported on these primes and on two and three therefore still forces
the descent to $\mathbb Z[1/3]$.

## Scope

The proof uses unbounded outgoing labels at each correction and then a
label-zero transition between two such corrections. A state chosen for
one actual source order need not have those transitions. The result
therefore does not classify partial graphs, varying coefficients or
pointwise source-dependent corrections. It does not exhibit an ordinary
source or disprove ordinary target admission. The shadow fixed point is
$+1$ for $3x-1$ and $-1/3$ for $5x+1$; the local shadow mechanism alone
provides no sign or multiplier separation.
