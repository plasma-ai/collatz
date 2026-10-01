---
name: research/g1_tower/shared_break_ledger_l428/leads/prepaid_agreement_ledger/evidence/FORMULATION
title: Formulation fixed before probing
desc: The P2 formulation frozen before execution; the O(1) reading fixed word-by-word.
tags: []
sources: []
created: 2026-07-29T22:21:23Z
updated: 2026-07-29T22:21:23Z
---

# Formulation fixed before probing

***

Original formulation, fixed before the probe ran (verbatim):

> **P2 prepaid_agreement_ledger** — exact script mod 2^16 over all hop
> windows in range: center law m*_w = C_w/(2^A − 3^D); ALL supercritical
> windows have m* < 0; 1-digit-per-clock-step spend law; prepayment
> ≤ log2 m + O(1) with the constant exhibited; (2,1) flagship: center −1
> uninhabitable, twin center +1 inhabited. Controls: carry-sign flip,
> digit-drop (both must fire).

Sharpening actually tested:

- Exhaust all odd starts \(s<2^{16}\), run each shortcut orbit to 1 within
  10,000 shortcut steps, extract every anchor hop, and test every observed
  consecutive hop window of one through four hops.
- If the composed window is
  \(m\mapsto(3^D m+C)/2^A\), test its exact observed-map identity, its fixed
  center \(m^*=C/(2^A-3^D)\), negativity for every supercritical
  \(3^D>2^A\) window, and
  \(v_2(f(m)-m^*)=v_2(m-m^*)-A\).
- Interpret `O(1)` word-by-word, as the explicit theorem
  \[
  v_2(m-m^*)\le\lfloor\log_2m\rfloor+
  \lceil\log_2((3^D-2^A)+C)\rceil
  \]
  for a fixed supercritical word.  No uniform constant over unbounded words
  is asserted.
- Exhaust every \(m<2^{16}\) with \(m\equiv15\pmod {16}\) for the
  \((d,g,d')=(2,1,2)\) channel, including its ride-length law.  Check the
  sign-reversed affine map separately.

The range and maximum window length are part of the probe, not a universal
claim.
