---
name: theory/g2_divergence/L4888_formal_h1_potential_growth/evidence
title: "Formal burst and ordinary-prefix controls"
desc: "Exact valley construction, ordinary parity witnesses, lifted carry replay, and native signed controls."
tags: []
sources: []
created: 2026-10-28T06:41:53Z
updated: 2026-12-04T04:00:12Z
---

# Formal burst and ordinary-prefix controls

[[theory/g2_divergence/L4888_formal_h1_potential_growth/_index|..]]

[[theory/g2_divergence/L4888_formal_h1_potential_growth/evidence/main.py|main.py]]: ...

***

Run from the repository root:
`uv run --no-sync python -O wiki/theory/g2_divergence/L4888_formal_h1_potential_growth/evidence/main.py`.
The full deterministic check takes a few seconds and writes no output files.
It uses the shared Checker and explicit exceptions, so failure still gives
a nonzero exit under optimized Python.

The checked domains are:

1. Complete ordinary half-source pairs for n=27,703,6171,23547,17023,
   5535: the valuation identity at nonzero carries and the elementary
   burst inequality on complete nonlocking runs. The tested inequality
   uses rational upper bounds beta<8/5, 2alpha<6/5 and an integer
   upper bound for log_2(|c|+3^K). The sharper analytic bound is in
   the linked research, not certified by these finite checks.
2. 4096 blocks of the claim's explicit word. Floor decisions and the
   valley bounds use exact integer comparisons. All prescribed parities
   are replayed for the ordinary witnesses of lengths 128,256,512 in
   assets/finite_sources.json. These are distinct finite originals.
3. The first 8192 output bits fed into the literal half-source carry
   recurrence from (1,0), recording their finite lag ranges. No
   asymptotic lag claim follows from these values.
4. Every one of L4887's 3072 controller rows at carry lifts
   -2,-1,0,1,7: forced words, endpoint lags, intermediate bands and
   exact rational affine constants. This confirms the interface used
   by the research controls, not the infinite H1 theorem.
5. Nonlocking all-odd local paths of lengths 8,16,32,64,128 and the
   native 3x-1 cycle multiplier and 5x+1 integer coordinate.

The carry helper and controller table are read by repository-relative
path from L4887's evidence. They are finite-control dependencies only;
the analytic construction in this claim is self-contained. Numerical
potential and ratio summaries use floating point for diagnostics;
none is a logical pass condition. The proof establishes all infinite
claims without treating a finite replay as an occurrence theorem.

`assets/README.md` and `util/README.md` describe the files in those
folders.
