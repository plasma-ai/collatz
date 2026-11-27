---
name: theory/models_computation/source_elimination/L5494_variable_terminal_guards
desc: "Two unbounded odd-run merger languages at a ternary terminal, with exact original-rank guards and a summable original-source parameter tail."
tags: []
sources: []
id: L5494
statement: "Use the positive original family B,A,n,p,R of L5493. Choose (h,c,E)=(2,5,A) when A=11 mod16, or (4,37,A-2) when A=19 mod64. Put z=(3^(A+1)-17)/2^(h+3), ell=v2(z+1), and w=(z+1)/2^ell. If w=5*3^(-ell-1) mod8, the original n and m_E=2*3^(E-1)-1 meet at clocks B+ell+h+60 and ell+h+6, at the odd integer (3^(ell+1)w-1)/4. The companion has rank2^E<rho(p)<R, and every source rank through the meeting is at least R. Each ell>=1 occurs for infinitely many originals in each of the two languages. For their union ell<=4B/3; total original mass 4/R^2 with ell>=H is at most4*2^(-ceil(3H/4)) for every integer H>=1. This is a parameter tail on the stated family, not an unresolved-return-depth bound."
status: proved
tier: 0
depends_on: [L5493]
created: 2026-10-27T07:53:00Z
updated: 2026-10-27T15:07:13Z
---

# theory/models_computation/source_elimination/L5494_variable_terminal_guards

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L5494_variable_terminal_guards/_proof|_proof]]: Exact neighbor-pair synchronization, two forward exponent adapters, original-rank bounds and a pointwise parameter-to-source-size estimate.

***

The [proof](_proof.md) records an unbounded merger language rather than
a finite list of parity words. Its rank threshold and mass belong to the
same original integer throughout. Standing is author-recorded.

The [successor analysis](../../../../research/models_computation/recursive_source_guards/_terminal_macros.md)
retains both nonterminal exits and the global coverage gap. The
[evidence](../../../../research/models_computation/recursive_source_guards/evidence/_index.md)
checks affine words, residue lifting, the rank formulas and native controls.

## Roadmap

The one-block parameter tail is summable, but a fixed original could still
make infinitely many unresolved returns with bounded block parameters.
No extinction conclusion follows without a rule excluding that possibility.

[[theory/models_computation/source_elimination/L5500_preterminal_phase_merger/_index|The earlier-phase certificate covers every original of the terminal family]]
under H(R), at source clock 58. The local successor questions here
remain mathematical questions, but their closure is not required
to cover those original labels. General fixed-original exhaustion
is still open.
