---
name: theory/models_computation/L9617_source_derived_doubled_splice
title: "L9617: source-derived doubled words and a fully priced native splice"
desc: "source-derived doubled words and a fully priced native splice."
tags: []
sources: []
id: L9617
statement: "For binary words u,v of the same signature (p,k) with 1<=k<=p, put Q=2^p,A=3^k,D=Q-A>0,H=Q+A. Their concatenation has S_uv=A*S_u+Q*S_v and is an ordinary positive shortcut 3x+d cycle, for positive odd d, exactly when D|d*(S_u+S_v) and H|d*(S_u-S_v). Every length 2p word with 2k ones has a balanced length-p window, so all such half-word pairs enumerate the entire doubled signature, including powers. If two actual source cuts have odd positions s_j,v_j, any legal rankwise complementary reassignment gives S_u+S_v=S_B+S_C, transmitting the entire source divisor. Independently rounding cumulative positions between actual cuts of the one offset 233 source through 1489 produces u=1110110101100 and v=1000111101110, a primitive native period 26 cycle through 647 of maximum 15490 below the source maximum 23824. Its proper-arc representation retains the actual source arc R=0 from 23824 to11912, has U=1111011101110110101100100, Delta=24062143, J=271060040895, h=11265, and canonical ordinary power-endpoint exponent 17618471 with the full symbolic prefix maximum stated in the proof. This is not unit transfer: S_u+S_v is 1554 modulo 1631."
status: proved
tier: 0
depends_on: [L9605, L9606, L9613]
created: 2026-10-29T08:05:08Z
updated: 2026-10-29T08:09:13Z
---

# L9617: source-derived doubled words and a fully priced native splice

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9617_source_derived_doubled_splice/_proof|_proof]]: source-derived doubled words and a fully priced native splice.

***

**Standing.** Author-recorded, tier 0. The stated scope is not an
independent verification or a proof of L526.

The [argument](_proof.md) supplies the derivation or counterexample.

**Dependency roles.** [[theory/models_computation/L9605_terminal_word_completion/_index|L9605 supplies canonical power-endpoint completion]]; [[theory/models_computation/L9606_signed_splice_normal_form/_index|L9606 supplies the signed proper-arc decoder]]; [[theory/models_computation/L9613_cumulative_rounding_certificate/_index|L9613 supplies complete source-derived rounding cells and exact phase constraints]].

[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/source_rounding/joint_selection/_index|Joint whole-source selection]] explains the precise consequence
for the open ordinary unit-source supplier.

## Verification

Read the argument and run the [[research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/source_rounding/joint_selection/evidence/_index|local exact evidence]]:

    uv run --no-sync python wiki/research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/source_rounding/joint_selection/evidence/main.py

## Roadmap

The stated result is closed at author standing. The complete ordinary
unit-source existence implication remains open.
