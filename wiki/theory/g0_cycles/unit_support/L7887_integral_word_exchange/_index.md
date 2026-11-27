---
name: theory/g0_cycles/unit_support/L7887_integral_word_exchange
desc: |
  Exact integral-source congruences govern block exchanges and exponent transfers, without implying support or strict descent.
tags: []
sources: []
id: L7887
statement: |
  For a positive-exponent word w of length k and sum A, put
  C(w)=sum_i m^(k-1-i)*2^(a_0+...+a_(i-1)) and D=2^A-m^k,
  where m>=3 is odd and the offset c is an odd integer. A periodic state
  is c*C(w)/D. For an integral source w=uvx, block transposition is integral
  exactly when D divides Delta=c*(d_v*C(u)-d_u*C(v)), where
  d_y=2^sum(y)-m^length(y). For a legal transfer of t>=1 exponent units
  between distinct positions i,j, the new word is integral exactly when
  D/gcd(abs(D),abs(c)) divides (2^t-1)*C(w[min(i,j)+1:max(i,j)+1]).
  For two altered blocks v,z of the same length and sum as w, with
  delta_v=C(v)-C(w), the doubled word is integral exactly when
  (2^(2A)-m^(2k)) divides c*(m^k*delta_v+2^A*delta_z).
  More generally, for any two nonempty positive-exponent words v,z and
  any integral source state n, put X_y=2^sum(y), Y_y=m^length(y),
  R_y=c*C(y)-(X_y-Y_y)*n, K=Y_z*R_v+X_v*R_z, and
  D'=X_v*X_z-Y_v*Y_z. The target concatenation has initial state
  n'=n+K/D' and is integral exactly when D' divides K; its positivity
  is c/D'>0. No equality of word lengths or exponent sums is required.
  These tests assume an integral source and assert neither support retention
  nor a strict smaller nontrivial cycle.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T23:06:53Z
---

# theory/g0_cycles/unit_support/L7887_integral_word_exchange

[[theory/g0_cycles/unit_support/_index|..]]

[[theory/g0_cycles/unit_support/L7887_integral_word_exchange/_proof|_proof]]: Exact argument, boundary hypotheses and literal controls.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) is
complete at its stated scope and has no independent verification warrant.
It does not prove a positive-cycle exclusion or a source-forced supply of
accepted rows.

**How to verify.** Read the proof and run the shared exact evidence from the
repository root:

    uv run --no-sync python wiki/theory/g0_cycles/unit_support/L7884_signed_pell_deflation/evidence/main.py

The elementary identities and literal witnesses are unconditional. The
executable separately labels its complete support-closure computations as
conditional on L7856 section 3; that premise is not used in this proposition.
The general changed-conductor controls are rebuilt by:

    uv run --no-sync python wiki/theory/g0_cycles/unit_support/L7888_pell_index_junctions/evidence/main.py

## Roadmap

The stated result is complete at author standing. Its application and the
remaining supplier are in
[[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/deflation_completion|the product and deflation analysis]].
