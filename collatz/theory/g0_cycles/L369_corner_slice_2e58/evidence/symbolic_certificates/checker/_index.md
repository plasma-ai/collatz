---
name: theory/g0_cycles/L369_corner_slice_2e58/evidence/symbolic_certificates/checker
desc: |
  Exact validation of symbolic finite-prefix partitions for h50/h54 wire v1
  and h55 wire v2, with self-made controls, complete input-stream checks,
  isolated endpoint and depth controls, and explicit residual accounting.
tags: []
sources: []
created: 2026-09-12T00:00:00Z
updated: 2026-09-13T04:58:24Z
---

# theory/g0_cycles/L369_corner_slice_2e58/evidence/symbolic_certificates/checker

[[theory/g0_cycles/L369_corner_slice_2e58/evidence/symbolic_certificates/_index|..]]

[[theory/g0_cycles/L369_corner_slice_2e58/evidence/symbolic_certificates/checker/check.py|check.py]]: ...

[[theory/g0_cycles/L369_corner_slice_2e58/evidence/symbolic_certificates/checker/h55_contract|h55_contract]]: The h55 wire-v2 consumer: exact input binding, complete candidate-stream and
witness replay, unconditional partition semantics, self-made controls,
numerical premises, resource bounds and construction provenance.

[[theory/g0_cycles/L369_corner_slice_2e58/evidence/symbolic_certificates/checker/main.py|main.py]]: ...

[[theory/g0_cycles/L369_corner_slice_2e58/evidence/symbolic_certificates/checker/test_controls.py|test_controls.py]]: ...

[[theory/g0_cycles/L369_corner_slice_2e58/evidence/symbolic_certificates/checker/test_h55.py|test_h55.py]]: ...

***

[check.py](check.py) validates one complete UTF-8 JSON manifest of format
`symbolic_prefix_certificates/1` for h50/h54 or
`symbolic_prefix_certificates/2` for h55. Acceptance establishes a disjoint partition
of the specified odd slice into PINCH, DIP, BUDGET, and residual supports, with
all certificate and accounting obligations checked. A zero residual certifies
whole-slice exclusion at the specified cell. A positive residual is a valid
partial partition and certifies no complete exclusion through that manifest.
The validity test imposes no target residual size.

The v1 baseline was independently implemented from the symbolic certificate
contract and the public premises below. The executable checker calls no producer,
bounded-scanner enumeration, orbit, or certificate-checking implementation. Its
only shared mathematical computation is the required constant derivation.
The h55 extension has a separate
[construction-provenance limitation](h55_contract.md): its construction context
read census and orbit helper bodies in the explicitly shared numerical kernel,
so it does not claim the commissioned strict implementation isolation.
The retained fixtures here are constructed by
[build_fixtures.py](util/build_fixtures.py) for v1 and
[build_h55_fixtures.py](util/build_h55_fixtures.py) for h55. The mathematical meaning of the certificates is
supplied by [L369 proof sections 3–5 and 7](../../../_proof.md).

## Inputs, map, and domain

The shortcut map is `T(x)=x/2` for even x and `T(x)=(3x+1)/2` for odd x.
Prefixes group this map between odd values:
`y_j=(3*y_(j-1)+1)/2^a_j`, where `a_j=v_2(3*y_(j-1)+1)` and
`c_j=a_1+...+a_j`. Depth counts odd-to-odd blocks.

The cell has `K=205632218873398596256` odd blocks and
`A=325919355854421968365` halvings. Its floor is
`T'=(3^K-2^K)/(2^A-3^K)`, with
`F=floor(T')=11235001691093021257301`. The checker freshly imports and calls
the [certified adapter](../../bounded_scanner/util/certified.py) in every
production process. It obtains `T220=floor(T'*2^220)`, the lower numerator
`L400` at scale `2^400`, and the certified band edges. It compares every
delivered constant and the adapter's actual SHA256 with this fresh result.
It does not construct the astronomical powers in the definition of T'.

| h | Odd slice | Odd integers | Retained candidates | PINCH occupancy |
| --- | --- | --- | --- | --- |
| 50 | `(11235001691093021257301,11235002816992928099925]` | 562949953421312 | 332 | 562949953420980 |
| 54 | `(11235001691093021257301,11235019705491530739285]` | 9007199254740992 | 581384 | 9007199254159608 |
| 55 | `(11235001691093021257301,11235037719890040221269]` | 18014398509481984 | 3841302 | 18014398505640682 |

Wire v1 accepts only h50/h54; wire v2 accepts only h55. No other height is
supported. The h55 candidate count is recomputed from exact progressions in
each replay, rather than selected from the v1 count table. All
mathematical decisions use Python integers; the fixture construction and
comparison tests also use exact `Fraction` arithmetic. No floating-point
quantity affects acceptance.

The v1 public retained inputs are
[case_2e50.json](../../bounded_scanner/assets/case_2e50.json),
[case_2e50.tsv.gz](../../bounded_scanner/assets/case_2e50.tsv.gz),
[case_2e54.json](../../bounded_scanner/assets/case_2e54.json), and
[case_2e54.tsv.gz](../../bounded_scanner/assets/case_2e54.tsv.gz), with the
[bounded-scanner contract](../../bounded_scanner/contract.md) defining their
record semantics. Their exact byte hashes are pinned in `PUBLIC_HASHES`.
The checker consumes the full retained candidate stream for the chosen slice,
checks its framing and ordered offsets, and locates every candidate in the
symbolic partition. It does not rerun the retained per-integer orbit search:
those records' candidate membership is the public premise. Candidate labels
describe the retained witnesses and need not match the new manifest's
certificate choices.

The [h55 input and partition contract](h55_contract.md) specifies the additional
v2 binding object, caller-supplied input paths, full typed metadata comparison,
independently enumerated complete candidate membership, and fresh D/B witness
replay. Every S record has no pointwise exclusion credit. The metadata maximum
depth counts D/B records only, and is zero on an all-S stream. Nonnull ALPHA
is forbidden in h55. Files under this checker's `assets/h55/` are self-made
controls. The separate producer family and complete input pair have their
own corpus homes and actual acceptance checks; the
[[research/g0_cycles/corner_slice_2e58_l369/doors/rung_2e60/leads/symbolic_prefix_certificates/combined_result|combined finite result records the two complete families, capped residual and exact input interface]].
Those shared-premise checks do not repair the strict construction isolation
limitation or confer an independent tier.

## Wire interface and ordered checks

A decimal string matches `0|[1-9][0-9]*` in ASCII, with no sign or leading
zeros. JSON counts are integers; booleans are rejected as counts. Floating
numbers, nonstandard JSON constants, duplicate keys at any nesting level,
trailing JSON data, absent keys, and extra keys are rejected. Decimal strings
have no Python decimal-conversion size limit.

Every key in the following v1 table is required; no unlisted key is allowed.
V2 retains these objects and adds exactly the `input_binding` object specified
in the h55 contract. Object key order is immaterial.

| Object | Keys |
| --- | --- |
| Manifest | `format`, `slice`, `constants`, `dip`, `budget`, `pinch`, `residual`, `totals`, `conclusion` |
| Slice | `h`, `lower_exclusive`, `upper_inclusive`, `odd_integers` |
| Constants | `K`, `A`, `F`, `T220`, `L400`, `derivation_sha256` |
| DIP or BUDGET entry | `a`, `m`, `word`, `lower_exclusive`, `upper_inclusive`, `occupancy` |
| PINCH entry | `z`, `cutoff`, `occupancy` |
| Residual entry | DIP/BUDGET entry keys plus `alpha` |
| ALPHA annotation | `nu`, `bands` |
| ALPHA band entry | `r`, `occupancy` |
| Totals | `dip`, `budget`, `pinch`, `residual`, `alpha_annotated` |
| Conclusion | `residual_occupancy`, `unconditional_exclusion` |

The format identifier and SHA256 are strings; the digest has exactly 64
lowercase hexadecimal digits. `h`, `m`, `z`, `nu`, `r`,
and word letters are JSON integers. `word` is an array of positive integers.
All other numerical fields are decimal strings. The four object collections
and the ALPHA `bands` field are arrays. Residual `alpha` is null or an
annotation object. The conclusion flag is a JSON boolean.

Checks run globally in this fixed order, stopping at the first failure:

1. Schema, key sets, canonical integer/residue encodings, and array sorting.
2. Re-executed constants, exact supported slice, and clipped interval bounds.
3. All orbit prefixes, recomputed from the canonical residue, and forcing.
4. Certificate depth bounds, nonempty orbit supports, DIP/BUDGET predicates,
   and every ALPHA obligation.
5. Every individual support's occupancy.
6. Pairwise disjointness of all nonempty supports.
7. The whole-slice occupancy identity, every individual total, and conclusion.
8. Complete PINCH inventory, exact cutoffs, and aligned keep endpoints.
9. All retained candidate memberships, per-kind counts, and PINCH complement.

Failures print `REJECT <check number> <object> <reason>`, with exit 1 for a
mathematical or accounting failure and exit 2 for a format or input-reading
failure. Reasons are rendered on one line. Depth failures list all violated
bounds. Malformed command arguments are format failures. There is no command
option that changes the constants, slice, forcing, or any acceptance check.

Success prints exactly one line and exits 0: `ACCEPT COMPLETE` when the
unconditional residual is zero, or `ACCEPT PARTIAL residual=<N>` otherwise.

## Mathematical predicates

An orbit support is `{x : l<x<=u, x=a mod 2^m}`, with `F<=l<u<=slice upper`
and odd canonical `0<a<2^m`, `m>=1`. Its occupancy is zero if `u<=l`;
otherwise it is `(u-a)//2^m - (l-a)//2^m`. A large period can give a singleton
and does not by itself make the support empty. DIP, BUDGET, and residual
objects with zero actual occupancy are rejected.

For every orbit entry the checker walks the residue a for `n=len(word)`
odd blocks. It verifies the stated word and `m>=c_n+1`, and computes:

```text
R_0=0; R_j=3*R_(j-1)+2^c_(j-1)
W_0=0; W_j=3*W_(j-1)+2^c_j-2^j
2^c_j*y_j=3^j*x+R_j
```

Every later certificate quantity comes from this recomputation, not from a
sum of the delivered word. The forcing inequality makes this prefix common to
all support members.

DIP requires `1<=n<=3000`, `n<K`, `B=2^c_n-3^n>0`, and
`x_min*B>R_n` at the least support member. This is the weakest endpoint
because B is positive.

BUDGET requires `1<=n<=3000`, `n<=K-172`, the tail guard
`2^100*2^171<3^171`, and the following strict comparison at the greatest
support member:

```text
(W_n*2^100+(2^(c_n-n)-1)*(2^100-1)*2^(n+1))*T220
  > 3^(n+1)*2^100*(x_max*2^220-T220).
```

The right side increases with x. R is the affine offset and W is the BUDGET
debt; they are not interchangeable. An unannotated residual may have an empty
prefix, with forcing vacuous at n=0. Its other support and accounting
requirements still apply.

PINCH uses every integer z>=1 with `2^z-1<=slice upper`, including zero-count
classes. Let `q=2^90`, `a=2^z-1`, and `m=z+1`. Its cutoff is

```text
theta_z=ceil(L400*(3^z*(q+1)+2^z*q)/(2^400*3^z*(q+1))).
```

Its excluded support is the class a mod `2^m` clipped to
`(F,min(slice upper,theta_z-1)]`. The first kept member is aligned to the
class at or above `max(theta_z,F+1)`. At an in-slice first kept member the
checker verifies

```text
3^z*(x*2^400-L400)*(q+1) >= 2^z*L400*q.
```

At the preceding member, if in the slice, it verifies failure of that
inequality. All arithmetic is exact, including ceiling and alignment.

The following ALPHA rules apply only to v1; h55 requires `alpha: null` and a
zero annotated total. An ALPHA annotation is conditional on L620(B), using the embedded statistic
and guard. It contributes no unconditional exclusion. The band edges are
`b_r=floor(T'*(1+(2/3)^r))` for r=1..201, with b_200=b_201=F.
The occupied intersection with band r is
`S_r=S intersect (b_(r+1),b_r]`. All 200 intersections are recomputed.
The delivered band list must equal the increasing list of occupied
intersections and their exact occupancies, with total occupancy equal to |S|.

The crossings of the recomputed word have positions j_i and excesses
`delta_i=a_(j_i)-1`. Put `D_0=0`, `D_i=delta_1+...+delta_i`, and
`E_i(r)=j_i-r`. The checker requires nu>=1 and enough recomputed crossings
to define j_nu<=n. In every occupied band it checks all-member congruence
`x=-1 mod 2^(r+1)`, `E_1(r)>=1`, the strict integer comparison

```text
sum(i=1..nu) 2^D_(i-1)*(2^delta_i-1)*2^E_i(r)*3^(E_nu(r)-E_i(r))
  > 3^E_nu(r),
```

and `6*j_nu+150<=K-r`. To check congruence for every member, it checks the
least member and, if there are at least two, requires `m>=r+1`. The singleton
case does not need that period condition. No additional L620 law or
uninspected claim page is used. Every annotated member remains residual.

## Disjointness and coverage

Two original supports are incompatible if their residues differ modulo
`2^min(m_i,m_j)`. Otherwise their intersection is the finer residue class
on `(max(l_i,l_j),min(u_i,u_j)]`, and the checker uses that class's exact
occupancy. Compatible residues can be disjoint, even when their numerical
intervals intersect.

`SupportIndex` finds all possibly intersecting pairs without a quadratic
scan through incompatible singleton certificates:

- A singleton {x} is indexed as x mod `2^B`, where `B=bit_length(slice upper)`.
  Since `2^B` exceeds every slice member, this represents exactly the same
  clipped set. A nonsingleton keeps its original residue and exponent.
- Supports are grouped by the resulting `(m,a)` and sorted by their actual
  least and greatest members. Adjacent occupied spans suffice to detect
  overlap within one class.
- Every finer bucket is compared with each present compatible coarser bucket.
  Two internally disjoint interval lists are scanned in order. Disjoint
  numerical spans are skipped; any overlapping spans are checked with the
  original clipped-support intersection formula.

This accounts for every pair: normalized classes of different exponents can
intersect only through a matching coarser residue, which is explicitly looked
up. The interval scan skips only intervals ending before the other's first
member. Normalization preserves sets, and the final predicate uses the
original supports. Empty supports have no pairs to obstruct. A nonsingleton's
period is at most the slice width minus one, so its exponent is below h;
singleton normalization bounds the number of index levels without restricting
delivered exponents.

Candidate lookup queries every present exponent level and all intervals in its
matching residue bucket. Prefix maxima keep lookup complete even for
overlapping buckets supplied to isolated negative tests. Every retained
candidate must have exactly one DIP/BUDGET/residual owner and no PINCH owner.

Individual occupancies are checked before totals. All supports are subsets of
the odd slice; pairwise disjointness plus the exact total `2^(h-1)` therefore
proves complete coverage of that finite set. A missing point cannot be hidden
by an overlapping point or by compensating incorrect declared occupancies.
Each category total is checked separately, including annotated occupancy.

## Implemented readings

These choices specify stage ownership and reporting where the prose contract
admits more than one implementation reading:

- Structural types and canonical residues belong to check 1. Numeric slice and
  clipped interval bounds belong to check 2. All word-length depth bounds,
  including residual `0<=n<=3000`, belong to check 4. Thus the required
  depth-3001 BUDGET fixture passes checks 1–3 and first fails at 4.
- Orbit arrays are numerically sorted by `(m,a,l,u)`, separately by kind.
  A repeated full tuple is rejected at check 1, including across different
  orbit kinds. Reusing `(a,m)` on distinct clipped intervals is allowed.
  PINCH and ALPHA arrays are checked for nondecreasing numeric order at
  check 1; uniqueness and exact inventories belong to checks 8 and 4
  respectively. A nonempty duplicate PINCH can already fail disjointness
  at check 6.
- The delivered PINCH cutoff determines its support during checks 5–7.
  Check 8 recomputes and compares the exact cutoff. An impossible large z
  has an exactly empty in-slice support before its domain rejection at 8,
  without allocating the enormous power `2^z`.
- The adapter supplies b_1 through b_200. The checker appends the contract's
  b_201=F. This also follows from monotonicity and b_200=F, since b_201 is
  at least floor(T')=F.
- Residual means not certified by a DIP/BUDGET object in this manifest.
  It does not assert that no other certificate exists for those members.
  In particular, the public retained per-integer witnesses may certify points
  that a partial symbolic fixture leaves residual.
- Per-kind retained reporting is available in the returned
  `Report.retained` from `check_bytes(manifest_bytes)`: it contains
  `by_support_kind` and the matrix `by_witness_kind`. The CLI preserves the
  exact one-line acceptance protocol and prints no additional reports.
- Each production process reads the manifest once as a bytes snapshot and
  validates that snapshot. It reads and pins both retained input files for
  its slice. The checksum is an input identity check, not a substitute for
  locating the candidate records.
- At each ordinary object check, kind traversal is DIP, BUDGET, residual for
  orbit-only checks and DIP, BUDGET, PINCH, residual for all-support checks.
  Within each array, wire order determines the first object. Check 6 first
  visits equal-class buckets in numeric `(m,a)` order and their adjacent
  occupied spans, then finer buckets and coarser exponent levels in numeric
  order. It names both objects of the first overlapping pair encountered.

## Retained self-made fixtures

These are checker controls, not measurements of a producer's compression or
search route. The complete small fixture reconstructs the retained depths
with independent direct integer orbit walks and singleton cylinders.
The partial fixtures partition by exact z classes, keeping the unpinched
class tails as empty-prefix residuals.

| Fixture | DIP | BUDGET | Unconditional residual | ALPHA annotated | CLI result |
| --- | --- | --- | --- | --- | --- |
| [valid_partial_2e50.json](assets/valid_partial_2e50.json) | 0 | 0 | 332 | 0 | `ACCEPT PARTIAL residual=332` |
| [valid_partial_2e54.json](assets/valid_partial_2e54.json) | 0 | 0 | 581384 | 0 | `ACCEPT PARTIAL residual=581384` |
| [valid_complete_2e50.json](assets/valid_complete_2e50.json) | 0 | 332 | 0 | 0 | `ACCEPT COMPLETE` |
| [valid_annotated_2e50.json](assets/valid_annotated_2e50.json) | 1 | 330 | 1 | 1 | `ACCEPT PARTIAL residual=1` |

The 2^54 fixture establishes a valid partial partition with residual 581384.
No complete symbolic fixture for that slice is supplied here.

[test_controls.py](test_controls.py) asserts these required planted faults:

| Control | Input | First failure |
| --- | --- | --- |
| (i) | [Overlapping valid cylinders](assets/fault_overlap.json) | 6: overlapping clipped supports |
| (ii) | [One occupancy off by one](assets/fault_occupancy.json) | 5: stated 2, actual 1 |
| (iii) | [m=c_n](assets/fault_forcing.json) | 3: forcing requires c_n+1 |
| (iv) | `test_primitive_exception_iv_dip_endpoint_direction` | Isolated DIP validator rejects x_min=1 |
| (v) | [Depth 3001 BUDGET](assets/fault_budget_cap.json) | 4: n<=3000 cap named |
| (vi) | [Cutoff above a retained candidate](assets/fault_pinch_cutoff.json) | 8: z=47 cutoff mismatch |
| (vii) | `test_primitive_exception_vii_budget_both_depth_bounds` | Isolated depth validator names both violated bounds |

The five production fault inputs are complete manifests for the actual 2^50
slice. Each passes every check before its named first failure. Later failures
are permitted. Control (vi) moves the first retained candidate from residual
into PINCH and repairs all preceding support and total accounting, so it
really reaches check 8.

Controls (iv) and (vii) are **primitive exceptions** to the all-prior-checks
promise. Control (iv) uses `(0,9]`, residue 1 modulo 8, word `(2)`, and explicit
K=4000 and cap=3000. Its members are 1 and 9; the first has no strict dip and
the last does. Control (vii) calls the depth validator directly with K=4000,
cap=3000, and n=K-171=3829. Both `n<=3000` and `n<=K-172=3828` must be named.
An additional isolated call checks the actual production K without allocating
a word of that length. None of these calls changes the production CLI.

Additional retained manifests test false constants, a partition hole,
compensating individual occupancies, compensating category totals, failed DIP
and BUDGET inequalities, and an empty residual. The test module also checks
JSON encodings, fixed stage precedence, residual and conclusion honesty,
ALPHA coverage/statistics/guards, R versus W, endpoint directions, PINCH
endpoint predicates, and execution under `python -O`.

The exact support formula is compared with explicit sets for all 140625 pairs
from the small interval/residue family in the test. The indexed disjointness
and lookup path has a separate exhaustive pair test. Defining sums for R and W
and exact Fraction sums for ALPHA provide alternative arithmetic checks.

Some predicates are logically implied once earlier checks and fixed premises
hold. With the exact retained public witnesses, a genuine partition with exact
PINCH supports already forces their membership property; this does not make
the separate check-9 implementation optional. Its isolated tests supply a
missing owner, duplicate owner, PINCH owner, wrong complement, truncated
record list, and changed public bytes in memory. They demonstrate failing
inputs for its guards without claiming those are production manifests that
pass checks 1–8. Likewise isolated endpoint, tail, and ALPHA tests expose
individual predicates that production bounds can make redundant.

## Rerun

Run these commands from the repository root using its prepared local `.venv`.
The v1 production command accepts exactly one manifest path:

```sh
uv run --no-sync python collatz/theory/g0_cycles/L369_corner_slice_2e58/evidence/symbolic_certificates/checker/check.py collatz/theory/g0_cycles/L369_corner_slice_2e58/evidence/symbolic_certificates/checker/assets/valid_complete_2e50.json
```

The full author-control suite includes the v1 partial, complete and annotated
fixtures, the h55 complete and partial fixtures, input-stream faults, isolated
controls, and byte-exact regeneration of the v1 fixtures:

```sh
uv run --no-sync python collatz/theory/g0_cycles/L369_corner_slice_2e58/evidence/symbolic_certificates/checker/main.py
```

To compare the fixture constructor's output with the exact retained files
without rewriting them:

```sh
uv run --no-sync python collatz/theory/g0_cycles/L369_corner_slice_2e58/evidence/symbolic_certificates/checker/util/build_fixtures.py --check
```

The v1-only `test_controls.py` suite takes a few seconds; the aggregate suite
includes multiple complete h55 replays and takes several minutes. There is no
quick mode: the full candidate stream for each accepted fixture is consumed.
`build_fixtures.py` without `--check` regenerates the retained v1 fixture
files under this checker's `assets/`; it is not the production checker.
No successful cached transcript is an acceptance input.

For other manifests, work scales with total delivered prefix length, the
number of related clipped-support pairs, and candidate lookups over the present
exponent levels. V1 imposes no silent object-count limit. The h55 limits are
1000000 orbit objects, a 128 MiB manifest and at most 6000000 input candidates
before any candidate walk. Extremely large malformed inputs may exhaust
external resources; interruption or resource exhaustion is not an acceptance
verdict.
