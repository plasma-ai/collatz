---
name: theory/g0_cycles/L369_corner_slice_2e58/evidence/bounded_scanner/h55_inputs/contract
title: h55 numerical input contract
desc: |
  Exact h55 domain, pinned numerical derivation, complete PINCH-complement
  enumeration, DIP/BUDGET/S wire semantics, checker acceptance, bounded
  discovery, incomplete custody, controls, and reproduction commands.
created: 2026-09-13T04:56:25Z
updated: 2026-09-13T04:56:25Z
---

# h55 numerical input contract

## Consumer and conclusion

The consumer needs a complete increasing list of the safe PINCH complement
inside the h55 odd slice, with exact witnesses or explicit unresolved records.
It must distinguish a complete finite census from complete exclusion. This
product's checker returns 0 only when the entire census has valid DIP/BUDGET
witnesses, 3 when the entire census is present but some records are S, and 2
for invalid or incomplete input. A discovery pilot returns 4 and supplies no
completed input pair. A missing record is never a symbolic residual.

The [baseline bounded-scanner contract](../contract.md) supplies the unchanged
map conventions, metadata field meanings, deterministic gzip convention, and
certificate semantics. Only the h55 domain and v2 format are supported by the
new entry points here. The old scanner and its h50/h54 inputs remain unchanged.
The [L369 proof, sections 3--5](../../../_proof.md), supplies the mathematical
soundness of PINCH, DIP and BUDGET. The input construction and replay recorded
here are author checks, not independent verification of that proof or its
numerical derivation. No claim about a larger interval follows.

## Exact inputs and numerical premise

K = 205632218873398596256 counts odd-to-odd blocks, and
A = 325919355854421968365 counts halvings. On an odd positive integer y,
one block is `y -> (3*y+1)/2^v2(3*y+1)` with its exact valuation as the letter.
The equivalent shortcut map is `T(y)=y/2` when even and `(3*y+1)/2` when odd.
Certificate depth counts blocks, not individual shortcut steps.

The rational floor is `T'=(3^K-2^K)/(2^A-3^K)` with positive denominator.
Its certified integer floor is F = 11235001691093021257301. The domain is
precisely the odd integers in `(F, F+2^55]`, whose inclusive upper endpoint is
11235037719890040221269 and whose odd occupancy is 18014398509481984.
These are exactly the integers in `(T', T'+2^55]`.

The common numerical premise is the behavior of the retained
[constant adapter](../util/certified.py) and
[corner kernel](../../util/corner_kernel.py), pinned by the new
[input adapter](util/inputs.py) to these SHA256 identities:

| Source relative to L369 evidence | SHA256 |
| --- | --- |
| `bounded_scanner/util/certified.py` | `c1bfb9091bc7d023a7ee807e2d94de42097b4e694fafe2d1ed2408f1c0a3995b` |
| `util/corner_kernel.py` | `7dc9324029f71ab0f32f863878fa8bd7b96a94654104f7c067984457a8d9162b` |

Both files remain accessible in the ordinary repository tree. No private
archive, Git revision lookup, stored success banner, or decimal approximation
is required. The adapter imports only Python standard-library modules and that
kernel. Each production checker process executes `constants()` afresh; only
repeat requests inside the same process use its in-memory cache.

The directed integer logarithm series at 520 fractional bits, positive Lambda
bracket, exponential remainder, 400-bit sandwich, all 200 edge separation
checks, eta and PINCH slack guard, and BUDGET tail guard are unchanged. The
resulting 220-bit lower constant is
`18930940399825943773785868528385173381412855408591382486875209016615974114677694156619185`.
The complete derivation output, including both 400-bit numerators and every
edge, occurs in each input's metadata and is compared exactly with the fresh
derivation. Identity checks disclose the shared premise; they do not make that
premise independently verified.

## Complete PINCH complement

Write L for the certified lower numerator at scale 2^400 and q = 2^90.
An odd integer in the exact-z class has `z=v2(x+1)` and
`x == 2^z-1 mod 2^(z+1)`. Its necessary safe keep condition is

`3^z * (x*2^400-L) * (q+1) >= 2^z * L * q`.

Thus the first possible kept integer in that class is at or above

`theta_z = ceil(L * (3^z*(q+1)+q*2^z) / (3^z*(q+1)*2^400))`.

The excluded portion ends at `theta_z-1`, with the slice endpoints still
strict/inclusive as specified. The slack and sandwich relax the necessary
condition safely; the exact meaning consumed is the integer inequality above,
not an approximate logarithmic cutoff.

The discovery geometry uses the certified bands `(E_(r+1),E_r]`, clipped to the
slice, and emits `x == -1 mod 2^(r+1)` in increasing order. It retains all
94 nonempty clipped intervals, including those with no odd integers or no
candidates. Their neighboring interval endpoints match and their odd counts
sum to the entire slice's odd occupancy.

The separately written [exact-z census](util/census.py) imports no band or
scanner implementation. For each of the 73 possible positive exact valuations,
it counts the entire class and its kept and excluded subintervals by exact
congruence occupancy. The valuation bound follows from `2^z-1 <= F+2^55`;
all larger z have no positive class member below the upper endpoint.

For every class the census directly checks the keep inequality at `theta_z`
and its strict failure at `theta_z-1`, independently of the ceiling division.
It also checks the first kept class member, its predecessor when above F,
the first and last in-slice members, and their adjacent out-of-slice neighbors.
Empty kept classes are checked through their last in-slice member. The classes
partition every odd integer, and kept plus excluded occupancy equals the full
occupancy class by class.

A heap merge orders the disjoint exact-z progressions. Before any discovery
orbit is walked, this stream and the band stream are compared integer for
integer until both are exhausted. Their exact count is **3841302**, below the
**6000000** candidate limit. A count above that limit stops before the walk.
The production checker compares the same two complete geometries with every
actual TSV offset, and requires simultaneous exhaustion of all three streams.
Aggregate counts or matching hashes alone cannot establish this property.

The first retained offset is 87456263410090 and the last is 36028794863325610.
SHA256 over every canonical decimal offset followed by a newline is
`272c02e14a3fb3e5489d7ff4946319fb87b336a864fc7aec96c237f611c722ca`.
This digest is diagnostic; it is not used in place of literal comparison.

## Exact witnesses and accepted accounting

For a candidate x, the checker reconstructs its positive integer orbit and
valuations from x alone. A record states an offset, kind, and depth n.
Depth is in `1..cap`, with `1 <= cap <= 3000`. DIP requires `y_n < x` and
`n < K`. BUDGET requires `n <= K-172` and the strict inequality

`(P_n*2^100 + (2^(c_n-n)-1)*(2^100-1)*2^(n+1))*T220 > 3^(n+1)*2^100*(x*2^220-T220)`.

Here `P_n = sum(3^(n-j)*(2^c_j-2^j), j=1..n)` and c_j is the exact cumulative
valuation. The compiled discovery loop updates P by its forward recurrence.
The checker independently evaluates the defining sum at the claimed depth;
terms with c_j=j vanish exactly and may be omitted. It accepts a valid stated
witness without requiring the earliest available one. Discovery checks DIP
before BUDGET, matching the existing deterministic legacy fixture prefixes.

S states that no exclusion is supplied at the cap. Its depth must equal cap;
it carries no exclusion credit, no assertion of nonexistence of a shorter
witness, and no assertion of a cycle. A complete input containing S is a valid
census with unresolved candidates and returns 3. A symbolic consumer must keep
these points unresolved unless it establishes another unconditional exclusion.

The complete retained cap-3000 result is:

| Quantity | Exact value |
| --- | --- |
| Odd slice occupancy | 18014398509481984 |
| PINCH-excluded occupancy | 18014398505640682 |
| Candidate records | 3841302 |
| DIP records | 15 |
| BUDGET records | 3841287 |
| S records / residual occupancy | 0 |
| Maximum D/B depth | 177 |
| Total odd steps in the supplied witnesses | 134989325 |
| Metadata bytes | 24826 |
| Stored witness bytes | 30573343 |
| Uncompressed witness bytes including header | 88227490 |

These are per-integer witnesses: 3841302 singleton records and no records
covering multiple integers. No symbolic cylinders or forcing moduli are
assigned here, so a symbolic object count or maximum symbolic modulus is not
a statistic of this input. The total witness depth is the number of letters
reconstructed by a full replay, not a stored word array. Full discovery and
replay both walked 134989325 odd steps. On the measured workstation discovery
took about seven seconds, compression and setup several seconds, and replay
about half a minute; timings are diagnostics, not acceptance conditions.

## Wire format and byte identity

`case_2e55.json` is UTF-8 JSON with exactly `format`, `input`, and `accounting`.
The format is `L369_BOUNDED_V2`. All baseline field names and types are kept,
with h55 and its freshly computed `expected_candidates`. Large integers are
canonical decimal strings where required by the baseline; counts and settings
are JSON integers, not booleans or decimal-valued JSON numbers. Duplicate keys
and extra or missing fields are rejected by the complete schema comparison.

`accounting.bands` records the increasing clipped band partition, with
`lo_exclusive` and `hi_inclusive` as offsets from F, odd counts as strings, and
candidate counts as JSON integers. All baseline aggregate fields remain:
`height_log2`, `cap`, `candidate_count`, `odd_count`, `excluded_count`, `DIP`,
`BUDGET`, `survivors`, and `max_depth`. The maximum is over D/B witness depths
only, excluding S, and is zero if no D/B witness is supplied. The identity is
`odd_count = excluded_count + DIP + BUDGET + survivors`.

The gzip file decompresses to ASCII. The first line consists of
`L369_CERT_V2`, `55`, cap, F, and T220 separated by tabs. Each subsequent
newline-terminated record has canonical positive offset, D/B/S, and canonical
decimal depth separated by tabs. There is no footer. Malformed, overlong,
truncated, omitted, duplicate, extra, or wrongly ordered records fail. A
truncated gzip member is not valid EOF. As in the baseline, gzip zero padding
and concatenated members are permissible only if the entire decompressed stream
is exactly the required stream. Generation emits one member with timestamp
zero and no embedded filename. Compressed-byte identity is pinned to the actual
stored file; a different compression-library version need not reproduce the
same compressed bitstream to reproduce every mathematical record.

| File | SHA256 of stored bytes |
| --- | --- |
| `case_2e55.json` | `0b3fcb3fcee79680400341f783fbd0612be625c5211290bd490ccafe01673b32` |
| `case_2e55.tsv.gz` | `959d3a6872bb87f059318a7b60d49393c3a5173af3fef5e43d80c34213d5ac33` |

A downstream symbolic v2 manifest must bind the actual pair's bytes and sizes,
then check numerical constants, accounting, complete expected membership, and
D/B witnesses. The locations supplied by a caller do not become trusted fields
inside the JSON. A prospective filename or hash agreement without replay is
not complete input acceptance.

## Commands, limits and incomplete output

From the repository root, the direct input checker is:

```sh
uv run --no-sync python collatz/theory/g0_cycles/L369_corner_slice_2e58/evidence/bounded_scanner/h55_inputs/util/checker.py --manifest collatz/theory/g0_cycles/L369_corner_slice_2e58/evidence/bounded_scanner/h55_inputs/assets/case_2e55.json --certificates collatz/theory/g0_cycles/L369_corner_slice_2e58/evidence/bounded_scanner/h55_inputs/assets/case_2e55.tsv.gz
```

It recomputes acceptance from those files and exits 0 only for complete
exclusion. To exercise complete census with depth exhaustion, generate into
a fresh ignored directory and expect exit 3:

```sh
uv run --no-sync python collatz/theory/g0_cycles/L369_corner_slice_2e58/evidence/bounded_scanner/h55_inputs/main.py --generate --cap 2 --output-dir collatz/theory/g0_cycles/L369_corner_slice_2e58/evidence/bounded_scanner/h55_inputs/output/cap2_example
```

To exercise a bounded interrupted prefix, the following command expects exit 4
and leaves its destination absent:

```sh
uv run --no-sync python collatz/theory/g0_cycles/L369_corner_slice_2e58/evidence/bounded_scanner/h55_inputs/main.py --generate --pilot-records 10000 --output-dir collatz/theory/g0_cycles/L369_corner_slice_2e58/evidence/bounded_scanner/h55_inputs/output/pilot_example
```

Each generator or checker invocation accepts `--timeout` in 1..3600 seconds.
The generator runs one subprocess at a time under `nice`, bounds every child
by its remaining deadline, and records process identity and actual closure in
ignored output. On timeout it terminates its own subprocess group and waits
for closure. Metadata is limited to one million bytes; individual input and
TSV token lengths are bounded. All accepted arithmetic is integer arithmetic;
wall-clock quantities and deliberately malformed numeric fixtures do not enter
mathematical acceptance.

Only a fully exhausted, replayed input pair is published by a directory rename
into a previously absent destination. Incomplete raw witnesses, certified
inputs and census data remain in their original output directory alongside an
`incomplete.json` record. It preserves the exact expected count, recognized
ordered raw prefix length, and unprocessed candidate occupancy. The raw prefix
is not thereby accepted: its full candidate population remains unaccepted
until exact replay. The incomplete record has a distinct schema and cannot be
mistaken for a completed `L369_BOUNDED_V2` input. No hidden restart follows a
timeout or pilot limit.

The [scanner source](util/scanner.c) retains the old GMP forward witness
recurrence with an h55-only internal input protocol, a freshly supplied census,
pre-walk candidate ceiling, and incomplete-pilot behavior. Its complete input
is reproduced by `scanner_input()`; no old compiled executable or private
input file is required. Generation retains the ordinary source needed to
reconstruct every metadata field and every supplied witness.

## Controls and limits of checking

The [control module](util/controls.py) rejects omissions, duplication,
premature EOF, an in-slice PINCH-excluded neighbor, altered domain/census or
constants, noncanonical types, false D/B witnesses, bad depths, malformed S,
missing newlines, duplicate JSON keys, truncated gzip and invalid DEFLATE. It also raises a
class's retained cutoff by one progression step and confirms that the unchanged
band stream detects the omitted member. The real standalone checker rejects
a forged BUDGET under `python -O`. No acceptance guard is a removable assertion.

The complete retained pair supplies the positive production case. Short faulty
streams are only rejection fixtures, and `--quick` is explicitly limited to
the candidate census and those faults. Default full evidence additionally
compares the first 332 and 581384 records literally with the unchanged h50 and
h54 fixtures, including witness kinds and depths. This fixture comparison does
not rerun or expand the old production generators. The repository gate is
separate from this mathematical evidence command.
