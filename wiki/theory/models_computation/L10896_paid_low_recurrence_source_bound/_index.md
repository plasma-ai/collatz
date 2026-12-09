---
name: theory/models_computation/L10896_paid_low_recurrence_source_bound
title: "A paid source bound for low recurrence complexity"
desc: "Minimum binary recurrence height pays a growing-degree filter and gives a clock floor only when the complete inverse word has degree at most B/10."
tags: []
sources: []
id: L10896
statement: |
  Let one positive integer y_0 and integers y_1,...,y_B satisfy
  q y_(j+1)=p y_j+(p-q)b_j, b_j in {0,1}, with coprime integers p>q>=2.
  Let h be the minimum rational recurrence degree of the B bits. For an integer
  kappa>=3 put C_kappa=1+log2(kappa)/(2(kappa-2)). If h>=1, B>=kappa h
  and (p/q)^(kappa-1)>2q kappa^(1/(2(kappa-2))), then
  log2(y_0+1)>=(log2 q)B-(log2 p+C_kappa)h. In the 243/128 chart,
  B>=10h and h>=1 imply log2(y_0+1)>243B/40>6B; h=0 and B>=1 imply
  log2(y_0+1)>7B. For the complete unique inverse history s=t_0,...,t_B=t
  of 128t_(j+1)=243t_j-d_j, d_j in {8,9}, use b_j=9-d_j and let r count
  its switches. If h<=B/10 then bitlen(t^100)-200B+105r>=-700; this also
  holds at B=0. For a hypothetical infinite positive integral y-source in
  the 243/128 chart, consecutive positive normal Hankel orders h<k with
  h>=log2(y_0+1)/60 satisfy k<=9h. No infinite positive source is asserted.
status: proved
tier: 0
depends_on: ["L10895"]
created: 2026-10-28T22:54:28Z
updated: 2026-12-09T08:08:24Z
---

# A paid source bound for low recurrence complexity

[[theory/models_computation/_index|..]]

[[theory/models_computation/L10896_paid_low_recurrence_source_bound/_proof|_proof]]: Minimum binary recurrence height pays a growing-degree filter and gives a clock floor only when the complete inverse word has degree at most B/10.

***

**Statement.** Let one positive integer y_0 and integers y_1,...,y_B satisfy q y_(j+1)=p y_j+(p-q)b_j, b_j in {0,1}, with coprime integers p>q>=2. Let h be the minimum rational recurrence degree of the B bits. For an integer kappa>=3 put C_kappa=1+log2(kappa)/(2(kappa-2)). If h>=1, B>=kappa h and (p/q)^(kappa-1)>2q kappa^(1/(2(kappa-2))), then log2(y_0+1)>=(log2 q)B-(log2 p+C_kappa)h. In the 243/128 chart, B>=10h and h>=1 imply log2(y_0+1)>243B/40>6B; h=0 and B>=1 imply log2(y_0+1)>7B. For the complete unique inverse history s=t_0,...,t_B=t of 128t_(j+1)=243t_j-d_j, d_j in {8,9}, use b_j=9-d_j and let r count its switches. If h<=B/10 then bitlen(t^100)-200B+105r>=-700; this also holds at B=0. For a hypothetical infinite positive integral y-source in the 243/128 chart, consecutive positive normal Hankel orders h<k with h>=log2(y_0+1)/60 satisfy k<=9h. No infinite positive source is asserted.

The [proof](_proof.md) consumes [[theory/models_computation/L10895_finite_binary_recurrence_height/_index|the full primitive height bound]]. [[research/models_computation/source_sensitive_nonvanishing/applications|The applications]] retain all three native chart prices.

**Remaining gap.** The global clock floor for h>B/10, all three block exclusions, L527, L528 and Collatz remain open.

**Verification.** Author-recorded, tier 0; no independent review or
Lean proof is claimed. The finite checks are described in
[[research/models_computation/source_sensitive_nonvanishing/evidence/_index|the deterministic evidence index]]. From the
repository root run `uv run --no-sync python wiki/research/models_computation/source_sensitive_nonvanishing/evidence/main.py`. Finite checks do
not replace a proof or construct an infinite ordinary source.

## Roadmap

The stated low-recurrence clock floor for $h \le B/10$ and consecutive Hankel-order bound are closed at author standing (tier 0; no independent review or Lean formalization). Extending the global clock floor to $h > B/10$ and closing the block exclusions in [[research/models_computation/source_sensitive_nonvanishing/applications|the source-sensitive applications]] remain open.
