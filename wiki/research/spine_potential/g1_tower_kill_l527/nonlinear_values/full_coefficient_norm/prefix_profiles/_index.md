---
name: research/spine_potential/g1_tower_kill_l527/nonlinear_values/full_coefficient_norm/prefix_profiles
title: Paid prefix profiles and growing source products
desc: |
  Graded covering families, exact uniform prefix order and fully priced nonlinear repairs expose the remaining H1 direction-cost estimate.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T03:31:25Z
---

# Paid prefix profiles and growing source products

[[research/spine_potential/g1_tower_kill_l527/nonlinear_values/full_coefficient_norm/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/nonlinear_values/full_coefficient_norm/prefix_profiles/evidence/_index|evidence/]]: Portable reconstruction of graded lifts, original-prefix valuation, residue covering, degree release and signed products.

***

The target is [[theory/spine_potential/L527_g1_tower_kill/_index|L527's exclusion of a positive integer H1 orbit]].
Every certificate below uses the same original word and bank. The results
are author-recorded. The universal supply of useful certificates remains open.

## Whole-target argument and exact gap

Suppose one positive integer orbit satisfies H1 and retain $N=x_0+1$.
The [[theory/g1_tower/L3480_nonlinear_orbit_certificate/_index|finite word identity]] identifies
$\alpha=-f(2/3)=N$ in $\mathbb Z_2$, where
$f_n=2^{E_n}-2^{E_{n-1}}$ and $E_{-1}=0$. For odd multiplier $p$ and
offset $e=\pm1$, keep $N=(p-2)x_0+e$ and $\alpha=-e f(2/p)$.

For each original prefix choose integer $A_1,\ldots,A_D$ of q-degree
at most $L$, the actual numerator $B=[\sum A_kf^k]_{0..L}$, and impose
all residual coefficients through $M\ge L$. Set

$$
C(q,Z)=\sum_{k=1}^D(-e)^k A_k(q)Z^k-B(q),\qquad
R=p^LC(2/p,Z)=g z(Z),\quad g=\operatorname{content}(R)>0.
$$

At a trial bank bound $b\ge1$, the
[[theory/g1_tower/L3498_graded_source_ceiling/_index|graded full-source norm]] is

$$
U_b=D_L(B)+\sum_{k=1}^D D_L(A_k)b^k,\qquad
D_L(A)=\sum_i|A_i|2^ip^{L-i},\qquad G_b=2^\kappa g/U_b.
$$

It uses every actual numerator coefficient and full primitive content.
If $N\le b$ and $z(N)\ne0$, then $G_b\le1$. Thus any compatible bank
must be a common integer root of all paid certificates with $G_b>1$.
The [[theory/g1_tower/L3501_paid_covering_families/_index|direct covering-family criterion]]
excludes all banks at most $b$ if those polynomials have no common
admissible positive integer root in that interval. No single combined
polynomial or common degree is required.

A convenient sufficient test is

$$
H_b=\min_{r\in\mathbb F_3}\max_{i:z_i(r)\ne0}G_{b,i}>1,
$$

with an uncovered residue assigned zero. Failure of this stronger modular
test does not prove a common positive integer root. A polynomial gcd can
supply the direct integer-root test instead.

**[GAP 1]** Prove that every H1 word supplies such a paid covering family
for every $b$. The implication from this supplier to L527 is proved:
choose $b\ge N$ and contradict the original integer. Its unrestricted
form is not claimed to be strictly weaker than L527, and no prescribed
family converse has been proved. A real series value or a succession of
finite residues cannot replace $N$.

The older root-free condition $G_*^{1/D}\to\infty$, with $G_*=G_1$,
remains sufficient. Growing $G_*$ without its degree is insufficient.
Pricing directly with $U_b$ permits different degrees in a covering
family without ignoring their costs.

## Original-prefix precision

For a prefix through $M$ put $\sigma=M+E_M+1$ and compute
$a=\alpha\bmod2^\sigma$ from that prefix alone. The
[[theory/g1_tower/L3502_exact_prefix_ball_order/_index|exact prefix-order formula]] gives

$$
\kappa_{\rm ball}(z)=\min_{0\le j\le\deg z}
 v_2(z(a+2^\sigma j)).
$$

This is the largest valuation bound valid throughout the known ball.
It can exceed $\sigma$ for a nonlinear polynomial. For primitive degree
$D$ it is at most $D\sigma+v_2(D!)$, and this bound is sharp. It bounds
uniform order from the prefix, not the actual order at the unknown point.

Let $n$ be the least positive integer in the known residue class. If
$n\le b$, a uniformly certified family with gains above one must leave
$n$ as a common root. Consequently the prefix construction organizes a
future-word argument; it cannot produce additional information about
that future from the same residue class.

## Paid transport, renewal and degree release

The [[theory/g1_tower/L3493_fiber_correction_area_law/_index|full-fiber correction]]
applies to all polynomial coordinates. At a new coefficient equation
$\ell$, take $h$ in the old zero-evaluation fiber with $\ell(h)=1$ and
replace $v$ by $v-\ell(v)h$. Every rational denominator is cleared.
For a preserved primitive polynomial, write $w_b=U_b/g$. Its exact
account is

$$
\frac{G_{\rm new}}{G_{\rm old}}=
\frac{2^{\kappa_{\rm new}-\kappa_{\rm old}}}
     {w_{b,\rm new}/w_{b,\rm old}}.
$$

Nested prefix balls can increase certified order until a fixed finite
actual order is reached. Transport alone cannot increase that actual
order. New polynomial directions require new literal source lifts.

An earlier certificate remains valid forever along the same tape. Hence
the envelope over all retained certificates is monotone by inclusion.
A selector restricted to lifts satisfying every equation at the current
horizon can decrease. Its losses do not revoke earlier bank exclusions.
Neither convention permits multiplying gains from distinct directions.

Extending q-degree within the current contact horizon embeds old rows:
$R,g,U_b$ all scale by the same power of $p$. Zero-padding the Z-degree
also preserves their gain. Thus degree release cannot worsen the available
optimum. A new reduced basis alone can be worse; retain the old rows.

**[GAP 2]** Bound the individual original-source cost of a new,
root-separating direction across a complete H1 pd block. Image rank,
full-fiber existence and a degree release do not provide that bound.
The estimate must include arbitrary shallow non-pd bursts.

## Odd content and signed products

For same-space inputs align primitive orders to $K$, put
$H=\sum_i c_i2^{K-\kappa_i}z_i$, and let $h$ be its full content.
The literal source sum, with every denominator cleared, has

$$
G_{\rm out}\ge\frac{\operatorname{oddpart}(h)}
 {\sum_i|c_i|/G_i}.
$$

This is [[theory/g1_tower/L3501_paid_covering_families/_index|paid odd-content cancellation]],
not division of an image followed by an unpriced lift. Its primitive
residue guards are checked after division. At most three covering inputs
also give a degree-preserving root-free combination with loss at most
three; the direct covering argument does not pay that loss.

The [[theory/g1_tower/L3503_signed_factorial_source_products/_index|signed growing-product construction]]
uses only a base literal source $C$ and its certified order. With
$t=pg2^\kappa/2^{L+1}$ integral, form

$$
\prod_{j=0}^{d-1}(C-\epsilon jtq^{L+1}),\qquad \epsilon=\pm1.
$$

Its degree/contact bounds are $L'=d(L+1)-1$, $D'=dD$,
$M'=L'+M-L$. Its image is $p^{d-1}g^d\prod_j(z-\epsilon j2^\kappa)$.
For the latter product's coefficient content $h$, its paid gain is at least

$$
\frac{\operatorname{oddpart}(h)2^{v_2(d!)}}
 {\prod_{j=0}^{d-1}(G_b^{-1}+j)}.
$$

Only the dyadic part of the factorial is order. Every extra odd factor
must occur in the exact content. No later coefficients are silently
read to establish the increased formal contact.

The gcd of the two primitive signed outputs is exactly $z$ up to sign.
The base factor that provides the extra contact retains its roots.
Thus these products do not repair a common-root obstruction. A different
paid direction is still needed. This exact limitation does not refute
nonlinear elimination by other constructions.

## Finite tests and their scope

The [[research/spine_potential/g1_tower_kill_l527/nonlinear_values/full_coefficient_norm/prefix_profiles/evidence/_index|portable evidence]]
rebuilds the original coefficient systems, not just projected values.
For strict TM, let $\tau(j)$ be binary digit-sum parity, $d_0=2$,
$d_{j+1}=d_j+1+\tau(j)$, $S_0=0$, and $S_{j+1}=S_j+d_j$;
the coefficients are $f_{S_j}=2^j$, zero elsewhere. The shallow tape
concatenates $1^{4s}0(10)^{3s-\lceil\sqrt s\rceil}$ for $s\ge1$,
and its coefficients follow the same literal even-count rule.
The fixed trial bound is $b=1024$. Cubic walks use
$M=27,\ldots,94$ and $L=\lceil(M+3)/3\rceil$, retaining both transported
champions and fresh reduced rows in each residue class. They use only
their own original prefixes for valuation certification.

| Word | Initial minimum profile | First $H_b>1$ | Final minimum profile |
| --- | --- | --- | --- |
| Strict Thue--Morse | $2^{-5}<H_b<2^{-4}$ | $M=33$ | $2^{34}<H_b<2^{35}$ |
| Shallow bursts | $2^{-8}<H_b<2^{-7}$ | $M=44$ | $2^{34}<H_b<2^{35}$ |

These are finite bounds. The current-horizon minimum decreases at 22 TM
steps and 31 shallow steps. The shallow profile crosses back below one
at $44\to45$, while its earlier valid exclusion remains retained. TM's
final certified polynomial order is $108$ from original precision $106$.
Complete tested support blocks and the shallow macroblock $37\to63$
have positive endpoint changes, but no assertion is made about arbitrary
H1 blocks or about the optimal lattice profile.

Degree release is tested at eight specified calibration horizons, using
$(L,D)$, $(L+1,D)$, $(L+2,D)$, $(L,4)$ and $(L,5)$ with $D=3$.
Including critical-word and integer controls gives 64 source spaces.
The finite odd-content search examines signed pairs and triples among
at most six actual rows. It uses the conservative cap
$\min(v_2(z(a)),\sigma)$, so its table is not a comparison with the
stronger exact ball selector.

| Word and horizon | $(L,D)$ | Minimum before combinations | After |
| --- | --- | --- | --- |
| TM, $M=33$ | $(13,3)$ | between $1/2$ and $1$ | between $2$ and $4$ |
| Shallow, $M=43$ | $(17,3)$ | between $1/2$ and $1$ | between $2$ and $4$ |
| Shallow, $M=45$ | $(17,3)$ | between $1/4$ and $1/2$ | between $1$ and $2$ |

The exact literal inputs and combinations for these rows are retained.
Both q-degree and Z-degree release help some finite instances, and neither
has a proved uniform price from H1. Reduction is not claimed to compute
a global optimum.

The signed-product first test uses $d=2,3,4,6$ in ten base spaces and
both signs. It checks all coefficients, contact, denominators, content,
ball precision and root gcds. Some products improve a paid gain, while
others lose it; no monotone or cofinal amplification is inferred.
The ten selected base orders already equal their exact uniform ball
orders, so the comparison does not omit an available base precision gain.

On the actual 3x+1 bank $28$, the retained cubic

$$
z(Z)=347596+980875Z+732920Z^2+168210Z^3
$$

has $z(28)=2^{32}$. The polynomial $z(z-2^{32})$ has coefficient
content five. Its full source lift, after all clearing and content, has
gain between $2^7$ and $2^8$, but vanishes at $28$. Its opposite
product is nonzero there and has gain below one. This is a concrete
counterexample to treating large product gain as bank exclusion without
nonvanishing. The minus bank $16$ and multiplier-five bank $22$ retain
the opposite signed root. The bank-seven polynomial $7-Z$ remains a
common factor of both signs, preserving the admissible root of
$\Delta(s)=9(s-7)/4096$.

## Post-mortem and continuation

The [[research/spine_potential/g1_tower_kill_l527/nonlinear_values/full_coefficient_norm/regime_split|real-deposit split]]
provides an additional regime-II sufficient condition. Its critical family
is excluded by elementary integer counting, but that family does not
exhaust H1. Neither distinctness nor deep values alone implies reciprocal
summability.

The construction now has exact prefix precision and priced operations
for transport, covering, odd content and signed growing products. These
remove specific losses and preserve useful failures. They do not bound
the cost of new directions for arbitrary H1. Retain degree release and
odd-content cancellation as tested operations and attack that cost over
complete pd blocks. Repeating one polynomial preserves its root
obstruction; treating independent cheap-looking images as free lifts
would discard the hard step.

For strict TM retain $K(2/3)=1-8M_{\rm bank}=-N$ and
$\rho=(1-K(2/3))/8=M_{\rm bank}$ only at the appropriate 2-adic value.
No automatic TM occurrence, unrelated shifted value, or finite real-sum
classification supplies a general H1 premise.
