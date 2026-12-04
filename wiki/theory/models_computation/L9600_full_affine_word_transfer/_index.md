---
name: theory/models_computation/L9600_full_affine_word_transfer
title: "L9600: full affine word transfer across arbitrary densities"
desc: "An exact affine identity pays the entire edited divisor; 6-smooth coefficient denominators give an exact reduced-denominator rule without requiring equal word densities."
id: L9600
statement: "Let w,v be positive rational shortcut 3x+1 word cycles with full numerators S_w,S_v and positive divisors D=2^p-3^k, D_v=2^q-3^l. If integers C>0,A,B satisfy C D S_v=D_v(A S_w+B D) and gcd(C,D_v)=1, then D|S_w implies D_v|S_v, and for any positive odd offset s, D|sS_w implies D_v|sS_v. These conclusions give every literal native phase, not only the initial value. If C is 6-smooth and X=S_w/D has reduced denominator d, then the reduced denominator of Z=(AX+B)/C=S_v/D_v is d/gcd(d,A). In particular an affine relation with nonzero slope plus or minus 2^a3^b, a,b integers, and additive coefficient in Z[1/6] preserves the reduced denominator. The statements impose no equality of source and target densities and assert no existence of a target word."
status: proved
tier: 0
depends_on: []
created: 2026-10-28T18:40:00Z
updated: 2026-10-28T18:47:16Z
---

# L9600: full affine word transfer across arbitrary densities

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9600_full_affine_word_transfer/_proof|_proof]]: Cancellation of the entire source divisor proves full target divisibility; reduced-denominator arithmetic identifies exactly when native scaling transfers unit integrality.

***

**Standing.** Author-recorded algebraic theorem, with the complete
[proof](_proof.md). Neither independent review nor formal verification
is asserted. A fixed-point relation assumes or constructs a target;
it does not force one from an arbitrary ordinary source.

The [[research/models_computation/finite_binary_carry_surgery/whole_word_selection/physical_returns/arithmetic_limits|arithmetic analysis]]
explains the distinction between a full numerator identity and a
common-divisor proxy. It also identifies terminal collapse at unit
conductor as an unresolved obstruction to source forcing.

## Verification

From the repository root:

    uv run --no-sync python wiki/research/models_computation/finite_binary_carry_surgery/whole_word_selection/physical_returns/evidence/main.py

The evidence checks a nonproportional full-cofactor identity, the failure
of unrestricted rational coefficients to transfer unit integrality,
and the exact prefix and pure-return identities used by L9601. The
general implication and denominator formula are proved algebraically.

## Roadmap

The stated conditional transfer is proved. Constructing a strictly
capped, nonterminal target from an arbitrary unit source remains open
in the [[research/models_computation/finite_binary_carry_surgery/whole_word_selection/physical_returns/_index|whole-source selector sketch]].
