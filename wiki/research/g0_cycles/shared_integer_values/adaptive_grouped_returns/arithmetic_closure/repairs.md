---
name: research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/repairs
desc: "Exact normalization limits and compatible local chart constructions whose actual cyclic joins remain open."
created: 2026-10-28T21:41:38Z
updated: 2026-10-29T00:49:17Z
---

# research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/repairs

The [[research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/_index|arithmetic closure route]]
retains the actual successor matching. Local chart identities below are
alternatives to its strict segment supplier, not substitute hypotheses
for that supplier.

## Literal offsets and the forcing-43 reformulation

For a literal word $w=(f_0,\ldots,f_{l-1})$, put
$S_j=\sum_{i<j}f_i$ and $s=\sum f_i$. In $Y=X+1$ its offset is

$$
O_w=C_w+2^s-3^l
 =\sum_{j:f_j\geq2}3^{l-1-j}2^{S_j+1}(2^{f_j-1}-1).
$$

This follows by composing $Y\mapsto[3Y+2^f-2]/2^f$.
Thus every summand is nonnegative, with support exactly at exponents
greater than one. The [[theory/g0_cycles/L8695_return_offset_normalization/_index|canonical return normalization]]
has offset $258G$.

The rational chart $(40X-3)/43$ gives the literal word formed by
concatenating $1^{a_i+3},5$. Equivalently, $\tau=40X-3$ follows that
word with forcing 43. Reversing this construction to an integer $R_B$
anchor requires $\tau+3\equiv0\pmod{40}$. The mod-eight condition follows
from the block equation
$2^{a+8}\tau_{i+1}=3^{a+4}(\tau_i+43)-43\cdot2^{a+4}$;
the mod-five condition follows from the
closed equation only when $5\nmid D$. If $5\mid D$, it remains an
additional congruence. This is a restricted integer forcing-43
reformulation, not an exclusion. The normalization preserves being a
43-adic unit, not the whole positive valuation.

## Fixed charts and a variable-chart limit

The [[research/g0_cycles/shared_integer_values/adaptive_grouped_returns/run_boundary|fixed-chart run-boundary law]]
forces entry and exit conditions for one fixed chart pair folding
infinitely many padding lengths:

$$
h_{\rm in}(-1)=T_P^{-1}(-1),\qquad
h_{\rm out}(1/128)=T_S(-1).
$$

On an ordinary source in the missing-43 branch, write
$h(X)=\lambda(X+1)+\nu$; $X+1$ is a 43-adic unit.
At entry $\nu=T_P^{-1}(-1)+1$ is 43-integral. Target integrality thus
requires $v_{43}(\lambda)\geq0$. At exit,

$$
\nu=T_S(-1)+1-\frac{129}{128}\lambda.
$$

If $v_{43}(\lambda)=-1$, $\nu$ is 43-integral and cannot cancel
$\lambda(X+1)$. If $v_{43}(\lambda)\leq-2$, the two terms of $h(X)$
have distinct negative valuations, again preventing cancellation.
These necessary conditions apply to the fixed-chart setting.

They do not extend merely by counting target excess to variable charts.
A closed localized fold has total excess $e-\ell=4N$, but a word
$(1^r,2)^4,1^r$ has excess four and longest one-run only $r$, despite
length $5r+4$. Fixed excess alone cannot supply one almost-full run.

## A concrete compatible local segment

Let $M=\Sigma R_B$ in $Y$ coordinates be
$(3^lY+258J)/2^s$. At cuts inside one-runs use
$\ell_i(X)=\lambda_i(X+1)-1$. A target segment $V$ with length $L$,
sum $B$, and offset $O_V$ gives

$$
\ell_{\rm next}\circ M\circ L^a
 =T_V\circ L^{a+t}\circ\ell_{\rm in}
$$

exactly when $a+t\geq0$ and

$$
\lambda_{\rm next}=\frac{O_V2^{s-B}}{258J},\qquad
\lambda_{\rm in}=\frac{O_V}{258J}\,3^{l-L}(2/3)^t.
$$

Comparison of the offset and slope proves this criterion. In particular,
for $d(\lambda)=v_2(\lambda)+v_3(\lambda)$,

$$d_{\rm next}-d_{\rm in}=(s-l)-(B-L).$$

Equal slope cores omit this necessary clock information.

There is a nontrivial literal edge, for every $a\geq0$:

$$
\ell_R\circ P_1\circ P_a=T_V\circ L^a\circ\ell_L,
$$

where

$$
\ell_L(X)=485X+484,\qquad
\ell_R(X)=\frac{3182085X-1012219}{4194304},
$$

$$
V=(8,2,2,1,2,1,1,2,1,1,2,2,2,1,2,4,5).
$$

Here $M=P_1R_B$ has $(l,s)=(9,17)$ and $J=755$;
$V$ has $(L,B)=(17,39)$. The two coefficient equalities above verify
the all-$a$ identity, and its clock difference is $-14$.

The proposed actual complement on
$H=3^{51}6000017150$, after the consumed pair $7,1$, is

$$
(5,0,3^{51},6,0,0,0,0,1).
$$

A join from $\ell_R$ back to $\ell_L$ would require target totals
$(393,615)$, but its unique forced numerator is nonintegral.
Inserting intermediate charts with these same endpoints and total
allocation cannot alter that composed failure. A different compatible
cycle of edges remains open; local success alone does not close it.

## Paid absorption still needs its actual numerator

Let $O=(944X-139)/81$, $J=(118X+13)/81$,
$K=(1888X-197)/729$, and $E_b=59(128X-1)/3^{b+5}$.
The established local edge $E_bP_b=T_{(5,3,b-3)}O$ has excess $b+2$
for $b\geq4$, borrowing $b-2$ from other returns' excess budget.
At least $\lceil(b-2)/4\rceil$ other returns must repay that debt
if this edge is used. Affordability does not give a literal join.

On $H$, all three proposed successors fail to each of $O,J,K$:
$E_6$ through $00001$, $E_7$ through $1$, and $E_5$ through $0,3^{51}$.
The slopes uniquely force the target totals; greedy exact numerator
decoding rejects them. The successful $E_4$ recovery through $2003$
and $E_6$ recovery through $002003$ to $J$ survive as positive controls.
These failures concern stated endpoints and words; they do not exclude
every variable-chart decoder.

## Content from projected offsets

Content factors can arise without equality of the two maps. For
$n=2th$ canonical returns of total padding $2tA_0$, let $A_j$ be the
cumulative padding and put $\ell_j=4j+A_j$, $s_j=8j+A_j$.
In $Y=X+1$ coordinates the offset of the full segment is

$$O=\frac{129}{128}\sum_{j=1}^n3^{\ell-\ell_j}2^{s_j}.$$

Project each $j$ to $(j\bmod h,\,hA_j-A_0j)$ with sign
$(-1)^{\lfloor j/h\rfloor}$. If every key has signed count zero,
then $B=2^{8h+A_0}+3^{4h+A_0}$ divides $O$. To see this, equal
keys differ by $j'-j=dh$, $A_{j'}-A_j=dA_0$; their monomial ratio
modulo $B$ is $(2^{8h+A_0}/3^{4h+A_0})^d=(-1)^d$. Powers of two
and three are invertible modulo $B$, so the signed cancellations are
valid. The full totals are even multiples of $(4h+A_0,8h+A_0)$,
so $B$ also divides $2^s-3^\ell$. Thus it divides the segment content.
The even physical return word differs between sheets only by a
power-of-two scaling of the $Y$ offset, preserving this odd divisor.

The pattern $(a,b,2b-a,b)$, $0\leq a\leq2b$, balances its two pairs
of projected keys with $h=1,A_0=b$. It therefore supplies
$2^{b+8}+3^{b+4}$ without requiring equal half maps. Replacing the
first four threes of $H=3^{51}6000017150$ by $(2,3,4,3)$ gives a
complete missing-43 source with physical minimum between 215 and 216.
Its actual segment at index zero, length 28 and exponent sum 44, has
content $4235=2^{11}+3^7$ and a strict threshold-one certificate.
The exact replay reconstructs this full source and the segment.
This sufficient cancellation identity does not classify every numerical
cyclotomic factor, and gives no uniform supplier.

Rational words can also have very few usable padding repetitions.
For a cyclic pattern $x,u,y,u,z$ with $|u|=j$ and $y\leq x+z$,
the virtual half of the associated square has exponent sum
$s'=y+\sum u+8(j+1)$. The full padding list
`repetition_poor_calibration` in the retained fixtures has 179 returns,
padding sum 508, exact missing-43 valuation, and 2448 distinct physical
values. Its minimum is between 2294 and 2295 and maximum between
415057426 and 415057427. Exhausting every cyclic cut and every
$0\leq j<N-1$ gives largest $s'=13$ and no example with $j\geq1$.
This finite rational example blocks long-repetition forcing from the
matching and these totals alone. It says nothing against an additional
ordinary-integrality-specific restriction.

## What remains open

The local segment equations supply an exact construction surface, but
no selection rule makes their clocks and values close on every given
source. The arithmetic route avoids that selection for the ordered
family and seeks the physical-content supplier for arbitrary actual
words. The 179-return square-free counterexample shows why an assumed
padding repetition or a restriction to return-anchor endpoints cannot
supply the general rational theorem. Ordinary-integrality-only repairs
remain logically possible and need a new source consequence.
