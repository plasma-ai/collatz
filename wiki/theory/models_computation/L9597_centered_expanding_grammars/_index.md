---
name: theory/models_computation/L9597_centered_expanding_grammars
title: "L9597: native descent on two expanding centered grammars"
desc: "Two explicit cyclic word languages admit full-modulus native affine compilers with strict bounds on every shortcut phase and nonterminal unit outputs."
id: L9597
statement: "Use shortcut branches x/2 and (3x+s)/2, with positive odd integer s, and let H=10. Put B=11111101010100, C=10110110001111. Every positive native integer cycle whose cyclic word is a concatenation of B and H containing B has a positive native target obtained by B->C and H->H, with strictly smaller complete shortcut maximum; the map at cuts is Y=4X-3s and S(v)=4S(w)-3D. Separately put U=011111110011111101000, V0=110110110010011110101, V1=111111111011011010010, A_j=UH^jU and C_j=V1H^jV0 for j in {0,1}. Every positive native cycle whose cyclic word is a concatenation of A_0,A_1,H containing an A_j has a positive native target obtained by A_j->C_j and H->H, with strictly smaller complete shortcut maximum; the cut map is Y=(2X+s)/3 and 3S(v)=2S(w)+D. Here D=2^p-3^k and both targets preserve the full source type (p,k) and reduced odd denominator of the normalized fixed point. Every unit-offset target is nonterminal. There is no claim that an arbitrary nonterminal unit source has either decomposition."
status: proved
tier: 0
depends_on: []
created: 2026-10-28T15:45:00Z
updated: 2026-10-28T16:05:50Z
---

# L9597: native descent on two expanding centered grammars

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9597_centered_expanding_grammars/_proof|_proof]]: Centered defects give closed-source cut bounds; exact affine prefix comparisons and following-run estimates prove both complete maximum descents.

***

**Standing.** Author-recorded conditional construction. The
[proof](_proof.md) pays the entire divisor, every native parity, every
phase cap, and nonterminality. It does not prove L526.

The [[research/models_computation/finite_binary_carry_surgery/whole_word_selection/centered_states/affine_states|source-driven affine-state recurrence]]
constructs the second grammar by changing scale and odd count between
individual blocks, while closing both around a pair. The
[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/centered_states/grammar_limits|placement counterexample]]
shows why the restriction j in {0,1} cannot simply be removed.

## Verification

From the repository root:

    uv run --no-sync python wiki/research/models_computation/finite_binary_carry_surgery/whole_word_selection/centered_states/evidence/main.py

The evidence reconstructs every affine prefix inequality from the
literal words, the full numerator identities, native examples, and
the counterexamples to contracting-anchor and unrestricted-placement
inferences. These are author checks, not independent review.

## Roadmap

- [x] Full native modulus and strict complete phase bounds on both languages.
- [x] Explicit expanding atoms and arbitrary following H runs.
- [x] Unit nonterminality and exact placement limitation.
- [ ] Force a successful state path from an arbitrary complete unit source.
