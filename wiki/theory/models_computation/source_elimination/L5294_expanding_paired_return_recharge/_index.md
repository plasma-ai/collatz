---
name: theory/models_computation/source_elimination/L5294_expanding_paired_return_recharge
title: "Expanding paired returns with an unbounded switch of binary budget"
desc: "Two native 22-letter returns expand the paired parameter, occur in an unpaid original-rank fixture, and allow arbitrarily large recharge on switching blocks."
tags: []
sources: []
id: L5294
statement: >-
  For the shortcut 3x+1 map and the oriented pair (3m-1,m), let a=3^14=4782969, N=2^22=4194304, d=a-N=588665, B1=6867833 and B2=6886265. The two word pairs displayed in the proof are native returns to (3f_j(m)-1,f_j(m)) on exactly m=2469887 mod N and m=4007935 mod N respectively, where f_j(m)=(a*m+B_j)/N>m for positive guarded m. They have no proper-prefix symbolic merger or same-orientation return identity. The source R=191439588352=2^10*186952723 realizes the first pair after the six-letter overlap; throughout its displayed 28-letter endpoint word, every physical odd-head normalization has rank at least 258735265792>R, and every direct incoming-fiber rank is at least R. With K_j(m)=d*m+B_j, a fixed block consumes exactly 22 from v2(K_j) per application. For every integer r>=1 there is a positive integer m that follows block 1 once and then block 2 exactly r times, with v2(K1(m))=33, v2(K1(f1(m)))=11 and v2(K2(f1(m)))=22r. Each r has its own finite native integer witness; no infinite switching orbit or universal smaller-source theorem is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T14:05:15Z
---

# Expanding paired returns with an unbounded switch of binary budget

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L5294_expanding_paired_return_recharge/_proof|_proof]]: Exact physical word identities, native source guards, and a positive integer congruence construction prove the specific return and switching statements.

***

The [proof](_proof.md) is author-recorded at tier 0. The result retains two
specific native return blocks, their fixed-original-rank fixture, and an
unbounded finite switching construction. The elementary fixed-block
affine-displacement identity is supporting algebra; no novelty is claimed
for a generic block-compression theorem.

**Consumer.** The pair (3m−1,m) arises after the interacting six-letter
prefixes of
[[theory/models_computation/source_elimination/L5293_native_quarter_seed_phase_obstruction/_index|L5293's quarter-source seed]].
This result rules out decreasing the pair parameter at every return and
rules out globally decreasing the binary defect of whichever block is
currently active. It does not rule out a measure using the original source
and the full carry history.

The unpaid fixture concerns only the stated actual-state normalizations and
direct incoming fibers, not every possible inverse source. The quantified
recharge family varies m with r; it is not one positive integer with
infinitely many prescribed returns.

## Evidence

From the repository root run:

```sh
uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/interacting_words/main.py
```

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/interacting_words/_index|The shared evidence]]
replays both exact word pairs, all native guards and ranks in the original
fixture, fixed-block examples and switches for r=1,2,3,5, and native
3x−1/5x+1 controls. The arbitrary-r construction is proved algebraically.
No global minimal-clock census, independent review, or formalization is
claimed.

## Roadmap

The stated returns and recharge construction are complete. The
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/interacting_words|interacting source-word argument]]
still needs a rule across actual block changes that supplies a smaller rank
than the fixed original source. The current block's finite repetition budget
does not provide that rule.
