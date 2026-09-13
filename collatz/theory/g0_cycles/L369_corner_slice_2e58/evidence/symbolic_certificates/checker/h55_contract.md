---
name: theory/g0_cycles/L369_corner_slice_2e58/evidence/symbolic_certificates/checker/h55_contract
title: H55 symbolic input and partition checks
desc: |
  The h55 wire-v2 consumer: exact input binding, complete candidate-stream and
  witness replay, unconditional partition semantics, self-made controls,
  numerical premises, resource bounds and construction provenance.
tags: []
sources: []
created: 2026-09-13T04:58:24Z
updated: 2026-09-13T04:58:24Z
---

# H55 symbolic input and partition checks

The h55 extension of [check.py](check.py) operates on the odd slice
`(F,F+2^55]`, where `F=11235001691093021257301`, inclusive upper endpoint
`11235037719890040221269`, and odd occupancy `18014398509481984`. K and A,
the odd-to-odd shortcut-map convention, forced-prefix supports, and DIP/BUDGET
predicates are those of the [checker contract](_index.md). The
[L369 proof](../../../_proof.md) supplies the pinch and certificate soundness;
the [bounded input contract](../../bounded_scanner/contract.md) supplies the
numerical and retained-record semantics. This slice is inside L369's existing
2^58 interval. Acceptance supplies no larger-slice or full-window conclusion.

The h55 extension has author checks, not an independent whole-mathematical
verification warrant. Its construction context read census and orbit helper
bodies in the explicitly shared `corner_kernel.py`, beyond its numerical
derivation. Consequently it does not claim strict isolated implementation
independence. The initial construction used no symbolic-producer or new numerical-input
implementation. Subsequent complete-product replay and accounting repairs are
author composition, with no renewed construction-isolation assertion. This limitation does not relabel the historical v1 baseline's attribution.
The executable numerical dependency remains the constant derivation below;
neither census nor orbit helper from that kernel is called by this checker.

## Numerical premises and exact domain

Every production invocation re-executes the shared
[constant adapter](../../bounded_scanner/util/certified.py), which calls the
numerical portion of [corner_kernel.py](../../util/corner_kernel.py).
It rebuilds the logarithm/Lambda bounds, 400-bit sandwich, floor, T220,
200 band edges and their tie guards, floor-correction/scale guards, and
the strict BUDGET tail guard. No cached success or decimal approximation
selects a candidate. The complete parameter record is compared with this
fresh result, including its JSON types. V2 also pins the exact shared source
identities:

| File | SHA256 |
| --- | --- |
| `bounded_scanner/util/certified.py` | `c1bfb9091bc7d023a7ee807e2d94de42097b4e694fafe2d1ed2408f1c0a3995b` |
| `util/corner_kernel.py` | `7dc9324029f71ab0f32f863878fa8bd7b96a94654104f7c067984457a8d9162b` |

The paths in the table are relative to L369's evidence home. These shared
numerical premises are distinguished from the checker's own acceptance work.
The v1 path keeps its original input pins, supported heights, certificate and
conditional-annotation semantics. V1 does not silently admit h55.

## Manifest and CLI

V2 has format `symbolic_prefix_certificates/2`, requires `slice.h` to be the
JSON integer 55, and retains every v1 key and object shape. It adds exactly
one top-level object `input_binding`, with exactly these five fields:

| Field | Type and meaning |
| --- | --- |
| `metadata_sha256` | String of 64 lowercase hexadecimal digits: SHA256 of complete supplied metadata bytes. |
| `witnesses_sha256` | String of 64 lowercase hexadecimal digits: SHA256 of stored supplied gzip bytes. |
| `metadata_bytes` | Nonnegative JSON integer: complete metadata byte size. |
| `witnesses_bytes` | Nonnegative JSON integer: complete stored gzip byte size. |
| `records` | Canonical nonnegative decimal string: complete retained candidate-record count. |

Booleans are rejected as integers. Decimal strings use ASCII `0|[1-9][0-9]*`.
Duplicate JSON keys, floats, nonstandard JSON constants, trailing JSON data,
incorrect key sets, unsorted object arrays and noncanonical residues are
rejected. A binding identifies input bytes; it cannot replace their validation.

The production command takes a manifest first, followed by each mandatory
option exactly once:

```text
uv run --no-sync python <checker>/check.py <manifest> --input-meta <metadata> --input-witnesses <witnesses>
```

Both paths come from the caller, never from JSON. V1 retains its single-path
invocation and rejects v2 input options. There is no production flag for a
smaller domain, altered constants, relaxed forcing or skipped input checks.
The manifest is read as an immutable byte snapshot. The two input files are
also read once as byte snapshots and those same bytes are hashed, parsed and
replayed. The caller owns keeping delivered files unchanged after that read.

## Numerical-input schema

Metadata is UTF-8 JSON with exactly `format`, `input`, and `accounting`.
`format` is `L369_BOUNDED_V2`.

The exact `input` keys are:

| Fields | JSON type and value |
| --- | --- |
| `map`, `depth_unit` | Strings `shortcut_T`, `odd_to_odd_blocks`. |
| `height_log2`, `cap`, `expected_candidates` | Integers: 55, a cap in 1..3000, and the freshly counted exact candidate census. |
| `height`, `left_exclusive`, `right_inclusive`, `whole_slice_odd_count` | Canonical decimal strings for `2^55`, F, `F+2^55`, and `2^54`. |
| `constants` | The complete regenerated parameter object described below. |

The parameter object contains decimal strings `K`, `A`, `lambda_lo_2e520`,
`lambda_hi_2e520`, `T_lo_2e400`, `T_hi_2e400`, `floor_T_prime`,
`T_lo_2e220`; integer settings `log_bits=520`, `sandwich_bits=400`,
`budget_scale_bits=220`, `keep_slack_bits=90`, `budget_guard_bits=100`,
`edge_margin_bits=84`, `edge_max=200`; and `edges`, the array of 200 exact
decimal-string band edges. All values, types, keys and array lengths are
compared with the regenerated object.

The exact `accounting` keys are `height_log2`, `cap`, `bands`,
`candidate_count`, `odd_count`, `excluded_count`, `DIP`, `BUDGET`,
`survivors`, and `max_depth`. All scalar fields are JSON integers except
`odd_count` and `excluded_count`, which are canonical decimal strings.
Each band object has exactly integer `r`, integer `candidate_count`, and
decimal strings `lo_exclusive`, `hi_inclusive`, `odd_count`.
The band endpoints are **offsets from F**, preserving the baseline format.
Bands appear in decreasing r, hence increasing clipped-interval order.
Every nonempty clipped interval is present, even if it contains no odd
integer or no candidate. Every interval/count field is reconstructed.
The three witness-kind counts and maximum depth are compared again after
the complete record stream has been consumed.

The stored gzip decompresses to ASCII with the exact header
`L369_CERT_V2`, 55, cap, F and T220 separated by tabs and followed by LF.
Every record is a canonical positive decimal offset, tab, one of `D`, `B`,
`S`, tab, a positive decimal depth, and LF. There is no footer. Every offset
must equal the next independently generated candidate offset literally.
Malformed lines, missing final newlines, missing or extra records, invalid
or truncated gzip members and incorrect CRCs reject. As in the baseline
consumer, gzip zero padding and concatenated members are permitted only when
the complete decompressed stream is exactly the required stream. The fixture
emitter writes a deterministic single member with timestamp zero and no
embedded filename.

The accounting field `max_depth` is the maximum over supplied D/B witness
depths only. S records are excluded from that maximum, which is zero when no
D/B record is supplied. This is inherited from the baseline scanner contract.
The streaming replay recomputes the same quantity after complete exhaustion;
a correctly rebound all-S input with a positive maximum is rejected.

## Complete finite membership and witness replay

[input_v2.py](util/input_v2.py) partitions possible odd starts by exact
`z=v2(x+1)`, where `x=2^z-1 mod 2^(z+1)` and `2^z-1` does not exceed the
slice top. The full class occupancies sum to `2^54`. With certified lower
numerator L at scale `2^400` and `q=2^90`, a class member is kept exactly when

```text
3^z (x*2^400-L) (q+1) >= 2^z L q.
```

The positive coefficient of x gives an exact rational ceiling. The checker
computes it with integer quotient/remainder arithmetic, aligns the first
class member at or above it, and checks that member and its preceding
in-slice neighbor directly against the inequality. Class occupancies give
the complete candidate count before any candidate walk.

A heap merge enumerates all kept exact-z progressions in increasing x.
A separate band construction emits the congruence `x=-1 mod 2^(r+1)` on
each clipped interval `(E_(r+1),E_r]`. Each band count and the full odd
tiling are checked. The two generated streams are compared literally,
with simultaneous exhaustion, alongside every supplied TSV offset. Count
agreement alone is insufficient. For h55 this gives exactly 3841302
candidates and PINCH occupancy 18014398505640682.

A D or B record is replayed from its actual candidate for the claimed depth,
with exact odd-step valuations. D requires a strict dip at that depth and
a proper-cycle prefix. B independently evaluates W as its defining sum
backwards, then checks the strict integer budget inequality and its tail
depth/scale guards. The claimed witness need not be the first available one.
Invalid witnesses reject even if the symbolic manifest separately certifies
the same point.

S is an uncredited record at the declared cap. It asserts that no exclusion
is supplied there; it is not a cycle witness or a proof that no certificate
exists. No negative orbit search is inferred from S. The checker validates
its depth equals the cap and records zero replayed exclusion work for it.
Its symbolic owner must be either residual or an unconditional DIP/BUDGET
support already checked by the symbolic checker. Thus a complete input with
S records can support a valid partial partition, or a legitimately complete
symbolic partition. Missing or unfinished candidate input cannot pass.

## Partition, check order and verdict

The global stages remain:

1. Manifest format, exact keys/types, canonical residues, sorting and binding
   schema. No input path is opened here.
2. Re-executed constants, numerical source identity, h55 domain and clipped
   support containment.
3. Every forced prefix, recomputed from its residue, with `m>=c_n+1`.
4. Every unconditional certificate at its proper extremal member, all depth
   bounds, nonempty orbit objects, and rejection of every nonnull h55 ALPHA.
5. Each individual occupancy, recomputed from its clipped residue class.
6. Pairwise disjointness of the represented finite supports.
7. Full odd-slice occupancy, all category/annotated totals, residual and the
   claimed conclusion. `alpha_annotated` must be zero.
8. The complete PINCH inventory, exact cutoffs and keep endpoints.
9. Actual input byte binding, full typed metadata, complete candidate streams,
   D/B replay, S discipline and membership in exactly one non-PINCH support.

Containment, exact individual counts, disjointness and total cardinality prove
coverage of the full finite odd slice, without enumerating all `2^54` odd
integers. The separate input replay traverses the entire candidate census.
The shared PINCH/DIP/BUDGET soundness arguments supply the exclusion
interpretation. A residual measures what this manifest leaves uncertified;
it is not a statement about the nonexistence of other certificates.

The CLI prints exactly one line. `ACCEPT COMPLETE` means residual zero and
every check passed. `ACCEPT PARTIAL residual=N` means an exhaustive valid
partition with positive residual. Both exit zero. The caller must distinguish
them. A rejection is `REJECT <stage> <object> <reason>`, with exit 1 for a
mathematical/accounting failure or 2 for a format/input-reading failure.
An actual binding/content mismatch is always a stage-9 rejection. A malformed
binding schema is stage 1. Primitive validator calls do not create a CLI bypass.

## Self-made controls and construction

The retained [metadata](assets/h55/case_2e55.json) and
[compressed records](assets/h55/case_2e55.tsv.gz) contain all 3841302 candidates
as S records at cap 3000. The input constructor performs **zero pointwise orbit
search**: it supplies no exclusions. This deliberately separates complete
candidate membership from symbolic certificate success.

The separate [fixture constructor](util/build_h55_fixtures.py) begins with
the unpinched tail of each exact-z class. At a support it extends only the
valuation prefix forced by its modulus. If a uniform certificate fails, it
splits into its two next-bit residue classes. Empty children contribute no
occupancy. A singleton can instead have its actual point orbit walked and
its modulus enlarged to force the resulting word. Splitting preserves a
disjoint union; each child retains its exact clipped interval. Hitting a node,
object or depth bound keeps the whole unresolved support explicitly residual.

The constructor checks DIP using the actual affine image of the least member,
and compares exact Fraction bounds for BUDGET at the greatest member. The
consumer separately recomputes all prefixes and its integer predicates. These
controls are author constructions, not measurements of another producer.

| Self-made manifest | DIP occupancy | BUDGET occupancy | Residual occupancy |
| --- | --- | --- | --- |
| [Pure partial](assets/h55/valid_partial_2e55.json) | 0 | 0 | 3841302 |
| [Two-certificate partial](assets/h55/valid_certified_partial_2e55.json) | 1 | 1 | 3841300 |
| [Bounded refinement](assets/h55/valid_pilot_2e55.json) | 9 | 1513878 | 2327415 |
| [Complete refinement](assets/h55/valid_refined_2e55.json) | 15 | 3841287 | 0 |

The complete refinement has 14 DIP objects, 166871 BUDGET objects, 73 PINCH
classes and no residual leaf. Its manifest occupies 40895875 bytes. The
retained input occupies 16723 metadata bytes and 27614981 compressed witness
bytes. These are control-artifact sizes; no compression optimality or
scalability conclusion follows. Forced-prefix construction performs 95912
prefix extensions and 6353141 singleton orbit blocks over 333746 occupied
refinement nodes, with 166861 binary splits. The emitted S input has no
pointwise exclusion-replay work; its complete membership is still replayed.

All four manifests passed the production CLI with these exact input bytes.
Their orbit-object statistics exclude the 73 PINCH classes:

| Manifest | Orbit objects | Singletons | Multiple-member objects | Maximum prefix depth | Maximum modulus exponent | Total prefix letters |
| --- | --- | --- | --- | --- | --- | --- |
| Pure partial | 24 | 2 | 22 | 0 | 57 | 0 |
| Two-certificate partial | 26 | 4 | 22 | 138 | 221 | 186 |
| Bounded refinement | 5029 | 3160 | 1869 | 116 | 164 | 223565 |
| Complete refinement | 166885 | 131952 | 34933 | 177 | 261 | 7880927 |

The complete replay recomputes all 7880927 symbolic prefix blocks and locates
all 3841302 candidates. S contributes zero pointwise D/B replay blocks. A
separate positive input control changes the first two records to valid B/D
witnesses, recomputes their complete metadata, and checks both direct witness
replay and the returned work accounting.

The stored byte identities are:

| File under `assets/h55/` | Bytes | SHA256 |
| --- | --- | --- |
| `case_2e55.json` | 16723 | `af479cf87b7df07d959484ea1a96f0433828baa7dc548386536c9838a944cd0f` |
| `case_2e55.tsv.gz` | 27614981 | `c8ba7122e5616cee7527b9ad8f88bd441e772c785c4ff5091545debb4925ea3f` |
| `valid_partial_2e55.json` | 9684 | `4eb5a45f2b049f5928e7587e86da3b4e760fbda7df8265e61a4dd0ebfb3a4df7` |
| `valid_certified_partial_2e55.json` | 10359 | `9d316893a9b0db821ea23b70a15dcef134c4e6cc6eb325d26f1e86985510312e` |
| `valid_pilot_2e55.json` | 1204412 | `b5166b2d8ec5f6aefc2478aa28beca59b4fdb65d514cefa8f4942e98cf45890d` |
| `valid_refined_2e55.json` | 40895875 | `3d766eee1f173ec79d0b97232ca273175c2af8fa9ccfe11afce933cbc0e50767` |

[test_h55.py](test_h55.py) exercises the production CLI and API on these
complete real-domain inputs. Its faults include matching-hash omitted,
duplicate and replaced candidates; incorrect binding hashes/sizes/counts;
all metadata and band fields; bad D/B depths and witnesses; S depth;
trailing/missing records, gzip truncation and CRC failure; compensated totals;
false COMPLETE; coarsened forcing; wrong BUDGET extreme; overlapping supports;
PINCH endpoints/inventory; ALPHA and the depth cap. The original v1 controls
retain the isolated DIP endpoint and proper-cycle depth exceptions. Resource
primitives are explicitly isolated; the manifest byte limit also has a real
JSON-padding control. No accepted scan is reduced to a diagnostic sample.
Three further production controls distinguish specific completeness and credit
defects:

- A singleton ALPHA annotation passes the v1 conditional validator, with
  comparison `10/3>1`, before its transplantation into a valid h55 residual
  partition is rejected at stage 4. The h55 prohibition is tested with a valid
  annotation, not just malformed statistics.
- Relabelling every empty-word residual as BUDGET and advertising zero residual
  rejects at stage 4 because certificate depth must be at least one.
- A valid complete symbolic partition bound to a well-formed gzip missing only
  the last candidate rejects at stage 9, at the final expected input record.
  The altered byte hashes and sizes agree; zero residual cannot skip exhaustion.

The complete entry point runs 54 author controls, including the complete all-S
positive case with maximum D/B depth zero, a wrongly reported positive maximum,
and mixed D/B/S accounting. These cases preserve the complete real-domain
stream; S contributes no witness replay work or exclusion credit. The retained
self-made controls do not substitute for acceptance of the actual retained numerical
input and symbolic manifest. That pairing, its exact identities and
the separate old production-manifest regressions are recorded in the
[symbolic lead](../../../../../../research/g0_cycles/corner_slice_2e58_l369/doors/rung_2e60/leads/symbolic_prefix_certificates/_index.md).

## Rerun and resources

Run from the repository root with its prepared local `.venv`. The complete
self-made control replays through the ordinary production interface:

```sh
checker_dir=collatz/theory/g0_cycles/L369_corner_slice_2e58/evidence/symbolic_certificates/checker
uv run --no-sync python "$checker_dir/check.py" \
  "$checker_dir/assets/h55/valid_refined_2e55.json" \
  --input-meta "$checker_dir/assets/h55/case_2e55.json" \
  --input-witnesses "$checker_dir/assets/h55/case_2e55.tsv.gz"
```

Substitute `valid_partial_2e55.json` to replay the pure partial. Run
`uv run --no-sync python "$checker_dir/main.py"` for all v1 and h55 author
controls, or `test_controls.py` for the v1-only suite. There is no quick mode.
The h55 replays take tens of seconds on a prepared machine; the aggregate
fault suite takes several minutes.

The Python API `check_bytes(data, input_meta=..., input_witnesses=...)`
returns a `Report`. `totals` and `retained` give exact occupancies and the
witness-kind/support-kind matrix. `retained["input"]` includes the verified
byte binding, complete candidate count, witness counts, maximum witness depth,
replayed D/B orbit-block count and complete-stream flag. `metrics` reports
object counts, singleton/multiple-member counts, maximum prefix depth and
modulus exponent, total letters and manifest bytes. The CLI keeps its exact
one-line protocol and does not print these extra statistics.

H55 accepts at most 6000000 candidates before a candidate walk, 1000000 orbit
objects and a 128 MiB manifest. The byte limit is checked after JSON decoding
and before mathematical work; pathological parsing/memory exhaustion is not
an acceptance. Every orbit certificate has depth at most 3000 and the original
proper-cycle/tail bounds. Substantial invocations require an external deadline
no longer than 3600 seconds and the caller's remaining authorized window.
Timeout or interruption is incomplete work. It must not be reported as a valid
partial input or silently restarted.

The three additional controls can also be run by name through
`test_h55.py`, using `H55Controls.test_valid_v1_alpha_is_still_forbidden_for_h55`,
`H55Controls.test_empty_words_cannot_be_relabelled_as_complete_certificates`,
and `H55Controls.test_zero_residual_still_requires_the_last_input_candidate`.
They reconstruct their faults from the retained own inputs in temporary storage;
no private challenge file is required by the corpus tests.

To reconstruct controls in a separate output directory, run the fixture
constructor with `--outdir <directory> --maximum-nodes 10000`, retain its
`valid_refined_2e55.json` as `valid_pilot_2e55.json`, then run it again on that
directory with `--reuse-input` and its default node bound. The second call
reuses the full input bytes and extends the authorized refinement scope.
It also emits the pure and two-certificate partial fixtures. Source and
retained witnesses suffice for replay without repeating this construction.

To reconstruct all six files into temporary storage and compare them byte for
byte with the retained controls, without overwriting those controls, run:

```sh
uv run --no-sync python "$checker_dir/util/build_h55_fixtures.py" --check
```

This separate reconstruction check passed for all six files. It includes the
fixed 10000-node pilot and the complete fixture's 2000000-node ceiling. It
returns zero exactly when all reconstructed files equal the retained bytes;
its comparison is not a substitute for production acceptance. It takes about
half a minute on a prepared machine and is separate from the 54-test suite.
