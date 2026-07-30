---
name: harness/lot_c
desc: |
  Target-directed Stern--Brocot certificates, BSGS quotient checks, and
  Bezout-generated fan checks for the STEPCL package.
tags: []
sources: []
created: 2026-07-30T15:11:00Z
updated: 2026-07-30T15:11:00Z
---

# harness/lot_c

[[harness/_index|..]]

[[harness/lot_c/verify_stepcl.py|verify_stepcl.py]]: ...

***

The STEPCL leg uses exact integers throughout.  It reconstructs each claimed
deep Stern--Brocot node from the target back toward its ancestors rather than
generating one forward spine, computes quotient membership by baby-step
giant-step rather than by subgroup enumeration, and generates test fans from
Bezout neighbours rather than scanning coordinate boxes.
