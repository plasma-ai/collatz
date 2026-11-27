---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/relation_cosets/balanced_forks/evidence/util
title: Phase and fork reconstruction helpers
desc: |
  Deterministic integer and polynomial workers invoked by the complete evidence entry point, with explicit optimization-safe obligations.
tags: []
sources: []
created: 2026-10-26T22:00:00Z
updated: 2026-10-26T22:00:00Z
---

# Phase and fork reconstruction helpers

***

These workers are invoked by [the complete entry point](../main.py),
which resolves all corpus paths and supplies disposable output paths.
Their exact source/cut constants and bounded enumerations are the
retained inputs. Every mathematical guard uses the shared explicit
checker rather than a removable Python assertion.
