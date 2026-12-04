---
name: theory/models_computation/source_elimination/L10057_guarded_native_exit_payments
desc: "Three exact positive donor progressions beat the unchanged original rank, with native clocks and explicit limits on repeating their entry guards."
tags: []
sources: []
id: L10057
statement: "For T the shortcut 3x+1 map and rho canonical rank, each of the following pairs, for integer u>=0, has positive odd source n and donor h, with rho(h)<rho(n)=n+1 and the stated native merger: (n,h,t,q)=(807+7558272u,447+4194304u,5,20), (4699+279936u,4399+262144u,0,11), and (2139+98304u,2031+93312u,14,6). Their source/donor words are respectively 11101/11111101110010111100, empty/11110101010 and 11011101111100/111101. In each family all source ranks up to and including the merger are at least the original rank. The first two entry guards admit every finite {1101110,1110110} extension of their respective first block, but neither guard can recur at source clocks t>=14 on an infinite native word in that language. The third family follows its actual exit at clock 10 and retains the original price."
status: proved
tier: 0
depends_on: [L10050]
created: 2026-10-28T20:13:47Z
updated: 2026-10-28T20:21:08Z
---

# theory/models_computation/source_elimination/L10057_guarded_native_exit_payments

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L10057_guarded_native_exit_payments/_proof|_proof]]: Three exact positive donor progressions beat the unchanged original rank, with native clocks and explicit limits on repeating their entry guards.

***

The [proof](_proof.md) gives full words, affine constants, complete divisor
formulas, price inequalities and all physical clocks. These are
particular guards, author-recorded at tier 0. They are not a general donor
selector or a positive-integer survivor exclusion.

**Dependency role.**
[[theory/models_computation/source_elimination/L10050_native_meeting_cells/_index|L10050 supplies the canonical-rank induction consumer and native-word residue criterion]].
The third family is an explicit original-price application of the B-address
merger in L5150, not a new claim about that reduction.

Run `uv run --no-sync python -O wiki/research/models_computation/native_quotient/evidence/main.py --part incoming`.
It replays the positive heads and all native letters, checks full ranks,
constructs finite GE extensions, and derives the exact late ternary-residue
exclusions. The parameter-uniform conclusions use the progression proof.

## Roadmap

The three guards are proved at author scope. A changing incoming word at
changing actual source cuts is still required by the
[[research/models_computation/native_quotient/_index|general coverage and exhaustion gaps]].
