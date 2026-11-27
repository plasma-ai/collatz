---
name: research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/adaptive_contacts/transport/controls
desc: "Exact limits of certificate-price comparison, generic continuation, finite geometry and rational-shadow alternatives to selected original-source price."
created: 2026-10-29T12:10:00Z
updated: 2026-10-29T12:10:00Z
---

# research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/adaptive_contacts/transport/controls

These author arguments test possible inputs to the
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/adaptive_contacts/transport/_index|cofinal original-image price supplier]].
They do not refute L527 or produce an ordinary integer H1 source.
Their exact finite tests are included in the
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/adaptive_contacts/transport/evidence/_index|portable replay]].

## A certificate still owes its selected price

Let $K$ be a contact lattice, $\phi:K\to\mathbb Z$ its actual evaluation,
$\phi(K)=g\mathbb Z\ne0$, and
$\chi:K\to\mathbb Z/q$ a homomorphism killing $\ker\phi$.
Then $K/\ker\phi\simeq g\mathbb Z$, so

$$
\chi(v)=c\phi(v)/g\bmod q.
$$

This factorization gives an upper bound on the distance of its dual coset,
$\delta_\chi\le |c|\|\phi\|_*/(qg)$ for $0\le c<q$.
Every $\chi$-escape is a $\phi$-escape. It does **not** imply an upper
comparison of their cheapest escape norms within a factor depending on $q$.
For

$$
K=\mathbb Z^2,\quad \|(x,y)\|=|x|+M|y|,\quad
\phi(x,y)=2^N(qx+y),\quad \chi(x,y)=y\bmod q,
$$

all the hypotheses hold, but the two minima are respectively 1 and $M$.
Fixing $q=3$ and letting $M$ grow disproves any such comparison.
This is an abstract lattice counterexample, not a literal-source example.

A unique smallest valuation in the complete residual tail is a valid
nonvanishing certificate. A finite tail calculation is conclusive only if
its minimum lies below the first unchecked index. The rule is not itself
a linear character: a fixed-row character also needs the other-row
content bounds. Rational-root divisibility and a valid top-degree
congruence likewise prove escape only when their own hypotheses hold.
Five independent original degree-four polynomials cannot all have $C$ as a
root; five independent contact coefficient vectors need not have independent
original images.

The repair is a bound for the **specified** character coset or primitive
jet class. Neither a short vector somewhere in the whole dual lattice nor
the valid factorization supplies that bound.

## Formal H1 does not supply generic analytic continuation

For a binary word let $d_t$ be the remaining odd-run depth, $O_t$ the
preceding odd count, and $B_t=3d_t-2t$. Present domination means
$B_t=\max_{u\ge t}B_u$, ties included.
Set $m_3=J_3=0$ and, for $j\ge4$,

$$
m_j=j^2,\quad J_j=\lfloor j^2/4\rfloor,\quad
d_j=m_j-m_{j-1},\quad r_j=J_j-J_{j-1}.
$$

The word $O^{d_4}E^{r_4}O^{d_5}E^{r_5}\cdots$ has only the following
nonzero even-letter coefficients:

$$
c_{m_j}=2^{J_j}-2^{J_{j-1}}.
$$

Here $d_4=16,r_4=4$, and $d_j=2j-1,r_j=\lfloor j/2\rfloor$ thereafter.
At the $j$th odd-run start, $t_j=m_{j-1}+J_{j-1}$ and the anchor score is
$B_j=3d_j-2t_j$. These scores decrease to $-\infty$:
the first difference is negative directly, and for $j\ge5$ it is
$6-2d_j-2r_j<0$.
Every intervening even time has score at most $-2(t_j+d_j)$, below the
next anchor because $3d_{j+1}-2r_j>0$.
Within a run the score drops by five per step. A present-dominated time
therefore has remaining depth at least
$(3d_{j+1}-2r_j)/5>j$ for all $j\ge5$. Future maxima are attained,
and all sufficiently late present-dominated depths tend to infinity.

One fixed all-time real bank is $2^{16}$:

$$
2^{t+d_t}\le2^{16}3^{O_t}.
$$

The first anchor is equality. At later anchors $\log_2 3>3/2$ gives
$t_j+d_j-(\log_2 3)m_{j-1}
\le2j-1-(j-1)^2/4\le5$.
The excess decreases during each odd run; in an even block it is bounded
by the endpoint excess
$(1+1/4-\log_2 3)m_j<0$.
The positive real source converges, since
$c_l(2/3)^l\le(2^{1/4}2/3)^l$.
The even count per odd index tends to $1/4$, with unfinished blocks of
length $O(\sqrt l)$, and the odd density is $4/5$.

Nevertheless $F$ has a natural boundary at $|z|=2^{-1/4}$.
For $f(w)=F(2^{-1/4}w)=\sum a_lw^l$, the coefficients are bounded by
one, vanish except at $l=j^2$, and the nonzero entries lie between
$1/4$ and one. Choose a subsequence along which $a_{j^2}\to b>0$.
Because the gaps on both sides tend to infinity, the two-sided translated
coefficient limit is $b$ at zero and zero everywhere else.

Here is the bounded-coefficient right-limit argument needed for this
particular example. If $f$ continued across an arc, write the translated
positive and negative tails at index $M$ as $f_+^M$ and $f_-^M$.
On an annular sector crossing the arc,
$f_+^M+f_-^M=w^{-M}f$.
Inside the circle the geometric bound is $|f_+^M|\le(1-|w|)^{-1}$;
outside it, $|f_-^M|\le(|w|-1)^{-1}$ and $|w^{-M}f|\le|f|$.
Multiply by $(w-w_1)(w-w_2)$, where $w_1,w_2$ are the unit-circle
intersections of the sector's boundary rays. This cancels the possible
boundary blowups on those rays. The inner and outer arcs are uniformly
bounded, so the maximum principle bounds the product throughout the sector.
Away from the two boundary zeros the positive tails form a normal family
across the arc. Along the chosen subsequence their interior limit is $b$.
Outside the circle the negative tails tend to zero, and $w^{-M}f\to0$,
so the same analytic limit must vanish there. This contradiction excludes
continuation across every arc. This is the elementary consequence of the
[[../library/breuer_simon_2011_natural_boundaries/_index|bounded-coefficient right-limit method]]
used here; its stronger boundary conclusions are not consumed.

Thus $F(2u/3)$ has a natural boundary at
$|u|=3/(2\cdot2^{1/4})$. So does
$(S_\infty-F(2u/3))/(1-u)$, the real tail-generating function.
Generic slit continuation is therefore not supplied by H1, a fixed real
depth bank, a bounded positive source and a convergent even-count ratio.
An actual-integer-specific continuation theorem remains a different open
input. This example is **not** in the critical-density subclass.

The finite replay checks every one of the 1361 letters in thirty blocks,
the bank, anchor comparisons and exact fourth-power spike bounds. The
infinite conclusions follow from the argument above, not those finite tests.
The corresponding disc-radius bookkeeping in general is

$$
R_\infty R_2
=2^{\liminf_{\mathrm{support}}E_l/l-
      \limsup_{\mathrm{support}}(E_l+r_l)/l}\le1.
$$

This blocks only the stated disc-product shortcut, not every adelic method.

## What finite geometry can decide

The critical H1 control uses the all-$100$ member of
[[theory/g1_tower/L3354_critical_density_h1_sources/_index|L3354's formal critical-density family]].
A bounded-depth comparison uses $\beta=\log_2 3-1$ and

$$
E_k=\max\left(0,\max_{1\le j\le k}
\{\lfloor\beta j\rfloor-4\lfloor\log_2((j+64)/64)\rfloor\}\right),
\qquad c_k=2^{E_{k+1}}-2^{E_k}.
$$

The running maximum has increments zero or one and
$E_k=\beta k-4\log_2(k+64)+O(1)$, hence bounded positive real source.
For the latter asymptotic, the raw expression differs from
$\beta k-4\log_2(k+64)+24$ by a bounded amount; that smooth function is
increasing for $k\ge0$, because $\beta>1/2$ and
$4/(64\log 2)<1/2$.
The running-maximum deficit from its current raw value is strictly below five.
Across sixteen indices the raw value increases by at least five:
$16\beta>9$ and the logarithmic floor increases by at most one.
Consequently every interval of seventeen indices contains an increase;
odd-run depth is bounded. This word is not H1, despite its critical density.

At bands $b_0=n-1$, $b_j=n-2$ for $j>0$, and $N=2n-2$,
the exact finite images are:

| $n,N$ | Formal source | Kernel rank | Image rank | Positive binary Smith exponents |
| --- | --- | --- | --- | --- |
| 10,18 | Critical H1 | 32 | 4 | Not full rank |
| 10,18 | Bounded depth | 28 | 5 | 23 |
| 20,38 | Critical H1 | 58 | 5 | 78 |
| 20,38 | Bounded depth | 58 | 5 | 49 |
| 40,78 | Critical H1 | 118 | 5 | 158 |
| 40,78 | Bounded depth | 118 | 5 | 104 |

Thus finite contact geometry can reflect the different prefixes. It does
not provide the needed selected-character distance. Conversely, either
infinite continuation can follow one prescribed finite prefix. The
coefficient matrices at a cut inside that common prefix are identical.
The replay checks all rows for common prefixes at $N=20,40,80$.
A finite-prefix detector of an infinite H1 property is not a substitute for
a cofinal bound along one fixed source.

## Rational shadows and the failed two-place estimate

For a complete prefix of $T$ letters put
$\theta=-F_{\rm prefix}(2/3)\bmod2^T$.
Any rational source $a/b$ with odd $b$ satisfies
$a=\theta b\bmod2^T$. Let $H=2^{\lfloor0.29O\rfloor}$ and use the lattice
generated by $(2^T,0)$ and $(\theta,1)$.
When $2H^2<2^T$, Gauss reduction decides the entire box
$|a|,|b|\le H$: if a candidate exists, it and a shortest vector have
length at most $\sqrt2H$, whereas two independent lattice vectors have
determinant at least $2^T$. All candidates must therefore be multiples
of that shortest vector; its coordinates and denominator parity settle
existence.

For completed all-$100$ critical H1 stages, the exact boxes
$(T,O,\log_2H)=(121,80,23),(249,164,47),(384,252,73),(525,344,99)$
contain no such fraction. Seed seven at $T=64,128$ gives the same shortest
vector $(8,1)$. These exhaustive finite tests prove no asymptotic
absence and construct no cofinally small H1 shadows. The phase of the
source lattice remains uncontrolled.

A separate two-place determinant attempt with four independent cubic
quotients would, under its triangle estimates, require

$$
\lambda^{N-D}>3^{4D}P^4
\quad\text{up to fixed or subexponential factors}.
$$

Any nonzero integral coefficient vector has weighted size
$P\ge(2/3)^D$. With $N\le3D$ the displayed sufficient criterion therefore
requires $\lambda\ge4$ at exponential scale; with no exponential saving in $P$
it needs $\lambda\ge9$. But infinitely many nonzero integral $F$ coefficients
give radius at most $3/2$ for $F(2u/3)$.
This defeats that particular triangle estimate. It does not rule out
a stronger signed original-image estimate or every two-place argument.
