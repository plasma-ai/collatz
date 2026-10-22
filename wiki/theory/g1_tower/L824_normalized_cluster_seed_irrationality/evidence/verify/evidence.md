---
name: theory/g1_tower/L824_normalized_cluster_seed_irrationality/evidence/verify/evidence
desc: "Exact finite domains, twenty-six failure controls, route separation and the original reproduction account for the L824 examination."
tags: []
sources: []
created: 2026-10-20T00:00:00Z
updated: 2026-10-20T17:44:40Z
---

# theory/g1_tower/L824_normalized_cluster_seed_irrationality/evidence/verify/evidence

This file accompanies `review.md`, `derivations.md` and `source_fidelity.md`.
The infinite conclusions rest on the mathematical arguments, not on the
finite counts below. All reported runs were performed on 2026-10-20.

## Retained inputs and exact coverage

`../assets/verification_2026_10_20/subject/` retains the exact supplied statement, proof, evidence description
and program, L823 statement and consumed interface, source specialization
and bibliography, 25 repository runtime modules, and environment records.
`../assets/verification_2026_10_20/subject/manifest.json` maps these copies to their source paths and extraction
spans. Copying changed their locations only; no mathematical bytes were edited.
The source statement and proof remain the supplied cuts with `[cut]` markers.
Runtime modules were executed as the frozen import closure, not read as
mathematical source.

The author entry is `../assets/verification_2026_10_20/subject/evidence/main.py`. Its default and `--quick`
domains both contain four linear-depth schedules through 128 blocks:
constant choice one, constant choice two, one plus binary digit-sum parity,
and one plus the indicator of a square among the first 128 indices. Its
compressed carry recurrence checks run-start inequalities and suffix-score
algebra. Its compatible rational seeds use denominators one and five,
compatibility through run start nine, indices zero through five, and cluster
width two. The default, quick and optimized default runs each passed all
50 named obligations. The original direct command in the frozen description
was superseded by the commissioned isolated launcher; it was not executed
against the editable working-tree subject.

The author's mutation is specifically the missing endpoint constant:
`signed - 1 != target`. There is no separately named reversed-sign mutation
in that program. Its description's requirement that sign and boundary
mutations be detected is covered here by separate sign and endpoint controls.
No broader mutation coverage is attributed to the author's program.

`independent_checks.py` has no file inputs, repository imports, cached
outputs or floating-point operations. It constructs:

- all 729 three-block patterns with each depth and gap in `{1,2,3}`;
- both stated depth families for every length-eight sequence in `{1,2}^8`,
  followed by two choice-one guard blocks: 512 finite prefixes;
- the four author schedules through 128 blocks.

Its routes are literal bit-by-bit carries, inverse affine composition
starting from terminal zero, direct rational parity walks, exhaustive
individual signed-term subsets, integer doubling brackets, and literal
finite-suffix maxima. These differ from compressed block carries and
symbolic score-identity checks. A dropped endpoint or reversed sign can
therefore disagree with inverse composition; an omitted future anchor can
disagree with literal suffix maxima. The floor check by doubling does not
reuse the author's `bit_length` generation of the gap.

Generic patterns use cluster widths one and two. The first ten blocks of
each canonical schedule additionally use widths up to three. Rational
cylinder seeds have denominators one, five and seven and both positive and
negative representatives. They realize only the finite prefix. Their
changing values never replace the fixed rational seed in the infinite proof.
Suffix comparisons exclude the last block, whose future is not supplied.
Window checks use the entire remaining one-run as the minimum over permitted
lengths; subtracting a smaller length can only increase the deficit.
Neither finite suffix maxima nor these samples establish an infinite limit.

Both the normal and optimized independent runs passed, with identical counts:

| Checked predicate | Evaluations |
| --- | ---: |
| Gap integer brackets | 11,344 |
| Positive gaps | 5,672 |
| Inverse composition versus carry | 1,249 |
| Chosen seed denominator | 4,398 |
| Literal rational parity | 56,022 |
| Normalized identity | 8,892 |
| Fixed normalized denominator | 8,892 |
| Ordinary normalized height bound | 8,892 |
| Signed telescope | 13,554 |
| Endpoint constant | 13,554 |
| Exact error valuation | 13,554 |
| All distinguished signed subsums | 117,072 |
| Drift lower bound | 5,632 |
| Drift upper bound | 5,632 |
| Paired fractional-part bound | 3,072 |
| Real partial-sum bound | 120,712 |
| Product lower bound at every position | 120,712 |
| Window floor bracket | 82,688 |
| Carry correction to deficit | 82,688 |
| Minimum over one-windows | 82,688 |
| Logarithmic-family deficit bound | 20,224 |
| Anchor descent and positive clearance | 110,918 |
| Literal suffix comparison | 110,918 |
| Two-run error-distance bound | 2,552 |
| Ratio in its actual coordinates | 2,552 |
| Logarithmic-family numerator bound | 6,144 |

The ratio comparison is the exact integer inequality
`2^(3e+4r) > (2^r+3^O+C)^4`, equivalent to `e/B > 4/3`.
It is not a comparison of only the neighboring error distance.
These counts overlap extensively; they are neither independent statistical
trials nor a probability of correctness.

## Failure inputs

Each control changes a candidate input to an unchanged predicate. Every row
was executed in both ordinary and optimized Python, and every run rejected
the candidate with exit code one. A requested but unrejected control instead
returns exit code two, so an unexercised control cannot count as a rejection.
The following table supplies a failing input for every predicate above.

| `--inject` | Rejected candidate and first witness |
| --- | --- |
| `gap` | Add one to the generated gap: depth six, choice one, gap three violates its exact bracket. |
| `gap_zero` | Supply gap zero to the positive-gap check at the first linear block. |
| `carry` | Add one to the first bit carry; inverse composition disagrees on three blocks `(1,1)`. |
| `seed_denominator` | Supply `1/2` where the first prescribed denominator is one. |
| `parity` | Replace the compatible initial value 65 by 66 in the first one-bit parity check. |
| `normalized_identity` | Replace the first normalized value 66 by 67. |
| `denominator` | Supply `133/2` for the normalized value with prescribed denominator one. |
| `height` | Replace normalized value 66 by 67 when the exact height bound is 66. |
| `sign` | Reverse the first negative normalized term in three blocks `(1,1)`, at `k=0,J=1`. |
| `endpoint` | Remove the endpoint constant one in the same telescope. |
| `error_index` | Ask for valuation four where the actual error is `200/3`, of valuation three. |
| `subsum` | Supply zero for the distinguished subsum with no selected unit terms. |
| `drift_lower` | Supply `2^(r+j)-1` for the positive power at the first run start. |
| `drift_upper` | Supply `2^(r+3j)` at `j=1`, violating the strict upper bound. |
| `paired_drift` | Supply zero for the power in the paired inequality at `j=0`. |
| `real_sum` | Supply `C=2*3^O+1`, beginning at `t=0`. |
| `product` | Supply `3^O=2^(t+j)-1` to the all-position lower bound. |
| `floor` | Increase the exact window floor by one at `t=0`. |
| `carry_deficit` | Supply carry-aware deficit one below the density-only deficit. |
| `window_minimum` | Supply one below `floor(alpha*A_j)-r_j-d_j`. |
| `residual_deficit` | Supply `j-d_j-2` to the residual deficit bound. |
| `anchor` | Supply clearance `5d_j`, violating strict anchor descent. |
| `suffix` | Replace `>=` by `>` at the actual equality `5h=Q=25`, linear `j=4,t=47,h=5`. |
| `distance` | Supply `e=4j+21` to the strict two-run distance bound. |
| `ratio` | Omit the normalization exponent `4r` from the exact ratio comparison, at `j=4,r=42,e=42`. |
| `residual_ratio` | Supply numerator `(2J+1)d_(j+J)`, at the strict upper boundary; first instance has `j=0,J=1,d_(j+J)=7`. |

These intentional failures are tests of the checks, not counterexamples to
the frozen theorem. Separate genuine mathematical counterexamples to
hypothesis-deleted variants are retained in `derivations.md`.

`checker_failure_control.py` separately calls the frozen shared Checker with
the false obligation `False`. It reports that obligation as failed and exits
one in both normal and optimized runs. It strips editable repository paths
before importing `tools`, requires a cold import, and checks the imported
module set against the retained exact runtime list. It executes no supplied
mathematical entry point. This checks that the evidence harness rejects a
false predicate even when Python assertions would be disabled.

## Clone-relative reruns

The independent mathematical checks require Python 3.10 or later and only
the standard library. From the directory containing this file:

```sh
python3 -I -S -B independent_checks.py
python3 -I -S -B -O independent_checks.py
```

Both commands should return zero with the coverage just stated. To rerun
every negative control:

```sh
for control in gap gap_zero carry seed_denominator parity normalized_identity denominator height sign endpoint error_index subsum drift_lower drift_upper paired_drift real_sum product floor carry_deficit window_minimum residual_deficit anchor suffix distance ratio residual_ratio
do
    python3 -I -S -B independent_checks.py --inject "$control"
    review_status=$?
    test "$review_status" -eq 1 || exit 1
done
```

Repeat with `-O` after `-B`. Do not enable shell exit-on-error while collecting
the intentional failures unless the command is explicitly handled.

The shared-Checker control uses the environment dependencies already
installed for the repository, with their exact records retained under
`../assets/verification_2026_10_20/subject/environment/`. Select that interpreter as `review_python`:

```sh
"$review_python" -I -B checker_failure_control.py ../assets/verification_2026_10_20/subject
"$review_python" -I -B -O checker_failure_control.py ../assets/verification_2026_10_20/subject
```

Each command is expected to exit one and name the false obligation. These
commands were also executed against the retained `../assets/verification_2026_10_20/subject/` copies, rather
than merely proposed.

For the unchanged author entry, a reader can reproduce the frozen import
placement from the retained copies as follows. This clone-relative command
is a recipe for the retained files; during the sealed examination the
commissioned launcher alone executed supplied evidence.

```sh
"$review_python" -I -B - ../assets/verification_2026_10_20/subject <<'PY'
from pathlib import Path
import json
import runpy
import sys
sys.dont_write_bytecode = True
packet = Path(sys.argv[1]).resolve()
manifest = json.loads((packet / "manifest.json").read_text())
runtime = packet / "runtime"
allowed = {(packet / p).resolve() for p in manifest["runtime_repository_modules"]}
retained = []
for value in sys.path:
    if not value:
        continue
    p = Path(value).resolve()
    if not (p / ".git").exists() and not (p / "tools/__init__.py").exists():
        retained.append(value)
sys.path[:] = [str(runtime)] + retained
if any(n == "tools" or n.startswith("tools.") for n in sys.modules):
    raise SystemExit("Unexpected prior tools import")
import tools
loaded = {Path(m.__file__).resolve() for n, m in sys.modules.items()
          if n == "tools" or n.startswith("tools.")}
if loaded != allowed:
    raise SystemExit("Frozen runtime closure differs")
entry = packet / "evidence/main.py"
sys.argv[:] = [str(entry)]  # append "--quick" for the identical quick domain
runpy.run_path(str(entry), run_name="__main__")
PY
```

Use `-O` before the lone `-` to select optimized Python. The source and
runtime copied here are exact inputs, not a substitution from the reader's
current claim directory. No cached output establishes a successful rerun.
No installation or synchronization was performed by this examination.

## Primary source and custody boundary

`source_crops.py` reconstructs only the permitted page regions from the
22-page journal PDF. The required print input is the source identified in
`source_fidelity.md`. Its accepted image crops and exact PDF container are
retained in private source custody and are excluded from this public package. Reproducing the source reading requires legitimate access to the identified journal print; the complete container was not permission to read its other sections.

```sh
python3 -I -S -B source_crops.py JOURNAL_PDF OUTPUT_DIRECTORY
```

This display helper requires the installed `pdftotext` and `pdftoppm`; it is
not a numerical proof checker. It fails when section anchors are absent or
ambiguous. The source reading and mathematical derivations do not depend on
cached images alone. The licensed source container and image crops are not
proposed for public copying into the claim's evidence directory.

The report, derivations, own checks, and target snapshots are the reusable
examination product. Private identity checks, launcher receipts, resource
records and message history are kept separately. Later integration must
retain the required inputs and disclose path changes without changing what
this review assessed.
