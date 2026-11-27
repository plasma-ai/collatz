---
name: theory/models_computation/pair_trace/L7816_critical_ladder_mass
desc: "The multiplier-weighted first-ladder kernel for fair shortcut words has exactly unit mass."
tags: []
sources: []
id: L7816
statement: |
  For independent fair odd/even symbols let C_m=3^O_m/2^m and
  tau=min{m>=1:C_m>1}. Summed over all finite words that first cross
  one at their last symbol, sum_w 2^(-|w|)*C(w)=1.
  Under the tilted symbol probabilities odd=3/4, even=1/4, the
  survival probability is at most ((sqrt(6)+sqrt(2))/4)^m.
  This auxiliary word measure is critical, not strictly contracting.
  It is not the fixed-source integer measure and does not include all
  carry-only physical first records.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T11:03:58Z
---

# theory/models_computation/pair_trace/L7816_critical_ladder_mass

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L7816_critical_ladder_mass/_proof|_proof]]: Proof of L7816 at author standing, with the stated hypotheses and limitations.

***

The [proof](_proof.md) establishes the stated result at author standing. No independent review or formal verification is claimed.

The statement concerns only the declared word measure.
[[theory/models_computation/pair_trace/L7812_carry_only_record_guard/_index|The complete 386 guard exhibits a physical record missed by multiplier crossing]].

## Verification

Read the statement and its hypotheses. The
[[research/spine_potential/reachable_pair_potential/evidence/_index|shared evidence reconstructs the exact finite inputs and source-tail enclosures]].
From the repository root:

```sh
uv run --no-sync python -O wiki/research/spine_potential/reachable_pair_potential/evidence/main.py
```

The executable checks do not establish a global Bellman inequality or an
asymptotic no-divergence statement.

## Roadmap

The stated result is proved at tier 0. No further obligation is claimed for this statement.
The [[research/spine_potential/reachable_pair_potential/proof_sketch|complete sketch identifies the remaining no-divergence input]].
