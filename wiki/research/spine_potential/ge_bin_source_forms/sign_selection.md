---
name: research/spine_potential/ge_bin_source_forms/sign_selection
title: "Selecting one positive form from the residual kernel"
desc: "Rank supply, exact failures of basis and finite-difference shortcuts, and the live degree and coefficient-price gap for weighted tails."
tags: []
sources: []
created: 2026-10-28T20:00:00Z
updated: 2026-10-28T20:00:00Z
---

# Selecting one positive form from the residual kernel

***

GE_bin is open. The retained arguments are author-recorded. Put
$p=243$, $q=128$, $R=115$ and $\rho=p/q$. All useful forms concern
the digits of one ordinary positive source
$qy_{j+1}=py_j+R\epsilon_j$, $y_0\equiv106\pmod{115}$.
The [[research/spine_potential/ge_bin_source_forms/dictionary|dictionary]] gives its fixed real constant
$C\in(y_0,y_0+1)$.

For an integral polynomial $P=\sum c_iX^i$, put
$Y_n=\sum c_i y_{n+i}$ and $E(P)=\max(\sum c_i^+,\sum c_i^-)$.
If $P$ annihilates $s$ consecutive digit residuals at $n$, then
[[theory/spine_potential/L10500_ge_terminal_shadow_rank/_index|the terminal shadow lemma]]
gives

$$q^s\mid Y_n,\qquad
|Y_n-C\rho^nP(\rho)|<\rho^{-s}E(P).$$

The goal is to select a form with proved nonvanishing and total
upper bound at most $q^s$. The sharper error helps, but does not
remove the source height or the integer coefficient cost.

## Why rank is not the missing input

Full rational row rank of the $(s+1)$-by-$d$ extended digit Hankel
matrix suffices for nonvanishing on the span of the residual kernel.
Integral onto-ness is unnecessary for this particular consumer.
It remains required by
[[theory/spine_potential/L10494_ge_residual_quotient/_index|the exact integer quotient theorem]].

[[theory/spine_potential/L10501_binary_normal_hankel_indices/_index|The normal-index argument]]
supplies arbitrarily large nonsingular leading Hankel blocks for every
non-eventually-periodic binary word. At normal index $r$, the choice
$s=r-1,d=2s$ gives the rational-rank hypothesis. A positive ordinary
survivor cannot be eventually periodic, so this rank supply is automatic.

This makes an independent family a valid nonvanishing device: some
member has $Y_0\ne0$. It does not make the entire family cheap.
A sufficient, still open bound is that the last Euclidean successive
minimum of its integral kernel is at most $32^s$ at unbounded such
scales. The general determinant estimate has an $s\log s$ cost.
Generic reduced bases do not control the worst relevant direction.

The retained structured tests take a block $v$ of length $s$, form
$v\overline v v$, and flip the last bit. They have distinct length-$s$
windows and a nonzero leading determinant at size $s+1$. Exact
rational vectors $\ell$ in the real kernel have integral pairings with
its saturated integral lattice, and satisfy $0<\|\ell\|<2^{-h}$.
Every spanning independent family must contain a vector with nonzero
integer pairing, hence norm at least $1/\|\ell\|>2^h$.

| $s$ | certified $h$ | avoids period-$k$ factors of length $\lfloor11k/5\rfloor+1$ for $k\ge3$ |
| --- | --- | --- |
| 16 | 7 | yes |
| 24 | 12 | yes |
| 32 | 21 | yes |
| 48 | 34 | yes |
| 64 | 52 | yes |
| 128 | 131 | no |

The literal words and exact dual vectors are in
[[research/spine_potential/ge_bin_source_forms/evidence/_index|the shared evidence]].
These finite lower bounds do not refute an asymptotic $2^{o(s)}$
claim, and are far below $32^s$. Their significance is the distinction
between whole-basis balance and the price of one useful direction.
The same words have the positive height-one form

$$P=(X-1)(1+X^s),$$

which fits $2s-2$ residuals at degree $s+1$. Its value is the sum of
two positive state increments. Thus these severe basis examples are
easy for sign selection.

## Repetition and coherence do not supply the price

If a length-$L$ factor starting at $n$ has period $k$, then
$P=X^k-1$ fits $L-k$ residuals and $Y_n>0$. Consequently

$$q^{L-k}\le y_{n+k}-y_n<C\rho^{n+k},$$

$$L<(1+\alpha)k+\alpha n+\log_q C,\qquad
\alpha=\log_q\rho.$$

The position term prevents a uniform global repetition prohibition.
For a fixed source, however, all sufficiently long prefixes of length
$3s$ have distinct length-$s$ windows at positions $0,\ldots,2s$:
two equal windows would force a positive state difference divisible
by $q^s$, yet smaller than $C\rho^{2s}<q^s$.
Distinct windows still do not imply integral onto-ness. The period-63
binary recurrence $w_{i+6}=w_i\mathbin{\mathrm{XOR}}w_{i+1}$ from
$100000$ has full rational rank and distinct windows at
$s=8,12,16,20$, but nonunit Smith entries.

The first coherence test compared candidate dual restrictions across
adjacent scales on two formal words. It did not establish a rigidity
theorem for exponentially unbalanced kernels. On the unchanged
18-digit source, every supported $d=2s$ comparison has
$q^s<(y_0+1)\rho^d$, so it never enters the proposed small-source regime.
Replacing it by a new least finite realizer would not test coherence of
one surviving integer. This route needs a quantitative rigidity theorem
in that regime and an additional contradiction, not merely recovery of
the source already assumed.

## Finite differences: their exact scope and failure

For $P=(X-1)Q$, $Q\ge0$ coefficientwise and nonzero,
$Y_n>0$ on a positive plus orbit. More generally for $1\le k\le6$,

$$\Delta^k y_j=C\rho^j(\rho-1)^k-\Delta^k\phi_j>0,$$

since $|\Delta^k\phi_j|<2^{k-1}$ and
$106(115/128)^k>2^{k-1}$. Higher orders require a larger paid
source or position bound. Thus $(X-1)^kQ$ with $Q\ge0$ gives a
sign certificate for those six orders whenever it fits the digits.

A first-order-only supplier already fails for $s=5,d=10$ at the word
$000001001010110$: weights $(3,5,7,6,3)$ give strictly increasing
sliding scalar products. A retained 186-digit word has $s=20,d=166$
and a strictly increasing potential with integer weights

$$(1490,2948,4339,5633,6802,7818,8660,9309,9749,9972,
9972,9749,9309,8660,7818,6802,5633,4339,2948,1490).$$

Its minimum increase is 10. This rules out first differences even
beyond the naive useful degree slope at that single scale.
Second differences repair both examples. The smaller example uses
$Q=(5,1,3,0,1,0,2)$ in coefficient order. The longer example admits
a second-difference form at degree 40. All comparisons on the latter
keep the entire 186-digit realizer, whose source height exceeds
1308 bits; no shortened prefix substitutes for it.

The stronger
[[theory/spine_potential/L10502_ge_all_difference_cone_supplier/_index|common all-order counterexample]]
uses $010001001010111$ at $s=5,d=10$. It defeats the union and every
nonnegative mixture of all ten allowed orders, even with normal rank
and distinct windows. That is the precise reason to change sign
mechanism. It refutes a fixed-scale universal assertion only.

## The positive-tail repair

Define $T_j(\beta)=\sum_{i=j}^d c_i\beta^{i-j}$. The exact identity

$$P(X)=T_0(\beta)+(X-\beta)
\sum_{j=0}^{d-1}T_{j+1}(\beta)X^j$$

provides a larger sign cone. At $\beta=3/2$, all tails nonnegative
and $P\ne0$ imply both $Y_n>0$ and $P(\rho)>0$. At $\beta=\rho$,
all tails nonnegative and the explicit condition $P(\rho)>0$ suffice.
[[theory/spine_potential/L10503_ge_positive_tail_forms/_index|L10503 proves the sign and the complete consumer]].
The auxiliary polynomial itself must have integral coefficients.
Rational coefficients used solely to certify its sign are not an
additional integer lift.

The common finite-difference obstruction is repaired by
$P=1-X^3-X^4+X^6$, with $E=2$ and height 1. Its sign identity is

$$64P=253+(2X-3)(63+42X+28X^2+40X^3+48X^4+32X^5).$$

The form is $P$, not $64P$. Its unchanged 15-digit positive source
is $2243619301638274177085066119357056$; its positive value and
precision are checked exactly. Its threshold is below that source,
so this is a successful repair of nonvanishing, not an exclusion.
The [[research/spine_potential/ge_bin_source_forms/zero_lines|zero-line diagnostics]] perform the same distinction
at the two retained vanishing-form fixtures.

[[theory/spine_potential/L10504_ge_normal_tail_cone/_index|The cone alternative]]
is also exact. Failure of a cone vector through degree $d$ is equivalent
to a sliding potential $f_i=u\cdot(\epsilon_i,\ldots,\epsilon_{i+s-1})$
with $f_i>0$ and $f_{i+1}>\beta f_i$ throughout the tested interval.
At a normal block $B$, such growth is impossible once
$\beta^{d-s+1}\ge s\|B^{-1}\|_\infty$. This proves eventual cone
existence for each normal size, but only supplies degree $O(s\log s)$.
Its general integer circuit bound is
$5(s+1)(3\sqrt{s})^s$ in coefficient norm. Both costs are too large
for the required asymptotic precision estimate.

The first inverse sharpening is
[[theory/spine_potential/L10505_ge_tail_inverse_bound/_index|false at a seven-square block]].
It bounds only the initial potential values and relaxes the later
window constraints. Its failure does not refute degree $2s$.
A short exact separator of the full $\rho$-tail cone occurs at
$s=6,d=7$, also below $2s$.

## The exact next link

The concrete sufficient supplier is: at arbitrarily large $s$ on the
same actual source prefix, select a nonzero integral polynomial
$P$ of degree at most $2s$, fitting $s$ residuals, with

$$T_j(3/2)\ge0\quad\hbox{for all }j,\qquad
\max_i|c_i|\le32^s.$$

Both useful-degree existence and the integral height bound are open.
The consumer works because the total bound divided by $128^s$ is at
most

$$(y_0+1)\frac{\rho}{\rho-1}
\left(\frac{59049}{65536}\right)^s
+(2s+1)\left(\frac{32}{243}\right)^s,$$

which tends to zero for the one fixed source. Quantified over
hypothetical survivors, this supplier is equivalent to GE_bin by
this implication and vacuity in the reverse direction. No strictly
weaker keystone claim follows.

The next attack retains all the intermediate window constraints in
the geometric separation problem, then controls a primitive integer
point in the surviving cone. The tests already distinguish this
repair from the failed inverse relaxation: the all-order obstruction
has a height-one tail form; normal and distinct-window searches
produce exact positive forms; and the large structured basis
adversaries also have cheap positive forms. These are first tests,
not uniform bounds. The source and sign tests do not need any
unexamined external theorem.

## Other attempted inputs and their limits

Real confinement alone cannot force a finite survivor set here.
The two branches for the real error overlap because
$115/243<128/243$, and their inverse contractions cover $[0,1]$.
Every formal binary word has a real error expansion. Arithmetic
information is still needed.

A third-place count of the same zero residual fit adds no precision:
$Y_n/q^s=Y_{n+s}/p^s$ is one quotient. A two-sided fit is precisely
a longer one-sided fit after the shift, with its corresponding real
height.

A special-word Mahler test used the Thue--Morse product
$D(z)=\prod_{j\ge0}(1-z^{2^j})$, with
$D(z)=(1-z)D(z^2)$, at $z=128/243$ in the binary-adic metric.
The inspected hypotheses of
[[../library/wang_2006_padic_transcendence_mahler_values/_index|Wang's 2006 Theorem 1]] fit that product,
but its theorem was not re-derived here and is not a premise.
The specialization has prime 2, $Q_0=1-z$, $Q_1=-u$,
$n_0=m_0=1$, $\rho_M=M_0=2$ and $g=1-z$.
Thus $M_0n_0^2=2<4$ and $\alpha=128/243$ has binary-adic
absolute value $2^{-7}<1$, with no vanishing $g(\alpha^{2^j})$.
The required functional transcendence can be checked directly:
for every fixed $M$ and $0<r<1$,
$0<D(r)\le2^{M(M-1)/2}(1-r)^M$. An algebraic function's local
Puiseux expansion at 1 cannot have this infinite order of vanishing.
Algebraicity of this rational-coefficient formal series over
$\mathbb C_2(z)$ would descend to $\mathbb Q(z)$: the rational
coefficient equations for the finitely many monomials in a proposed
relation have their rank attained on finitely many rows.
This supplies the functional hypothesis, not a re-derivation of the
external value theorem.
No Mahler functional equation was supplied for an arbitrary GE
source word. This leaves that route open only with an additional
source-specific closure mechanism; a structured test word does not
provide it.
