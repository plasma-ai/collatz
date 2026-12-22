---
name: theory/g2_divergence/L14153_natural_boundary_of_an_escaping_orbit/_proof
desc: |
  Normalize the orbit series to radius one. Continuation forces
  periodic parities on a tail, and division by two at each step
  then forces the integer states to repeat.
tags: []
sources: []
created: 2026-12-20T04:42:23Z
updated: 2026-12-20T04:42:23Z
---

# theory/g2_divergence/L14153_natural_boundary_of_an_escaping_orbit/_proof

***

For [[theory/g2_divergence/L14153_natural_boundary_of_an_escaping_orbit/_index|L14153]]
write $y_n=T^nx$ and $e_n=y_n\bmod2$. A repeated value would
make the orbit eventually periodic. Thus the $y_n$ are distinct
positive integers and $y_n\to\infty$. We use the case $\tau=1$
of `lem_boundary_transfer` in
`paper/parts/p05_non_reaching_orbits/natural_boundaries.tex`.
All boundary labels below refer to that file.

## Normalizing the coefficients

Since $Ty+1\le3(y+1)/2$ for $y\ge1$, we have
$1\le y_n\le(3/2)^n(x+1)$. The Cauchy–Hadamard formula gives
$$
       1\le\beta=\limsup_{n\to\infty}y_n^{1/n}\le3/2,\qquad
       r=\beta^{-1}\in[2/3,1].
$$
Set $A_n=y_n/\beta^n$. These numbers are positive with
$\limsup A_n^{1/n}=1$. If $F_x$ extends through a point of
$|z|=r$, the series $F_x(rz)=\sum_{n\ge0}A_nz^n$ extends through
a nonempty open arc $I$ of the unit circle.

The transfer lemma needs ratios asymptotic to
$(k_0^{m_n}/\alpha)^\tau$, where $k_0\ge2$ is integral,
$m_n$ are nonnegative integers, $\alpha>0$ and $\tau=\pm1$.
Take $k_0=3$, $m_n=e_n$, $\alpha=2\beta$ and $\tau=1$. Indeed,
$$
       \frac{A_{n+1}}{A_n}=r_n\left(1+\frac{e_n}{3y_n}\right),
       \qquad r_n=\frac{3^{e_n}}{2\beta}.
$$
The relative error tends to zero. For each fixed $p\ge1$,
iteration of $y_{n+1}=3^{e_n}y_n/2+e_n/2$ gives
$$
     A_{n+p}=A_n\prod_{j=0}^{p-1}r_{n+j}+O_p(\beta^{-n}),
$$
since the affine remainder before rescaling is at most
$\tfrac12\sum_{j<p}(3/2)^j$. When $\beta>1$, a product equal to
one therefore implies $|A_{n+p}-A_n|\le c_p(\beta^{-1})^n$
for some fixed $c_p>0$. When $\beta=1$ the product is $3^h/2^p$
for an integer $0\le h\le p$, so it cannot equal one. This
verifies `natural_boundaries_equality` in both cases.

## Why continuation forces periodic parities

The conclusion of `lem_boundary_transfer` is that $m_n=e_n$
is eventually periodic. Here is the deduction in this case.
For the fixed parameters $3,2\beta,I$, choose $P$ by
`lem_boundary_uniform_period`. This lemma applies to positive
two-sided sequences $B$ of at most polynomial growth with ratios
$3^{m_j}/(2\beta)$ for nonnegative integers $m_j$. If the support
of the distribution $\mu_B=\sum_{j\in\mathbb Z}B_je^{ijt}$ on
$I$ lies among the $P$th roots of unity, the sequence has period
$P$. The series acts on smooth periodic tests as in
`def_boundary_gaps`. The proof of the uniform period uses
`lem_boundary_period` on an arc avoiding those roots, then finite
Fourier inversion and conjugacy of roots of unity.

Put $d_n=A_{n+P}-A_n$. Its series continues through $I$ by
shifting the original series and has radius at least one.
If the radius is greater than one, the $d_n$ decay exponentially.
Summing along each residue class modulo $P$ gives limits of $A_n$
with exponentially small errors. If all limits vanished, we would
have $\limsup A_n^{1/n}<1$. A zero limit would force the preceding
one to vanish since $A_{n+1}/A_n\ge1/(2\beta)$. Thus the limits
are all positive. In each class $r_n$ converges and has only two
possible values, so $e_n$ is eventually constant there.

If the difference series has radius one, `lem_boundary_selection`
gives a subsequence with
$|d_n|^{1/n}\to1$ and $d_{n+j}/|d_n|\to E_j$ for every integer
$j$. Here $|E_j|\le1$, $|E_0|=1$ and the Fourier distribution of
$E$ vanishes on $I$. The product over $P$ steps is eventually
different from one on this subsequence by the verified exponential
estimate. The finitely many other products are bounded away from
one. Hence $A_n+A_{n+P}=O(|d_n|)$ by the ratio formula.
All intermediate terms satisfy this bound by the lower ratio bound.
Telescoping in steps of $P$ and extracting a common subsequence
now gives
$$
 B_j=\lim\frac{A_{n+j}}{|d_n|},\qquad
 0\le B_j\ll1+|j|,\qquad B_{j+P}-B_j=E_j .
$$
Since $\mu_E=(e^{-iPt}-1)\mu_B$ vanishes on $I$, the support of
$\mu_B$ on $I$ is confined to the $P$th roots of unity.
A zero of $B$ would force all earlier entries to
vanish by the lower ratio bound. On an open subarc avoiding the
roots, `lem_boundary_half_line` would then give $B=0$, impossible
since $|B_P-B_0|=1$. Positivity gives the required ratios by
passage to the limit. The uniform period lemma now gives
$B_P=B_0$, the final contradiction in this case.

## From parities to states

Suppose a parity period $p\ge1$ begins at $a$, with $h$ ones per
period. Every such block acts by the same affine map of slope
$3^h/2^p$. Consecutive block differences therefore satisfy
$$
      y_{a+(j+1)p}-y_{a+jp}
        =(3^h/2^p)^j(y_{a+p}-y_a)\qquad(j\ge0).
$$
The left side is integral. Since $3^h$ is odd, $2^{pj}$ divides
$y_{a+p}-y_a$ for every $j$. Thus $y_{a+p}=y_a$, contrary to
distinctness. This excludes continuation through any point.
