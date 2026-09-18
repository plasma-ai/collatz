---
name: theory/wall/foundations/L31_divergent_boundary_conditions/evidence/verify/refutation_review_4b32b39b7/mutants
desc: |
  The eleven mutants of the L31 review: copies of the frozen
  evidence/main.py at 4b32b39b7, each with one deliberate edit (the ceiling,
  a certificate digit, the period-18 odd count, the envelope constant, the
  floor constant 8 to 5, 6 and 7, the 7-chain past arrival, the gap bound,
  the tail band, the 0-run symbol), run in --quick mode: eight caught (exit
  1), the floor mutants 6 and 7 surviving in quick and full mode (Finding
  1), the gap mutant surviving as the sharp bound predicts.
tags: []
sources: []
created: 2026-09-18T21:10:00Z
updated: 2026-09-18T21:10:00Z
---

# theory/wall/foundations/L31_divergent_boundary_conditions/evidence/verify/refutation_review_4b32b39b7/mutants

[[theory/wall/foundations/L31_divergent_boundary_conditions/evidence/verify/refutation_review_4b32b39b7/_index|..]]

[[theory/wall/foundations/L31_divergent_boundary_conditions/evidence/verify/refutation_review_4b32b39b7/mutants/m_ceil_k.py|m_ceil_k.py]]: ...

[[theory/wall/foundations/L31_divergent_boundary_conditions/evidence/verify/refutation_review_4b32b39b7/mutants/m_ceil_k.py.out|m_ceil_k.py.out]]: ...

[[theory/wall/foundations/L31_divergent_boundary_conditions/evidence/verify/refutation_review_4b32b39b7/mutants/m_cert_digit.py|m_cert_digit.py]]: ...

[[theory/wall/foundations/L31_divergent_boundary_conditions/evidence/verify/refutation_review_4b32b39b7/mutants/m_cert_digit.py.out|m_cert_digit.py.out]]: ...

[[theory/wall/foundations/L31_divergent_boundary_conditions/evidence/verify/refutation_review_4b32b39b7/mutants/m_cycle6.py|m_cycle6.py]]: ...

[[theory/wall/foundations/L31_divergent_boundary_conditions/evidence/verify/refutation_review_4b32b39b7/mutants/m_cycle6.py.out|m_cycle6.py.out]]: ...

[[theory/wall/foundations/L31_divergent_boundary_conditions/evidence/verify/refutation_review_4b32b39b7/mutants/m_env_k2.py|m_env_k2.py]]: ...

[[theory/wall/foundations/L31_divergent_boundary_conditions/evidence/verify/refutation_review_4b32b39b7/mutants/m_env_k2.py.out|m_env_k2.py.out]]: ...

[[theory/wall/foundations/L31_divergent_boundary_conditions/evidence/verify/refutation_review_4b32b39b7/mutants/m_floor5.py|m_floor5.py]]: ...

[[theory/wall/foundations/L31_divergent_boundary_conditions/evidence/verify/refutation_review_4b32b39b7/mutants/m_floor5.py.out|m_floor5.py.out]]: ...

[[theory/wall/foundations/L31_divergent_boundary_conditions/evidence/verify/refutation_review_4b32b39b7/mutants/m_floor6.py|m_floor6.py]]: ...

[[theory/wall/foundations/L31_divergent_boundary_conditions/evidence/verify/refutation_review_4b32b39b7/mutants/m_floor6.py.full.out|m_floor6.py.full.out]]: ...

[[theory/wall/foundations/L31_divergent_boundary_conditions/evidence/verify/refutation_review_4b32b39b7/mutants/m_floor6.py.out|m_floor6.py.out]]: ...

[[theory/wall/foundations/L31_divergent_boundary_conditions/evidence/verify/refutation_review_4b32b39b7/mutants/m_floor7.py|m_floor7.py]]: ...

[[theory/wall/foundations/L31_divergent_boundary_conditions/evidence/verify/refutation_review_4b32b39b7/mutants/m_floor7.py.full.out|m_floor7.py.full.out]]: ...

[[theory/wall/foundations/L31_divergent_boundary_conditions/evidence/verify/refutation_review_4b32b39b7/mutants/m_floor7.py.out|m_floor7.py.out]]: ...

[[theory/wall/foundations/L31_divergent_boundary_conditions/evidence/verify/refutation_review_4b32b39b7/mutants/m_floor7_pastone.py|m_floor7_pastone.py]]: ...

[[theory/wall/foundations/L31_divergent_boundary_conditions/evidence/verify/refutation_review_4b32b39b7/mutants/m_floor7_pastone.py.out|m_floor7_pastone.py.out]]: ...

[[theory/wall/foundations/L31_divergent_boundary_conditions/evidence/verify/refutation_review_4b32b39b7/mutants/m_gap1.py|m_gap1.py]]: ...

[[theory/wall/foundations/L31_divergent_boundary_conditions/evidence/verify/refutation_review_4b32b39b7/mutants/m_gap1.py.out|m_gap1.py.out]]: ...

[[theory/wall/foundations/L31_divergent_boundary_conditions/evidence/verify/refutation_review_4b32b39b7/mutants/m_tail1.py|m_tail1.py]]: ...

[[theory/wall/foundations/L31_divergent_boundary_conditions/evidence/verify/refutation_review_4b32b39b7/mutants/m_tail1.py.out|m_tail1.py.out]]: ...

[[theory/wall/foundations/L31_divergent_boundary_conditions/evidence/verify/refutation_review_4b32b39b7/mutants/m_zr.py|m_zr.py]]: ...

[[theory/wall/foundations/L31_divergent_boundary_conditions/evidence/verify/refutation_review_4b32b39b7/mutants/m_zr.py.out|m_zr.py.out]]: ...

***

The eleven mutants of the report's attack 10, filed as the edited copies
the reviewer ran, each beside the output captured at this filing
(`<name>.py.out`, `--quick` mode; `<name>.py.full.out` for the two floor
mutants also run in full mode). Each copy differs from the frozen
`evidence/main.py` at `4b32b39b7` at the planted edit only, so from the
repository root
`diff collatz/theory/wall/foundations/L31_divergent_boundary_conditions/evidence/main.py $W/mutants/<name>.py`
prints that edit and nothing else; the table below is each edit in words,
with the line numbers of the frozen program. The report gives the mutants
no launch line of their own ("quick mode unless stated"); its launch line
for the author evidence, `PYTHONDONTWRITEBYTECODE=1
PYTHONPATH=<repository root> python3 main.py --quick`, runs a copy with
the copy's path in place of `main.py`. To run one by hand from the
repository root, with `W` the record folder:

```sh
W=collatz/theory/wall/foundations/L31_divergent_boundary_conditions/evidence/verify/refutation_review_4b32b39b7
uv run --no-sync python $W/mutants/m_floor7.py --quick
```

A caught copy exits 1 and ends with a `FAILURES (<n> of 7 checks): ...`
line naming the failing check or checks; a surviving copy ends
`ALL CHECKS PASS (7 checks)`, exit 0.

| Mutant | Edit | Check expected to fail | At review and at filing |
|---|---|---|---|
| `m_ceil_k` | the ceiling check `2 * a <= k + 1` tightened to `2 * a <= k` at both places it appears (lines 92 and 140) | tightness (the ceiling attained by 2^30 - 1) and the orbit sweep | exit 1, two checks fail |
| `m_cert_digit` | the last digit of 6^23 changed from ...816 to ...817 in the docstring (line 36) and the check (line 269) | certificates | exit 1 |
| `m_cycle6` | the period-18 3n-1 cycle through 17 declared with 6 odd values {17, 25, 37, 55, 41, 61} (line 250) | cycles | exit 1 |
| `m_env_k2` | the envelope constant `n0 * n0 * 8` (2^{k+3}) weakened to `n0 * n0 * 4` (2^{k+2}) (line 84) | the orbit sweep | exit 1 |
| `m_floor5` | the floor-chain constant `pow8a *= 8` made `*= 5` (line 102) | the orbit sweep | exit 1 |
| `m_floor6` | `pow8a *= 8` made `*= 6` (line 102) | the orbit sweep (the floor chain) | exit 0 in quick and in full mode: survives (Finding 1) |
| `m_floor7` | `pow8a *= 8` made `*= 7` (line 102) | the orbit sweep (the floor chain) | exit 0 in quick and in full mode: survives (Finding 1) |
| `m_floor7_pastone` | `pow8a *= 7` as in `m_floor7`, and the sweep's `break` on arrival at 1 replaced by a counter that continues nine steps past arrival (lines 102, 110) | the orbit sweep | exit 1: the 7-chain fails once the arrival step and the laps beyond are checked |
| `m_gap1` | the interpolation gap bound `Fraction(2, kk)` tightened to `Fraction(1, kk)` (line 197) | recoding | exit 0: survives, consistent with the sharp bound 1/k (an observation, not a harness weakness) |
| `m_tail1` | the convergent-tail band `base + 3` tightened to `base + 1` (line 165) | convergent tail | exit 1 |
| `m_zr` | the symbol after a 0-run expected to be 0 instead of 1 (line 220) | the 0-run/valuation identity | exit 1 |

The eight caught copies show that six of the seven checks of the author
evidence have a failing input; the seventh, the orbit sweep, has failing
inputs for its algebra, ceiling and envelope legs but not for its
floor-chain leg at the constants 7 and 6, because `sweep_orbit` breaks on
arrival at 1 before evaluating that step's checks, which is where the
chain n_0 8^{a(k)} >= 2^k is tight: this is Finding 1 of the report, and
`m_floor7_pastone` is its diagnosis, the same 7-chain failing as soon as
the sweep continues past arrival. The reviewer's two planted map defects
on scratch copies of the shared package are described in the report and
not filed. At this filing every copy was rerun from the repository root
with the repository's `.venv` (Python 3.12, `tools` resolved to the
repository, `PYTHONDONTWRITEBYTECODE=1`) and produced the filed `.out`
beside it with the exit code in the table.
