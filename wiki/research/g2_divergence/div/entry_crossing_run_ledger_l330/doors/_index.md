---
name: research/g2_divergence/div/entry_crossing_run_ledger_l330/doors
desc: |
  Doors of L330: four recorded routes against the ledger's residuals
  -- single-step transport (walled: exactly conservative), LP
  composition of counting capacities (walled: pigeonhole-only binding
  with an explicit 1.78x-headroom flow), dwell-blind pricing (walled:
  judgment on the source kill pair), and the drift dwell-cap
  mechanism (dormant: reaches capacity order only, mooted by the
  residue-side closure).
tags: []
sources: []
created: 2026-07-23T23:41:07Z
updated: 2026-10-07T21:26:56Z
---

# research/g2_divergence/div/entry_crossing_run_ledger_l330/doors

[[research/g2_divergence/div/entry_crossing_run_ledger_l330/_index|..]]

[[research/g2_divergence/div/entry_crossing_run_ledger_l330/doors/capacity_composition_lp/_index|capacity_composition_lp/]]: Walled door: close the floor by linearly composing the ledger's
per-level counting capacities (an LP cut). Walled by an exact
fence: the only binding constraint family is the sign-blind
distinct-values pigeonhole, and an explicit hand-built flow
satisfies every constraint with >= 1.78x headroom, so the cut
class cannot close at any window size. Positive residue: a
harness that closes the moment BOTH bands' entry caps are minted
(either band alone leaves the LP unbounded).

[[research/g2_divergence/div/entry_crossing_run_ledger_l330/doors/drift_dwell_cap/_index|drift_dwell_cap/]]: Dormant door: supply the dwell cap that L330(e)'s conditional
hover kill consumes via the one-directional drift term (each
in-block odd step carries a +1/(3x) log2-correction the letter
word must absorb within its width-1 window). Yields dwell
<= c 2^j -- capacity order, beta = 1, short of the beta < 18/25
kill by exactly one exponent. Dormant rather than walled: the
channel was later closed by the residue-side dwell-cap theorem
L343, mooting the sharpening.

[[research/g2_divergence/div/entry_crossing_run_ledger_l330/doors/dwell_blind_pricing/_index|dwell_blind_pricing/]]: Walled door: price the spray residual dwell-blind -- an
entry-charged positional-game potential and a fractional-moment
change of measure over coarse-graining windows, both paid by the
ledger's certified capacities. Walled by judgment on the source
program's kill pair (plain text): the realized pinning exponent
is constant in j against a required (2+eps) log2 j, and the
change-of-measure program provably cannot contract on the
corridor middle-band wedge. Reopening conditions in body.

[[research/g2_divergence/div/entry_crossing_run_ledger_l330/doors/single_step_transport/_index|single_step_transport/]]: Walled door: bound the run mass by transporting reciprocal weight
along single steps of the ledger. Walled by an exact
conservativity identity: 2^v/x = (3 + 1/x)/x' step by step, so
every single-step-financed channel measure is a two-sided
constant-factor sub-sum of the reciprocal sum itself -- transport
ends at "Sigma <= c sub-sum(Sigma)", true and useless. Retriable
outside: genuinely multi-step mechanisms (chained pinning).

***

All four doors are walled or dormant: the ledger's live frontier is
carried by L325's program doors; these record why transport, LP
composition and dwell-blind pricing cannot close the floor from the
ledger alone, and where the drift mechanism stopped (capacity order,
a quantitative stop, not a theorem).
