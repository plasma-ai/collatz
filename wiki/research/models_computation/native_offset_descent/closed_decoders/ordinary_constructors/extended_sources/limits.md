---
name: research/models_computation/native_offset_descent/closed_decoders/ordinary_constructors/extended_sources/limits
title: "Rational scope, polynomial exits and failed state repairs"
desc: "Rational minimum arguments retain their domain; exact counterexamples isolate coefficient, decoder, carry and source-selection gaps."
tags: []
sources: []
created: 2026-10-29T03:30:00Z
updated: 2026-10-29T03:30:00Z
---

# Rational scope, polynomial exits and failed state repairs

***

These limitations concern the stated constructions. None excludes an
ordinary closed source or proves that all possible descents fail.

## What a rational class minimum prohibits

For odd d coprime to six, let $\mathcal C_d$ consist of positive native
rational cycles with $E<2n$ and common reduced denominator dividing d.
Its complete heights lie in $(3/d)\mathbb Z+1$, so every nonempty
class has a least height. There are finitely many distinct orbits below
any height bound because the possible rational labels form a finite set.

At a minimum, a map defined there and returning a positive cycle in
$\mathcal C_d$ cannot strictly lower complete height, regardless of
target type. This is a conditional domain statement. A construction
proved only for ordinary sources need not be defined at that rational
minimum or satisfy its height, positivity or nonterminality hypotheses.
For instance, the word 121213 is outside the literal 12/124, 12/125/126
and 12/123 source alphabets. The valid conclusion is a disjunction:
definedness, denominator inheritance, positive nonterminal output, or
strict full-height descent must fail at the minimum. It does not force
the denominator-inheritance branch to fail for every ordinary supplier.

If all prime factors of d are 1 or 3 modulo eight, the denominator
formula in [[theory/g0_cycles/L375_c1_kernel/_index|L375 for mechanical words]]
shows that such a minimum is nonmechanical. Indeed its reduced mechanical
slope p/q would have exact denominator $2^p-3^q$, with $q<p<2q$;
this is 5 or 7 modulo eight, whereas every divisor of d is 1 or 3.
This additional observation uses L375 at its retained standing. The
elementary minimum and domain argument itself does not depend on it.

The finite graph checker retains the following exact minima, one orbit
in each class at or below the indicated word's own complete height:

| d | Word | d | Word |
|---|---|---|---|
| 11 | 11221133 | 59 | 121213 |
| 73 | 11312133 | 83 | 1113213 |
| 209 | 11312132 | 233 | 12121222 |
| 499 | 1121221213 | 827 | 1121231141313 |
| 1201 | 1221223 | 1753 | 113121221213 |
| 2617 | 121221222 | 2777 | 112221321412 |
| 9097 | 1222122221232 | 10289 | 1212221222 |
| 67033 | 12213122213 | 103427 | 112212212213 |
| 384001 | 12222221223 | 1358857 | 1212221222123 |

A rational label $a/d$ corresponds to the odd integer numerator map
$a\mapsto(3a+d)/2^{v_2(3a+d)}$. Enumerating every positive odd
numerator up to the candidate maximum, then deleting zero-indegree
vertices, leaves exactly the cycles below that height. Numerators with
common factors with d are retained, so divisor-denominator cycles are
included. The filter $E<2n$ is applied only after extracting a cycle.
This certifies all types below the bound, not just the candidate's type.

Eighteen further retained candidate words of lengths fourteen or fifteen
are specified in `assets/root_candidates.json`. Two are not class minima:
$d=116497=97\cdot1201$ and $128507=107\cdot1201$ each contain a
smaller cycle of denominator 1201, word 1221223, height $10756/1201$.
Among the minima reconstructed from this finite list, the largest least
phase is $4379443/186793$ and the largest number m of exponents at
least two is eleven. Thus these fixtures do not certify arbitrarily
high phase floors or an arbitrarily large complexity domain. They do
not justify extending a rational obstruction to ordinary sources.

## Polynomial semiconjugacy does not control new denominator primes

Take $s=121213$, $x_s=217/59$, type $(6,10)$ and conductor 295.
Take $t=(122)^4$, $x_t=23/5$, type $(12,20)$ and conductor
$517135=5\cdot59\cdot1753$. Put

$$
P(x)=\left(x-\frac{217}{59}\right)^2+\frac{23}{5}
=x^2-\frac{434}{59}x+\frac{315508}{17405}.
$$

The two affine word slopes are a and $a^2$, with $a=729/1024$,
and the displayed centers are their fixed points. Hence
$F_tP=PF_s$ identically. Both words have positive native rational
cycles, with complete heights $1736/59$ and $116/5$, respectively.
The target is strictly lower and both source denominator and target
conductor have 59-valuation one. Nevertheless the target denominator
is five, not a divisor of 59. Target conductor valuations at source
primes alone do not prove denominator inheritance.

The missing hypothesis is local integrality outside d. If P maps
$\mathbb Z_p$ into itself for every $p\nmid d$, no new prime can
appear in the target denominator. If additionally
$v_p(D_t)\leq v_p(d)$ for every $p\mid d$, target closure bounds
the remaining powers and the denominator does divide d. Integer
coefficients suffice for the first condition; rational integer-valued
polynomials also suffice by continuity and density of $\mathbb Z$ in
$\mathbb Z_p$. The displayed counterexample fails already at P(0).

## A real algebraic escape, followed by a decoder failure

For a reduced source a/d, an odd prime $p\mid d$, and
$R\equiv a^p\pmod{pd}$, the polynomial

$$
P_R(x)=\frac{(dx-a)^p+R}{pd}
$$

has integer coefficients. The constant coefficient is integral by the
congruence; middle binomial coefficients supply p, and $d^j$ supplies
d; at the leading coefficient $p\mid d$ supplies the remaining p.
Its value at a/d is $R/(pd)$, which can have denominator pd.
For a source of type $(n,E)$, $pd\mid 2^{pE}-3^{pn}$, so
the affine target at this center has integral numerator and satisfies
the degree-p semiconjugacy. This does not produce a positive exponent
word or its complete-height bound.

The exact first lifts fail those two requirements:

| d | Degree | Proposed center | Proposed type | First native production reaching source height, zero based |
|---|---|---|---|---|
| 11 | 11 | $233/121$ | (88,154) | 13 |
| 59 | 59 | $6825/3481$ | (354,590) | 10 |

In each case the unique numerator peeling decoder fails and the native
trace does not return. Complete bounded graph checks also find no
smaller $E<2n$ cycle with denominator dividing $11^h$ for $1\leq h\leq5$,
or $59^h$ for $1\leq h\leq3$. For an integer-valued polynomial
k-lap target at these roots, the only possible denominator prime is
the original one, and LTE gives conductor valuation $1+v_{11}(k)$
or $1+v_{59}(k)$. A strict descent of this design would therefore
require $11^5\mid k$ or $59^3\mid k$, respectively. This is a
scoped root obstruction, not a barrier for ordinary-only constructions.

At an ordinary input represented as $N_s/D$, choose $p\mid D$.
The same algebraic formula forces $R\equiv0\pmod{pD}$ and gives
an integer target center. Choosing that integer with the required
native return and lower full height is the still-missing decoder
obligation. Nonlinear degree alone does not solve it.

## Truncations and carries

Let $c_s=N_s/D\pmod{2^E}$ be the least nonnegative representative,
and $K_s=(Dc_s-N_s)/2^E$. Then

$$
\gcd(K_s,D)=\gcd(N_s,D).
$$

For integral $\lambda$, $H(x)=\lambda(x-N_s/D)+N_t/D$ has
$H(c_s)$ integral exactly when
$N_t+\lambda2^EK_s\equiv0\pmod D$. Some integer $\lambda$
works if and only if $\gcd(N_s,D)\mid N_t$.
Writing $e_s=(c_t-H(c_s))/2^E$ gives the exact identity

$$
K_t=\lambda K_s+De_s.
$$

The target integer criterion is $K_t\equiv0\pmod D$, not
$e_s=0$ without further bounds. Even an ordinary source gives only
$x_s\equiv c_s\pmod{2^E}$ unless a size bound is proved.
If $x_s=c_s$, target integrality gives $e_s\in\mathbb Z$;
replacing this by zero additionally needs a target size bound.
No such universal bounds are supplied here.

## State repairs and their precise failures

For the pairing construction at $\ell=1$, let
$K=3^{70}+2^{111}$ and b be the V slope. A proposed same-H
return on $RV^jR$ has target numerator denominator exactly
$K/\gcd(K,1-b^j)$, interpreting $b^j$ modulo K. In coordinates
centered at $c_V$, R has translation $e=\alpha+(a-1)c_V$,
and the source translation is $e(ab^j+1)$. Here $a=-1\pmod K$
and $(b-1)e$ is a unit modulo K; the V suffix cancels the remaining
power-of-three denominator. The denominator exceeds one for
$j=1,\ldots,8$. This is a necessary numerator condition for these
rows, not a theorem against every odd-run transient repair.

For $A=1^r2$, $B=A(2r+2)$, choosing entry $2^{r+1}$ and exit
$2^{r+2}$ reproduces the successful short design at $r=1$ but
fails at $r=2$: its forced loop numerator is 463 of type (4,10),
which does not decode, and its cut coefficients have denominator
core thirteen. Varying entry and exit gives the two exact longer-run
constructions of L9713. Their direct state join fails because their
slope ratio is $339/409$, outside $2^{\mathbb Z}3^{\mathbb Z}$.
The B-containing return of L9714 is a tested compatible repair;
arbitrary mixed one-run lengths are still open.

For the original 12-based short two-state design, testing every total
five-letter entry/exit word of exponent sum $e+6$, both neutral
anchors -5 and -7, every split, and the forced three-letter loop
gives no strict eventual-height solution at B=123 in the coefficient
ring $\mathbb Z[1/6]$. The same test reproduces e=4,5,6 successes.
It does not cover longer delayed entries or point-dependent states.

## Complexity and finite arithmetic scope

With $m=\#\{j:a_j\geq2\}$, exact module counts give:

| Module | $m_{target}-m_{source}$ |
|---|---|
| L9703, $B^qA^r$ | $q+1$ |
| L9704, mixed B-run then A-run | 1 minus the number of B5 letters |
| L9705, L9706, L9711, L9712 | 0 |
| L9707, each B=123 row | +1 |
| L9708, $A^6$ | 0 |
| L9708, $P_k$ | $-3-6k$ |
| L9708, Q | -7 |

Thus some compatible modules lower complexity while retaining their
proved height bounds. The missing input is a source-forced cyclic parse
with its gates; a known small-complexity base would not itself force
that parse. No literature base is consumed in these constructions.

The exact exceptional scan for $3\leq n\leq150$, $n<E<2n$,
$D=2^E-3^n>1$ has 4625 eligible types and 93235 eligible
$E'<E$ with $2^{E'}>3^n$. It finds neither $D\mid2^E-1$
nor $2^{E+E'}\equiv1\pmod D$. This is finite absence, not an
all-parameter exceptional exclusion or ordinary source forcing.

A separate unit-transfer test starts with each mechanical word for
$20\leq n\leq40$ and the first four positive-conductor exponent
sums, then increases one exponent and decreases a different exponent
while retaining positivity. Among 49426 transfers, 1016 have a
nontrivial reduced denominator with all primes 1 or 3 modulo eight.
The candidates selected for greatest least phase within each type reach
a least phase above 57 and complexity 25, but
their all-type minimality is not established. They cannot extend the
certified minimum-domain thresholds or supply ordinary source coverage.
The retained check reconstructs the exact test rather than reading a
success table. The post-mortem is that enumerating plausible words is
easier than proving a relevant all-type minimum or an ordinary selector.

The [[research/models_computation/native_offset_descent/closed_decoders/ordinary_constructors/extended_sources/evidence/_index|evidence entry point]]
reconstructs the exact witnesses, retained candidate minima, failed
decoders, scoped state tests and finite arithmetic domain. The successful
new constructors remain consistent with every correctly scoped rational
minimum statement above.
