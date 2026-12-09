---
name: theory/g1_tower/L1451_affine_carry_certificates
desc: |
  Finite-prefix lower bounds from integer relations annihilating composed
  carries. Two independent affine forms remove the zero exception; a single
  form needs a root check. Exact certificates test the ramp, burst and corridor.
tags: []
sources: []
id: L1451
statement: |
  Fix a finite shortcut-T parity word and r complete reset windows in it.
  Window j has 2^K_j m'_j = 3^D_j m_j + A_j, with A_j a positive
  odd integer, and its starting bank is m_j = a_j M + b_j for every
  positive integer M realizing the word. Put D_* = min_j D_j,
  K = min_j K_j. For an integer vector u satisfying sum_j u_j A_j = 0,
  put (U_u,V_u) = sum_j u_j 3^(D_j-D_*) (a_j,b_j).
  Then U_u M + V_u is an integer divisible by 2^K.
  If U_u != 0 and -V_u/U_u is not a positive integer realizing the word,
  every such M satisfies M >= (2^K-|V_u|)/|U_u|.
  If two vectors u,v have U_u V_v-U_v V_u != 0, put
  B = max(|U_u|+|V_u|, |U_v|+|V_v|). Every such M satisfies M >= 2^K/B.
  No H1 growth assertion is included. [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-10-24T17:50:42Z
updated: 2026-12-09T08:08:24Z
---

# theory/g1_tower/L1451_affine_carry_certificates

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L1451_affine_carry_certificates/_proof|_proof]]: Proof of the affine carry certificates, their zero exceptions and the
exact endpoint factorizations that distinguish cancellation from saturation.

[[theory/g1_tower/L1451_affine_carry_certificates/evidence/_index|evidence/]]: Exact affine-carry certificate checks, three retained finite-word witnesses,
endpoint identities and positive cyclic controls. No lattice search is trusted.

***

**Standing.** Proved, tier 0: author-recorded. The elementary proof and the
finite certificates have no independent verification warrant.

The [proof](_proof.md) gives the exact fixed-integer transfer, the
nonvanishing alternatives, common-endpoint factorizations and a full-rank
counterexample to discarding the root condition. The
[evidence](evidence/_index.md) checks three retained four-window certificates:

| Finite prefix | Letters | Bound for every positive integer realizer |
| --- | ---: | ---: |
| Linear depth ramp, starting depth 4 | 2993 | `M >= 2^883` |
| Slowly clearing shallow bursts | 1520 | `M >= 2^284` |
| Guarded corridor | 4793 | `M >= 2^1326` |

These are bounds on three specified finite words, not asymptotic theorems
about the corresponding infinite words. The data contain the exact words,
window endpoints and two integer coefficient vectors per certificate.
The checker uses rational arithmetic and direct parity iteration; it does
not need the lattice search that found the vectors.

The [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/_index|adaptive-carry
argument]] explains the open all-H1 supplier. Cancelling large carries is
possible on these instances. Proving a uniform decrease of two independent
affine forms, or obtaining single forms with a controlled zero exception,
remains a separate mathematical obligation. This result does not settle L527.

## How to verify

```sh
uv run --no-sync python wiki/theory/g1_tower/L1451_affine_carry_certificates/evidence/main.py
```

The exact certificates and cyclic controls take a few seconds. The written
proof carries the universal finite-certificate statement.

## Roadmap

The stated finite-prefix affine carry certificates and nonvanishing alternatives are closed at author standing (tier 0; no independent review or Lean formalization). Proving a uniform cofinal decrease of two independent affine forms, or controlling the zero exception of a single form across arbitrary H1 orbits in [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/_index|the adaptive-carry argument]], remains open.
