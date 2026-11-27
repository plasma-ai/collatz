---
name: theory/g0_cycles/L8645_frozen_paired_ancestry_motifs
desc: "A nonzero cleared numerator prices every repetition of a paired motif and excludes short-period zero-debt ancestry."
id: "L8645"
statement: |
  Let alpha,beta be paired B-to-B words of the same length k with division
  counts A>B. Write Da=2^A-3^k,Db=2^B-3^k,ra=rho(alpha),rb=rho(beta).
  At an ordinary pair Y=2^e X+L put J=Da*Db*L+2^e*ra*Db-rb*Da.
  If N copies of this pair of words are inverted natively and ordinarily
  while the debt is nonnegative, then 3^(kN) divides J.
  For the crossing family e=24m+3,m>=1,L=(3*2^e-143)/17,
  if e>=3k+8 then J is nonzero and no positive-debt inverse path
  consisting of repetitions of this single motif, including a last partial
  repetition, can reach zero debt. No repetition supplier or bound for
  arbitrary changing motifs is asserted.
status: "proved"
depends_on: []
tier: 0
created: 2026-10-29T15:50:00Z
updated: 2026-10-29T16:13:43Z
---

# theory/g0_cycles/L8645_frozen_paired_ancestry_motifs

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L8645_frozen_paired_ancestry_motifs/_proof|_proof]]: A nonzero cleared numerator prices every repetition of a paired motif and excludes short-period zero-debt ancestry.

[[theory/g0_cycles/L8645_frozen_paired_ancestry_motifs/evidence/_index|evidence/]]: Exact replay of the stated finite scope of L8645.

***

**Standing.** Author-recorded proof, tier 0. The complete argument is in [_proof.md](_proof.md). No independent review or formal verification is claimed.

The [[research/g0_cycles/nonone_returns/source_ancestry/_index|source-conditioned ancestry argument]] states the target, the consumer and the remaining gap.

## How to verify

From the repository root:

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L8645_frozen_paired_ancestry_motifs/evidence/main.py
```

The [[research/g0_cycles/nonone_returns/source_ancestry/evidence/_index|evidence account]] states the exact domain, arithmetic, runtime and limitations. Finite replays do not prove a uniform closed-source bound.

## Roadmap

The stated result is proved at author scope. The source-conditioned cumulative bound for arbitrary mixed returns remains open in the linked research argument.
