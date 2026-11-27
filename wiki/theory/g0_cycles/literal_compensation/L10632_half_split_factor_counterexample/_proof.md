---
name: theory/g0_cycles/literal_compensation/L10632_half_split_factor_counterexample/_proof
desc: "Author proof of L10632, including its exact hypotheses, controls and limitations."
tags: []
sources: []
created: 2026-10-29T10:30:40Z
updated: 2026-10-29T10:30:40Z
---

# theory/g0_cycles/literal_compensation/L10632_half_split_factor_counterexample/_proof

***

## Actual source and all possible smaller cycles

The full source word and every native phase are in the retained
`native.json` census through period 50. The minimum is1445 and the
maximum 319051; the primitive counts are $(50,80)$ and
$\gcd(251,1445)=1$. The exact census proof of
[[theory/g0_cycles/literal_compensation/L10630_terminal_native_controls/_proof|L10630]]
shows that the only positive native 251 cycles of period at most50 have
primitive counts $(1,2),(40,74),(50,80)$.

A word of counts $(25,40)$ fixing an odd positive native phase must be
a repetition of one of these deterministic primitive cycles. The only
eligible primitive period is1, whose25-fold presentation has total50,
not40. Hence no such half target exists. The same argument excludes
counts $(10,16)$ and $(5,8)$.

## Every actual proper factor

For each of the 50 cyclic starting positions and every length from1
through 49, the evidence extracts the actual source factor $u$. Set
$D(u)=2^{\sum u}-3^{|u|}$. Skip $D(u)\le0$ and powers of the single
letter 2, which give only the forcing fixed point. Every other factor
fails

$$
D(u)\mid x_{i+|u|}-x_i.
$$

This finite check covers all 2450 marked proper factors. It also checks
the equivalent word test $D(u)\mid251C(u)$: the actual path equation is

$$
2^{\sum u}(x_{i+|u|}-x_i)=251C(u)-D(u)x_i,
$$

and $D(u)$ is odd. Thus the two failures agree with full multiplicity;
no endpoint or source-conditioning hypothesis is discarded.

## Which implication is refuted

At the half split,
$D_0=252223018333$ is divisible by251 and
$\gcd(251,2^{40}+3^{25})=1$. All phases exceed the forcing. The two
claimed conclusions, a half target or an eligible actual closing factor,
both fail. This is therefore a counterexample to that half-split rule.

However $\gcd(50,80)=10$, so the finest reduced counts are $(5,8)$ and
$2^8-3^5=13$. Since251 does not divide13, the source fails the crucial
hypothesis of
[[theory/g0_cycles/literal_compensation/L10621_fold_or_actual_factor/_index|L10621]].
That claim remains open. Powers of the letter 2 are expressly excluded
from the factor conclusion; asserting absence of those trivial closing
factors would be false.

The positive changed-count target of period 40 through 91 is available
in L10628, outside the half-target conclusion. Neither this native
failure nor that finite repair supplies or refutes an ordinary selector.

## Verification record

Author-recorded full argument at tier 0. The fixed certificate checks and
finite enumerations described above are reproduced by
`wiki/research/g0_cycles/higher_support_literal_descent/closed_return_repairs/evidence/main.py`, with explicit failure checks active under
Python optimization. They do not constitute independent review or a proof
of the missing all-source implication.
