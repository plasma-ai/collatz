---
name: theory/g0_cycles/L7940_signed_quotient_decoder_failure
desc: "All signed source quotient residues can miss an inhabited half cell, while dyadic corrections repair the two controls."
tags: []
sources: []
id: L7940
statement: |
  Write rho(e)=sum_j 3^(n-1-j)2^(sum_(i<j)e_i). For the primitive
  words e=(1,1,1,1,2,1,4,3,1,1,3,1,2,2) and
  e=(1,1,1,2,1,1,2,1,1,4,1,2,4,2,1,2,1,2), put n=2t,
  sum e=2a, D=2^a-3^t, M=2^a+3^t and Q_i=rho(rot_i e)/M.
  Every Q_i is integer. No positive t-word v of total a satisfies
  rho(v)=s Q_i+D*b for any phase i, sign s, integer b. Nevertheless
  the native half cells at forcings 1909 and 2617 are inhabited.
  Allowing s*2^k Q_i+D*b gives native targets first at k=1 and k=4,
  respectively. At a genuinely ordinary unit source Q_i=D*x_i, so
  unrestricted integer translations in this family reduce exactly to
  the original condition D divides rho(v), for every k and sign.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T16:58:29Z
updated: 2026-10-28T16:59:30Z
---

# theory/g0_cycles/L7940_signed_quotient_decoder_failure

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L7940_signed_quotient_decoder_failure/_proof|_proof]]: All signed source quotient residues can miss an inhabited half cell, while dyadic corrections repair the two controls.

***

The native failures occur in inhabited cells, so they test the
decoder rather than merely restating target emptiness. The dyadic
repairs are genuine ordinary native targets, with their remaining
unit denominators retained. No all-rectifications prohibition follows.

**How to verify.** Read the [proof](_proof.md) and run the [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/joint_returns/evidence/_index|exact executable evidence]].

**Standing.** Complete author-recorded argument and exact finite checks, tier 0; no independent review. The scoped ordinary unit supplier remains open.

## Roadmap

The stated result has no remaining proof obligation. The [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/joint_returns/_index|joint-return construction]] still needs a source-conditioned ordinary unit target; this result settles only the displayed repair or relaxation.
