---
name: theory/g0_cycles/L11669_conditional_single_loop_exclusion
desc: "Full integer admission excludes the single-loop anti-state family under an explicit logarithmic bound and the retained period floor."
tags: []
sources: []
id: L11669
statement: |
  Let u,v,w>=0, P=(2^[u+1],5,1^[v],4,1^[w+3],2,1), Q=(2^[u],3,1^[v+2],2,5,1^[w],3,1,1), U=(1,1,3)P(2,1,3), V=(5,1,1)Q(1,1,2), t=u+v+w+14, R=2u+v+w+28, and H=2^R-3^t>0. Put F=12899*2^(v+w+11)+112*3^(w+11)*2^v+3^(v+w+14). Then q(UV)=H/gcd(H,F). If t>=200 and Lambda=R log 2-t log 3>=R^(-13.3), then q(UV)>1. Consequently, assuming this logarithmic estimate for every positive such Lambda and the ordinary primitive-period floor K>=1636, no word in this single-loop family is an ordinary positive cycle. No exclusion of arbitrary loop lists is asserted.
status: proved
tier: 0
depends_on:
- L11668
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T19:34:04Z
---

# theory/g0_cycles/L11669_conditional_single_loop_exclusion

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L11669_conditional_single_loop_exclusion/_proof|_proof]]: An exact quotient, an exponential numerator bound and the explicitly conditional ordinary exclusion.

***

**Statement.** The specified single-loop source has exact admission H|F.
Under the explicit logarithmic hypothesis it cannot be ordinary at
t>=200; the retained finite period floor then excludes the remaining
ordinary cases. The [proof](_proof.md) keeps both inputs separate.

**Standing.** Author-recorded conditional proof, tier 0. The logarithmic
input is the published Rhin Proposition, with the precise specialization
identified in the proof; its Padé construction is not re-proved here.
No independent review or Lean warrant is claimed.

**Dependency roles.**
[[theory/g0_cycles/L11668_antiperiod_fold_coalescence/_index|L11668 supplies the literal family, conductor and original primitive period]].

**Evidence.** From the repository root run
`uv run --no-sync python -O wiki/research/g0_cycles/nonaffine_words/antiperiod_admission/evidence/main.py`.
The [[research/g0_cycles/nonaffine_words/antiperiod_admission/evidence/_index|replay]]
checks the quotient algebra, exact induction constants and contrasting
many-loop controls. It does not certify the external logarithmic input.

## Roadmap

The conditional statement is proved. The
[[research/g0_cycles/nonaffine_words/antiperiod_admission/mixed_loops|many-loop limitation]]
shows why the numerator bound is not a general source-coverage theorem.
