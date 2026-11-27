---
name: theory/g0_cycles/L12168_rational_reset_admission/_proof
desc: "Symbolic reset identities, whole-conductor denominator admission, and explicit finite prime-order certificates."
tags: []
sources: []
created: 2026-10-29T11:35:00Z
updated: 2026-10-29T11:35:00Z
---

# theory/g0_cycles/L12168_rational_reset_admission/_proof

***

Write $Y_0=27781$, $Y_1=29287$ and
$f_l=16\cdot3^l-81\cdot2^l$. For a positive exponent word w of
length n and total b, let

$$
\rho(w)=\sum_{i=0}^{n-1}3^{n-1-i}2^{w_0+\cdots+w_{i-1}}.
$$

Given a coefficient H, a source block of label l and target state change
$Y\longmapsto Y'$, a word with totals $(21+l,36+l)$ is compatible with
$z=(HZ+Y)/251$ exactly when

$$
251\rho(w)=Hf_l+2^{36+l}Y'-3^{21+l}Y. \tag{1}
$$

Indeed this is obtained by substituting the stated Z recurrence into
$2^{36+l}z'=3^{21+l}z+\rho(w)$.

## Symbolic resets for arbitrary r

The two positive four-words in
[the witness table](evidence/assets/witnesses.json) have totals $(25,40)$
and satisfy (1) for the swaps $Y_0\leftrightarrow Y_1$, independently
of H because $f_4=0$. This assertion needs only their explicit numerator
identities, which the driver checks.

For a non-four block, take the prefixes

$$
p_0=(1,1,1,1,12,1),\qquad p_1=(4,1,6,2,1,3).
$$

Both have length six and clock seventeen, and
$\rho(p_0)-\rho(p_1)=6\cdot3^6$. Append $r+18$ ones and a final
exponent five, obtaining $w_0,w_1$ of totals $(25+r,40+r)$.
Put

$$
A=1689149457835110,\quad B=636724606664704,\quad
q=3^r-2^r,\quad H_r=\frac{A3^r-B2^r}{27q}>0.
$$

Expanding the numerator, using
$\rho(1^k)=3^k-2^k$, gives (1) with $l=4+r$, $Y=Y_i$ and
$Y'=Y_0$. One can check the expansion coefficient by coefficient:

$$
48A=251\cdot3^{19}(\rho(p_0)+2^{17})+3^{25}Y_0,
\qquad 48B=251\cdot2^{36}+2^{40}Y_0.
$$

The prefix difference gives the second identity from the first. This
proves the construction for every r, rather than extrapolating a finite
label test. At four the state map swaps; at $4+r$ it is constant $Y_0$.
Since $m>0$, their cyclic composition is constant and has a fixed state.
Thus the target words concatenate periodically with totals $(t,a)$.

## Admission by the closed conductor

For both Y values, $184A+27Y$ and $184B+27Y$ are divisible by 251.
Writing $Z=184+251k$ therefore shows
$z\in(27q)^{-1}\mathbb Z$. Independently, the closed positive target
word v gives $z=\rho(v)/D$ at its chosen boundary. Since D is prime
to both two and three, $\gcd(D,q)=1$ forces z to be an integer.
The same reasoning holds at every selected boundary.

Every internal phase has a dyadic denominator by forward transport from
an integer boundary and an odd denominator by its rotated closed-word
formula. Hence it is an integer. A positive exponent word has odd
numerator, as does D, so each rotated phase is odd and its prescribed
division exponent is exact. Positivity follows from $D>0$.
Finally $2t-a=10J+rm>0$, so this target is nonfixed: the only positive
ordinary fixed unit cycle is one, with exponent two. Its primitive odd
period is at most t. Leastness is used only after these admission steps.
No height-box constraint has been imposed on v.

Modulo q one has $3^r=2^r$, giving the useful sufficient test

$$
\gcd(D,q)=\gcd(2^{40J}-3^{25J},q). \tag{2}
$$

There is also an exact source-dependent denominator. Every ordinary
cyclic Z boundary is divisible by $3^4$: a non-four incoming block has
$v_3(f_{4+r})=4$, while its other numerator term has valuation at least
$25+r$; each successive four increases the valuation by 25. Define
$C_0=(A-B)/251=4192927693906$. After cancelling 251, the numerator
of z before division by $27q$ is

$$
C_0 3^r Z+q(BZ+27Y)/251. \tag{3}
$$

The last quotient is integral by the source congruence. This identity
also covers q divisible by 251; no inverse of 251 modulo q is used.
The numerator in (3) is divisible by 27. Its residue modulo q is
$2^rC_0Z$, up to a unit after cancelling 27. Consequently

$$
\operatorname{den}(z)=q/\gcd(q,C_0Z). \tag{4}
$$

The recurrence modulo q preserves $q\mid C_0Z$ in both directions,
because its linear coefficient and power-of-two denominator are units
there. Thus admission at one boundary pays every boundary. It is not
proved that every ordinary source satisfies this divisibility condition.

## Thirty separate binary languages

Use instead the smaller prefixes

$$
\widetilde p_0=(4,3,1),\qquad\widetilde p_1=(1,2,5),\qquad
\rho(\widetilde p_0)-\rho(\widetilde p_1)=162.
$$

Append a common suffix of length $r+22$ and clock $r+32$. With
$w_i=\widetilde p_i s$, set

$$
H=\frac{251\rho(w_0)+(3^{25+r}-2^{40+r})Y_0}{1296q}. \tag{5}
$$

For each $1\le r\le30$, the table retains positive H and two explicit
words satisfying (1), not a search procedure. For every such H compute
the common denominator of H and $(184H+Y_i)/251$, which bounds the
denominator of $(HZ+Y_i)/251$ for every allowed Z. The two anchors have
the same denominator. Remove its factors two and three to obtain d.

The table certifies $d\mid q$. For every prime $p\mid d$, it also
certifies that $c_p=2^{40}3^{-25}\pmod p$ has even multiplicative
order. For odd J this implies $c_p^J\ne1$; by (2), $p\nmid D$.
Thus $\gcd(D,d)=1$. All remaining boundary denominator factors are
two or three, already excluded from D. The admission argument above
again makes the complete target ordinary and nonfixed.

The finite certificates include the complete factorization of each q,
primality of every factor, and exact orders: $c_p^o=1$ and
$c_p^{o/s}\ne1$ for every prime $s\mid o$. They are verified with
integer modular arithmetic; the primes are below $2^{64}$.
For example, r=13 has $H=2781497697233851163/11448$, remaining
denominator 53 and order 52. Its coefficient differs from the unbounded
family, so a failed common-prime test for that family is not a failure
of this construction.

The quantified languages are $\{4,5\},\{4,6\},\ldots,\{4,34\}$
separately. Combining their coefficients into one mixed-order supplier
requires an additional interface argument; it is not licensed by the
individual binary constructions.
