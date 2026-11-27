---
name: theory/spine_potential/paid_excursion/L11380_bounded_carry_many_run_excursions
title: "L11380: Many-run excursions with bounded carry"
desc: "Fully admitted primitive words refute every contraction-weighted local run charge while retaining a periodic source payment."
tags: []
sources: []
id: L11380
statement: |
  Put e=ceil(r log2(9/8)), c_r=9^r/2^(3r+e), and restrict positive
  r to c_r>2/3. Let E_r=(110)^r 0^e and V_r=1 E_r.
  There is an explicit positive ordinary y_r admitting V_r, whose
  first state w_r=(3y_r+1)/2 begins exactly the complete stopping
  excursion E_r. The word V_r is primitive, R(E_r)=R(V_r)=r,
  and g(E_r)=4+1/c_r-5(8/9)^r<11/2.
  There is a subsequence r->infinity with delta_r=-log c_r->0.
  Consequently no uniform finite A,B can bound every such climbable
  excursion by R(E)<=A log(w+1)(-log c(E))^p+B for any fixed p>0.
  Nevertheless its full native admission pays
  3y_r+11=2*8^r A_r and 2^e z_r+5=9^r A_r with A_r positive
  integral, and for r>=3, r<[log2(z_r+1)+1]/3.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T03:17:18Z
---

# L11380: Many-run excursions with bounded carry

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L11380_bounded_carry_many_run_excursions/_proof|_proof]]: Fully admitted primitive words refute every contraction-weighted local run charge while retaining a periodic source payment.

***

This is an author-recorded conditional or elementary result, tier 0. No independent verification or proof of L529 is claimed.

Read [the complete argument](_proof.md).

## Verification

The [[research/spine_potential/paid_excursion/paid_ancestry/asymptotic/new_lows/evidence/_index|exact evidence]] tests the
native identities, required finite originals, boundary cases and controls.
From the repository root run

    uv run --no-sync python -O wiki/research/spine_potential/paid_excursion/paid_ancestry/asymptotic/new_lows/evidence/main.py

Finite tests do not verify an ineffective estimate or an infinite quantifier.

## Roadmap

The stated implication has no open proof obligation at author standing; its premises retain their qualifications. The
[[research/spine_potential/paid_excursion/paid_ancestry/asymptotic/new_lows/_index|native-interface sketch]] identifies
what this result supplies and the remaining original-source bound.
