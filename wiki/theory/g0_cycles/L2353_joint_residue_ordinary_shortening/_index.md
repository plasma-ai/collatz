---
name: theory/g0_cycles/L2353_joint_residue_ordinary_shortening
desc: "Equal joint fractional residues on an odd arc do not guarantee an ordinary shortened return, even when the new difference conductor passes."
tags: []
sources: []
id: L2353
statement: |
  Let a primitive positive ordinary 3x+f cycle with positive odd f
  have constant absolute half-height H>=1 and a repeated normalized sum.
  Put B=2^H, S=l+B*sigma, W=l-B*sigma, z=S/(B+1), w=W/(B-1).
  Suppose an arc of its normalized word has odd reversal parity,
  length N and total A with 2^A>3^N, and both z_end-z_start and
  w_end-w_start are integers. Then the unique closed paired return
  on that same arc with the same f and H has ordinary integer inverse
  phases. This assertion is in the changed-forcing domain, without a
  global-leastness or forcing-one hypothesis.
status: refuted
tier: 0
depends_on: ["L1069"]
created: 2026-10-27T11:57:28Z
updated: 2026-12-04T02:12:50Z
---

# theory/g0_cycles/L2353_joint_residue_ordinary_shortening

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2353_joint_residue_ordinary_shortening/_refutation|_refutation]]: A complete positive ordinary changed-forcing source with equal joint residues but a nonintegral shortened sum and inverse grid.

***

**Refutation.** A primitive rank-24 source at $H=4$ and
$f=108472552647921371$ has actual normalized denominators $17$ and $5$.
Cuts zero and four have both fractional returns, and the intervening arc
has one reversal. Its closed shortened return has every sum denominator
and every inverse-coordinate denominator equal to $137$, even though
every difference phase is integral.

**Dependency roles.**
[[theory/g0_cycles/L1069_half_arc_conductor_split/_index|L1069 supplies the paired coordinates and conductor decomposition]].
The [refutation](_refutation.md) derives the missing complete arc
divisibilities and provides the exact source.

**Standing.** Author-recorded refutation, tier 0. This defeats automatic
shortening in the displayed general domain. It does not refute a
forcing-one source-conditioned construction or $E_{\min}$.

**How to verify.** From the repository root, run
`uv run --no-sync python -O wiki/research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/repeated_rows/evidence/main.py`. [[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/repeated_rows/evidence/_index|The evidence contract]] distinguishes the written all-period arguments from finite controls and complete finite seed closures.

## Roadmap

The automatic implication is false.
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/repeated_rows/_index|The surviving full-conductor problem]] must
select an arc with both complete quotient divisibilities, then check
the inverse grid, positivity and original primitive rank. Mere residue
repetition supplies none of these extra conditions.
