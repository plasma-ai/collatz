---
name: theory/g0_cycles/L722_clipped_terminal_tail_partitions/evidence
desc: |
  Default evidence entry for L722, forwarding to the retained complete checker and exact witnesses.
tags: []
sources: []
created: 2026-09-13T08:08:00Z
updated: 2026-09-13T13:21:26Z
---

# theory/g0_cycles/L722_clipped_terminal_tail_partitions/evidence

[[theory/g0_cycles/L722_clipped_terminal_tail_partitions/_index|..]]

[[theory/g0_cycles/L722_clipped_terminal_tail_partitions/evidence/main.py|main.py]]: ...

***

The complete h50 checker validates every support and all 332 actual members, recomputes the incompatible basis, and runs six fault controls. The proof covers the conditional h50/h54/h55 theorem; the executable supplies only the h50 construction.

The [entry point](main.py) executes the existing [durable checker](../../../../research/g0_cycles/corner_slice_2e58_l369/doors/rung_2e60/leads/symbolic_prefix_certificates/terminal_tails/evidence/main.py). It does not read a cached success.
