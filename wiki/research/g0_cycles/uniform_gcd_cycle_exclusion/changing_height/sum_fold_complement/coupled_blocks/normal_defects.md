---
name: research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/coupled_blocks/normal_defects
desc: "The uniform all-normal-one descent, its ordinary-integer controls, and a finite first test with one normal exponent two."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T00:00:00Z
---

# research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/coupled_blocks/normal_defects

***

[[theory/g0_cycles/L2008_constant_height_normal_one_exclusion/_index|The uniform theorem]]
uses $W=(2^H-1)w$, not a reduced forcing chosen independently.
A crossing seed $0<3r<2^H-1$ passes through normal letters one
and the next reversal to a smaller crossing seed. Thus every
remaining source has a nonreversal letter greater than one.

## First repair: exactly one normal two

Write $c=2^H-1$. Consider a crossing-to-reversal segment with $n-1$
normal letters followed by the reversal $\ell>H$. Suppose exactly
one normal letter is two, at position $m-1$ (zero-based).
Its positive affine numerator is

$$
\rho=3^n+2^m3^{n-m}-2^{n+1}.
$$

The final reversal condition forces

$$
r=c\rho(3^n)^{-1}\pmod{2^{n+H+1}},\qquad 0<3r<c.            \tag{1}
$$

Here the inverse is in the indicated power-of-two ring; the seed
itself is the unique possible ordinary representative in the small
positive interval, not an arbitrary two-adic unit.

Before the two, $m=v_2(c-r)<H$. Just after it, the distance $c-W$
is less than $c(1+(3/2)^m)$. If there are $n-m-1$ further normal
ones, the exact final-reversal valuation gives

$$
n-m=v_2(c-W)<H+\log_2(1+(3/2)^m)<2H.
$$

Thus $n<3H$. The endpoint $n=2$ has numerator seven and output

$$
0<s<\frac{7c}{2^{H+3}}<1,
$$

so it cannot occur. For $3\le H\le128$, checking
$3\le n<3H$ and $1\le m<\min(H,n)$ gives 1739262 candidate pairs.
Exactly 13 reconstruct the stipulated valuations at every phase;
all have $s<r$ and $3s<c$. This is a finite first test only.
It does not prove a uniform single-two theorem, and arbitrary
numbers or sizes of normal defects remain outside its scope.

For comparison, the all-one prefix has at most one eligible seed
for each $(H,n)$: write $c-r=2^nu$ and solve
$3^nu=c\pmod{2^H}$ with $0<u<2^H$. Through $H=256$ there are
55 returns at 54 heights, all strictly decreasing. Examples
$(H,r,s,n,\ell)$ are $(5,3,1,2,6)$, $(11,227,1,2,12)$ and
$(31,26512143,1,4,34)$. No such return occurs at $H=37$.

## Why unit transfers do not normalize away the gap

[[theory/g0_cycles/L2010_positive_arc_bound/_index|The conditional signed arc estimate]]
shows that an integral-to-integral transfer of one division between
two positions at fixed reversal flags requires $t<2(H+2)$.
For a nontrivial positive ordinary source, multiplying its step
ratios gives $2^{2a}<4^{2t}$, hence $a<2t$.
Also $a\ge t+Hr$. Therefore $t>Hr$, incompatible with that transfer
bound in the retained $r\ge19$, $H\ge35$ range.
The use of that retained reversal-count range inherits its L328
qualification from the surrounding sketch.

Consequently individual integral unit transfers cannot be assumed
to normalize every source into the all-normal-one family. A coupled
operation with a complete numerator identity remains a distinct
possibility; its existence and rank are open.

## Map and integrality controls

At $H=2$, forcing 59 has the primitive full source word
$(1,1,5,1,1,1)$ and phases
$589,913,1399,133,229,373$. Its difference loop is
$57,-3,-93,57$ with forcing $177$.
The seed does not decrease; $v_2(177-57)=3>H$.
The forcing-one identity $c=2^H-1$ is essential.

The comparison cycles have these primitive period and exponent totals:

| Map and starting value | Period | Total exponent | Failed source hypothesis |
| --- | ---: | ---: | --- |
| $3x-1$ through 5 | 2 | 3 | Forcing has the wrong sign |
| $3x-1$ through 17 | 7 | 11 | Forcing has the wrong sign |
| $3x+1$ through $-5$ | 2 | 3 | Source is negative |
| $3x+1$ through $-17$ | 7 | 11 | Source is negative |
| $3x+1$ through $-1$ | 1 | 1 | Source is negative |
| $5x+1$ through 13 | 3 | 7 | Multiplier five fails the descent inequality |
| $5x+1$ through 17 | 3 | 7 | Multiplier five fails the descent inequality |

Their even-period, even-total repeated lifts pair identical phases,
so have half-height zero rather than the target's nonzero height.
The comparison is not a claim that all cycles of those maps have
height zero. For multiplier five the proof would require
$(5/2)^n\le2^n-1$, already false for $n\ge2$.
The
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/evidence/_index|original source evidence]]
also retains the local $(213,35)$ lift control; its local integer
congruence is not a substitute for whole-loop integrality.
