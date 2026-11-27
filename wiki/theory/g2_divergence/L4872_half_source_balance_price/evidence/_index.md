---
name: theory/g2_divergence/L4872_half_source_balance_price/evidence
title: "L4872 — exact evidence and its scope"
desc: "Deterministic finite domains, exact controls and limits of the mathematical checks."
tags: []
sources: []
created: 2026-10-27T19:15:00Z
updated: 2026-10-27T19:17:30Z
---

# L4872 — exact evidence and its scope

[[theory/g2_divergence/L4872_half_source_balance_price/_index|..]]

[[theory/g2_divergence/L4872_half_source_balance_price/evidence/main.py|main.py]]: ...

***

The complete binary-cylinder first-balance tree for n=3 modulo four is
exhausted through length 21: 283146 extensions and 8365 first-balance
leaves. Each node retains its least positive original residue modulo 2^L,
actual endpoints and powers of three. A binary lift adds the corresponding
prefix multiplier to each endpoint. At equal weight their difference is
independent of further lifts; the least positive original is therefore
the most demanding price in the cylinder. All tested prices pass.

A separate deterministic domain contains 4493 structured and reproducibly
random originals, up to 257 bits. Each pair is followed for at most 2000
steps or until its pair-and-lag state repeats. The 1881852 zero-lag cuts
have no price failure. This domain is a bounded prefix test: not every
orbit in it is claimed complete. The domain generator and seed are retained
in util/balance_checks.py. Extremal rows are replayed from their originals.

The negative-root first-clearing identity is replayed on
7,39,111,127,415,447,487,4347,23547 whenever the first balance is found
within the stated 2000-step search. The exact positive rational control,
its entire input floor and its agreement with 111's ballot words are
checked. So are the ternary increasing-difference step, the quinary n=23
price failure and n=3 sign failure, and complete pair-cycle certificates
that 27 and 31 never visit lag zero.

The driver uses exact integer and rational arithmetic, explicit failure
conditions and tools.Checker. It writes no output and needs no external
inputs. It normally runs in under a minute; quick mode has the same
coverage. The universal ordinary-source proposition remains open.
