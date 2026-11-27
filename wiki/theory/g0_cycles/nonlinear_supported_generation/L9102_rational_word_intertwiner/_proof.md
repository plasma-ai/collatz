---
name: theory/g0_cycles/nonlinear_supported_generation/L9102_rational_word_intertwiner/_proof
desc: "Proof and exact scope of L9102."
tags: []
sources: []
created: 2026-10-28T09:28:51Z
updated: 2026-10-28T09:28:51Z
---

# theory/g0_cycles/nonlinear_supported_generation/L9102_rational_word_intertwiner/_proof

***

The slopes are positive rational numbers different from 1, since an odd
prime power cannot equal a power of 2. Let their fixed points be $p,p'$
and set $h(X)=H(p+X)-p'$. The intertwining identity becomes

$$
h(rX)=r'h(X).
$$

A nonzero finite zero or pole of $h$ would yield infinitely many distinct
zeros or poles along its orbit under multiplication by $r$. That is
impossible for a nonzero rational function, since $r>0$ and $r\ne1$.
Thus the only possible zeros and poles are at 0 and infinity. Factoring
the numerator and denominator over the complex numbers gives
$h(X)=cX^e$ for an integer $e$. Nonconstancy gives $c\ne0$ and
$e\ne0$. Substitution yields $r'=r^e$.

If the odd prime multiplier is the same, its valuation gives
$K'=eK$ and the 2-valuation gives $A'=eA$. Positive forward lengths
force $e>0$, excluding a pole at the source fixed point. For distinct
prime multipliers, the source prime valuation of $r'$ is zero whereas
that of $r^e$ is $eK\ne0$, a contradiction.

The offsets affect the centers but not the clock restriction. For
example, the 5x+1 word through 13 and the one through 17 have the same
slope. The map $H(x)=(x-13)^2+17$ intertwines the first word with the
second word presented twice. A blanket ban on nonlinear polynomial
identities would therefore be false; the theorem states their exact
clock restriction instead.

A residue-defined function such as $(35n+j(n))/59$ is not a single
rational function on an open domain. An identity at a finite set of
actual source states is also not a global rational identity. Neither
is classified by this proof. Likewise a changed-count native transfer
from the 5x+1 cycle through 13 to the cycle (1,3), whose clocks are
(3,7) and (2,5), does not contradict this theorem: it is not such an
intertwiner.
