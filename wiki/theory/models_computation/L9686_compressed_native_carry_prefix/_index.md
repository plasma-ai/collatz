---
name: theory/models_computation/L9686_compressed_native_carry_prefix
title: "L9686: compressed native carry prefix"
desc: "An unbounded offset family synchronized with long source ascents, with exact valuations and strict whole-prefix charge control."
tags: []
sources: []
id: L9686
statement: "For positive odd t and L>=3, put x_0=2^(L+1)t-1, y_0=(x_0+3)/2 and J=floor((L-1)/2). For 0<=j<=J, the first j native 3x+1 odd steps of x_0 have exponent one and those of y_0 have exponent two, with x_j=3^j*2^(L+1-j)t-1 and y_j=3^j*2^(L-2j)t+1=(x_j+2^(j+1)+1)/2^(j+1). Every y_j exceeds one. Over the first J target steps the whole maximum is 3*2^L*t+4, strictly below the first source production 3*2^(L+1)*t-2. At y_J the next native exponent is one for odd L, and 2+v2(3^(L/2)*t+1) for even L. No cyclic return is asserted."
status: proved
tier: 0
depends_on: []
created: 2026-10-28T02:58:53Z
updated: 2026-10-28T02:58:53Z
---

# L9686: compressed native carry prefix

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9686_compressed_native_carry_prefix/_proof|_proof]]: Induction on the synchronized prefix, its complete production maximum, and the exact next exponent.

***

The offsets grow as $2^{j+1}+1$ but have a closed formula. A bounded list of
offset states is therefore unnecessary for this prefix. The unresolved step is
to return these states to compatible cyclic cut coordinates.

**Standing.** Author-recorded tier 0, with the
[[theory/models_computation/L9686_compressed_native_carry_prefix/_proof|direct native proof]].
No independent or formal verification is asserted.

## Verification

The following checks all valuations, carry relations and charges for
$3\leq L\leq40$ and $t=1,3,\ldots,31$:

    uv run --no-sync python wiki/research/models_computation/native_offset_descent/evidence/main.py

The all-parameter assertion follows from the proof, not the finite replay.

## Roadmap

No author-proof obligation remains for the prefix formula.
[[research/models_computation/native_offset_descent/_index|The open cycle-cover sketch]]
needs admissible returns after the stated next transition, while preserving
counts, exponent sums and the full height bound.
