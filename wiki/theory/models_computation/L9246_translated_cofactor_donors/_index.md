---
name: theory/models_computation/L9246_translated_cofactor_donors
title: "Translated relatives with exact original payment"
desc: "Reduced translated heads have an exact price test and three families of literal smaller donors for every normalized odd-unit cofactor."
tags: []
sources: []
id: "L9246"
statement: "Let h>=2 be even, u positive odd, r+1=2^h*u, H=h+2, A=(9^(r+1)-1)/2^(H+1), n=12*8^r-3 and Z=3^H*A-1. For integer e<=H and delta!=0, suppose a reduced guarded inverse word J sends -1+delta-3^(H-e)/2^(H+1) to -3, with b_J=H+1+k, k in {0,1,2}. Put D=H+1-e-a_J, B=b_J-H-3, d=floor((1+D)/2), R=2^(B+3d)*3^(D-2d). Then R<1 iff c_J=b_J-a_J<=e+1, and this implies (3/2)^(H-3e-2)<=abs(delta). The three rows below give d=0, R=1/2 or 1/6 and ordinary donors m=R(n+3)-3<n whose literal prefix (ou)^r reverse(J) ends at 3^(H-e)*A-1+delta."
status: "proved"
tier: 0
depends_on: ["L9233", "L9234"]
created: 2026-10-28T11:10:00Z
updated: 2026-10-28T11:10:51Z
---

# Translated relatives with exact original payment

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9246_translated_cofactor_donors/_proof|_proof]]: Reduced translated heads have an exact price test and three families of literal smaller donors for every normalized odd-unit cofactor.

***

Use the inverse letters \(V(x)=(2x-1)/3\), \(U(x)=4x/3\),
\(P(x)=4x+2\), with their actual ternary guards. Counts are
\(a_J=\#V+\#U\), \(b_J=\#V+2\#U+2\#P\).
The [[theory/models_computation/L9234_fixed_tail_capture_normal_form/_index|reduced-head normalization]]
supplies the allowed \(k\), ratio and reserve convention. The
[[theory/models_computation/L9233_exact_cofactor_centers/_index|exact cofactor
identity]] supplies the unchanged ordinary original.

| \(H\) | \(e\) | \(\delta\) | Inverse word \(J\) | \(R\) |
| --- | --- | --- | --- | --- |
| \(3j\), \(j\ge2\) | \(j-1\) | -3 | \(V(UV)^jV\) | 1/2 |
| \(3j-1\), \(j\ge2\) | \(j-1\) | -2 | \((UV)^jV\) | 1/2 |
| \(3j+1\), \(j\ge1\) | \(j+1\) | -2 | \((UV)^{j-1}PV^4\) | 1/6 |

The table covers all \(H\ge4\). A later actual meeting with \(Z\) would
pay the same original, but no such meeting is asserted for every parameter.


**Standing.** Author-recorded proof, tier 0. No independent review or formal
verification is claimed. Finite executable checks do not certify the
infinite argument or universal convergence.

## How to verify

Read [_proof.md](_proof.md). The
[[research/cofactor_approximation/donor_extensions/evidence/_index|donor-extension evidence]] replays the stated
finite examples and identities, using actual cofactor residues and exact
affine equalities. From the repository root:

```sh
uv run --no-sync python wiki/research/cofactor_approximation/donor_extensions/evidence/main.py
```

## Roadmap

The price and three prefix families are closed at author scope. [[research/cofactor_approximation/donor_extensions/_index|Occurrence of a subsequent paying meeting]] is a separate open obligation.
