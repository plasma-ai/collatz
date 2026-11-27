---
name: theory/models_computation/L9247_expanded_pure_cofactor_donors
title: "Expanded pure donors and two actual capture certificates"
desc: "Five additional residual heads supply ordinary donors, including exact finite capture certificates at h=36 and40."
tags: []
sources: []
id: "L9247"
statement: "For even h>=2, r=2^h-1, H=h+2, A_h=(9^(2^h)-1)/2^(h+3), n_h=12*8^r-3, the five residual rows below extend the eight rows of L9241. Whenever H>=e+s and 2r+2+s>=a_J, m=R(n_h+3)-3 is an ordinary nonnegative integer below n_h and has literal prefix (ou)^(r+d) reverse(J) o^(H-e-s) ending at 3^(H-e)A_h-1. The retained h=36,e=15 and h=40,e=30 word pairs give actual equal endpoints at binary counts 5729 and 4660, respectively, and hence capture these originals by those same smaller donors."
status: "proved"
tier: 0
depends_on: ["L9241", "L9234"]
created: 2026-10-28T11:10:00Z
updated: 2026-10-28T11:10:51Z
---

# Expanded pure donors and two actual capture certificates

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9247_expanded_pure_cofactor_donors/_proof|_proof]]: Five additional residual heads supply ordinary donors, including exact finite capture certificates at h=36 and40.

***

The [[theory/models_computation/L9241_normalized_companion_donors/_index|direct
ordinary-prefix construction]] supplies the proof after each residual row is
checked. The [[theory/models_computation/L9234_fixed_tail_capture_normal_form/_index|complete residual decoder]]
enumerates the finite permitted \(s\) range for a fixed excess.

| \(e\) | \(s\) | \(J\) | \(a_J\) | \(d\) | \(R\) |
| --- | --- | --- | --- | --- | --- |
| 13 | 0 | PUVPPVVVVVV | 8 | -3 | 1/3072 |
| 15 | 1 | PPUVVVVVPVUVV | 10 | -4 | 1/8192 |
| 27 | 2 | PPPVUVVPUVVVUUUVVVVVVV | 18 | -7 | 1/12582912 |
| 28 | 0 | PVVVVPVVVUVVUVUVVUVUU | 19 | -9 | 1/536870912 |
| 30 | 0 | PVPVPVVVPVVVPVVUVVVVUUVV | 19 | -9 | 1/268435456 |

The thirteen productive excesses through 32 in this residual construction are
\(1,2,3,4,6,7,9,10,13,15,27,28,30\). This finite enumeration is not
a description of all possible donors. For the two certified captures:

| \(h\) | \(e\) | Common \(b\) | Target \(a\) | Companion \(a\) |
| --- | --- | --- | --- | --- |
| 36 | 15 | 5729 | 2808 | 2823 |
| 40 | 30 | 4660 | 2305 | 2335 |

The full words and affine constants, rather than only their summaries, are
retained as `pure_certificates.json` in the linked evidence assets.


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

The displayed prefixes and two certificates are closed at author scope. The [[research/cofactor_approximation/donor_extensions/_index|selection problem]] asks for an attained productive excess at a paying depth for every actual normalized input; the finite list does not prove it.
