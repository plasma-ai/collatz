---
name: theory/g1_tower/L840_post_support_pd_profile_completion/evidence
desc: |
  Exact construction and branch replay for all 255 short profiles
  and two larger staircases, including both ternary-unit lifts,
  finite-support exhaustion and the whole-future endpoint bound.
tags: []
sources: []
created: 2026-10-20T18:53:41Z
updated: 2026-10-20T18:53:41Z
---

# theory/g1_tower/L840_post_support_pd_profile_completion/evidence

[[theory/g1_tower/L840_post_support_pd_profile_completion/_index|..]]

[[theory/g1_tower/L840_post_support_pd_profile_completion/evidence/main.py|main.py]]: ...

***

From the repository root:

```sh
uv run --no-sync python wiki/theory/g1_tower/L840_post_support_pd_profile_completion/evidence/main.py
```

The driver uses the standard library and `tools`, with exact
integers throughout. It writes no files. Runtime is seconds;
default and `--quick` have the same scope.

The input domain is every Boolean word beginning with one of
lengths one through eight, exactly 255 words, together with
the two words whose successive one-run lengths are
`5(a+i)` for `0<=i<N`, at `(a,N)=(3,7)` and `(10,10)`.
Each input is specified in the code, and the retained
construction is deterministic: it takes the smaller
admissible backward exponent at every step.

The checks cover the entire mod-nine inverse table, exact
integrality and positivity, all actual prelude branches,
the full padded profile, the stated binary-length bound,
and both cases of the ternary-unit lift. Actual depths
are compared with the finite word's run lengths, and
two suffix-score calculations are compared.

Pd flags are justified by the
[[theory/g1_tower/L840_post_support_pd_profile_completion/_proof|proved bound on every score after the padded endpoint]].
The code checks its finite hypotheses and exact inequality;
it does not run a finite orbit cutoff and call that the
infinite maximum. The same proof makes the terminal zero
pd. Nothing here certifies an H1 witness.

These author checks exercise the construction at its smallest
one-counts and at larger diagnostic profiles. They do not
replace the universal written proof.
