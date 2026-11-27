---
name: theory/models_computation/L10905_nonnegative_binary_window_selection
title: "Nonnegative selection at every normal binary window"
desc: "Strict positive separators rule out every fixed linear width, even on finite noncolliding words; signed filters survive the examples."
tags: []
sources: []
id: L10905
statement: |
  There is an integer C>=2 such that for every L>=1 and every binary
  prefix epsilon of length (C+1)L with
  det(epsilon_(i+j))_(0<=i,j<=L) nonzero, the lattice of integer
  c=(c_0,...,c_(CL)) for which sum_i c_i epsilon_(i+j) is constant
  for 0<=j<L contains a nonzero vector whose coefficients are all
  nonnegative.
status: refuted
tier: 0
depends_on: []
created: 2026-10-29T02:03:08Z
updated: 2026-10-29T02:16:28Z
---

# Nonnegative selection at every normal binary window

[[theory/models_computation/_index|..]]

[[theory/models_computation/L10905_nonnegative_binary_window_selection/_refutation|_refutation]]: Strict positive separators rule out every fixed linear width, even on finite noncolliding words; signed filters survive the examples.

***

A family with L=2a+1 and a(a+1) binary digits has a strict separating
potential on every available length-L window. Its available width
divided by L tends to infinity. Both epsilon and its complement are
normal, and all available length-(L-1) windows are distinct.

This refutes the proposed every-normal-index nonnegative supplier.
It does not refute a liminf selecting other normal indices, or a
mixed-sign selector, or an additional property forced by one infinite
ordinary source. The same examples admit inexpensive nonzero signed
filters at their actual finite originals.

## Roadmap

The nonnegative supplier is refuted. The surviving repair is the
[[research/models_computation/source_sensitive_nonvanishing/quotient_lifts|mixed-sign quotient lift]],
with its full source price. L10901 and the uniform arithmetic tool
remain open.

**Verification.** Author-recorded, tier 0. No independent examination or
Lean proof is claimed. The [refutation](_refutation.md) gives the mathematical
argument. The finite inputs and checks are retained in
[[research/models_computation/source_sensitive_nonvanishing/evidence/_index|the shared exact evidence]]. From the repository
root run `uv run --no-sync python wiki/research/models_computation/source_sensitive_nonvanishing/evidence/main.py`.
The executable checks supplement the argument; they do not construct an
infinite positive ordinary source.
