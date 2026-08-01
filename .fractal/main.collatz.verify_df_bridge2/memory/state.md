---
name: state
desc: Current verified state of the digit-forcing alignment bridge commission.
tags: []
sources: []
created: 2026-08-01T00:39:05Z
updated: 2026-08-01T00:39:05Z
---

# state

The frozen commit is `402c91c37b7f9d86a5c41494dc53ab07a8dabaae`.
Isolation remains intact: no merge, no subscription, no inbox body read, and
all package reads came from `git archive` of that pin. The merge-base remains
the frozen commit.

The six-lot docket is closed in dependency order. Lots 1 (THEOREM A), 2
(COROLLARY B plus the M=1 witness), 4 (THEOREM N2), and 6 (the narrow
package-head dictionary/additionality claim) are `refutation-failed`. Lots 3 (THEOREM
N1 plus COROLLARY N1′) and 5 (THEOREM R2) are `refuted-as-stated`. `REPORT.md`
carries the complete per-lot contracts; the structurally disjoint legs are
`harness/lot1/reproduce.py` through `harness/lot6/reproduce.py`.

Lot 3 falls because N1′ conflates exact
`δ(t,L) = floor(log2 Λ_t)-t-L` with lower-form
`δ̂(t,L) = floor(O_t log2 3)-t-L`, and because `deficit_trend.py` is not
exit-determining. Lot 5 independently repeats the scalar error: N1(3)--(4) use
`δ̂`, while R2's limsup partition uses exact `δ`, yet R2(4) calls them one
functional. On strict past `0^(t-8)1^7 0` followed by maximal `11` and exit
`0`, `δ=1`, `δ̂=9-t`, and their gap is unbounded. R2 also asserts a whole
interior wedge while conceding its general pd inventory as a routine gap. The
endpoint `w**` forcing, suffix inventory, strong H1, DIV*, aperiodicity, and
exact super-criticality survived.

The frozen page explicitly consumes L577 although the seed's row-context list
omitted it. Live L577 is tier 1, unstaled, and byte-equal to the pin; radio
`C1B21083` records the seed defect. L260 is live tier 2. L601 is live tier 0,
but only its self-contained definitions are used; no TIF* equivalence is a
premise.
