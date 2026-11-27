---
name: theory/g0_cycles/L2595_literal_unit_cut_completion
desc: 'L2595: a balanced combination of literal unit rows completes any nonzero small balanced cut to two strict cuts with positive constant sum; a zero input stays on the boundary.'
tags: []
sources: []
id: L2595
statement: >-
  Let a connected cyclic rational source satisfy
  2^e_i*y_(i+1)=3*y_i+1 with every y_i>1 and positive integer e_i.
  There are rows i,j with e_i=1 and e_j=b>=2. Put L=2^b-2
  and J(X)=(2^b-3)*(2*X_(i+1)-3*X_i)
  +(2^b*X_(j+1)-3*X_j). Then J has balanced integer coefficients
  and J(y)=L. For any balanced integer-coefficient linear form F
  and positive integer M with 0<F(y)<M, the forms
  F_1=L*F and F_2=M*J-L*F are balanced, integer-coefficient,
  have values strictly between 0 and L*M, and sum to L*M at y.
  On any integer unit realization X of the same rows with M dividing
  F(X), both F_1(X),F_2(X) are divisible by L*M.
  When F(y)=0 instead, this construction gives F_2(y)=L*M.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T16:42:13Z
updated: 2026-10-27T16:42:13Z
---

# theory/g0_cycles/L2595_literal_unit_cut_completion

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2595_literal_unit_cut_completion/_proof|_proof]]: Balanced literal-row constants, complementary strict cuts, and the exact offset and zero-input boundaries.

***

The [proof](_proof.md) keeps a literal constant inside a homogeneous
balanced vertex form. It completes a nonzero strict certificate but
does not produce that certificate, decide its sign, or handle a zero
input by strictness. On an integer source the original nonzero small
divisible cut already gives a contradiction.

**Verification record.** Complete author-recorded proof, tier 0. The
[[research/g0_cycles/shared_integer_values/weighted_thresholds/evidence/_index|shared
exact checker]] checks the ordinary-prefix example, all eight literal
controls, and the offset-five and offset-59 normalized completions and
integer clearings. No independent review or formalization is claimed.

## Roadmap

The conditional completion is proved. Supplying its nonzero strict
input remains open in the
[[research/g0_cycles/shared_integer_values/weighted_thresholds/cut_coupling|weighted
threshold sketch]], with its compatible-zero case explicit.
