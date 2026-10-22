---
desc: "Exact finite coverage, inputs, independent route and portable reruns."
---

# Evidence and reruns

The mathematical verdicts are supported by `derivations.md`, the source
interface examination, and the exact adverse witness in
`polynomial_boundary.md`. The programs below test finite identities,
conventions, hypothesis boundaries and failure propagation. No number of
passing finite prefixes is used as a transcendence proof.

## Retained inputs and mechanical mapping

`inputs/manifest.json` is the unchanged supplied mathematical manifest.
Its `source` and `selection` fields identify the original repository paths
and exact cuts. All its file entries are retained byte-for-byte under
`inputs/` with their original relative names. The current administrative
launcher, policy and operating copies are also retained under
`inputs/_launch/`. They are historical operating evidence and confer no
authority on a later reader. Original runtime-only and source-section
restrictions remain attached to their inputs.

The mapping for the examination was purely mechanical:

| Supplied relative path | Retained relative path | Mathematical modification |
| --- | --- | --- |
| `mathematics/`, `support/`, `context/`, `sources/` excerpts | Same paths under `inputs/` | None; extraction markers remain. |
| `evidence/perron/main.py` | `inputs/evidence/perron/main.py` | None. |
| `evidence/cascade/main.py` | `inputs/evidence/cascade/main.py` | None. |
| `evidence/perron/perron_witness_probe.py` | Same path under `inputs/`; execution used an exact scratch copy | None; its TSV was allowed only beside the scratch copy. |
| The 25-file `runtime/tools/` import closure | Same paths under `inputs/` | None; executed/imported without reading runtime source as mathematics. |
| Environment descriptors | `inputs/environment/` | None; no installation or synchronization performed. |
| Encoded primary PDF and source metadata | `inputs/primary_assets/` and associated metadata | None; decoded by the commissioned decoder. The identical decoded PDF is retained as private source data. |

`independent.py`, `checker_failure.py` and `replay_frozen.py` are newly
written examination code. They do not replace or repair the supplied
programs. `replay_frozen.py` is a relocation adapter for a later authorized
ordinary-clone replay. It preserves the supplied mathematical entries and
runtime, disables site initialization, adds only the installed dependency
directory and retained runtime, checks the import closure, and executes one
named finite entry. It never executes the retained historical launchers or
reads live claim standing.

Actual mathematical replays during this examination used only the
commissioned safe launcher. The portable adapter received an import-only
preflight: all 25 repository modules came from the retained runtime and
required installed imports were available. Its mathematical entry branches
were not executed during the sealed review, because the commission required
the original launcher. No execution claim for those branches is implied.

## Ordinary-clone commands

Use an existing project environment with the dependencies identified by
the retained environment descriptors. The observed interpreter was
CPython 3.14.6. The independent program needs only the standard library.
The Checker controls and supplied drivers need the frozen runtime and its
already installed external dependencies, including `packaging.licenses`.
The `-I -S` commands avoid editable-install activation; on this interpreter
the virtual-environment prefix is established before site initialization.

From an ordinary clone, set `REVIEW_DIR` to the clone-relative location of
this retained directory. These are complete core commands; apply the
commissioned resource wrapper when running under a constrained review.
For this examination each research run used nice level 10 and a one-GiB
ceiling, with at most two concurrent runs.

```sh
REVIEW_DIR=path/to/retained/review
.venv/bin/python -I -S "$REVIEW_DIR/independent.py"
.venv/bin/python -I -S -O "$REVIEW_DIR/independent.py"
.venv/bin/python -I -S "$REVIEW_DIR/replay_frozen.py" --preflight
.venv/bin/python -I -S "$REVIEW_DIR/replay_frozen.py" perron
.venv/bin/python -I -S -O "$REVIEW_DIR/replay_frozen.py" perron
.venv/bin/python -I -S "$REVIEW_DIR/replay_frozen.py" cascade
.venv/bin/python -I -S -O "$REVIEW_DIR/replay_frozen.py" cascade
.venv/bin/python -I -S "$REVIEW_DIR/replay_frozen.py" probe
```

The first two commands should return zero and report 5,515 checks and
33 rejected inputs. The maintained driver expectations are 60 and 15
checks respectively. The probe uses ordinary Python only and writes its
TSV under `rerun_output/probe/`; it is not eligible for optimized replay.
It checks the original W/N vectors, not the 7B/11B membership example.
None of these runs needs a network request, new source, installation,
repository gate or Lean.

The following four commands deliberately return status 1. A zero status
would be a failure of the negative-control contract.

```sh
.venv/bin/python -I -S "$REVIEW_DIR/independent.py" --bad-seed
.venv/bin/python -I -S -O "$REVIEW_DIR/independent.py" --bad-seed
.venv/bin/python -I -S "$REVIEW_DIR/checker_failure.py" "$REVIEW_DIR/inputs/runtime"
.venv/bin/python -I -S -O "$REVIEW_DIR/checker_failure.py" "$REVIEW_DIR/inputs/runtime"
```

The Checker program requires a genuinely cold import and verifies all
loaded repository modules lie in the named retained runtime. Its false
witness is “residue zero begins with parity one.” The independent
program's false witness is seed 0 with word `[1,0]`. The inspection and
failure-propagation checks are finite software evidence, not mathematical
acceptance of the shared package.

## Actual finite runs and coverage

| Program | Exact domain and arithmetic | Observed outcome |
| --- | --- | --- |
| Supplied Perron maintained driver | 16,384 seed bits; 16 recurrence indices per example; exact integers, rationals and modular inverses; bounded-gap, singular, 7B/11B and signed-shift cases | 60 checks passed in ordinary mode and 60 in optimized mode. |
| Supplied cascade maintained driver | Nine literal blocks, 40,302 letters, 55 runs; 16,384 seed bits; 128 compressed blocks; sampled conservative margins for blocks 16–128 | 15 checks passed in each mode. |
| Supplied exploratory probe | 2,048 bits; 27 generated blocks and 2,584 letters; W=(30,35,41,48,56), N=(40,47,55,64,75) | Ordinary-mode assertions passed; telescope equality, sampled score descent and clearances reproduced. No optimized execution. |
| `independent.py` | All 1,022 nonempty binary words of length at most 9; 16,384-bit example seeds; 16 matrix identities per relevant orbit; 128 cascade blocks and all 55 literal run ends; finite literal pd comparison through the sixteenth anchor, with a longer 24-block suffix | 5,515 checks and 33 rejected inputs in each mode; identical result structures. |
| `checker_failure.py` | Fresh import of frozen Checker; one deliberately false parity obligation | Status 1 in each mode, with 25 repository modules loaded from the frozen runtime. |
| Independent process failure | Seed 0 against literal `[1,0]` | Status 1 in each mode. |

The full independent check counts by category are: binary 1,024; matrix
61; boundary 6; bounded, singular, dimension-one, signed, shifted and
outside-cone cases 4 each; recurrence 3; membership 70; literal pd
3,609; cascade 683; and hypothesis-boundary checks 35.
These counts are coverage descriptions, not a mathematical strength metric.
The supplied `--quick` modes were not used for this examination's reported
runs.

## Structurally different reproduction route

The supplied driver computes the defining per-one seed sum, a forward
cylinder carry and a matrix-generated analytic carrier. The independent
route starts with terminal value zero and composes the shortcut inverse
branches backwards:

\[
x\longmapsto2x\quad\hbox{for a zero},\qquad
x\longmapsto(2x-1)/3\quad\hbox{for a one}.
\]

Each branch contracts by one binary digit. Changing the terminal value
therefore changes the initial value by a multiple of \(2^L\) after L
letters. This justifies terminal zero for an L-bit cylinder, with no
orbit-realizability assumption. Ordinary integer forward iteration then
checks its actual parity itinerary. Small rational inverse compositions
provide an additional exact control for all short binary words.

The independent bounded-gap and singular streams use their closed forms.
The 7B/11B streams use the scalar five-term recurrence; they are not
generated by copying the author's matrix-orbit routine. Cascade generation
uses quotient/remainder headroom updates, while offsets are measured from
literal positions and total lengths. Endpoint formulas are compared with
the backward seed, rather than only with a second rearrangement of the
forward seed sum.

This direction change catches a common sign or normalization error in
two forward formulas. Closed-orbit generation catches an incorrect matrix
transpose. Literal suffix maxima catch the wrong coefficient in the pd
threshold. None of these agreements is extrapolated to unsampled indices;
the report's infinite arguments supply that coverage.

## Concrete failing inputs and boundary witnesses

| Leg | Input or mutation that makes the asserted check fail | Control retained |
| --- | --- | --- |
| Binary domain | `[0,2]` at two-bit precision | Explicit rejection. |
| Positive schedule and adequate window | W=(0,1), N=(0,1), or requesting three bits from W=(0,1), N=(0,2) | Zero gap and exhausted schedule rejected. |
| Seed cylinder | Seed 0 for `[1,0]` | Explicit rejection and process-level failures under both Python modes. |
| Matrix orientation | Transpose the bounded-gap matrix acting on q1=(10,17,15) | Gives (87,94,113), while q2=(91,104,99); rejected. |
| Constant and carrier normalization | Omit the constant 1, or omit \(3^{W_0}/2^{N_0}\), in each of the six independent schedule cases | Each mutation rejected against the backward residue. |
| Finite-prefix sign | Reverse the sign of the prefix seed for u=(1,0,1,1,0), whose seed is −29/27 | Rejected in each schedule case. |
| Finite terminal term | Omit \(2^{r_M}/3^{A_M}\) from the finite boundary formula | Rejected in each schedule case. |
| Rank and characteristic polynomial | Replace the claimed singular polynomial \(X^2(X-6)\) or bounded-gap polynomial \((X-7)(X-1)^2\) by one differing at the exact test points | Exact determinant comparisons fail. Four points determine these monic cubics; the orbit identities are also derived symbolically. |
| Primitive power cap | Use the zero matrix instead of the companion matrix | No positive power exists within the cap, so the code raises rather than returning a certificate. The retained companion computation finds power 17. |
| Clearance sign | Replace \(3d_1-2g_0=86\) by \(3d_1+2g_0=166\) | Rejected against the literal anchor score. |
| pd threshold | At t=17, remaining depth 18 and Q0=86, replace \(5h\geq Q\) by \(3h\geq Q\) | 90≥86 holds and 54≥86 fails; the literal suffix maximum rejects the mutation. |
| Cascade terminal and initial zero | At its first endpoint 12, replace seed \(-2+2^{12}/3^{11}\) by −2 or by \(-1+2^{12}/3^{11}\) | Both rejected. |
| Cascade selected-run offset | Subtract one separating zero instead of two | Supplied mutation and independent literal position/formula comparison detect the discrepancy. |
| Failure propagation | Ask Checker to accept false parity \(0\bmod2=1\) | Status 1 under normal and optimized Python. |

The table names a falsifying input for each logical leg. The 33 reported
rejections are the concrete `reject` cases in `independent.py`; determinant,
positive-power and other obligation comparisons additionally fail directly
when their stated input is false. They are not all counted as mutation
executions. The separate process-level controls test that failures escape
the harness.

Exact mathematical hypothesis boundaries are retained separately:
zero gaps with an artificial all-ones schedule (seed −1), zero runs
(seed 0), the nonprimitive slow-subspace example (seed 1), and the
zero-Perron-projection observations (seed 19/37). These distinguish
necessary hypotheses from software errors.

## Primary source and private material

The source witness is the supplied Corvaja–Zannier 2002 PDF, decoded
without source acquisition. Only notation on printed p.320 before the
Laurent-series discussion, Section 1 on pp.324–330 before Section 2,
and [Sc] on p.340 are readable under this examination's grant.
The private source-view receipt records the exact 300-dpi crops used.
Their one-based PDF page numbers, as passed to pdftoppm, are printed
page minus 318. Boundary crops omit
unpermitted sections.

The input snapshot, current launch policy, environment inventory, complete
receipts and source renderings are private handoff materials. Do not copy
their local paths, runtime identifiers or copyrighted primary assets into
public mathematical prose. An integrator must retain the assessed subject
and keeper inputs in the authorized durable homes before claiming an
accepted corpus warrant. This handoff performs no such publication or
standing change.
