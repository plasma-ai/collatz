# L601 definition-source standing

The wider L601 proposition is not assumed. The reviewer must confirm the selected definitions are well-defined without its unproved assertions. The frozen and current extracts below identify the definition source only.

## Frozen source

id: L601
status: proved
tier: 0
lean: Collatz.L601.claim
depends_on: [L527, L529, L577, L379]

wiki/standing.md

| L601 | [tape infinitude form](../../../../../../../../../../g1_tower/L601_tape_infinitude_form/_index.md) | g1_tower | proved | 0 | `Collatz.L601.claim` |

wiki/lemmas.md

| L601 | THE TAPE-INFINITUDE FORM — L527 ⟺ TIF*; the block machinery removed. `T` the shortcut map. For a parity word `w = (ω_0, ω_1, …)` put `O_N = Σ_{k<N} ω_k`, and let `C_N` be the cylinder carry `C_0 = 0`, `C_{N+1} = 3^{ω_N} C_N + ω_N 2^N`, so that any seed realizing the word satisfies `2^N x_N = 3^{O_N} n + C_N`. The 2-adic seed of `w` is `ν(w) := lim_N (−C_N 3^{−O_N}) ∈ Z_2`, the limit of the prefix-compatible cylinder residues `R_N ≡ −C_N 3^{−O_N} (mod 2^N)`. Write `S_N := Σ_{k<N} ω_k 2^k 3^{−O_{k+1}}` (≥ 0) and `P_N := 3^{O_N}/2^N`; a property is positional when it is a function of the parity word alone. Since `C_N = 3^{O_N} S_N`, the cylinder identity reads, exactly, `x_N = P_N·(n + S_N)`, so with `1 ≤ n < ∞` fixed and `P_N(1+S_N) ≤ x_N ≤ n·P_N(1+S_N)`: DIV*(w)  :≡  P_N (1 + S_N) → ∞ — positional, and equivalent to divergence for every seed `n ≥ 1`, in the kernel's own sense (`Collatz.L529.DivergentOrbit` is `Tendsto … atTop atTop`, i.e. `x_N → ∞`, and `Collatz.L527.statement` consumes it). H1 is positional (the run law; the positionality inventory on this card). `ν(w) ∈ Z_{≥0}` iff its binary expansion terminates — a 2-adic integer is a non-negative rational integer exactly when it has finitely many nonzero binary digits. PROPOSITION. Let `w` satisfy DIV*(w) and H1(w). If `ν(w)` has finitely many nonzero binary digits then `ν(w)` is a positive integer whose `T`-orbit is divergent and satisfies H1 — i.e. an L527 counterexample. Conversely, every L527 counterexample yields such a `w`. COROLLARY (the tape-infinitude form). L527 is exactly: (TIF*) for every parity word `w` with DIV*(w) and H1(w), the 2-adic seed `ν(w)` has INFINITELY MANY nonzero binary digits. No class restriction: the hypothesis of L527's horn — divergence *and* H1 — is positional in full, and the single non-positional input in the problem is integrality of `ν(w)`. An equivalence, never a reduction. [map: T] | g1_tower | proved | 0 | `Collatz.L601.claim` | [L601_tape_infinitude_form](../../../../../../../../../../g1_tower/L601_tape_infinitude_form/_index.md) |

## Current commissioning branch at preparation

id: L601
status: proved
tier: 0
lean: Collatz.L601.claim
depends_on: [L527, L529, L577, L379]

wiki/standing.md

| L601 | [tape infinitude form](../../../../../../../../../../g1_tower/L601_tape_infinitude_form/_index.md) | g1_tower | proved | 0 | `Collatz.L601.claim` |

wiki/lemmas.md

| L601 | THE TAPE-INFINITUDE FORM — L527 ⟺ TIF*; the block machinery removed. `T` the shortcut map. For a parity word `w = (ω_0, ω_1, …)` put `O_N = Σ_{k<N} ω_k`, and let `C_N` be the cylinder carry `C_0 = 0`, `C_{N+1} = 3^{ω_N} C_N + ω_N 2^N`, so that any seed realizing the word satisfies `2^N x_N = 3^{O_N} n + C_N`. The 2-adic seed of `w` is `ν(w) := lim_N (−C_N 3^{−O_N}) ∈ Z_2`, the limit of the prefix-compatible cylinder residues `R_N ≡ −C_N 3^{−O_N} (mod 2^N)`. Write `S_N := Σ_{k<N} ω_k 2^k 3^{−O_{k+1}}` (≥ 0) and `P_N := 3^{O_N}/2^N`; a property is positional when it is a function of the parity word alone. Since `C_N = 3^{O_N} S_N`, the cylinder identity reads, exactly, `x_N = P_N·(n + S_N)`, so with `1 ≤ n < ∞` fixed and `P_N(1+S_N) ≤ x_N ≤ n·P_N(1+S_N)`: DIV*(w)  :≡  P_N (1 + S_N) → ∞ — positional, and equivalent to divergence for every seed `n ≥ 1`, in the kernel's own sense (`Collatz.L529.DivergentOrbit` is `Tendsto … atTop atTop`, i.e. `x_N → ∞`, and `Collatz.L527.statement` consumes it). H1 is positional (the run law; the positionality inventory on this card). `ν(w) ∈ Z_{≥0}` iff its binary expansion terminates — a 2-adic integer is a non-negative rational integer exactly when it has finitely many nonzero binary digits. PROPOSITION. Let `w` satisfy DIV*(w) and H1(w). If `ν(w)` has finitely many nonzero binary digits then `ν(w)` is a positive integer whose `T`-orbit is divergent and satisfies H1 — i.e. an L527 counterexample. Conversely, every L527 counterexample yields such a `w`. COROLLARY (the tape-infinitude form). L527 is exactly: (TIF*) for every parity word `w` with DIV*(w) and H1(w), the 2-adic seed `ν(w)` has INFINITELY MANY nonzero binary digits. No class restriction: the hypothesis of L527's horn — divergence *and* H1 — is positional in full, and the single non-positional input in the problem is integrality of `ν(w)`. An equivalence, never a reduction. [map: T] | g1_tower | proved | 0 | `Collatz.L601.claim` | [L601_tape_infinitude_form](../../../../../../../../../../g1_tower/L601_tape_infinitude_form/_index.md) |
