---
name: research/g0_cycles/marf_checker_benchmarks_l179/doors/basin_certificates
desc: |
  Door (walled): MARF-class certification of basin descent --
  "every orbit above n0 descends into the known cycle basin" -- for
  the 3n-1 twin or for T. Walled by L167: the expressiveness kill
  transports to the twin (B3: at n0 = 136, with every x in [1, 136]
  audited into the three twin cycles, all 148 zoo rows die by family
  witnesses above the basin), so the class cannot express basin
  descent; and a language strong enough to certify twin basin
  descent would be deciding a statement of the open conjecture's own
  strength.
tags: []
sources: []
status: walled
created: 2026-07-23T18:20:00Z
updated: 2026-10-07T21:01:41Z
---

# research/g0_cycles/marf_checker_benchmarks_l179/doors/basin_certificates

[[research/g0_cycles/marf_checker_benchmarks_l179/doors/_index|..]]

***

**Status: walled.**

**The idea.** Use the certificate machinery positively on the twin:
every x in [1, 136] provably reaches one of the three cycles (the
exact orbit audit), so the basin is fully audited below the
threshold -- surely some MARF certificate at the basin threshold
captures descent into it? (Descent of every orbit above 136 is itself
open, observed computationally, as L167 records.)

**The wall.** Two bricks. The theorem brick is
[[theory/g0_cycles/L167_marf_no_decrease_certificate/_index|L167]] transported to
the twin (B3): at n0 = 136 every one of the 148 zoo rows is
refused by a family witness strictly above the basin -- the twin's
climb-entry jump (x = 1 mod 2^j against the potential nu2(x-1))
kills the class exactly as on T, and the status of the underlying
descent statement is irrelevant because the class cannot EXPRESS
it: the refutation windows sit in the climb geometry the format
must price and cannot. The judgment brick: any certificate language
expressive enough to certify twin basin descent uniformly in the
threshold would be deciding statements of the same strength as the
open 3n-1 basin conjecture; an instrument upgrade of that size is a
new mathematics claim, not an engineering lane. Reopening this door
means walking through the L167 survivor axes (richer observables or
relaxed descent semantics), not through checker engineering.
