---
name: research/record_depth_duality/escaping_images/residue_fast
desc: "Canonical signed endpoints, density-matched FAST, and the precise failures of separate run and full-period image estimates."
tags: []
sources: []
created: 2026-10-28T08:50:00Z
updated: 2026-10-28T08:50:00Z
---

# research/record_depth_duality/escaping_images/residue_fast

***

The [[research/record_depth_duality/escaping_images/_index|full consumer]]
needs a FAST theorem at the depth coefficient actually supplied by
pressure. Put $L=\log_2 3$, $\alpha=L-1$.
[[theory/models_computation/L9551_distinct_residue_fast/_index|L9551]]
gives an exact sufficient source-floor hypothesis. It remains open at
the required density; the following reductions do not establish it.

## Canonical endpoints retain their actual representative

Each parity word of length $m$ determines one class modulo $2^m$.
Inductively the two lifts of a class have next-step images differing
by an odd power of three, hence opposite next parities. Thus a positive
source below $2^m$ is the canonical representative of its own word.
[[theory/models_computation/L9547_canonical_signed_endpoints/_index|L9547]]
identifies its actual endpoint by signed reflection:

$$ (T_a^c)^m(x)=a^k-(T_a^{-c})^m(2^m-x),\qquad 0<(T_a^c)^m(x)<a^k. $$

The notation denotes $m$ iterations. No record condition or additional
bound on $m/\log x$ is needed. The endpoint is the least residue of
the exact signed affine correction modulo $a^k$. This is an identity,
not a lower bound on the original source.

A uniform source floor on all canonical paths with a strict maximum at
their endpoint would already preclude arbitrarily late records of any
fixed start. It is a sufficient strengthening of boundedness, not a
certified easier keystone. Likewise, for $C\ge1$, a logarithmic depth
bound can be tested on canonical paths: a violating path of length
$m>C\log_2y$ already has source $x<y<2^m$. Any restriction to
divergent endpoints must be retained on both formulations.

## Density still has to match

Write $\mathrm{LR}_{\rm dist}(p,\beta)$ for the eventual assertion
that a canonical positive source of a distinct $m$-step path with at
least $pm$ odd inputs is at least $2^{\beta m}$. The implication
to FAST requires

$$\beta>0,\qquad p<\frac{1+1/C}{L}.$$

For $p>1/L$ this only covers $C<1/(pL-1)$. A theorem at $p=3/4$,
for example, cannot supply $C=43$. One needs densities approaching
$1/L$ from above to obtain all finite depth constants by this route.

The native $3x-1$ cycle $5,7,10$ refutes a blanket source floor
without distinctness whenever $p\le2/3$. It is canonical at every
length $3j$ and its source stays five. Distinctness repairs that
particular control failure without proving the positive-map floor.
For $5x+1$ the multiplier and required density change; the plus-three
choice $p=16/25$ cannot match $C=43$ for multiplier five.

## Separate odd-run budgets do not give a positive floor exponent

Set $z=x+1$. An odd shortcut step sends $z$ exactly to $3z/2$;
an even step sends it to $(z+1)/2\le z$. A run of $j$ odd steps
therefore requires $2^j\mid z$ at its start. Let
$b=\log_2(x_0+1)$, with $e$ even steps and $k$ odd steps in a prefix.
Decompose it into $e+1$ possibly empty odd runs. If $K_i$ is the
number of odd steps before run $i$, its initial log height is at most
$b+\alpha K_i$, so

$$K_{i+1}\le L K_i+b,\qquad
k\le b\frac{L^{e+1}-1}{\alpha}.$$

This is a valid positive-integer inequality. At $e=(1-p)m$ for a
fixed $p<1$, the resulting lower bound on $b$ decays exponentially
and cannot give $x_0\ge2^{\beta m}$ with $\beta>0$.
The native reset congruences must be paid jointly. A bound such as
$k\le Ke+B\log_2(x_0+1)$ with $K/(1+K)<p$ would provide a
new sufficient input, but is not proved by the separate-run estimates.
The local valuation counterexamples in
[[theory/models_computation/L9544_local_record_potential_obstruction/_index|L9544]]
remain necessary tests of such a proposed joint budget.

## Full-period image compression also has a first-scale barrier

For a plus-three word of length $m$ with $k$ odd positions
$0\le t_0<\cdots<t_{k-1}<m$, its correction is
$C=\sum_{j=0}^{k-1}3^{k-1-j}2^{t_j}$. Since $t_j\le m-k+j$,

$$0\le C\le2^{m-k}(3^k-2^k).$$

If two canonical sources have the same $k$ and endpoint, their
difference is less than $2^{m-k}$. Thus such a fiber has at most
$2^{m-k}$ sources. The $\binom mk$ words with odd count $k$
give

$$|\{(k,T^m(x)):0\le x<2^m\}|\ge
\sum_{k=0}^m\frac{\binom mk}{2^{m-k}}=(3/2)^m.$$

The full endpoint image, including source zero, consequently has at
least $(3/2)^m/(m+1)$ values. The positive-source image has at least
that quantity minus one. Logarithmic compression at exactly the first
bit-length scale is impossible; a larger multiple of $\log Y$ is
not ruled out. This elementary bound applies to unpruned full-period
images, not automatically to the escaping images.

## Power cuts still require a uniform strict margin

The [[theory/models_computation/L9542_record_power_cut/_index|record power-cut
criterion]] is an alternative matching FAST supplier. For a distinct
boundary path of length $\ell$ from $r$ to $y$ with $k$ odd inputs,
the uniform harmonic correction gives

$$\log_2(y/r)\le kL-\ell+\log_2(\ell+1).$$

Indeed the logarithmic correction is at most
$\sum_{x\text{ odd on the path}}\log_2(1+1/(3x))$;
distinct positive inputs allow the upper bound
$\sum_{j=1}^{\ell}\log_2(1+1/j)=\log_2(\ell+1)$.
A large boundary source alone does not imply all its intermediate
values are large. At $r\le y^\theta$ this yields

$$\log_2r\le\frac{\theta}{1-\theta}
\bigl(kL-\ell+\log_2(\ell+1)\bigr).$$

A suitable uniform density-sensitive source floor could exclude
$k/\ell\ge p'>1/L$ and give any passage coefficient
$C'<1/(p'L-1)$, with strict room for the error and finite threshold.
The limiting equality is not a uniform margin. The needed source
floor is still open.

An exact finite square-root-cut witness starts at
1980976057694848447. Its boundary source at time two is
4457196129813409007; the endpoint at time 399 is
32012333661096566765082938647132369010, giving 397 passage steps.
Its integer square root is 5657944296393926744. This finite fast
passage does not refute an eventual cutoff or the discounted kernel,
whose source weight can pay a large original start.
