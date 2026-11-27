---
name: theory/g0_cycles/L11674_balanced_twisted_family_exclusion
desc: "A balanced Euclidean numerator conditionally excludes every coprime two-type Christoffel antiperiod source."
tags: []
sources: []
id: L11674
statement: |
  For coprime s,p>0, form the antiperiod word UV of L11668 with s loops (u,v,w)=(0,0,4) and p loops (0,0,8), ordered by sigma(j)=0 iff j*p mod (s+p)<s. Put t=6+12s+16p, R=11+21s+25p and H=2^R-3^t>0. A nonzero integer Nhat, obtained by balanced prefix reciprocity, satisfies ordinary admission implies H divides Nhat and abs(Nhat)<2^(3R/4+86)(s+p)^13. If R/t<8/5, t>=818 and R log 2-t log 3>=R^(-13.3), then ordinary admission is impossible. Consequently the logarithmic bound together with the retained ordinary minimum 330750 and original-period floor 1636 excludes this entire family. Arbitrary loop orders and general source coverage remain open.
status: proved
tier: 0
depends_on: [L11668]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T21:34:55Z
---

# theory/g0_cycles/L11674_balanced_twisted_family_exclusion

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L11674_balanced_twisted_family_exclusion/_proof|_proof]]: A balanced Euclidean numerator conditionally excludes every coprime two-type Christoffel antiperiod source.

***

**Statement.** For coprime s,p>0, form the antiperiod word UV of L11668 with s loops (u,v,w)=(0,0,4) and p loops (0,0,8), ordered by sigma(j)=0 iff j*p mod (s+p)<s. Put t=6+12s+16p, R=11+21s+25p and H=2^R-3^t>0. A nonzero integer Nhat, obtained by balanced prefix reciprocity, satisfies ordinary admission implies H divides Nhat and abs(Nhat)<2^(3R/4+86)(s+p)^13. If R/t<8/5, t>=818 and R log 2-t log 3>=R^(-13.3), then ordinary admission is impossible. Consequently the logarithmic bound together with the retained ordinary minimum 330750 and original-period floor 1636 excludes this entire family. Arbitrary loop orders and general source coverage remain open.

**Standing.** Author-recorded proved statement, tier 0. The
[proof](_proof.md) gives the exact scope.
Any logarithmic estimate is an explicit hypothesis; no independent
review or Lean warrant is claimed.

**Dependency roles.** [[theory/g0_cycles/L11668_antiperiod_fold_coalescence/_index|L11668 supplies the literal antiperiod family and complete half-factor admission]].

**Evidence.** From the repository root run
`uv run --no-sync python -O wiki/research/g0_cycles/nonaffine_words/rotation_eliminants/evidence/main.py`.
The [[research/g0_cycles/nonaffine_words/rotation_eliminants/evidence/_index|exact replay]] checks the stated finite
domains and induction constants, not the external logarithmic theorem.

## Roadmap

The stated result has no remaining proof obligation at its author
standing. The [[research/g0_cycles/nonaffine_words/rotation_eliminants/_index|source-coverage sketch]] keeps its
limited consequence for L526 separate from the unrestricted supplier.
