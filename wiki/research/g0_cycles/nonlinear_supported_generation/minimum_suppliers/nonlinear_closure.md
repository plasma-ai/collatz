---
name: research/g0_cycles/nonlinear_supported_generation/minimum_suppliers/nonlinear_closure
desc: "Finite universal rational covers are affine; polynomial degree bounds conductor change, and positive formal targets still require literal words."
tags: []
sources: []
created: 2026-10-29T09:52:27Z
updated: 2026-10-29T13:44:39Z
---

# research/g0_cycles/nonlinear_supported_generation/minimum_suppliers/nonlinear_closure

***

These are author-recorded arguments about exact functional identities. The
universal ordinary source selector remains open. Pointwise identities on one
source are outside the rational-functional hypotheses.

## Closed rational identities and clock balance

[[theory/g0_cycles/nonlinear_supported_generation/L9102_rational_word_intertwiner/_index|L9102 supplies the closed-word rational-intertwiner classification]].
For nonempty source and target words with clocks $(n,A)$ and $(N,B)$,
let $q=C_u/D_u$ and $r=C_v/D_v$ be their fixed points. A nonconstant rational
function satisfying $FT_u=T_vF$ must be

$$
F(x)=a(x-q)^e+r,\qquad e\in\mathbb Z_{>0},\qquad N=en,\quad B=eA.
$$

For completeness, center the identity to obtain $G(\alpha z)=\beta G(z)$,
where $\alpha=3^n/2^A$ and $\beta=3^N/2^B$. A finite nonzero pole would
have an infinite orbit under multiplication by $\alpha$, so $G$ is a
Laurent polynomial. Distinct powers of positive $\alpha\ne1$ cannot agree;
only one monomial remains. The 3- and 2-valuations then force the displayed
clocks and positive degree. Composing a closed state path gives this same
classification at its initial state. This is an application of L9102, not
a separate general classification or a new claim of standing.

A nonlinear literal example is available. Put $Q=11114$ and

$$
V=(1,1,1,3,1,1,1,1,1,2,1,2,1,2,5).
$$

The polynomial

$$
F(x)=\frac{13x^2-422x+3465}{4}
=\frac{13}{4}(x-211/13)^2+131/13
$$

satisfies $FT_{Q^3}=T_{V^2}F$. The source clocks are $(15,24)$ and target
clocks $(30,48)$. Its coefficients are free and both words are literal.
It has $F(17)=12$ and $F(x)<x$ precisely for $15<x<231/13$, so it supplies
no uniform dip on the whole ray $x\ge17$. Its source fixed point is not
an ordinary integer. The evidence checks every polynomial coefficient.

## A finite universal rational-state cover must be affine

Let finitely many nonconstant rational functions be state maps. Suppose
every state can read either of two source affine blocks $P,Q$, whose
positive slopes differ from 1 and whose fixed points $q_P,q_Q$ are
distinct. Every accepted edge is a functional identity
$T_vF_s=F_tT_u$, with a literal affine target map.

Take the finite union $S$ of all finite poles and finite derivative zeros
of all state functions. The edge identity transports both sets by $T_u$.
Universal availability from every state gives $T_P(S)\subseteq S$ and
$T_Q(S)\subseteq S$. If $S$ were nonempty, injectivity would make each
map a permutation of $S$. A positive affine map of slope different from
1 has only its fixed point as a finite periodic point. Thus $S$ would lie
in both $\{q_P\}$ and $\{q_Q\}$, which is impossible.

Consequently $S$ is empty. No finite poles makes each rational function a
polynomial, and no derivative zeros makes it affine. This obstruction
does not depend on coefficient bounds or degree bounds.

The conclusion also holds with any fixed finite future window $W$ and
arbitrary continuations thereafter. An exceptional point at the initial
state would have to be sent by $T_W$ to $q_P$ under the continuation
$P^\infty$, and to $q_Q$ under $Q^\infty$, to remain in the finite union
of state exceptional points. These conditions disagree.

The universal quantifier is essential. The argument includes continuations
which need not be positive integer cycles. It does not apply to one
selected cyclic source, an infinite family of states, a restricted language
excluding the two continuations, or identities only at selected points.

## Polynomial degree pays for denominator growth

Assume additionally that $F\in\mathbb Z[1/6][x]$ in the centered form
above. Let $d$ be the reduced denominator of $q$. For a prime $p>3$ with
$t=v_p(d)>0$, the coefficient of $x$ is $ea(-q)^{e-1}$. Its integrality
at $p$ forces

$$
v_p(a)\ge(e-1)t-v_p(e).
$$

The constant coefficient $a(-q)^e+r$ is also integral at $p$, hence

$$
v_p(r)\ge-t-v_p(e).
$$

A prime not dividing $d$ cannot enter the denominator of $F(q)$ by
polynomial evaluation. The target reduced denominator therefore divides
$d\prod_{p\mid d}p^{v_p(e)}$. In particular, a denominator-five source
cannot acquire a larger 5-part under a free polynomial functional transfer
unless the degree is divisible by 5. This necessary bound does not
construct a literal word.

## A quintic with paid conductor and nonliteral target

The native $3x+5$ cycle with minimum 187 has word

$$
u=(1,1,1,1,1,2,1,1,2,1,2,3,2,1,1,1,5)
$$

and normalized fixed point $q=187/5$. Put $r=501/25$ and

$$
F(x)=2250(x-187/5)^5+501/25.
$$

Every coefficient is an integer and $17<r<q$. Let
$D=2^{135}-3^{85}$ and $C=501D/25$. The number $D$ is divisible by 25;
the formal carry $C$ is a positive integer. Coefficient arithmetic gives

$$
FT_u=\left[\frac{3^{85}x+C}{2^{135}}\right]F.
$$

The putative target nevertheless has no literal 85-letter word of sum
135. The carry recurrence forces the prefix $3,1,1,7$. The remaining
clocks are $(81,123)$, and the remaining carry is

$$
17994177457301093966708510431718889591<3^{80}.
$$

Every literal 81-letter carry contains $3^{80}$ as its first positive
summand. Equivalently, native $3x+25$ from 501 follows

$$
501,191,299,461,11,29,7,23,47,83,137,109,11,\ldots
$$

with preperiod four and period eight. This example passes coefficient
integrality, positivity, integer formal carry, degree-paid conductor and
both clocks, but fails literalness. It is a native control, not an ordinary
source counterexample.

## Exact same-clock minima, without a period cutoff

For native $3x+5$, the cycle through 187 is the least-minimum cycle of
clock ratio $27/17$. To certify this, follow every smaller positive odd
candidate until it descends below itself, returns to itself, or repeats a
different state. No smaller candidate is unresolved. This excludes smaller
cycles of arbitrary period, not just words up to a chosen length. Its
normalized minimum $187/5=37.4$ exceeds 17, so an offset-uniform same-clock
descent based only on $m\ge17d$ is false. The example does not have the
least minimum across other clock ratios, and is not ordinary at $d=1$.

The same certification gives these minimum values:

| Offset | Clock ratio | Least minimum at that ratio |
|---|---|---|
| 25 | 27/17 | 935 |
| 125 | 27/17 | 4675 |
| 625 | 27/17 | 23375 |
| 13 | 8/5 | 131 |
| 169 | 8/5 | 1703 |
| 2197 | 8/5 | 22139 |
| 28561 | 8/5 | 287807 |

All entries have exact terminating smaller-start certificates. The native
625 endpoint also excludes every denominator dividing 625 by scaling.
Thus a descending free polynomial transfer from the normalized cycle
through $187/5$ must have degree divisible by 625. Likewise the native
28561 endpoint forces degree divisible by 2197 for a descent from the
normalized cycle through $131/13$ at ratio $8/5$. Both statements allow
arbitrary repetition of the source period. Neither excludes larger degree
or proves an ordinary source selector.

## Integer-valued polynomials and the remaining distinction

Allowing odd-prime coefficient denominators while demanding integer values
on every integer does not remove the functional obstruction at an actual
ordinary source. If its integer fixed point is $m$, the centered form is
$F(x)=a(x-m)^e+r$. Global integer-valuedness gives $r=F(m)\in\mathbb Z$
and $a=F(m+1)-F(m)\in\mathbb Z$. The polynomial already has integer
coefficients.

As a concrete test, $\binom{x}{5}$ cannot be a centered fifth power plus
a constant. Its $x^4$ coefficient forces center 2, but the $x^3$
coefficient is $35/120$, whereas that center requires $40/120$.
Functions integer-valued only on selected source states, and pointwise
nonlinear identities, remain outside this statement.

## Verification record

All arguments are author-recorded, with no independent whole-statement
review. L9102 is the identified premise for the centered form. The shared
[evidence](evidence/_index.md) checks the literal quadratic identity,
the complete quintic identity and failed carry, and the decisive native
minimum certificates. Native cycles of other signs and multipliers are
controls, not ordinary integer sources. Nothing here pays frozen target
support or proves L526.

The [[theory/g0_cycles/nonlinear_supported_generation/L12424_sharp_polynomial_conductor/_index|sharp coefficient theorem]] proves sufficiency of the degree/conductor bound. The [[research/g0_cycles/nonlinear_supported_generation/minimum_suppliers/conductor_selection/nonlinear_lifts|literal degree-25 native lift]] escapes an affine denominator minimum; ordinary forcing and frozen support remain separate.
