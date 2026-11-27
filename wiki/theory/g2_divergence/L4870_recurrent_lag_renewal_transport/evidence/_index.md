---
name: theory/g2_divergence/L4870_recurrent_lag_renewal_transport/evidence
title: "L4870 — exact evidence and its scope"
desc: "Deterministic finite domains, exact controls and limits of the mathematical checks."
tags: []
sources: []
created: 2026-10-27T19:15:00Z
updated: 2026-10-27T19:17:30Z
---

# L4870 — exact evidence and its scope

[[theory/g2_divergence/L4870_recurrent_lag_renewal_transport/_index|..]]

[[theory/g2_divergence/L4870_recurrent_lag_renewal_transport/evidence/main.py|main.py]]: ...

***

The entry point checks carry extrema on all 2046 binary words of lengths
one through ten. It completes the paired ordinary histories for all
n=3 modulo four with 3<=n<4096, together with 23547 and 31435423:
1026 originals. It checks 31652 equal-lag comparisons and 21844 strict
record intervals. The counts pin this declared finite domain rather than
stand in for mathematical coverage.

The 800 fixed-clock mergers need no renewal calculation. For the remaining
pairs the checker certifies an eventual pair-and-lag cycle, confirms the
nonmerging terminal difference has magnitude one and certifies the periodic
return gaps. It then tests 1562 complete envelope instances of
49D_h<=48E and 9292 complete bounded-gap instances of D_h<=D_n+8L.
Omitted periods have identical depths or gaps and a strictly larger time
penalty. These are complete future suprema for the checked histories,
not arbitrary truncated maxima.

Exact controls include the equal discounted values at n=111 and the
changing-lag false certificate at n=7. The same driver preserves the
negative-root, rational-price and quinary-price controls used by the
open balance-price analysis. The reset-gap construction is checked at
q=4,6,10,50, after replaying the six symbolic whole-original completion
checks in L4862's evidence. Large originals there are represented by
integer formulas and exact modular exponentiation, not expanded binary
strings. No convergence of the half-source, cofinal lag-zero return or
complete record envelope is asserted for that counterfamily.

The driver resolves the L4862 evidence from its corpus-relative location.
It uses exact Python integers and fractions, explicit failure conditions
and tools.Checker, writes no output files and normally runs in a few
seconds. Full and quick modes have the same domain. No computation proves
the conditional hypotheses or L528.
