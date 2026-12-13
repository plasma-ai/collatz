---
name: theory/models_computation/tao_power_rate/L13832_odd_threshold_crossings/_proof
desc: |
  Bound offset moments by summing norms over
  suffix lengths. Count first crossings by parity
  at the rational source and by the number of
  different maximizing prefixes on positive lifts.
tags: []
sources: []
created: 2026-12-13T10:50:01Z
updated: 2026-12-13T10:50:01Z
---

# theory/models_computation/tao_power_rate/L13832_odd_threshold_crossings/_proof

[[theory/models_computation/tao_power_rate/L13832_odd_threshold_crossings/_index|..]]

***

## The offset and its moments

At any ordinary unit one can prepend an odd return
from an ordinary unit. Indeed some $g\ge1$ makes
$2^g v$ congruent to four modulo nine, since two
generates the units there. The inverse is $(2^gv-1)/3$.
This extension increases the offset by the new additive
term times the positive slope of the old path. Use
one positive lift for both depths to see monotonicity.

In the forward order write a gap word as $g_1,\ldots,g_n$.
A suffix of length $i$ with gap sum $H$ contributes
$3^i2^{-H}/3$ to the offset, from the additive term
at the first departure of that suffix. A given suffix
requires one class of targets modulo $3^i$ since its
inverse has to be ternary integral. Let $A_i(z)$ be
the supremum of $3^i2^{-H}$ over suffixes admissible
at $z$, or zero for an empty set. For $1<p<2$,
$$
 \int A_i^p\,dm
 \le \sum_{g_1,\ldots,g_i\ge1}3^{-i}
           (3^i2^{-\sum g_j})^p
 =\left(\frac{3^{p-1}}{2^p-1}\right)^i .
$$
The base is less than one. The function
$\ln(2^p-1)-(p-1)\ln3$ is strictly concave and
vanishes at one and two. The $L^p$ norms are
summable. Since $M\le\frac13\sum_{i\ge1}A_i$,
this proves (1) also for smaller positive exponents.

## Inverting at the threshold

At depth $n\ge1$ count pairs
$$
      (z\bmod 3^{n+1},y),\qquad
      y>0\ {\rm odd},\qquad M_{n-1}(z)\le y<M_n(z).
$$
Take the maximizing word at an ordinary lift $v$ of
$z$. Invert this same word at $y$. Every inverse step
on a rational with odd numerator and odd denominator
preserves those properties and produces a nonzero
rational. The successive forward gaps are the prescribed
ones, by $3((2^g u-1)/3)+1=2^g u$. Thus the rational
source is
$$
  x=2^{H_n}(y-M_n(z))/3^n=-d/3^n
$$
for a positive odd integer $d$, using $H_j$ for the
sum of the first $j$ gaps. The suffix after the first
gap was admissible at $v$, so its offset is at most
$M_{n-1}(z)\le y$. Inverting the suffix at $y$ gives
a nonnegative, hence positive, number. It equals
$(3x+1)/2^{g_1}$. This proves
$$
                        0<d<3^{n-1}.
$$
The lower bound $x>-1/3$ uses the first crossing.

At fixed $n$ the numerator $d$ determines $x$, the word
and $y$. For this word the two possible source residues
modulo three at the ordinary lift give at most two target
classes modulo $3^{n+1}$ by the forward slope. Thus
each numerator accounts for at most two pairs.

## Counting numerators

Take $n\ge2$, $l=\lfloor(n-1)\log_2 3\rfloor$ and
$j=\lfloor3l/5\rfloor+1\le n$. Each residue of $x$
modulo $2^l$ admits at most two possible $d$, since
$3^{n-1}<2^{l+1}$. Use the shortcut on odd-denominator
rationals with the usual two parity branches. Its
first $l$ parities determine the input modulo $2^l$.
Indeed two inputs with that word have output difference
$3^s2^{-l}$ times their difference, where $s$ counts
the odd steps. The output difference has odd denominator.

If $H_j\le l$, those parities contain more than $3l/5$
odd steps. There are at most $2^{l H_2(3/5)}$ such
words, with $H_2(t)=-t\log_2 t-(1-t)\log_2(1-t)$.
This follows by giving a one probability $3/5$
independently at each place. Each counted word has
probability at least $2^{-lH_2(3/5)}$.

If $H_j>l$, the first $j$ gaps determine those parities.
On the positive lift this prefix maximizes at its own
target by
[[theory/models_computation/tao_power_rate/L13830_product_on_one_ternary_period/_proof|L13830]].
Its word is fixed by the target class modulo $3^{j+1}$,
so there are at most $2\cdot3^j$ choices.

Both $H_2(3/5)$ and $(3/5)\log_2 3$ are below $39/40$.
Multiplying the count by the mass $3^{-n-1}$ of
one terminal class gives
$$
  \sum_{y>0\ {\rm odd}} m\{M_{n-1}\le y<M_n\}
          \ll 3^{-n/40}.
$$
The bound at $n=1$ holds as well. Each strict crossing
after depth $a$ occurs for the first time at exactly
one $n>a$. Summing proves (2).
