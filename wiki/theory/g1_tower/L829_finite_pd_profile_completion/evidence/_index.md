---
name: theory/g1_tower/L829_finite_pd_profile_completion/evidence
desc: |
  Exact finite-word realizations and whole-tail pd checks for the
  positive pd-profile completion, including the padding boundary.
tags: []
sources: []
created: 2026-10-20T17:10:00Z
updated: 2026-10-20T17:19:04Z
---

# theory/g1_tower/L829_finite_pd_profile_completion/evidence

[[theory/g1_tower/L829_finite_pd_profile_completion/_index|..]]

[[theory/g1_tower/L829_finite_pd_profile_completion/evidence/main.py|main.py]]: ...

***

The entry point checks every word of length 3 through 10 which
starts with one and has at least three ones: 968 words. It
constructs the specified seed, checks every actual branch through
the padding, and compares the finite profile with a second direct
orbit computation.

That second computation stops at `20(M+L)`, with a proof bounding
every later score. Indeed `27^20<2^96` and `n+1<=2^M` make
the global score after this cutoff strictly smaller than `-2L`.
It does not assume termination. A control at `n=7` shows why
an unpadded finite prefix does not certify pd at its final zero.

From the repository root:

```sh
uv run --no-sync python wiki/theory/g1_tower/L829_finite_pd_profile_completion/evidence/main.py
```

Dependencies are the Python standard library and `tools`.
Default and `--quick` have the same scope; expected runtime is
a few seconds. The program writes no files. These are author
checks, not a proof by enumeration of the universal statement
or an H1 test.
