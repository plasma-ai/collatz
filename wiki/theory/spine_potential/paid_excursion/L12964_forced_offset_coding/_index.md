---
name: theory/spine_potential/paid_excursion/L12964_forced_offset_coding
title: "L12964: Forced offset coding and rational controls"
desc: "Forced offset coding and rational controls."
tags: []
sources: []
id: L12964
statement: |
  For binary words let lambda_u=3^o_u/2^u, and use the branches
  t'=3t/2 at letter 1 and t'=(t-1)/2 at letter 0. An infinite path
  in 0<t<3/2 has letter 1 exactly when t<1. After its first zero,
  successive zeros are separated by at least four ones; return branches
  1^k0 have map 3^k t/2^(k+1)-1/2, with full open branches for k>=5.
  For its itinerary w, the real sum F_R=sum_k 2^u_k/3^(k+1) is 1+t_0,
  and psi(t_0)=-F_2 lies in Z_2 and admits exactly w. Every eventually
  periodic itinerary has psi(t_0)=-(1+t_0), a negative nonintegral
  rational. The strict-window image of psi is not compact in Z_2.
  For an ordinary integer orbit with these offsets for all times,
  N_u=floor((x_u+1+t_u)/2) obeys N'=ceil(3N/2) at odd letters and
  N'=N/2 at even letters, the latter requiring N even.
status: proved
tier: 0
depends_on: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T07:04:49Z
---

# L12964: Forced offset coding and rational controls

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L12964_forced_offset_coding/_proof|_proof]]: Forced offset coding and rational controls.

***

The [complete author argument](_proof.md) is recorded at tier 0. There is no independent review or formal verification.

The result describes real coding and exact arithmetic interfaces, not
the existence of a positive admitted original. The latter is the open
claim L12966. Negative rational cycles and their preperiodic prefixes
are controls, not positive integer examples.

## Verification

[[research/spine_potential/paid_excursion/offset_admission/evidence/_index|The exact original-source evidence]] reconstructs the finite witnesses and controls. It does not establish an open asymptotic bound or confer an independent tier.

## Roadmap

The stated result has a complete author argument. [[research/spine_potential/paid_excursion/offset_admission/_index|The complete offset-admission sketch]] identifies the remaining original-source estimate and its scope.
