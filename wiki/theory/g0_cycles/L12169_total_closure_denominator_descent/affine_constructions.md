---
name: theory/g0_cycles/L12169_total_closure_denominator_descent/affine_constructions
desc: "The common-coefficient affine family, its local valuation repairs and the partial-graph selection gap beyond total closure."
tags: []
sources: []
created: 2026-10-29T12:15:27Z
updated: 2026-10-29T12:15:27Z
---

# theory/g0_cycles/L12169_total_closure_denominator_descent/affine_constructions

***

The [denominator theorem](_proof.md) restricts total closure. The
constructions here explain the surviving partial-graph question. All
arguments and checks are author-recorded; no ordinary closed source
or general periodic target is constructed.

## Coordinates and uniform affine identities

Use $Z=(251N-16)/3^{21}$ and

$$
z=(\kappa Z+Y)/251=\gamma N+\delta,\qquad
\gamma=\kappa/3^{21},\quad\delta=(Y-16\gamma)/251.
$$

The physical coefficient in L12163 is
$\gamma_0=53\cdot2^{26}/3^{13}$, so its coefficient in the Z
coordinate is $\kappa_0=3^{21}\gamma_0=23335966605312$.
These two coordinate coefficients must not be identified.

Suppose a physical block has slope $3^{n_i}/2^{b_i}$ and a target
word has slope $3^n/2^b$. Equality as affine maps forces

$$
\kappa_{i+1}/\kappa_i=3^{n-n_i}/2^{b-b_i}.
$$

Thus a uniform affine design keeps one coefficient class in
$\mathbb Q^*/\langle2,3\rangle$. Several shifted source coordinates
do not change that conclusion when their affine substitution is an
identity. Equality at one actual source point is weaker and does not
permit coefficient comparison. For example, the ordinary window
$3\longmapsto5$ has exponent one. Define its target by $y=x$ at the
start and $y=5x-20$ at the end. The target values are also 3 and 5,
but the coefficient ratio is 5. This is a finite-window calibration,
not a closed-source counterexample. Pointwise corrections that depend
on the source remain outside the uniform-identity obstruction.

## A family for all large labels

At label $4+r$ the physical Z map is

$$
2^{40+r}Z'=3^{25+r}Z+1296(3^r-2^r).
$$

Let p and s be fixed positive exponent words, of lengths $n_p,n_s$
and clocks $b_p,b_s$. Choose an integer c with
$n_p+n_s+c=25$ and $b_p+b_s+c=40$. For $r+c\ge0$, put
$w=p\mathbin{.}1^{r+c}\mathbin{.}s$. The concatenation identity gives

$$
\rho(w)=3^{r+c+n_s}(\rho(p)+2^{b_p})
       +2^{r+c+b_p}(\rho(s)-3^{n_s}).
$$

For any rational $\kappa$, set

$$
Y_{\rm in}=
\frac{1296\kappa-251\,3^{25-n_p}(\rho(p)+2^{b_p})}{3^{25}},
\qquad
Y_{\rm out}=
\frac{1296\kappa+251\,2^{40-b_s}(\rho(s)-3^{n_s})}{2^{40}}.
$$

Comparing the $3^r$ and $2^r$ coefficients proves the word identity

$$
251\rho(w)=1296\kappa(3^r-2^r)
         +2^{40+r}Y_{\rm out}-3^{25+r}Y_{\rm in}.
$$

This is an affine identity, not yet an ordinary target. For an ordinary
source at label $4+r$, put $Z_\infty=-1296/3^{25}$.
Then $v_2(Z-Z_\infty)=r+4$, and after the prefix,

$$
v_2(z_{\rm after\ p}+1)=v_2(\kappa)+r+4-b_p.
$$

The proposed run of $r+c$ ones requires
$v_2(\kappa)+3\ge b_p+c$. Equality is needed if s starts with an
exponent at least two; any initial ones in s consume further valuation.
The other prefix and suffix valuations still need to hold.

## Exact local repairs

Use L12163's words

$$
\begin{aligned}
p_A&=(1,1,1,1,1,1,2,5,3,1,3,3,2),&
s_A&=(3,1,1,1,2,1,1,1),\\
p_B&=(4,2,1,3,1,1,1,1,1,1,3,2,2),&
s_B&=(1,1,3,2,1,1,1,3),
\end{aligned}
$$

and c=4. At $\kappa_0$ the input/output Y pairs are
$(27781,29287)$ and $(29287,27781)$. At $\kappa_0/5$ and
$\kappa_0/53^2$, the output corrections instead have valuations
$-8$ and $-7$, respectively. Reusing this suffix after arbitrary
odd rescaling therefore fails local oddness.

The coefficients

$$
\kappa_0(1+2^{11}/5),\qquad
\kappa_0(1+2^{11}/53^2)
$$

retain the needed local valuations in the checked range $1\le r\le40$.
The [exact driver](evidence/main.py) constructs positive ordinary local
source pairs from the forward dyadic and inverse $3^{21}$ congruences.
It checks every target exponent, positivity and endpoint equality for
both repaired coefficients and the physical control. These targets are
odd 2-adic rational windows, not closed ordinary targets. The squared
53 denominator avoids cancellation against the factor 53 in $\kappa_0$.

Both repaired output corrections still have a genuine pole at 5 or 53.
Such a correction cannot admit arbitrarily large outgoing labels with
odd successors: the large-label argument in the proof would force its
denominator to be a power of three. This leaves a concrete partial-graph
question: can the actual source order select restricted return paths
from these states and pay the full ordinary target divisor?

## Prime exclusion is only an admission ingredient

For the resonant totals and odd J, the proof excludes a prime p from D
when $\operatorname{ord}_p(3/2)\mid1398020$ and
$\operatorname{ord}_p(2^{40}/3^{25})$ is even. The finite checks give:

| p | Order of 3/2 | Order of 2^40/3^25 |
| ---: | ---: | ---: |
| 5 | 2 | 4 |
| 211 | 5 | 14 |
| 53 | 13 | 52 |
| 4621 | 20 | 154 |
| 79 | 26 | 26 |
| 4057 | 26 | 338 |
| 745181 | 19 | 149036 |
| 555029 | 38 | 555028 |

A closed word's boundary denominator divides D. If all other possible
denominator factors are cleared, these excluded primes cannot survive
in that boundary either. This still requires a periodic target, exact
valuations, positivity and the existing 251 residue condition. The
prime exclusion supplies none of those objects by itself. Total closure
cannot exploit these coefficient poles, by the denominator theorem;
source-conditioned partial graphs remain unclassified.
