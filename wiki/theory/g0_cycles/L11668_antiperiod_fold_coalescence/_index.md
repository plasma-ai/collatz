---
name: theory/g0_cycles/L11668_antiperiod_fold_coalescence
desc: "A paired-word language cancels the full antiperiod factor, while every equal-half fold coalesces into the primitive source."
tags: []
sources: []
id: L11668
statement: |
  For any nonempty finite list of triples u_j,v_j,w_j>=0, set P_j=(2^[u_j+1],5,1^[v_j],4,1^[w_j+3],2,1), Q_j=(2^[u_j],3,1^[v_j+2],2,5,1^[w_j],3,1,1), U=(1,1,3)P_1...P_m(2,1,3), V=(5,1,1)Q_1...Q_m(1,1,2), and S=UV; n^[r] denotes r repetitions. The halves have counts t=6+sum_j(u_j+v_j+w_j+8) and R=11+sum_j(2u_j+v_j+w_j+17). Assume H=2^R-3^t>0 and put E=2^R+3^t. Then C(V)-C(U)=2E, q(S)=H/gcd(H,C(U)+C(V)), S is primitive of period 2t, and its only equal-half cuts are 0 and t. At every admitting positive odd forcing d, X_0-X_t=2d, v_2(C(U)+C(V))=2, and the folded seed Z=(X_0+X_t)/4 follows exact exponents 1,2,1 into source phase 3. Thus (C(U)+C(V))/4 is not the carry of any positive word with counts (t,R). If u_1=0, J=(27X_0-13d)/512 is a positive odd integer with exactly one transient step before entering source phase t+4. This language contains sources with unbounded original period and normalized minimum, even with uniformly bounded runs of each letter.
status: proved
tier: 0
lean: Collatz.L11668.claim
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-11-25T01:24:40Z
---

# theory/g0_cycles/L11668_antiperiod_fold_coalescence

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L11668_antiperiod_fold_coalescence/_proof|_proof]]: Literal state rows, full conductor, primitive cuts and two coalescing seeds for the antiperiod language.

***

**Statement.** The paired words defined in the statement have complete
antiperiod cancellation and a primitive source, but both equal-half folds
coalesce. The normalized minimum means the minimum integer phase divided
by the admitting forcing. The word convention and all properties are
proved in the [exact argument](_proof.md).

**Standing.** Author-recorded proof, tier 0. The declaration named in the
`lean:` field, `Collatz.L11668.claim`, exists in the Lean corpus and passes
the axiom audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide); it states every part of the statement above, the
unbounded-period family with uniformly bounded runs included. No
`Fidelity.lean` pins and no independent whole-statement fidelity audit of
that declaration are retained, so the tier stays as recorded.
No member with conductor 1 is asserted. Full cancellation of the other
factor H remains separate from the stated construction.

**Evidence.** From the repository root run
`uv run --no-sync python -O wiki/research/g0_cycles/nonaffine_words/antiperiod_admission/evidence/main.py`.
The [[research/g0_cycles/nonaffine_words/antiperiod_admission/evidence/_index|replay contract]]
retains exact rows, literal orbits, all cuts and large native controls.

## Roadmap

The construction is proved. The
[[research/g0_cycles/nonaffine_words/antiperiod_admission/_index|ordinary-source sketch]]
still needs the full H admission or an exclusion; coalescence does not
exclude the existence of the source.
