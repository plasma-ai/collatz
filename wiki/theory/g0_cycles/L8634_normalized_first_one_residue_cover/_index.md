---
name: theory/g0_cycles/L8634_normalized_first_one_residue_cover
desc: "Five coupled residual bits close 80 parameter classes of the C=2 first-one cancellation interface, uniformly in valuation, odd parameter and ordinary height."
id: L8634
statement: |
  In the C=2 right-T first-one cancellation interface, write
  m=2^t*n with t>=1 odd and n>=1 odd, e=24m+3, j=(t+5)/2,
  and X=1+2^(t+6)*v for positive odd v divisible by three.
  The left entrance phase is B when j is even and T when j is odd.
  For every one of the 80 classes (t mod16,n mod32) in the proof's
  table, every such ordinary paired path stays in M<4^d at positive
  debt through a forced grammar failure. In its normalized five-bit
  certificate, every right failure has division price Q=B-e-2j<=4;
  every left failure occurs within three further rows after the
  first one. There is no upper bound on t,n or v. Together with
  L8629, this confines both entrance phases of the corresponding
  initial C=2 right-T states, including other first-one positions
  and the all-two case. The other 48 parameter classes and later
  mixed resets are not excluded.
status: proved
tier: 0
depends_on: [L8629, L8631]
created: 2026-10-29T10:40:00Z
updated: 2026-10-29T13:56:48Z
---

# theory/g0_cycles/L8634_normalized_first_one_residue_cover

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L8634_normalized_first_one_residue_cover/_proof|_proof]]: Five coupled residual bits close 80 parameter classes of the C=2 first-one cancellation interface, uniformly in valuation, odd parameter and ordinary height.

[[theory/g0_cycles/L8634_normalized_first_one_residue_cover/evidence/_index|evidence/]]: Exact arithmetic replay for L8634.

***

The [[theory/g0_cycles/L8639_next_paired_interface_half_classes/_index|next actual two-cut transformation]]
continues the branch $t=1\pmod{16},n=3\pmod{32},v=25\pmod{32}$.
It excludes half its next parameter classes inside the paid budget;
the surviving asynchronous relation retains both original times and
does not settle the full residual complement.

**Standing.** Author-recorded proof, tier 0, in [_proof.md](_proof.md). No independent verification, universal seeded bound or nontrivial-cycle exclusion is claimed.

**Dependency roles.** [[theory/g0_cycles/L8629_first_left_one_interfaces/_index|L8629]] supplies the exact first-one interface and confines its nonexceptional cases. [[theory/g0_cycles/L8631_paired_first_one_division_budget/_index|L8631]] pays the actual division count through either forced failure; no small-carry restart is used.

The [[research/g0_cycles/nonone_returns/seeded_resets/paid_windows|division-budget argument]] and
[[research/g0_cycles/nonone_returns/seeded_resets/residual_covers|residual-cover account]] explain the use and the
remaining source-conditioned gap. An ordinary open pair supplies no closed
source conductor. Primitive source minimality is not invoked by this claim.

## How to verify

From the repository root:

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L8634_normalized_first_one_residue_cover/evidence/main.py
```

The [[research/g0_cycles/nonone_returns/seeded_resets/evidence/_index|shared evidence account]] states the complete
checked domains. The program reconstructs its certificates and witnesses;
saved output is not an input. The symbolic argument supplies the infinite
quantifiers, with any finite residue exhaustion explicitly identified.

## Roadmap

The stated result is complete at
author standing. The remaining residual branches and cumulative height price
are open in the [[research/g0_cycles/nonone_returns/seeded_resets/residual_covers|continuation argument]].
