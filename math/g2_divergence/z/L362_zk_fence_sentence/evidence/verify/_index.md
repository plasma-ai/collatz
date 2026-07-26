---
name: g2_divergence/z/L362_zk_fence_sentence/evidence/verify
desc: |
  Second-route check for L362 from the fresh-context adversarial
  round: an independent 2-adic lifting engine computes minimal twin
  realizers at the seven evidence intercepts (length 800) and 40
  fresh intercepts, hunting a cap violation z_i >= 3z -- held
  everywhere (max ratio 2.8656; the 2.9658 pin re-derived at
  gamma = 99/100); the conjugation identity swept on [-10^4, 10^4];
  B(u) >= 0 over all 2^14 length-14 words; D1 at exact irrational
  intercepts. Exit 0 = all attacks survived.
tags: []
sources: []
created: 2026-07-24T05:20:00Z
updated: 2026-07-24T05:20:00Z
---

# g2_divergence/z/L362_zk_fence_sentence/evidence/verify

[[g2_divergence/z/L362_zk_fence_sentence/evidence/_index|..]]

[[g2_divergence/z/L362_zk_fence_sentence/evidence/verify/main.py|main.py]]:
three-leg exact integer/rational harness with its own 2-adic lifting
engine: constructs minimal twin (3n-1) realizers at the seven
evidence intercepts (length 800) and 40 LCG-random rational
intercepts (length 300), hunting a z_i >= 3z cap violation that would
kill Lemma M2/M3, and re-derives the 2.9658 extremal pin at
gamma = 99/100; sweeps the conjugation identity on [-10^4, 10^4] and
checks B(u) >= 0 with exact c-linearity for all 2^14 length-14 words
by direct affine composition; and checks the D1 boundary pattern at
exact irrational intercepts via the integer power oracle. Exit 0 iff
all legs hold.

***

**Provenance.** `main.py` was written by the fresh-context verifier of
the z/c2 stragglers band during L362's adversarial verification round
and committed here verbatim from its staged copy (no edits; no flags
parsed -- `--quick` is accepted and ignored).

**What it adds.** A genuine counterexample hunt the primary evidence
never runs: the 2-adic lifting engine constructs minimal twin
realizers directly and would exhibit any z_i >= 3z cap violation --
which would kill Lemma M2/M3 -- at seven evidence intercepts to length
800 plus 40 fresh random rational intercepts. The word-length coverage
of the sign datum is deepened (all 2^14 length-14 words vs the
primary's length 12) on an independent exact-Fraction composition
route, and the D1 boundary pattern is checked at exact irrational
intercepts rather than rational stand-ins.

**Runtime.** ~1.4 s; no quick/full split.
