# Exact keeper sources and reproduction

The graded record is [fidelity_v2_graded.md](../../../verify/fidelity_v2_graded.md). This directory preserves the delivered sources; two comment spellings in `Fidelity.lean` and `FidelitySpec.lean` are written in American English under convention 9 (a disclosed edition with no declaration changed), and introductory comments in the historical sources are not updated certificates.

The successful set is `FidelitySpec.lean` (definitions) and `Fidelity.lean` (statement checks), listed in [source-manifest.json](source-manifest.json). The theorem `statement_iff_spec` assumes `densityConstant = Spec.c` and `cutoff = Spec.X0`; neither equality has a successful delivered kernel proof. `FidelityBridge.lean` is a failed experiment and is excluded from the successful build target.

The grader's separate `grader/GraderDiagnostics.lean` prints the successful keeper's axiom profiles/types and proves that the outer `max 1` of the Case-3 threshold is arithmetically redundant. It does not prove the L715 count or the enormous constant equalities.

From an ordinary clone containing these assets, install the pinned Lean toolchain through elan and run the following from the repository root, choosing a new private destination:

```sh
python3 collatz/theory/g2_divergence/L715_explicit_positive_density_log_time/evidence/assets/fidelity_v2/independent/reproduce.py --dest /absolute/path/to/new-keeper-project
```

The destination must not already exist. The helper copies exactly seven authorized native definition sources, three environment pins, the two successful delivered sources, and the grader diagnostic, each by its manifest path. It then runs, in that definition-only project with `LEAN_NUM_THREADS=2`:

```sh
lake exe cache get
lake build Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Fidelity
lake build Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.GraderDiagnostics
```

Expected: both explicit targets compile without errors or sorry warnings. A successful axiom listing contains only `propext`, `Classical.choice`, `Quot.sound` (the redundant-maximum lemma uses a subset). An unqualified default build also requests the intentionally absent audit executable in this definition-only project; use the explicit targets. The environment is `leanprover/lean4:v4.32.0-rc1`, mathlib revision `79aee35d9696d759b73eed71d7dde666750bc35e`. Only matching pinned dependency caches may be used; no compiled corpus proof is required or copied. `--prepare-only` assembles the inputs without invoking Lake. The grader tested this assembly route and checked its thirteen outputs against the manifest; the same sources compiled in the commissioned definition-only project. At publication, the complete helper command above was also run with a new destination: input checks, dependency-cache retrieval and both explicit builds exited successfully. This rerun confirms the instructions, not an additional independent mathematical review.

The full accepted proof is a separate check. Before applying this fidelity record to a checkout, compare its seven native definition sources and three environment pins with the retained copies listed in `source-manifest.json`, which are the files at their original paths at revision `f5da34aad648e87bf63875d61a35beeaa56bf428`, and compare the claim statement and consequences with `../native/claim-statement.txt` and `../native/claim-consequences.txt`. A mathematical change requires reassessing the affected correspondence; an unchanged file is not a proof by itself. The native `Fidelity.lean` and `FidelitySpec.lean` differ from these frozen originals only by corrected comments, as recorded in the graded account.

From the repository root, read the committed gate and run:

```sh
bash lean/scripts/gate.sh --clean HEAD
```

The gate archives the checked-out revision's Lean subtree into its own clean temporary project, fetches the pinned dependency cache, builds the complete corpus, runs the live axiom audit and verifies the committed self-test stamp/digest. It exits zero only if all required checks pass. It does not include uncommitted changes. The full native proof is retained in this repository, so a fresh clone needs no private asset revision or earlier Git history. A cached success log or building only this keeper project is not a substitute.

The grader successfully ran this clean gate on Lean subtree `5fcae7b2c59ce18a703d5bfcf2cb2dc893045fc5`, identical to public source revision `f5da34aad648e87bf63875d61a35beeaa56bf428`. The source manifest's asset revision is not in this repository's history; the reviewed assets are preserved as the plain files in this directory tree, and the historical revisions identify provenance, not prerequisites for these reproduction commands.
## Failed optional experiments

These are diagnostic sources, not accepted keeper certificates. No successful mutation results are retained or claimed.

- `FidelityBridge.lean` is the exact delivered layered bridge. Copying it to the corresponding L715 module directory allows `lake build Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.FidelityBridge` to be attempted. The recorded attempts fail kernel checking. The grader reran its exact first-layer bisection, not the whole target. Failure is not a certificate of mutation rejection.
- `failed/Fidelity-envlean-2.lean` is an earlier source reconstructed from the current review's recorded source writes and edits. It is not the current delivered `Fidelity.lean`. Continuing the recorded edits reproduced the current delivered `Fidelity.lean` byte for byte. From the prepared project, `lake env lean /absolute/path/to/failed/Fidelity-envlean-2.lean` was rerun by the grader and exited one with kernel deep-recursion errors at lines 76 and 90 and no unsolved-goal messages. It imports the same exact specification. This supplies an available reproduction of the elaboration diagnostic, not a kernel theorem.

The record's value-level constant correspondence is the explicit human symbolic derivation. Large closed powers should not be evaluated numerically. A future successful bridge or mutation harness would be new evidence and must not be retroactively attributed to these submitted bytes.
