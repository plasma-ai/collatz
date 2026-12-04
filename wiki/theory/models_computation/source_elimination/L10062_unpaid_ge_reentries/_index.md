---
name: theory/models_computation/source_elimination/L10062_unpaid_ge_reentries
desc: "Original 27 has successive full binary-language entries before any eligible donor payment; rank stopping characterizes eventual payment under induction."
tags: []
sources: []
id: L10062
statement: "For the shortcut Collatz map let rho(n)=2^(a+b)*w when the odd part u satisfies u+1=2^a*3^b*w and gcd(w,6)=1. Original n=27 has rho(n)=28 and cannot meet any positive integer of rank below 28 at source clocks 0 through 56, at any donor clock. Its GE_bin entries at clocks 11 and 26 are respectively 91 and 167; each has ten matching letters in {1101110,1110110}^omega, and the first exits at clock 21. Its first rank decrease is at clock 57. More generally, for R>2 under termination of all originals of rank below R, eventual eligible-donor meeting, eventual rank decrease below R, and termination at 1 are equivalent for every original of rank R."
status: proved
tier: 0
depends_on: ["L10050"]
created: 2026-10-28T22:00:38Z
updated: 2026-10-28T22:13:47Z
---

# theory/models_computation/source_elimination/L10062_unpaid_ge_reentries

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L10062_unpaid_ge_reentries/_proof|_proof]]: Original 27 has successive full binary-language entries before any eligible donor payment; rank stopping characterizes eventual payment under induction.

***

For the shortcut Collatz map let rho(n)=2^(a+b)*w when the odd part u satisfies u+1=2^a*3^b*w and gcd(w,6)=1. Original n=27 has rho(n)=28 and cannot meet any positive integer of rank below 28 at source clocks 0 through 56, at any donor clock. Its GE_bin entries at clocks 11 and 26 are respectively 91 and 167; each has ten matching letters in {1101110,1110110}^omega, and the first exits at clock 21. Its first rank decrease is at clock 57. More generally, for R>2 under termination of all originals of rank below R, eventual eligible-donor meeting, eventual rank decrease below R, and termination at 1 are equivalent for every original of rank R.

The [proof](_proof.md) is author-recorded, tier 0; no independent
verification or whole-target conclusion is asserted.

**Dependency role.** [[theory/models_computation/source_elimination/L10050_native_meeting_cells/_index|L10050 supplies canonical heads and the rank-induction consumer]].

This is a counterexample to the specified timing and progress rules, not to eventual donor supply or Collatz. The [[research/models_computation/native_quotient/_rank_and_exits|actual-exit analysis]] preserves the later-cut alternative.

From the repository root run
`uv run --no-sync python -O wiki/research/models_computation/native_quotient/evidence/main.py --part closure`.
The finite exact checks test the stated constructions and counterexamples;
the universal conclusions use the written argument.

## Roadmap

The displayed statement is proved at author scope. The
[[research/models_computation/native_quotient/_index|general original-priced selector and same-integer exhaustion]]
remain open; this result does not supply either obligation.
