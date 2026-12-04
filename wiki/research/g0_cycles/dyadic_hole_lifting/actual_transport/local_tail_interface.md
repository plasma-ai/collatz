---
name: research/g0_cycles/dyadic_hole_lifting/actual_transport/local_tail_interface
desc: "The exact TAIL interface used by the PT theorem, supplied at author scope by uniform single-state bounds."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T19:32:59Z
---

# research/g0_cycles/dyadic_hole_lifting/actual_transport/local_tail_interface

***


This is the explicit hypothesis of the conditional PT theorem. It is supplied
at author scope by
[[theory/g0_cycles/L8608_uniform_single_state_tails/_index|L8608's stronger single-state bounds]].
The interface remains stated in full to distinguish the PT implication
from its tail input. All probabilities refer to the unconditioned BOD
law of [[research/g0_cycles/dyadic_hole_lifting/actual_transport/conventions|the conventions]].

**TAIL.** There are absolute positive constants A,c such that, for all
sufficiently large K, every fixed integer kappa with |kappa|<=2^b, b>=1,
every fixed initial label a in the first ceil(C log(K+2)) rows, and
1024(b+16)<=r<=k0,

\[
 \Pr(x_a\ne\kappa,\ \alpha_a\ne\kappa,\ v_2(D(x_a-\kappa))\ge r)
       \le A\exp(-cr),
\]
\[
 \Pr(x_a\ne\kappa,\ v_3(D(x_a-\kappa))\ge r)
       \le A\exp(-cr).
\]

Here alpha_(K-1)=-1/3 and alpha_i=(2^e_i alpha_(i+1)-1)/3.
The constants and sufficiently-large-period threshold must be uniform over
the b,r,a,kappa ranges just displayed. In particular b is allowed to grow
as O(log log K); a statement only for each fixed shift separately would not
suffice. The two prime bounds are added, never multiplied.

L8608 proves, uniformly for every fixed rational center and 1<=r<=k0,
the bounds 2^(5/2)2^(-r/12) at two (for a<K-k0) and
2 exp(-r/18)+(2/3)^((r-21)/4) at three (for every cyclic a).
They imply this interface, since the initial logarithmic window lies below
K-k0 eventually and the excluded equality/alignment events only shrink it.
Both constants are uniform in the center's height, including b growing as
O(log log K). The proof uses a forward binary decoder and a backward
ternary decoder conditioned only on J, which fixes the closing exponent.

This composition removes an unproved TAIL premise from the author-scope
conclusion of
[[theory/g0_cycles/L8606_conditional_pair_terminal_rarity/_index|L8606]].
It neither raises a verification tier nor accepts the separate broader
fixed-recipe local-tail statements. A center chosen after observing the
source still needs a paid union over numerical values or another argument.
Finite decoder checks do not prove the probability estimate; L8608's
block-mass argument does so at its recorded author standing.
