---
name: theory/g0_cycles/literal_compensation/L10630_terminal_native_controls/_proof
desc: "Author proof of L10630, including its exact hypotheses, controls and limitations."
tags: []
sources: []
created: 2026-10-29T10:30:40Z
updated: 2026-10-29T10:30:40Z
---

# theory/g0_cycles/literal_compensation/L10630_terminal_native_controls/_proof

***

## Exact census proof

For forcing $b>0$ and a cycle minimum $z$, the product identity gives
$2^az^k\le(3z+b)^k$. At each period $k$, a positive cycle requires
$a\ge\operatorname{bitlength}(3^k)$. The bound decreases as $a$
increases. Taking the maximum exact integer bound over $k\le P$ gives
the following complete ranges of possible odd minima.

| $b$ | $P$ | Bound on minimum | Counts attaining the bound |
| --- | --- | --- | --- |
| 53 | 17 | 7778 | $(17,27)$ |
| 59 | 6 | 1877 | $(5,8)$ |
| 251 | 50 | 299213 | $(41,65)$ |

For every odd integer in each range, the evidence performs at most $P$
exact odd steps. It stops early only on a return to that start or a drop
below it. A minimum of a cycle of period at most $P$ cannot drop below
itself and must return within $P$ steps. This proves completeness,
independently of trajectory growth elsewhere.

The exact words, phases and recomputed census agree with the statement.
For native 59 the six nonfixed maxima are559,571,751,775,967,1399, all
at period 6 and total10. The least is through 217. Native 53's nonfixed
cycle has counts $(17,29)$, and native 251's two nonfixed cycles have
counts $(40,74)$ and $(50,80)$. The native 251 period 40 minimum 91 is
less than251, so it is not an above-forcing target; it is nevertheless
a positive lower-rank cycle.

## Consequences and limitations

A rule admitting native 53 through 103 and always producing a nonfixed
positive cycle below its original rank is false. The same applies to
native 59 through 217. A rule admitting native 251 through 1445 and always
producing a lower cycle entirely above forcing is false. The latter
statement cannot be broadened to all positive targets: the cycle
through 91 is an explicit counterexample to that broadening.

Positive affine chart coefficients do not imply above-forcing preservation,
even at actual source phases. The exact examples are

$$
\frac{5(899)+89093(125)}{131072}=85<125,\qquad
\frac{9(1445)+41(251)}{256}=91<251.
$$

Both inputs belong to above-forcing native sources; both outputs belong
to smaller positive native cycles. The second is the complete point
return of L10628. Hence a barrier based on native terminality must state
both its input admission and its output requirement.

Native 53 has coprime primitive totals $(17,29)$, and native 59 has an
even-total primitive source. Their roles cannot be disposed of by
restricting attention to artificially repeated even-even controls.
Neither is a unit-forcing integer source. No theorem here prohibits a
source-conditioned supplier using full normalized ordinary admission.

## Verification record

Author-recorded full argument at tier 0. The fixed certificate checks and
finite enumerations described above are reproduced by
`wiki/research/g0_cycles/higher_support_literal_descent/closed_return_repairs/evidence/main.py`, with explicit failure checks active under
Python optimization. They do not constitute independent review or a proof
of the missing all-source implication.
