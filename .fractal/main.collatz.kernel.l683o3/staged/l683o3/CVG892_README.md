89.2

# CONVERGE 89.2 promote set — this seat's own additions

**Tier 0 throughout: author-recorded.** This seat asserts no tier and promotes
nothing. These two files are drafts for REVIEW to judge and move; REVIEW holds
the pen.

The eight 89.1 files beside this README (`O3dFundamental.lean`,
`GT6CensusAssembly.lean`, `ConvergeGT6Dyadic.lean`, `ConvergeFidelityProbe.lean`,
`ConvergeDyadicProbe.lean`, `check.sh`, `README.md`, `DIGESTS.sha256`) are the
**inherited** 89.1 promote set, unmodified and still digest-verified by their
own `DIGESTS.sha256` (7/7 OK, re-checked this step). They are left in place
deliberately: the 89.2 plan's work items 2–3 and ATTACK 89.2's `SUMMARY.md`
re-run commands cite them at this exact path, and `check.sh` resolves its own
`$here`-relative digest file from here. Byte-identical copies already sit in
`tmp/attack/staging_89.2/converge_promote/` (verified by `diff -r`, no output).

## The two new files

### `CVG892ScopeNote.lean` — finding F1, kernel-checked

| | |
| --- | --- |
| **Claim** | Every synchronized-collision-free set of integers that reach `1` has **at most 2 elements**; hence under the Collatz conjecture `GT6Census` holds trivially with `C = 2`, `r = 1/2`, `J = 0`. |
| **Ladder rung** | **Proved** (Lean-verified, sorry-free, axioms within the permitted trio). |
| **Corpus tier** | none asserted — Tier 0, author-recorded. |
| **Proposed tracked home** | a scope paragraph in `staged/l683o3/README.md` (replacing the `j ≈ 8.2×10³` sentence, see §5 F1 of `CONVERGENCE.md`), with the file itself alongside the other staged sources as `staged/l683o3/CVG892ScopeNote.lean`. Filing into `math/` is **not** proposed: this is scope commentary on an existing tier-1 claim, not a new claim. |

Compiled declarations and their printed axiom lines (read, not inferred):

```
'Collatz.cvg892_iterate_even_one'                 depends on axioms: [propext]
'Collatz.cvg892_synchronouslyCollides_of_parity'  depends on axioms: [propext, Quot.sound]
'Collatz.cvg892_card_le_two'                      depends on axioms: [propext, Classical.choice, Quot.sound]
'Collatz.cvg892_gt6Census_of_reachesOne'          depends on axioms: [propext, Classical.choice, Quot.sound]
```

**Runnable check.** The file imports `L683QualitativeTarget` only, so it needs
the oleans that `check.sh` already builds. From a completed `check.sh` run with
workdir `<W>`:

```sh
cp <this dir>/CVG892ScopeNote.lean <W>/clone/lean/
cd <W>/clone/lean
base="$(lake env printenv LEAN_PATH)"
LEAN_PATH="<W>/olean:$base" lake env lean \
  -o <W>/olean/CVG892ScopeNote.olean CVG892ScopeNote.lean
```

Exit 0, four axiom lines, each inside `[propext, Classical.choice, Quot.sound]`.
Recorded run: exit code `0`, log at `tmp/converge/logs/cvg892_scopenote_89.2.log`,
compiled bytes sha256 `319b70ec434ef925168979c5547bbd6a067725e54b63a4a62cc7c2f38e70babd`
— identical to the file in this directory, so the reproduction is auditably of
these bytes.

**What it does not do.** It refutes nothing and weakens nothing. The `≤ 2` cap
is conditional on the elements reaching `1` — the open conjecture — so it cannot
prove `GT6Census`; the unconditional proof in `GT6CensusAssembly.lean` is
exactly what this shortcut does not supply. Its use is to locate the census
bound's content: entirely on sets **disjoint** from the reachers-of-1, which is
precisely the hypothetical divergent configuration the reduction feeds it.

### `CVG892_README.md` — this file.

## Digests

`CVG892_DIGESTS.sha256` pins both new files. It is deliberately named apart from
the inherited `DIGESTS.sha256` so neither shadows the other; verify with

```sh
shasum -a 256 -c CVG892_DIGESTS.sha256
```
