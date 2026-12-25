---
name: theory/models_computation/tao_power_rate/L15048_essential_norms_of_syracuse_powers/_proof
desc: |
  Minkowski on each residue gives the upper estimate. A normalized
  sum of characters almost invariant under integer translations
  and doubling supplies the reverse estimate against every compact map.
tags: []
sources: []
created: 2026-12-24T21:53:40Z
updated: 2026-12-24T21:53:40Z
---

# theory/models_computation/tao_power_rate/L15048_essential_norms_of_syracuse_powers/_proof

***

For [[theory/models_computation/tao_power_rate/L15048_essential_norms_of_syracuse_powers/_index|L15048]], write $R_n=T^n1$.
Substitution on each branch shows $\int Tf=\int f$ and
identifies $R_n$ with the residue densities of L13779.

## Residue classes

A word $w=(g_1,\ldots,g_n)$ with partial sums $s_i$ gives
$Y_w=\sum_{i=1}^n3^{i-1}2^{-s_i}$ and total $s=s_n$.
Its forward image is $Y_w+3^n 2^{-s}x$.
For $0\le r<3^n$ write the output as $r+3^n x$. Then
$$
 T^n f(r+3^n x)=
 \sum_{w:\ Y_w\equiv r\bmod3^n}3^n2^{-s}
 f(2^s x+c_w),\qquad c_w=2^s(r-Y_w)/3^n\in\mathbb Z .
$$
The numerator defining $c_w$ is integral and divisible by
$3^n$. The weights sum to $R_n(r)$, and each argument
preserves Haar probability in $x$. Minkowski on each class
followed by averaging their $p$-th powers gives
$\|T^n f\|_p\le\|R_n\|_p\|f\|_p$.

## A sequence escaping compact corrections

For $e(t)=\exp(2\pi i t)$ put
$$
 H_N(x)=\sum_{j=0}^{N-1}e(2^j x/3^N),\qquad
 h_N=H_N/\|H_N\|_p,
$$
using the residue of $x$ modulo $3^N$ in the character.
Orthogonality gives $\|H_N\|_2^2=N$ and
$\|H_N\|_4^4=2N^2-N$. Indeed the pair sums of powers of two
are below $3^N$ and determine the unordered pair, including
a repeated summand. Hölder gives
$\|H_N\|_p\ge\|H_N\|_1\ge\sqrt{N/2}$.
Each frequency is a ternary unit. Hence $h_N$ has mean zero
on every class modulo $3^{N-1}$. The sequence is weakly null
by density of locally constant functions in the dual $L^{p/(p-1)}$.

For fixed nonnegative $s$ and integer $c$, translating the input
of $H_N$ by $c$ changes it uniformly by at most
$2\pi |c|(2/3)^N$. Dilating by $2^s$ costs at most $2s$
by cancellation of the common terms. After normalization,
$h_N(2^s x+c)-h_N(x)$ therefore tends to zero in $L^p$.
Use this for each fixed word, dominating the normalized norm
of each difference by 2. The weights on each class are
summable. Hence
$$
 \|T^n h_N(r+3^n x)-R_n(r)h_N(x)\|_{L^p(dx)}\longrightarrow0 .
$$
Average over the finitely many classes. Every compact operator
on the full space or its closed mean-zero subspace takes $h_N$
to zero in norm. Thus the essential norm in either case is at
least $\|R_n\|_p$, proving both equalities.

Finally take $n$-th roots and use the spectral radius formula
in the operator algebra and its quotient by compact operators.
For $p<2$ L13779 gives convergence in $L^p$ to a density of
mass one, at two the squared norms grow linearly, and above two
the $p$-th moments grow as a positive constant times
$(3^{p-1}/(2^p-1))^n$.
