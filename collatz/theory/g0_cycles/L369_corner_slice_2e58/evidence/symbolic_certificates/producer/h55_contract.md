---
name: theory/g0_cycles/L369_corner_slice_2e58/evidence/symbolic_certificates/producer/h55_contract
desc: |
  The h55 producer contract: complete input binding, exact BUDGET cutoff
  clipping, singleton containment, bounded exhaustive residual partitions,
  nine-stage author replay, and reproducible representation measurements.
tags: []
sources: []
created: 2026-09-13T04:57:00Z
updated: 2026-09-13T05:00:26Z
---

# theory/g0_cycles/L369_corner_slice_2e58/evidence/symbolic_certificates/producer/h55_contract

The product is a finite partition of the odd integers in `(F,F+2^55]`, where
F = 11235001691093021257301 and the upper endpoint is
11235037719890040221269. Its consumer may use `ACCEPT COMPLETE` to exclude
every member as a cycle minimum in the fixed cell
K = 205632218873398596256, A = 325919355854421968365. An
`ACCEPT PARTIAL residual=N` result supplies an exhaustive partition with
exactly N unexcluded members. It does not exclude that residual. These are
author-checked finite statements, with no tier or larger-slice inference.
The cycle-minimum implications and PINCH premise are those of
[[theory/g0_cycles/L369_corner_slice_2e58/_proof|L369 sections 3--5 and 7, which connect the exact finite tests to this fixed cell]].

The symbolic manifest is sufficient for uniform certificate replay without
repeating discovery. Its accompanying numerical input must contain the entire
PINCH complement. [check.py](check.py) is the author consumer; a separately
developed checker can consume the same manifest and input pair without
importing the producer. Passing the author checks confers no independent
standing.

## Exact inputs and interface

The shared numerical premise is the freshly executed
[constant derivation](../../bounded_scanner/util/certified.py), together with
its [integer kernel](../../util/corner_kernel.py). Every production checker
process executes that derivation. It establishes the 400-bit sandwich, the
220-bit lower numerator T220, band edges and scale/tail guards. No cached
success output or approximate real number chooses a candidate. The manifest
records K, A, F, T220, L400 and the derivation source SHA-256.

The complete numerical input uses the
[bounded-scanner metadata and witness meanings](../../bounded_scanner/contract.md),
with these h55 amendments: format `L369_BOUNDED_V2`, height 55 and cap in
1 through 3000. Its metadata has exactly `format`, `input`, and `accounting`;
all baseline parameter names, types and band-accounting fields remain
required. The ASCII gzip stream starts with the tab-separated header
`L369_CERT_V2`, `55`, cap, F, T220, followed by a newline. Each subsequent
newline-terminated row is a canonical decimal offset from F, D/B/S, and a
canonical decimal depth. Offsets are strictly increasing and must equal the
complete expected stream. D and B supply an exact witness at their stated
depth. S has depth equal to the input cap and supplies no exclusion claim.
The metadata maximum depth is over D/B witnesses only, and is zero when
every record is S; the S cap never increases that maximum.
The emitter uses deterministic gzip; the reader checks every stored byte,
including any gzip member framing or allowed zero padding, and the exact
decompressed stream.

The symbolic format is `symbolic_prefix_certificates/2`, for h55 only. It
retains the [v1 object and partition schema](_index.md) and adds exactly one
top-level key, `input_binding`. Its exact key set is:

| Key | Required representation |
| --- | --- |
| `metadata_sha256` | Lowercase 64-hex SHA-256 of the complete metadata file |
| `witnesses_sha256` | Lowercase 64-hex SHA-256 of the stored gzip file |
| `metadata_bytes`, `witnesses_bytes` | Nonnegative JSON integers; booleans are rejected |
| `records` | Canonical nonnegative decimal string for the complete candidate count |

The caller supplies both input paths; the manifest does not choose them.
Large arithmetic values are canonical decimal strings, while counts,
moduli and valuation letters use actual JSON integers where the schema
requires them. Duplicate keys, non-JSON numeric constants, unknown keys,
noncanonical residues, and unsorted object arrays are rejected. Every h55
residual has `alpha: null`, and `totals.alpha_annotated` is `"0"`.
V1 retains its original h50/h54 domain, fixed inputs, one-argument acceptance
and conditional-annotation controls.

## Arithmetic and uniformity

All decisions use Python integers. Depth is the number of odd-to-odd blocks
of the shortcut Collatz map. Write
`y_j=(3*y_(j-1)+1)/2^a_j`, with the exact valuation
`a_j=v_2(3*y_(j-1)+1)`, and let c_j be the cumulative valuation. An orbit
support is the residue a modulo `2^m`, clipped to `(lower,upper]`.
Its occupancy is
`floor((upper-a)/2^m)-floor((lower-a)/2^m)`; D/B/R supports must be nonempty.

The word is recomputed from the canonical odd residue a. The forcing
condition is `m >= c_n+1`. Indeed, at step j the two trajectories differ by
a multiple of `2^(m-c_(j-1))` before dividing by the stated valuation. The
extra bit makes the remaining quotient odd, so each valuation is fixed for
the entire class. Clipping the class preserves that property. Replaying one
supported endpoint alone would not establish forcing.

With R_0=W_0=0, the affine and budget quantities are kept distinct:
`R_j=3*R_(j-1)+2^c_(j-1)` and
`W_j=3*W_(j-1)+2^c_j-2^j`.
DIP requires `2^c_n-3^n > 0` and
`x_min*(2^c_n-3^n) > R_n`, using the smallest supported member.
It also requires `1 <= n <= 3000` and `n < K`.

For BUDGET put
`Q=W_n*2^100+(2^(c_n-n)-1)*(2^100-1)*2^(n+1)` and
`D=3^(n+1)*2^100`. The strict inequality is
`Q*T220 > D*(x_max*2^220-T220)`, evaluated at the largest supported member.
It requires `1 <= n <= 3000`, `n <= K-172`, and
`2^100*2^171 < 3^171`. The author validator recomputes R and W as backward
sums, separately from the forward updates used during discovery, and also
walks the actual extremal member.

When BUDGET fails on the entire support, rearranging that same strict
inequality gives the largest allowable integer
`X_B=ceil((Q+D)*T220/(D*2^220))-1`. If the first supported member is at most
X_B, emit the class on `(lower,piece_top]`, where piece_top is its largest
member at most X_B. Retain the same class on `(piece_top,upper]` for further
refinement. These two pieces are disjoint and exhaust the previous support.
The implementation checks that piece_top passes the original inequality
and that its next class member fails. The subtraction of one remains
necessary when the rational threshold is an integer. Clipping changes the
partition representation, never the certificate inequality.

Otherwise refine a modulo `2^m` into a and `a+2^m` modulo `2^(m+1)` with
the same interval. Their occupancies must sum to the parent's. Discard only
empty children. If a support already contains exactly one integer x, search
that x for a witness and jump directly to modulus exponent
`max(m,c_n+1)`, taking the canonical residue of x there. The new class is a
subset of the original and still contains x, so the clipped singleton is
unchanged. Keeping the old modulus as a floor prevents reintroducing an
earlier sibling. The final word remains subject to the normal forcing check.
This direct jump avoids repeated examination of known-empty siblings.

## PINCH, coverage and input exhaustion

Every odd integer has one exact z=`v_2(x+1)` class with residue `2^z-1`
modulo `2^(z+1)`. List every z with `2^z-1 <= F+2^55`, including empty
PINCH pieces. With q=`2^90`, the exact keep cutoff is
`theta_z=ceil(L400*(3^z*(q+1)+2^z*q)/(2^400*3^z*(q+1)))`.
PINCH occupies that class on `(F,min(F+2^55,theta_z-1)]`; its kept
complement occupies `(max(F,theta_z-1),F+2^55]`. The first aligned kept
member must satisfy the original non-strict keep inequality, and an
adjacent in-slice predecessor must fail it.

Before any candidate orbit is walked, the input adapter counts the kept
progressions and separately counts the band congruences over their clipped
intervals. The latter intervals must tile the entire slice. Both counts
must agree and be at most 6000000. During acceptance, a heap merge of the
exact-z progressions and the independently generated band sequence must
agree member for member with the TSV. Both expected streams and the input
must end together. Aggregate counts alone do not certify this equality.

The symbolic forest starts with all nonempty kept supports. Binary
refinement, cutoff clipping and singleton containment preserve the original
finite set. Validation separately checks every occupancy, compatible-class
overlap, total partition occupancy, and exact PINCH class. The complete
input stream then consumes a map containing every symbolic D/B/R member
exactly once. Every D/B input witness is recomputed, and compressed hashes,
byte sizes and metadata are checked again. An S record may lie in a
certified support only because that uniform symbolic certificate already
passed; otherwise its member remains in the residual. Labels from different
valid discovery orders need not match.

## Caps and output meaning

The hard bounds are 3000 odd blocks, 6000000 input candidates, 1000000
retained orbit objects and 134217728 manifest bytes. The producer also bounds
examined nonempty classes by 4194304. Smaller class, depth, object and byte
caps may be requested. Every pending support is already reserved as an
empty-word residual. A refinement or certificate replacement is admitted
only if the resulting complete partition representation fits both retained
limits. The exact byte reserve accounts for compact object encodings,
array commas, changing decimal totals, the conclusion flag and final newline.
Final serialization must equal this reserve exactly.

If a refinement cannot fit, its original support stays residual. Class
exhaustion preserves every pending support; depth exhaustion preserves the
current support. A completed bounded construction still receives every
validation stage and may print `ACCEPT PARTIAL residual=N`. Limits too small
even for the initial residual partition, a missing or unfinished input,
invalid data, or a timeout are incomplete/failed execution. They never
produce an accepted partial manifest. Validated output is written atomically;
an interrupted temporary file has no acceptance meaning. Each CLI invocation
has an 1100-second alarm, uses one process, and has no automatic restart.

The nine acceptance stages are schema, freshly derived constants and domain,
forcing, certificates and ALPHA, occupancy, disjointness, partition, PINCH,
and complete input binding/witness membership. Rejection reports the earliest
failed stage as `REJECT <stage> <object> <reason>`. Schema errors exit 2;
other numbered rejections exit 1. Both accepted conclusions exit 0. The
producer's uncompleted-construction diagnostic is `INCOMPLETE` with exit 3;
a signal termination likewise supplies no accepted output.

## Retained h55 partition

The [retained manifest](../assets/producer_2e55.json) passes the full author
checker as **ACCEPT COMPLETE**, with residual occupancy **0**. It partitions
all 18014398509481984 odd integers in this slice. The complete supplied input
contains 3841302 candidates: 15 D, 3841287 B, and no S. Every input record
was replayed and consumed by its validated symbolic support.

| Kind | Objects | Occupancy | Singleton objects | Multiple-member objects | Empty objects |
| --- | --- | --- | --- | --- | --- |
| DIP | 14 | 15 | 13 | 1 | 0 |
| BUDGET | 122303 | 3841287 | 103883 | 18420 | 0 |
| PINCH | 73 | 18014398505640682 | 1 | 45 | 27 |
| Residual | 0 | 0 | 0 | 0 | 0 |

There are **122317** orbit objects: **103896** singleton objects and
**18421** objects with multiple members. The maximum word length is **177**,
the maximum modulus exponent is **261**, and the maximum exponent among
multiple-member orbit supports is **54**. The stored words contain
**6045462** letters in total; the largest orbit support has **290692** members.
The compact manifest occupies **30070513 bytes**, within the 128 MiB limit.
It examined 229881 nonempty classes, used 14729 exact BUDGET clips, and hit
no class, depth, object or byte cap. ALPHA occupancy is zero.

| Retained file | Bytes | SHA256 |
| --- | --- | --- |
| Symbolic manifest | 30070513 | `d7c102be0f656ef59a690442ed6c048e46fca0c9a345b1a645505563b36b8433` |
| Input metadata | 24826 | `0b3fcb3fcee79680400341f783fbd0612be625c5211290bd490ccafe01673b32` |
| Input gzip | 30573343 | `959d3a6872bb87f059318a7b60d49393c3a5173af3fef5e43d80c34213d5ac33` |

The [h55 metadata asset](../assets/producer_2e55_metadata.json) retains exact
source identities and separate discovery and checking measurements. Discovery
took 8.142275125 wall seconds and 8.112000000 CPU seconds; the complete
author acceptance replay took 51.504366292 wall seconds and 51.357384000 CPU
seconds. That replay includes all 134989325 supplied input witness steps as
well as the uniform symbolic checks. The input pair occupies 30598169 bytes,
separately from the manifest and its metadata. These measured representation
counts and costs imply no optimality or larger-domain result.

## Replay and measurements

Run from the repository root using its local environment. Set the paths to
the actual retained complete input pair; the following commands use its
contracted home:

```sh
producer=collatz/theory/g0_cycles/L369_corner_slice_2e58/evidence/symbolic_certificates/producer
inputs=collatz/theory/g0_cycles/L369_corner_slice_2e58/evidence/bounded_scanner/h55_inputs/assets
manifest=collatz/theory/g0_cycles/L369_corner_slice_2e58/evidence/symbolic_certificates/assets/producer_2e55.json
nice -n 10 uv run --no-sync python "$producer/check.py" "$manifest" --input-meta "$inputs/case_2e55.json" --input-witnesses "$inputs/case_2e55.tsv.gz"
uv run --no-sync python "$producer/test_h55.py"
nice -n 10 uv run --no-sync python "$producer/test_h55_input.py" "$manifest" --input-meta "$inputs/case_2e55.json" --input-witnesses "$inputs/case_2e55.tsv.gz"
```

To reproduce construction separately, using those same path variables:

```sh
nice -n 10 uv run --no-sync python "$producer/produce.py" --h 55 --input-meta "$inputs/case_2e55.json" --input-witnesses "$inputs/case_2e55.tsv.gz" --out tmp/producer_2e55.json --report tmp/producer_2e55_measurements.json
```

Discovery requires the complete input pair to bind it before constructing
supports. The separate replay command checks a sufficient manifest without
repeating construction. Neither h55 command has a `--quick` acceptance path.
The existing `main.py` and its `--quick` mode retain their documented v1
scope and do not supply positive h55 coverage.

The optional measurements file is outside the fixed manifest schema. It
records the actual source and input hashes; each kind's object count and
occupancy; empty, singleton and multiple-member counts; maximum prefix and
modulus; total prefix letters; exact stored bytes; and construction counters.
Fresh constant derivation, input preflight, discovery, full author replay,
and serialization have separate wall/CPU nanosecond measurements. Input
replay also records the number of walked odd steps and the D/B/S membership
matrix. Timings are measurements, not correctness evidence or performance
guarantees. Representation ratios establish neither optimality nor scaling
to a larger slice.

The h55 controls exercise the real census and strict cutoff, an isolated
exact-equality budget boundary, singleton containment, explicit residual
preservation under each cap, schema rejection before input access, and
damaged legacy input rejection. Their incomplete h55 subjects are rejected
at stage 9; none is presented as a valid production fixture. Positive h55
acceptance requires execution on the actual complete retained pair.

`test_h55_input.py` additionally requires the complete all-D/B retained pair
and its bound manifest. Its altered input prefixes must fail at their
specific content guards even after their new byte hashes are bound. Its
complete original stream with one appended record must also be rejected.
Its positive S control changes one record to S while retaining every candidate,
updates the exact metadata, and checks both the supplied partition and a
full residual partition. Thus the latter must accept exactly the candidate
count as residual, and the former may credit S only through a valid symbolic
support. This full control has no quick mode and repeats witness replay;
the small primitive suite alone does not establish its outcome.
A complete all-S control also requires zero D/B maximum depth, zero replayed
orbit steps, and a residual equal to the complete candidate count. A nonzero
D/B maximum for that same input is rejected.
