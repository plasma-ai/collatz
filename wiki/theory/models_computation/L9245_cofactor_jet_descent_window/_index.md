---
name: theory/models_computation/L9245_cofactor_jet_descent_window
title: "Cofactor jets and the literal descent window"
desc: "Exact valuations of truncated cofactor expansions quantify the common itinerary, while inflation excludes fixed-order windows as eventual literal descent suppliers."
tags: []
sources: []
id: "L9245"
statement: "Let h>=2 be even, r=2^h-1, H=h+2, A_h=(9^(2^h)-1)/2^(h+3), L=log_2adic(9)/8, Z_h=3^H A_h-1 and n_h=12*8^r-3. For J>=1 with h+3>s_2(J+1), put P_(J,h)=sum(j=1..J) 2^((j-1)(h+3))*L^j/j!. Then v2(A_h-P_(J,h))=nu_J=J(h+3)-v2((J+1)!). A literal endpoint below n_h within the prefix (ou)^r op o^H followed by the common complete-word window of binary count nu_J requires h+5+nu_J>r*log2(9/8). Thus every fixed J eventually fails this literal-descent window requirement. This does not exclude capture by a smaller donor."
status: "proved"
tier: 0
depends_on: ["L9233"]
created: 2026-10-28T11:10:00Z
updated: 2026-10-28T11:10:51Z
---

# Cofactor jets and the literal descent window

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9245_cofactor_jet_descent_window/_proof|_proof]]: Exact valuations of truncated cofactor expansions quantify the common itinerary, while inflation excludes fixed-order windows as eventual literal descent suppliers.

***

The [[theory/models_computation/L9233_exact_cofactor_centers/_index|exact
cofactor limit]] supplies \(v_2(L)=0\) and \(v_2(A_h-L)=h+2\).
Here \(s_2\) counts binary ones; the logarithm in the real size inequality
is base two, whereas the definition of \(L\) is 2-adic.

For \(J=1\), the full common window has binary count \(3r+2h+7\).
No literal descent below \(n_h\) occurs in that window when \(h\ge8\).
The exact recurrence still determines every further requested digit of
\(A_h\); only substitution of a truncated center discards those digits.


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

The valuation and necessary size bound are closed at author scope. [[research/cofactor_approximation/donor_extensions/_index|Actual-digit donor selection]] remains open beyond any fixed-order window.
