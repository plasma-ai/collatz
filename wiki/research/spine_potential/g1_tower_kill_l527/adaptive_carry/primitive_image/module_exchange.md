---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/module_exchange
desc: A two-generator polynomial module controls degrees and determinant exactly, but a content-aware exchange estimate is still needed to control primitive height.
tags: []
sources: []
created: 2026-10-26T12:16:26Z
updated: 2026-10-26T18:12:18Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/module_exchange

***

Let $F=f\bmod q^N$ and consider

$$
\mathcal M_N=\{(P,B)\in\mathbb Q[q]^2:Pf-B\equiv0\pmod{q^N}\}.
$$

Its initial basis is $(0,q^N),(1,F)$. Euclidean division with the
polynomial multipliers retained yields adjacent rows with distinct
leading positions: the first leads in $B$, and the second strictly
in $P$. Clearing each row's denominators and its full polynomial
coefficient gcd gives integer rows satisfying

$$
P_1B_2-P_2B_1=Cq^N,\qquad
\delta_1+\delta_2=N,\qquad
\delta_i=\max(\deg P_i,\deg B_i),\quad C\ne0.
$$

The elementary Euclidean row operations preserve the module basis
over $\mathbb Q[q]$. Rational scaling is a unit there. Distinct
leading positions prevent cancellation of the maximal row degree,
so the determinant degree is the sum of row degrees. They also give
the predictable-degree property: every pair of degrees at most $n$
has a unique expression with multipliers of degrees at most
$n-\delta_i$. Thus the rational kernel dimension is
$\sum_i\max(0,n-\delta_i+1)$. Integer saturation is a separate
requirement; primitive rows and their shifts need not span the full
integer kernel.

Evaluating each row at $2/3$ and clearing by $3^{\delta_i}$ gives
integer affine pairs with determinant $C2^N$. When both rows fit the
budget, they are independent, so they cannot both vanish at one
seed. A paired integer ceiling uses the smaller of their primitive
surplus bounds. This retains every possible positive root instead of
assuming either individual form is nonzero.

## First test and the height gap

Exact Euclidean rows are retained for $n=40,80,120$, $N=\lfloor
(19n+5)/10\rfloor$, on all five word families. The evidence verifies
the complete polynomial determinant, degree balance, approximation
conditions, full projected gcds and original-seed roots. At $n=120$
their guaranteed paired nominal surpluses lie respectively in
$(-59,-58)$, $(-32,-31)$, $(-819,-818)$, $(-952,-951)$,
and $(-644,-643)$. Extra exact valuation does not rescue the tested
rows: the two binary-digit-ramp values lie in $(-43,-42)$ and
$(-45,-44)$, and the shallow-burst ones in $(-727,-726)$ and
$(-729,-728)$. All retained row roots are negative. These are
finite facts, not a universal sign or height assertion.

The shallow-burst $n=40$ row degrees are $(44,32)$. Only the
second fits the budget, and its nine shifts span the entire rational
kernel. Their affine image has rank one, with primitive form

$$
335035089649M+384174310129.
$$

It has a negative root and exact surplus between 56 and 57. Thus
assuming both module rows fit at every level would lose a real
case. A finite nonzero-bit certificate still works on such an interval.


## Online exchanges and the exact content account

For a reduced rational module basis $r_i=(P_i,B_i)$ at order $N$, put
$e_i=[P_if-B_i]_N$. At least one discrepancy is nonzero. Among those
with nonzero discrepancy choose the row $p$ with smallest leading
monomial, breaking equal-degree ties by coordinate position. If $o$ is
the other row, the next module has basis

$$qr_p,\qquad e_pr_o-e_or_p,$$

or $qr_p,r_o$ when $e_o=0$. Indeed, in an arbitrary combination of the
old rows the discrepancy constraint is a single linear relation between
the two constant multipliers. Solving it leaves one free multiple of
$qr_p$ and one free multiple of the displayed other row. The pivot degree
rises by one; the other leading monomial survives because it was larger.
Distinct leading positions and degree sum $N+1$ follow. This is a basis
over $\mathbb Q[q]$, not a claim of integral saturation.

For a row of degree $\delta$, write its cleared image as $g z$, with
$z$ primitive. Multiplication by $q$ changes the cleared image to $2gz$,
leaving its primitive direction and precision unchanged. For a genuine
exchange, align the degrees and divide the scalar coefficients by their
gcd to obtain

$$A z_o+B z_p,\qquad\gcd(A,B)=1,\qquad
 k=\gcd(Az_o+Bz_p),\quad z_{\rm new}=(Az_o+Bz_p)/k.$$

Put $D=\det(z_p,z_o)$. Taking determinants with each old pair gives
$k\mid AD$ and $k\mid BD$, hence

$$k\mid D,\qquad |\det(z_p,z_{\rm new})|=|AD|/k.$$

Thus the positive odd parts obey the exact telescoping account

$$\prod k_{\rm odd}=\prod |A|_{\rm odd}
 \frac{|D_{\rm start}|_{\rm odd}}{|D_{\rm end}|_{\rm odd}}.$$

The polynomial coefficient gcd has already been removed; it is not a
second dividend. New odd factors can enter through the reduced
discrepancy coefficient $A$. The assertion that powers-of-two deposits
prevent such replenishment is false. On the binary-digit ramp, at
$N=26$ the prefix is
$f=q^4+2q^9+4q^{16}+8q^{25}\bmod q^{27}$, and the exchange has

$$A=3,\quad B=-16,\quad k=1,\quad
 D=2^{24},\quad |D_{\rm new}|=3\cdot2^{24}.$$

In particular this injection occurs at $c_{26}=0$. The first analogous
burst exchange is at $N=48$, with $A=4295032833$, $B=256$ and $k=1$.

The [quotient-selection evidence](quotient_selection/evidence/_index.md)
reconstructs every congruence, degree, determinant and content identity
through orders 320 on the binary-digit ramp and slow formal word, and
180 on the burst word and actual seed 63728127. The final canonical
rows still have negative weighted margins, respectively near
$(-117.40,-115.29)$, $(-268.82,-259.90)$,
$(-544.36,-537.35)$ and $(-514.49,-502.65)$.
These are sampled canonical rows, not minima over all exchanges.

## Root replacement and the successful finite repair

If an old nonzero image has actually been forced to vanish at the same
integer $Y$, its primitive pair is $z_0=\pm(1,-Y)$. Every independent
primitive pair $z_1$ is nonzero there, with the exact identity

$$z_{0,1}(z_{1,1}Y+z_{1,2})=\det(z_0,z_1),\qquad
 v_2(z_{1,1}Y+z_{1,2})=v_2(\det(z_0,z_1)).$$

This settles conditional nonvanishing; it supplies no height bound.
At actual seed 63728127 and $n=70,N=133$, the retained forced root row
has primitive image $(1,-63728128)$. Two independent module
replacements have exact primitive precisions 200 and 201. Their
polynomials, full contents and determinant identities are checked in
the quotient-selection evidence.
The old row need not have a cheap primitive integral lift. The complete
content repair instead minimizes over all multiples, which
[[theory/g1_tower/L3184_primitive_quotient_width/_index|L3184 identifies exactly with a quotient norm]].
At the burst's rank-two return $n=44,N=84$, this produces an independent
primitive direction with exact precision 111 and optimal weighted
margin between 33 and 34. Its full witness and dual certificate are on
the [selection page](quotient_selection/_index.md).

The required cofinal replacement cost on actual integer H1 remains
open, including one-row degree intervals and arbitrarily long irregular
shallow bursts. The content account shows what must be charged, but
bounds neither discrepancies nor primitive height. Complete quotient
optimization supplies an intrinsic width to study; it does not turn the
finite success into the missing H1 estimate.

[[theory/g1_tower/L3187_cofinal_rank_two_returns/_index|L3187 proves that rank two returns cofinally for the nonrational H1 carry series]],
so eventual rank-one trapping is not the outstanding occurrence issue.
[[theory/g1_tower/L3189_charged_quotient_transport/_index|L3189 supplies a conditional discrepancy charge for full quotient transport]].
The [complete finite-prefix selector](prefix_selection/_index.md) makes
each finite comparison exact while leaving accumulated height loss and
root replacement on one integer H1 orbit open.
