---
name: theory/g0_cycles/L2372_word_realized_plus_factor_transport
desc: "Actual word-pair concatenation cancels the complete plus factor while retaining the two remaining source conditions."
tags: []
sources: []
id: L2372
statement: |
  For positive exponent words L,R of common clocks X=2^b,Y=p^n,
  with odd p>2, suppose P_p(R)-P_p(L)=k(X+Y). If positive words u,v
  have common clocks U,V and P_p(v)-P_p(u)=k(U-V), then Lu,Rv have
  numerator difference k(XU+YV). Minus pairs concatenate at the same k.
  The complete word LR satisfies P_p(LR)=(X+Y)(P_p(L)+kX).
  For p=3, fixed height H and original positive odd forcing f, an
  admissible odd reversal set on LR gives an ordinary full source exactly
  when qminus divides P_3(L)+kX and qM divides
   eps_R Y J_L+X J_R, where qminus=(X-Y)/gcd(X-Y,f(2^H+1))
  and qM=(X^2+Y^2)/gcd(X^2+Y^2,f(2^H-1)), and X>Y.
  Thus the complete plus factor cancels by a word identity, including
  when LR is primitive; no rank decrease or forcing-one supplier is
  asserted for an arbitrary source.
status: proved
tier: 0
depends_on: [L2368]
created: 2026-10-27T23:25:00Z
updated: 2026-10-27T23:27:13Z
---

# theory/g0_cycles/L2372_word_realized_plus_factor_transport

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2372_word_realized_plus_factor_transport/_proof|_proof]]: Exact argument and scope for L2372.

***

The unsigned numerator is P_p(w)=sum_j p^(n-1-j)2^A_j.
The signed numerator uses J_(j+1)=eps_j(pJ_j-2^A_j).
An admissible reversal has exponent greater than H, and the full reversal
set has odd cardinality. Rank retains the primitive literal period and
maximum of the original ordinary cycle. Both residual conditions concern
the same words and flags at the unchanged forcing.

**Dependency roles.** [[theory/g0_cycles/L2368_contextual_numerator_rigidity/_index|L2368 supplies affine composition and the full inverse-grid criterion]].

The words themselves are essential. A pair of free numerators satisfying
these congruences and a positive initial grid need not be realizable;
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/repeated_rows/joint_clocks/exchange_families/compensated_words/word_transport/limits|the exact free-numerator counterexample]] distinguishes the two statements.


**Standing.** Author-recorded, tier 0. No independent verification or exclusion
of E_min is asserted.

**How to verify.** Read the argument in `_proof.md` and run
`uv run --no-sync python -O wiki/research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/repeated_rows/joint_clocks/exchange_families/compensated_words/word_transport/evidence/main.py`.
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/repeated_rows/joint_clocks/exchange_families/compensated_words/word_transport/evidence/_index|The evidence contract distinguishes exact constructions from bounded searches]].

## Roadmap

The stated result has no remaining mathematical obligation. A source-conditioned
forcing-one construction remains open in
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/repeated_rows/joint_clocks/exchange_families/compensated_words/word_transport/_index|the complete-word continuation]].
