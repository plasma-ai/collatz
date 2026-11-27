---
name: theory/g0_cycles/L9040_ordinary_signed_tail_selector
desc: "The open legal negative-charge selector for one complete ordinary binary source."
tags: []
sources: []
id: L9040
statement: |
  Every primitive nontrivial positive ordinary binary source w, rotated to
  its minimum state, has a zero-pulse or one-pulse cyclic height profile
  as specified in the signed_tails research account, with H_0=1, such that
  f_i=e_i+H_(i+1)-H_i are positive, some f_i>=3,
  C=sum_i W_i(2^H_i-2)<0 and D divides C, where
  W_i=3^(K-1-i)2^(sum_(j<i)e_j). No strict-weakness claim relative
  to L526 is made.
status: open
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T06:25:37Z
---

# theory/g0_cycles/L9040_ordinary_signed_tail_selector

[[theory/g0_cycles/_index|..]]

***

**Standing.** Open. The finite first tests do not prove this statement.
[[theory/g0_cycles/L9048_rational_pulse_supplier/_index|A complete rational counterexample]] refutes the full-gcd
extension, not this ordinary statement. The [[research/g0_cycles/recursive_denominator_targets/source_quotients|source-size
repair]] keeps one complete ordinary source and its size together. Its
some-rotation formulation does not establish this minimum-rotation claim.

**Conventions.** For a positive exponent word w, K is its length, A its sum,
N(w)=sum_j 3^(K-1-j)2^(sum_(i<j) w_i), D=2^A-3^K, and b counts
letters greater than one. Powers of a letter denote repetition. An ordinary
source means D>0 and D divides N(w). Its primitive rank is (A-K,b)
evaluated on its primitive root, ordered lexicographically.

The exact missing input is in the linked research account.
The [[research/g0_cycles/recursive_denominator_targets/_index|whole-cycle sketch]] explains the consequence for a
globally least countercycle and the remaining source classes.

**Verification.** Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/recursive_denominator_targets/evidence/main.py
```

The [[research/g0_cycles/recursive_denominator_targets/evidence/_index|evidence account]] states the finite domains,
inputs and limitations. Computational replay supplies no independent tier.

## Roadmap

Prove full-divisor admission and the strict weight inequality for a legal profile of every complete ordinary source, or refute this selector and construct a replacement.
