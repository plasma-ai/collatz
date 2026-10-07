---
name: research/g0_cycles/marf_checker_benchmarks_l179/doors/nu2_native_termination
desc: |
  Door (open): positive use of the certificate language -- exact
  termination certification for nu2-native shift-and-add loops
  beyond binary GCD. The GCD pass needed tuple-mode state and order
  guards, carried by an ad-hoc polynomial route; S7 shows the
  one-variable PASS path is real when reads pin or pay. The open
  lane is a guard-complete tuple-mode class prover with the same
  exactness contract (every sign an integer power comparison).
tags: []
sources: []
status: open
created: 2026-07-23T18:20:00Z
updated: 2026-10-07T21:05:04Z
---

# research/g0_cycles/marf_checker_benchmarks_l179/doors/nu2_native_termination

[[research/g0_cycles/marf_checker_benchmarks_l179/doors/_index|..]]

***

**Status: open.**

**The target.** Termination certificates for the broader family of
nu2-native shift-and-add algorithms -- extended binary GCD, Stein
variants on more than two variables, binary modular inverse ladders,
shift-and-subtract division -- in the same exact-arithmetic verdict
discipline: replayable certificates, every claim-bearing sign an
integer power comparison or a polynomial coefficient inspection.

**What stands on each side.** The GCD pass (B1) is the existence
proof: a 2-variable state with ORDER guards (a > b) falls outside
the one-variable class the window prover covers, yet a complete
certificate exists -- per-branch bijective guard parametrization
plus slack-polynomial nonnegativity, with delta = 1 exact. The S7
pass (B7) is the one-variable existence proof: the class-analysis
route certifies a true nu2-requiring descent end to end when every
read is determined or free only on the benign side of its beta. The
[[theory/g0_cycles/L167_marf_no_decrease_certificate/_index|L167]] kill does not
block this lane: it kills the certificate class on T and on the 3n-1
twin, where the climb-entry jump points the adverse way at every
template, and says nothing about the language's ability to certify
descent for other systems whose reads pin or point the benign way.

**What the door needs.** A tuple-mode prover: guard-complete branch
tables over Z^d with order guards, residue-class analysis in each
coordinate, and the polynomial-slack route generalized from the
ad-hoc GCD instance to a mechanical certificate class. The concrete
hazards are known from B1: order guards force domain
parametrization (bijectivity is what makes coefficient
nonnegativity a proof), and delta-exactness lives at branches with
zero slack, so the certificate format must distinguish attained
from asymptotic margins.
