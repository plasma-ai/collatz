---
name: theory/g2_divergence/L12992_paid_source_supported_exchange_paths/_proof
title: "Proof of L12992"
desc: "Complete author-recorded argument for L12992, with its precise scope."
tags: []
sources: []
created: 2026-10-30T00:21:54Z
updated: 2026-10-30T00:21:54Z
---

# Proof of L12992

***

The witness data in the shared evidence assets `source_support_fresh.json`
and `pigeonhole_joint.json` specify the original integer rows, not rounded
values or cached success output. The evidence entry point reconstructs
the actual orbit, normalizes each local row, and applies the complete price
identity of
[[theory/g2_divergence/L12988_paid_source_schedule_compactness/_index|L12988]]. It checks every inequality in the statement with
integers or exact fractions, including the final transport at149.

The successive pairs(R0,S0) in the source-gap-supported witness are

    (19,1), (65,19), (239,5), (6431,13),
    (4015,109), (1,59), (117860303,365).

For the pair-difference witness they are

    (19,1), (65,19), (1,5), (6431,13),
    (4015,109), (1,59), (1,5).

The checker tests S0 against the actual incoming numerator core and verifies
the exact U,V cancellation, rather than merely counting apparent source
factors. Source covers refer to actual previously observed differences;
they certify prime support, not a free multiplicity or a cost bound. The
complete bank prices pay the exponents and multiplicities separately.

The original n first descends at149. Thus these witnesses test a finite
construction on one ordinary positive source. They are not counterexamples
to L528 and do not establish an arbitrarily long finite extension property.
All computations are author checks; their independent implementation from
the search does not supply an independent verification tier.
