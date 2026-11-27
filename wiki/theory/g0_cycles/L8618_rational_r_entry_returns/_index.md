---
name: theory/g0_cycles/L8618_rational_r_entry_returns
desc: "Complete rational R-entry transients reach strict one-lap primitive targets on three residual paired sources."
tags: []
sources: []
id: L8618
statement: |
  For each (c,r)=(2,5),(4,8),(5,11), let w be the rational paired-source
  coordinate at the boundary immediately before the two-run in the
  primitive cyclic label word 0^c 2^r 11. The native rational 3x+1
  orbit starting at R(w)=(17w+13556)/2187 has its first repeated
  value after respectively the complete transient counts
  (2133,4194),(7121,14155),(690,1388) followed by a primitive period
  of counts (30,48),(46,74),(60,96). These equal the corresponding
  source counts. The target block counts are respectively7,15,24,
  strictly below the source block counts18,28,36. Each target cycle
  has denominator dividing that of its source. The full transient
  and period words are the retained inputs. These three rational
  calibrations make no assertion of ordinary-source coverage or of
  uniform behavior for arbitrary c,r.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T03:49:12Z
updated: 2026-10-28T03:49:12Z
---

# theory/g0_cycles/L8618_rational_r_entry_returns

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L8618_rational_r_entry_returns/_proof|_proof]]: Complete rational R-entry transients reach strict one-lap primitive targets on three residual paired sources.

[[theory/g0_cycles/L8618_rational_r_entry_returns/evidence/_index|evidence/]]: Exact author checks and complete replay inputs for L8618.

***

**Standing.** Author-recorded exact finite orbit calculation, tier 0.
The retained full words, not cached success logs, are replayed to the
first repetition. Original primitive ranks are compared.

The entry $R$ is reached by the mixed return identities described in
[[research/g0_cycles/nonone_returns/coupled_returns|the coupled-return account]].
That relationship motivates the calculation; the present finite claim
defines $R$ directly and has no conditional ordinary source premise.
The earlier U-entry five-lap calculation remains a valid warning about
primitive rank. A different entry at the same slope class can have a
different eventual cycle.


## How to verify

From the repository root:

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L8618_rational_r_entry_returns/evidence/main.py
```

## Roadmap

The stated result is complete at author standing. The
[[research/g0_cycles/nonone_returns/_index|ordinary paired-source selection problem]]
still needs a complete strict return at its full conductor.
