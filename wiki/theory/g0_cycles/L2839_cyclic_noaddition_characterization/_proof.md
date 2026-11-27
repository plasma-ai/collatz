---
name: theory/g0_cycles/L2839_cyclic_noaddition_characterization/_proof
desc: "Below mean exponent two, all-cut no-addition selects unit forcing or forcing seven with no exponent two."
tags: []
sources: []
created: 2026-10-27T13:00:00Z
updated: 2026-10-27T13:00:00Z
---

# theory/g0_cycles/L2839_cyclic_noaddition_characterization/_proof

[[theory/g0_cycles/L2839_cyclic_noaddition_characterization/_index|..]]

***

The mean bound forces a letter one. Rotate it to the end, so the
first inverse insertion starts from $r=1,L=2$. If $d\equiv1\pmod3$,
the selected digit is $j=2$ and the raw predecessor is $(10-d)/3$.
For it to be positive, a positive odd $d$ in this residue class can
only be $1$ or $7$. If $d\equiv2\pmod3$, the digit is $j=0$ and the
raw value $(2-d)/3$ is negative for every allowed $d$. This proves
the forcing restriction.

At $d=7$, a letter two at the end selects $j=0$ and has raw value
$-1$. Thus no letter two is allowed. Conversely suppose $d=7$ and
each letter is one or at least three. At an inverse insertion let
$z=r+Lj$, a positive odd integer with the selected divisibility.
If the letter is one, $(2z-7)/3$ integral forces $z\equiv5\pmod6$,
so $z\ge5$ and the predecessor is positive. If the letter is at
least three, positivity is immediate. Since $0<z<3L$,
the raw predecessor is also strictly below the new modulus $2^bL$.
Every insertion therefore needs no addition. The $d=1$ case follows
from the same positivity and upper-bound argument (or L2830).

At unit forcing the entire addition array consists of zeros for
every word of a fixed length. A function of that array is constant.
In particular the sum of additions is identically zero and the
indicator of $C_1$ is identically one. The latter returns the old
unweighted count; this is not a barrier to a new identity between
such counts, nor to weights involving other integer coordinates.

Exact finite tests cover all 14736 word/forcing combinations specified
in the evidence. On complete rooted full-source cells the sum-of-additions
weight is 1254 for $(3,5,59)$ and 72 for $(4,7,11)$, with respectively
36 and 8 full words, no half-swap fixed words, and no word satisfying
$C_d$. The unit full cells are empty. Thus this weight detects changed
forcing but supplies no nonzero term from a hypothetical unit source.
These complete cells do not establish the still-open exclusion under
the all-cut condition.
