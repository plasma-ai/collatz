---
name: theory/g0_cycles/L2551_balanced_word_conductor
desc: "A mechanical exponent word has numerator gcd exactly the factor introduced by repeating its reduced-count mechanical word."
tags: []
sources: []
id: L2551
statement: |
  Let m>=3 be odd, K>=1 and A>=K be integers, and rho be an integer.
  Set S_j=floor((j*A+rho)/K)-floor(rho/K), w_j=S_(j+1)-S_j,
  D=2^A-m^K, and N_w=sum_(j=0)^(K-1) m^(K-1-j)*2^S_j.
  If d=gcd(K,A), k=K/d and a=A/d, then
  gcd(N_w,abs(D))=abs((2^A-m^K)/(2^a-m^k)).
  In particular coprime counts give gcd(N_w,abs(D))=1.
  The literal rational cycle for unit forcing b=+1 or -1 has
  conductor abs(2^a-m^k). This is a word-arithmetic statement,
  with no assertion that general ordinary words are mechanical.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T22:34:08Z
---

# theory/g0_cycles/L2551_balanced_word_conductor

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2551_balanced_word_conductor/_proof|_proof]]: Coprime mechanical discrepancies give a unit geometric sum; repetition supplies exactly the additional gcd.

***

**Standing.** Author-recorded proof, tier 0; no independent review is
claimed. Read [_proof.md](_proof.md). From the repository root run
`uv run --no-sync python -O wiki/research/g0_cycles/higher_support_literal_descent/source_lattices/evidence/main.py --only arithmetic`.
The 102200 exact cases test the stated formula; the proof supplies its
unbounded quantifiers.

The result identifies the arithmetic of the minimizers in
[[theory/g0_cycles/L2549_balanced_word_minimax/_index|the balanced minimax theorem]].
It does not rule out a lower same-count word in the original gcd class.
The [[research/g0_cycles/higher_support_literal_descent/source_lattices/_index|source-lattice argument]]
exhibits such a literal descent and separates arithmetic folding from
positive-word decoding.

## Roadmap

The mechanical-word formula is complete at author standing. A uniform
changed ordinary target from arbitrary hypothetical positive sources
remains open.
