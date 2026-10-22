---
name: research/spine_potential/reaching_one_iff_kills_l315/outside_methods/goodstein_descent/evidence
desc: |
  Exact hereditary base changes, actual pd jumps, terminating
  composition failure, and natural delayed-exit witnesses with a
  proved infinite-future score bound.
tags: []
sources: []
created: 2026-10-20T17:10:00Z
updated: 2026-10-20T17:19:04Z
---

# research/spine_potential/reaching_one_iff_kills_l315/outside_methods/goodstein_descent/evidence

[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/goodstein_descent/_index|..]]

[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/goodstein_descent/evidence/main.py|main.py]]: ...

***

`assets/controls.json` contains the complete 203-bit word from
`350660031` to 1, the three marked values, and the canonical
base-change value. The checker reconstructs the orbit and its
exact eventual `(10)` tail before making any pd assertion.

It also retains the seed and marked value, in hexadecimal, of
each delayed-exit witness at `s=1,2,4`. The driver reconstructs
the seed congruence, checks every actual branch, and verifies
the first later pd time with depth at most the initial depth.
The infinite-future bound is tested at the actual endpoint.
Hereditary base change and ordinal comparison are computed
separately.

Five additional controls use `d=32,33,50,64,128`,
`e=d+1`, `b=floor((5d+2)/3)`, `c=floor((5e+2)/3)`,
and prefix `1^d 0 1^b 0 1^c`. They use L829's completion.
Their seed bit lengths are respectively `562,579,878,1122,2230`.
The checker verifies their ordinal rises, initial pd floors
and the literal positive carry formula. They are finite
boundary samples, not a claim about H1.

Every selected jump in these eight constructed prefixes with
initial depth at least 15 and time increment greater than one
is also checked against the jump inequalities. Earlier states
whose suffix maxima would need information beyond the proved
completion boundary are not used.

From the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/reaching_one_iff_kills_l315/outside_methods/goodstein_descent/evidence/main.py
```

Dependencies are the standard library and `tools`. Default and
`--quick` have the same scope; expected runtime is a few seconds.
No files are written. The all-threshold and all-constant claims
rest on the written constructions, not the finite samples.
These are author checks and confer no independent tier.
