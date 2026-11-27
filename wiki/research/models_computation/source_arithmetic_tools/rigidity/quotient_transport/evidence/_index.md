---
name: research/models_computation/source_arithmetic_tools/rigidity/quotient_transport/evidence
title: "Quotient transport evidence"
desc: "Deterministic exact checks of full quotient bodies, augmented fibers, grouped transitions and primitive binary circulant obstructions."
tags: []
sources: []
created: 2026-10-30T06:10:00Z
updated: 2026-10-30T06:11:00Z
---

# Quotient transport evidence

[[research/models_computation/source_arithmetic_tools/rigidity/quotient_transport/_index|..]]

[[research/models_computation/source_arithmetic_tools/rigidity/quotient_transport/evidence/main.py|main.py]]: ...

***

From the repository root, run:

    uv run --no-sync python -O wiki/research/models_computation/source_arithmetic_tools/rigidity/quotient_transport/evidence/main.py

Allow several minutes under 2 GiB. Dependencies are the repository's pinned Python environment and python-flint. All decisive operations use exact integers or rational arithmetic. Floating logarithms in generated diagnostics prove nothing. Every guard remains active under Python -O and every failure exits nonzero.

The input sources, charts and cuts are explicit formulas in util/transport.py and util/grouped_transport.py. The native scalar source891711488 and physical original1783422971 are unchanged through cuts9,12,15,18; the next residue after18 is forbidden. The infinite3/2 control uses source1. The native polynomial6/8 control uses scalar3680888, physical7361771. The weighted l1 contact ball is reconstructed through all circuits, not a coefficient box. Facets and a weighted l2 image bound certify exhaustive odd-image minima. Augmented old fibers are checked at every new vertex. Every selected primitive pair, entire gcd, actual value and guaranteed conductor are recomputed.

The binary family uses primes19,43,67,103,263,503 and the nonzero quadratic-residue indicator with residues1,4 deleted. util/paley_ceiling.py checks both cyclic polynomial identities, determinants, inverse-column denominator equality, full primitive content, the nine-generator exponent bound, exact dual projection and mod2 rank. At263 it also checks odd-normal completion, all631 digits and endpoints of a positive9/8 realization, and the norm-two useful contact with its full original pullback and bill. No cyclic-cokernel assumption is used in the proof.

The four cycle inputs are retained in assets/controls.json and checked edge by edge. Signed fixed points and a positive3/2 prefix are recomputed. All JSON products are regenerated under ignored output/ and are never success premises.

The finite checks calibrate the complete proof and the surviving useful-row repair. They do not establish a cofinal metric, fixed-original exclusion, all-shift estimate or independently verified tier.
