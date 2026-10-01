---
name: research/spine_potential/g2_prime_top_density_kill_l528/routes/gap_b_parity_bit_event/evidence/verify/six_claim_batch/reverse_transfer/README
title: Subject (e) harness — reverse/high-bit-lift transfer
desc: |
  The verifier's subject-(e) harness note, adopted: the structurally
  disjoint reverse transfer attack behind the route's 6,152-row
  survival statement, its disjointness argument, and the two concrete
  failing inputs (the left-shifted window and the x-1 sign flip).
tags: []
sources: []
created: 2026-08-05T05:52:10Z
updated: 2026-09-05T00:54:50Z
---

# Subject (e) harness — reverse/high-bit-lift transfer

***

`independent_reverse_transfer.py` uses only exact Python integers. Its seed
residue is discovered by high-bit-first two-lift trials against the actual
shortcut orbit, and its band representative uses a closed deposit sum. The
frozen author paths instead use forward carry recurrences, modular-inverse
cylinder formulas, and endpoint-digit recurrences; the enumeration direction
and the two principal primitives are therefore structurally disjoint.

Rerun, from the repository root:

```sh
python3 collatz/research/spine_potential/g2_prime_top_density_kill_l528/routes/gap_b_parity_bit_event/evidence/verify/six_claim_batch/reverse_transfer/independent_reverse_transfer.py --max-blocks 9
```

Expected: `SUBJECT E INDEPENDENT REVERSE TRANSFER PASS: words=1016 rows=6152
gap_bits=[0, 1]`, then the two red witnesses. This is the executable backing
for the route page's "structurally disjoint 6,152-row reverse enumeration".

The left-shifted window input and the `x-1` sign-flip input printed by the run
are concrete failing inputs — the discriminating one is
`(2,2,2,2,2,2,2,1,2)` at `N=7`, where the true position 22 carries bit 0 while
position 21 carries bit 1, so shifting left reverses the verdict. A leg that
could not find either witness exits nonzero.

## Adoption

The leg is adopted with two declared repairs: its docstring's rerun line, like
the invocation on this page, names the committed copy instead of the verifier's
working directory, and its pass banner names the subject rather than the batch
label it was frozen with. No assertion, datum, or verdict path changed.
The subject verdict — refuted-as-stated on proof custody, with the transfer
identity, clock weld and parity criterion surviving — is carried on the route
page's adjudication paragraph and in
[[theory/g2_divergence/L565_ks_mass_closing_composite/evidence/st_free_charge_financing/verify/report|the
adopted six-claim batch report]]. Neither the harness nor its adoption asserts a
tier.
