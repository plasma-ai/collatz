---
name: theory/g1_tower/L12230_exact_root_carry_price/_proof
desc: "Complete author argument, retained finite certificates and exact limitations."
created: 2026-10-29T16:15:00Z
updated: 2026-10-29T16:15:00Z
---

# theory/g1_tower/L12230_exact_root_carry_price/_proof

This proves [[theory/g1_tower/L12230_exact_root_carry_price/_index|L12230]] at author standing.

Use $\|J\|_C=\sum_i|[X^i]J|C^i$ throughout.
For any $J(C)=2^\nu$, successively divide its coefficient $a_i$ by
$C2^{b_i}$, obtaining quotient $t_i$ and remainder in
$[0,C2^{b_i})$. Add $t_i2^{b_i}(X-C)X^i$. This changes $a_i$ to
the remainder and adds $t_i2^{b_i}$ to $a_{i+1}$, preserving membership
and actual value. The operation is triangular, so the representative
modulo $G$ is unique. Its last coefficient satisfies

$$
a_dC^d=2^\nu-L,\qquad
\|J\|_C=L+|2^\nu-L|=2^\nu+2\max(L-2^\nu,0).
$$

If $2^\nu>H$, then $L\le H<2^\nu$, giving positive $a_d$ and all
nonnegative coefficients. Its full coefficient gcd divides its value
$2^\nu$, hence is $2^s$. The primitive polynomial has positive top
coefficient and value $2^{\nu-s}\ge C^d\ge2$, so $\nu-s>0$.
The exact norm boundary can therefore be attained by a nonconstant
polynomial with positive remaining conductor.

The full integer root lattice $\ker(\operatorname{ev}_C)$ has basis
$(X-C)X^i$. Evaluation is onto $\mathbb Z$; the exact quotient sequence
therefore gives

$$
[\ker\operatorname{ev}_C:I_0]=2^{a-\nu},\qquad
[\ker\operatorname{ev}_C:G]=2^{\sum b_i}.
$$

Their ratio proves the phase count. Each phase has a unique carried
representative. Checking its last coefficient decides whether that phase
contains a nonnegative polynomial of exact value $2^\nu$; if the carried
top coefficient is negative, no nonnegative representative can exist,
because carrying a nonnegative vector preserves nonnegativity.

## Full mixed binary conditions

Let $B$ be a basis matrix of $I$, transform each row into Hasse jets
$J^{[r]}(C)$, and put $e_r=\min_{J\in I}v_2(J^{[r]}(C))$.
After dividing column $r$ by $2^{e_r}$, let $M$ be an integral basis
matrix of the normalized jet lattice. For an arbitrary integer polynomial,
membership is exactly

$$
2^{e_r}\mid J^{[r]}(C)\quad\hbox{for all }r,
\qquad (J^{[r]}(C)/2^{e_r})_r M^{-1}\in\mathbb Z^{d+1}.
$$

The centered Taylor transformation is integral unimodular at integer $C$.
Thus $|\det M|=2^\kappa$ with $\kappa=a-\sum e_r$. These mixed
congruences, not just the separate $e_r$, determine the root exponents.
For example $b_i\le\kappa+\max_{r\ge1}e_r$: multiply a root vector
by that power of two, then its normalized jets are divisible by $2^\kappa$,
which annihilates the normalized quotient.

## Controls

At seed seven, $C=8$, caps five and order fourteen, the complete image
has $\nu=14$, all $b_i=0$, and the carry construction gives $4X^4$.
Its primitive polynomial is $X^4$ with norm and value $2^{12}$.
The root $X-8$ remains in the image. For the quinary cycle $x=1$, $C=4$,
caps six give $64X^4$ at $\nu=14$, primitive conductor eight. The caps-five
quinary image instead has rank four and is captured; the full-rank
hypothesis fails. The signed $C=-4$ control fails both positivity and
full rank and retains its actual roots. This theorem does not distinguish
the ternary H1 hypothesis from ordinary cycles.

The [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/adaptive_contacts/residual_price/evidence/_index|finite evidence entry point]] checks the
stated controls from retained exact inputs using integer and rational arithmetic.
