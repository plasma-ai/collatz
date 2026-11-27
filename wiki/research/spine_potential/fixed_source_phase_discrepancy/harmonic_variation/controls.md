---
name: research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/controls
desc: "Signed-map cycles, five-map reference growth and fixed ordinary sources delimit the harmonic variation consumer."
tags: []
sources: []
created: 2026-10-28T10:00:00Z
updated: 2026-10-28T10:00:00Z
---

# research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/controls

***

The
[[theory/models_computation/pair_trace/L7798_harmonic_variation_consumer/_index|conditional consumer]]
uses positive carry and strict decay of the three-map fair reference.
Neither property can be omitted merely because the branch algebra is
available for other multipliers or signs.

## The negative-sign cycle defeats the homogeneous supplier

For shortcut $3x-1$, $5\to7\to10\to5$ is an ordinary positive cycle.
After $3h$ steps its coefficient is $(9/8)^h$ and its carry is
$5(8/9)^h$, so its reciprocal-realizer term grows.
At root $(5,9)$ use the negative-sign odd child and the same harmonic
function $f=L(r/q)-\log q$. The path of this cycle is a term in the
positive pole trace. With the same $K$, $\kappa$, $\gamma$ as the
three-map normalization, but with the negative-sign branch, it gives

$$
 (K_-^{3h}D_0)(5,9)
 \ge\frac{(9/8)^{5h/4}}5
 -\frac{(\log9+1)\kappa^{3h}
      +3h(\gamma/3)\kappa^{3h-1}\log3}{9}
 \longrightarrow\infty.
$$

The regular-part bound follows directly from $0\le U\le1$ and
$K_-(1/q)=\kappa/q$; it uses no orbit assumption.
Thus the bounded homogeneous root supplier itself is false in this
control, rather than being mistakenly applied to the cycle.

The local loss identity changes too: the odd shift is negative,
so its positive loss becomes a positive addition.
The plus-map upper bound
$M_{n,0}\le f(2,3)+n\log(4/3)/2$ cannot be transported unchanged.
At the actual negative-sign state $(5,9)$, the children are $(7,9)$
and $(7,27)$, and

$$
 f(7,27)-f(7,9)
 =18/7-\log3+U(7/9)-U(7/27)>0.
$$

The monotonicity of $U$ follows term by term from its series.

In the six-weight normalization, source 5 at $n=60$ has $o=40$,
$j=4$, terminal value 5, carry
$5764607523034234880/12157665459056928801$, and own-window term

$$
 \frac{10716513578298370081}{12157665459056928801}>\frac12.
$$

Its last coefficient at most one is at time zero, yet it returns after
three steps. The strict suffix-climb argument uses the positive sign.

## The five-map fair reference does not decay

For shortcut $5x+1$ and any $s>0$,

$$
 \kappa_5(s)=\frac{2^{-s}+(5/2)^s}{2}
   >(\sqrt5/2)^s>1.
$$

The strict first inequality is the arithmetic-geometric mean inequality.
The three-map proof uses $\kappa<1$ to pay the harmonic boundary and
linear-in-$n$ terms. This implication is lost for the five-map even if
one separately proves a base sign. Its corresponding base drift is
$\log(4/5)/2$, which alone is not a substitute for reference decay.

A local marking control also fails: at $(3,5)$ the children are
$(4,5)$ and $(8,25)$, so

$$
 f(8,25)-f(4,5)
   =15/8-\log5+U(4/5)-U(8/25)>0.
$$

Here $\log5<15/8$ follows from the rational logarithm enclosure in the
evidence. No divergent five-map orbit is assumed or inferred from a
finite prefix.

## Integrality and original endpoints

Every length-$n$ root word is identified with the unique ordinary
source $m\equiv2\pmod3$ in $[1,3\cdot2^n)$. More importantly, a fixed
such $m$ represents its own word at every sufficiently large depth.
Its terminal representative is the actual $T^n(m)$ and its conductor is
$3^{o_n(m)+1}$. The final contradiction uses that one fixed positive
term inside $B_n$, not typicality of a sequence of residue samples.

The retained first tests start from 27 and 31 and follow the same
positive suffixes 41 and 47 at total horizons 22, 55, 120, 400 and
2000. They check the actual terminal residue and conductor at each
horizon. The
[[research/spine_potential/fixed_source_phase_discrepancy/six_weight/source_payment/evidence/_index|original $I_{16}=(16,32]$ checks]]
retain the selected cuts and terminal phase at horizons 22 and 55.
The harmonic projection changes the signed test function; it does not
claim a translation-uniform estimate for those source intervals.

For the translated all-odd family $m=2^H-1$, the terminal value is
$3^H-1$. Its first odd suffix is $2$ modulo three and the root tree
ends at $(q-1,q)$ with $q=3^H$. This exact test retains the terminal
phase. The source grows with $H$; it cannot refute a bound with
constants depending on one fixed source interval, or replace the
fixed-source requirement in a proof.
