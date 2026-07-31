89.1

# RESOLVE promotion drafts — Tier 0 throughout

Both files are the RESOLVE seat's own work (author-recorded; this seat asserts
no tier and promotes nothing — REVIEW judges and files).

| File | Contents | Rung |
|---|---|---|
| `ResolveProbe.lean` | Second independent statement-fidelity probe: all three GT(6) targets + the filed FLOOR content restated inline in primitive Core + Mathlib vocabulary by the RESOLVE seat (binders renamed, references fully qualified, `Collatz` not opened — transcribed from the pinned seed text, not from CONVERGE's probes), typechecked against BOTH ATTACK's terms (`o3d_gt6Census`, `o3d_garciaTalFloor`) and CONVERGE's (`cvg_gt6Census`, `cvg_gt6Dyadic`, `cvg_gt6DyadicEventual`, `cvg_garciaTalFloor`); plus concrete-value guards incl. the affine/carry identity at hand-computed depth 5 (`2^5·T^5(7) = 3^4·7 + 73`) | proved statement (about the statements: drift excluded by two independent transcriptions) |
| `ResolveAntiProbe.lean` | Negative control on the probe METHOD: a deliberately wrong restatement (threshold 28 for 29). MUST FAIL to compile — and does, with `Type mismatch` at the assignment. Never include in a passing build; its role is documentation that probe acceptance is meaningful | computational evidence |

Compile check (from a built clone of repo `lean/` with the chain's oleans in
`$olean`):

```sh
LEAN_PATH="$olean:$(lake env printenv LEAN_PATH)" lake env lean ResolveProbe.lean
# expect: 6 axiom lines, each `[propext, Classical.choice, Quot.sound]`, no error
LEAN_PATH="$olean:$(lake env printenv LEAN_PATH)" lake env lean ResolveAntiProbe.lean
# expect: exit 1, `Type mismatch` — the control MUST fail
```

Proposed home: `staged/l683o3/` beside CONVERGE's promote set, as the second
independent fidelity instrument (REVIEW's call; `check.sh` would need its
stage/compile lists extended by `ResolveProbe.lean` only — the anti-probe is
documentation, not part of a passing chain).
