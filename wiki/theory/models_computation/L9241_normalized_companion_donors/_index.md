---
name: theory/models_computation/L9241_normalized_companion_donors
title: "Explicit ordinary donors for normalized cofactors"
desc: "Eight fixed smaller donors reach exact companions; the inverse reserve is independent of tail depth."
tags: []
sources: []
id: "L9241"
statement: "Let h>=2 be even, r=2^h-1, H=h+2, A_h=(9^(2^h)-1)/2^(h+3), n_h=12*8^r-3 and Z_h=3^H A_h-1. For each row (e,s,J,d,R,q*) in the table below with H>=e+s, the ordinary integer m=R(n_h+3)-3 satisfies 0<=m<n_h and has the literal prefix (ou)^(r+d) reverse(J) o^(H-e-s) ending at Z_(h,e)=3^(H-e)A_h-1. The original has literal prefix (ou)^r op o^H ending at Z_h. Thus any actual intersection of the forward orbits of Z_h and Z_(h,e), with arbitrary clocks, gives capture by this same smaller m. A zero head of excess e at any tail depth is a sufficient supplier: the constructed head's actual guard condition is 2r+2+s>=a_J, independent of both tail counts."
status: "proved"
depends_on: ["L9233", "L9234", "L9238"]
tier: 0
created: 2026-10-28T06:45:00Z
updated: 2026-10-28T07:05:32Z
---

# Explicit ordinary donors for normalized cofactors

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9241_normalized_companion_donors/_proof|_proof]]: Tail counts cancel from the reserve, and direct prefixes establish all actual guards.

***

Use the forward and inverse letters of
[[theory/models_computation/L9234_fixed_tail_capture_normal_form/_index|the literal head consumer]]. Here
\(\operatorname{reverse}(J)\) reverses the inverse word and replaces
\(V,U,P\) by \(o,u,p\), respectively. The table is part of the claim.

The [[theory/models_computation/L9233_exact_cofactor_centers/_index|exact cofactor recurrence]] supplies the integer identity
used by both prefixes. The [[theory/models_computation/L9238_zero_head_companions/_index|zero-head equivalence]] supplies the
stated sufficient coincidence condition; the asynchronous consumer itself
requires only an actual meeting.

| \(e\) | \(s\) | \(J\) | \(a_J\) | \(b_J\) | \(d\) | \(R\) | \(q^*\) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 0 | P | 0 | 2 | 1 | 2/3 | 1 |
| 2 | 0 | UPV | 2 | 5 | 0 | 1/3 | 4 |
| 3 | 0 | PU | 1 | 4 | 0 | 1/4 | 3 |
| 4 | 0 | UVP | 2 | 5 | 0 | 1/12 | 1 |
| 6 | 0 | PVUU | 3 | 7 | -1 | 1/32 | 3 |
| 7 | 0 | PUVVVPV | 5 | 10 | -2 | 1/64 | 12 |
| 9 | 1 | PPUVVUVV | 6 | 12 | -2 | 1/128 | 6 |
| 10 | 0 | UVVUPUVV | 7 | 12 | -3 | 1/1024 | 6 |

In particular the first row gives
\(m_h=8^{2^h}-3\), with shifted ratio \(2/3\), for every stated \(h\).
There is no bound on the length of a future tail or on the clocks of its
eventual meeting. Existence of that meeting remains a separate obligation.

**Standing.** Author-recorded proof, tier 0; no independent review or formal proof.

## How to verify

Read [_proof.md](_proof.md). The
[[research/cofactor_approximation/companion_dynamics/evidence/_index|companion evidence]] verifies every row by exact rational
arithmetic and replays all 39 admissible ordinary prefixes for even
\(2\le h\le12\), including every binary guard.

From the repository root:

```sh
uv run --no-sync python wiki/research/cofactor_approximation/companion_dynamics/evidence/main.py
```

## Roadmap

[[theory/models_computation/L9242_density_one_companion_capture/_index|Haar transport]] supplies meetings for density-one
parameters. [[theory/models_computation/L9243_normalized_terminal_comparison/_index|Terminal comparison]] is an open arithmetic
supplier for all remaining parameters.
