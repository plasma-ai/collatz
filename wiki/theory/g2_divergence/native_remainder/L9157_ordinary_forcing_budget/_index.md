---
name: theory/g2_divergence/native_remainder/L9157_ordinary_forcing_budget
title: L9157 Distinct ordinary states pay a square-root forcing budget
desc: Nonrepetition bounds normalized positive forcing by the square root of the zero count and pays one initial count-cone side, without a uniform renewal budget.
tags: []
sources: []
id: L9157
statement: |
  Let Y(t)=S^t(R) with R>=2 an integer, using S(z)=3z/2 for even z
  and S(z)=(z+1)/2 for odd z. Let o(t) and q(t) count the even and
  odd states, respectively, at times 0,...,t-1. Set
  M(t)=3^o(t)/2^t and G(t)=Y(t)/M(t).
  If Y(0),...,Y(t-1) are distinct, then
  R<=G(t)<=R sqrt(q(t)+1).
  In particular the accumulated normalized additive forcing is at most
  R(sqrt(q(t)+1)-1). If Y(7k)>=L>=2 and the states before 7k
  are distinct, every integer c>=0 with 3^(2c)L^2>=2R^2 satisfies
  o(7k)>=11k/3-c.
  At a genuine future minimum R>=9 the last inequality holds with c=0.
  These are initial-anchor or specified finite-window bounds; no common
  allowance after arbitrary restarts is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T20:43:00Z
updated: 2026-10-28T21:03:33Z
---

# L9157 Distinct ordinary states pay a square-root forcing budget

[[theory/g2_divergence/native_remainder/_index|..]]

[[theory/g2_divergence/native_remainder/L9157_ordinary_forcing_budget/_proof|_proof]]: Nonrepetition bounds normalized positive forcing by the square root of the zero count and pays one initial count-cone side, without a uniform renewal budget.

***

The [[theory/g2_divergence/native_remainder/L9157_ordinary_forcing_budget/_proof|proof]]
records the stated conditional scope.

**Standing.** Author-recorded, tier 0. No independent examination or formal
verification is claimed. This result does not prove L528 or supply an
infinite chain of native returns.

**Research role.** The
[[research/g2_native_remainder/transported_defects/_index|transported-defect argument]]
explains how this result changes the source-payment problem and what remains
unproved.

**How to verify.** Read the proof and run the
[[research/g2_native_remainder/transported_defects/evidence/_index|exact finite controls]]:

    uv run --no-sync python wiki/research/g2_native_remainder/transported_defects/evidence/main.py

The executable checks the stated finite witnesses and arithmetic identities.
The analytic proof, rather than a finite search, supports the infinite
conditional statements.

## Roadmap

The stated result is closed at author standing. The research argument retains
the original-dependent renewal and future-height obligations.
