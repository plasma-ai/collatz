---
name: theory/g0_cycles/L369_corner_slice_2e58/evidence/symbolic_certificates/producer
desc: |
  Exact finite-prefix producers for the retained h50/h54 slices and the h55
  extension: uniform DIP/BUDGET certificates, exact PINCH and residual
  accounting, sufficient manifests, and discriminating author controls.
tags: []
sources: []
created: 2026-09-12T02:58:47Z
updated: 2026-09-13T05:00:26Z
---

# theory/g0_cycles/L369_corner_slice_2e58/evidence/symbolic_certificates/producer

[[theory/g0_cycles/L369_corner_slice_2e58/evidence/symbolic_certificates/_index|..]]

[[theory/g0_cycles/L369_corner_slice_2e58/evidence/symbolic_certificates/producer/check.py|check.py]]: ...

[[theory/g0_cycles/L369_corner_slice_2e58/evidence/symbolic_certificates/producer/h55_contract|h55_contract]]: The h55 producer contract: complete input binding, exact BUDGET cutoff
clipping, singleton containment, bounded exhaustive residual partitions,
nine-stage author replay, and reproducible representation measurements.

[[theory/g0_cycles/L369_corner_slice_2e58/evidence/symbolic_certificates/producer/main.py|main.py]]: ...

[[theory/g0_cycles/L369_corner_slice_2e58/evidence/symbolic_certificates/producer/produce.py|produce.py]]: ...

[[theory/g0_cycles/L369_corner_slice_2e58/evidence/symbolic_certificates/producer/test_controls.py|test_controls.py]]: ...

[[theory/g0_cycles/L369_corner_slice_2e58/evidence/symbolic_certificates/producer/test_h55.py|test_h55.py]]: ...

[[theory/g0_cycles/L369_corner_slice_2e58/evidence/symbolic_certificates/producer/test_h55_input.py|test_h55_input.py]]: ...

***

The [h55 contract and construction](h55_contract.md) extends the producer to
one additional slice with explicit input-byte binding, exact BUDGET clipping,
and bounded output size. The [retained h55 manifest](../assets/producer_2e55.json)
has zero residual, 122317 orbit objects and 6045462 stored prefix letters.
Its full author replay requires the actual complete numerical input pair;
[h55 measurements](../assets/producer_2e55_metadata.json) retain its source/input
identities and separate discovery/check costs. The remaining sections describe
the preserved h50/h54 v1 path;
`main.py` keeps that legacy replay scope, including under `--quick`.

The retained [h = 50 manifest](../assets/producer_2e50.json) and
[h = 54 manifest](../assets/producer_2e54.json) have residual occupancy zero.
Each partitions its entire odd slice into exact PINCH supports and certified
finite-prefix cylinders. The uniform certificate soundness is supplied by
[[theory/g0_cycles/L369_corner_slice_2e58/_proof|L369 sections 3--5, which justify the pinch and the two cycle-minimum exclusions]].
The default replay checks both manifests, every retained candidate membership,
and all planted controls. It is an author check; the independent consumer is
a separate implementation.

## Computational contract and exact scope

The interface is `symbolic_prefix_certificates/1`, the fixed finite-prefix
contract, with exactly the keys `format`, `slice`, `constants`, `dip`, `budget`,
`pinch`, `residual`, `totals`, and `conclusion`. It uses canonical decimal
strings for large integers and genuine JSON integers for counts, exponents,
and valuation letters. No diagnostic or compression fields are added to the
manifest. A residual object always carries `alpha`; this producer emits null
annotations. Object arrays are numerically sorted as required.

The map is the shortcut Collatz map, grouped between odd values:
`y_j = (3*y_(j-1)+1)/2^a_j`, where `a_j = v_2(3*y_(j-1)+1)`.
Depth counts odd-to-odd blocks, and `c_j` is the sum of the first j valuations.
The fixed cell has K = 205632218873398596256 odd blocks and
A = 325919355854421968365 halvings. Its floor is
F = 11235001691093021257301. The only supported domains are odd x in
`(F, F+2^h]` for h = 50 and 54.

All decision arithmetic is Python `int`; compression ratios use `Fraction`.
The producer and each replay process freshly import and execute
[the retained constant derivation](../../bounded_scanner/util/certified.py)
from the repository tree. They never read a generated constant-output file.
The manifest contains K, A, F, T220, L400 and the SHA-256 of that adapter's
source. The adapter's behavior is the contract's shared premise. The
[bounded-scanner contract](../../bounded_scanner/contract.md) supplies the
retained per-integer input semantics. Those witness records are used only
after discovery, for the required exhaustive membership cross-check.

A valid manifest is a disjoint partition into PINCH, DIP, BUDGET and residual
supports. Validity does not require an empty residual. Its conclusion flag
is true exactly when residual occupancy is zero: only then does it certify
that every odd member of the slice is excluded as a cycle minimum at this
cell. Positive residual is an exact partial partition and establishes no
complete exclusion. Conditional ALPHA annotations, if supplied to the author
validator, leave their members in the unconditional residual. These checks
use only the contract's provisional L620(B) statistic and L719 guard. No
larger domain follows from either manifest.

## Construction and uniform certificates

Every odd x has a unique `z = v_2(x+1)` and belongs to
`C_z = {x == 2^z-1 (mod 2^(z+1))}`. All z with `2^z-1 <= F+2^h` are listed.
For each z, the producer computes the exact keep cutoff
`theta_z = ceil(L400*(3^z*(q+1)+2^z*q)/(2^400*3^z*(q+1)))`, with `q = 2^90`.
The PINCH support is C_z on `(F, min(F+2^h, theta_z-1)]`; its complementary
kept support is C_z on `(max(F, theta_z-1), F+2^h]`. These pieces are disjoint
and exhaust the class, including zero-occupancy PINCH classes.

The nonempty kept pieces root a forest of binary refinement trees. A node
`(a,m)` has the two children `(a,m+1)` and `(a+2^m,m+1)`, with the same clipped
interval. These children partition the parent residue class exactly. Empty
children are counted and discarded, and no empty orbit object is emitted.
The representative a is walked only as far as its word is forced: a letter
is appended when the resulting cumulative valuation satisfies `c_j+1 <= m`.

DIP checks all forced depths for its first firing; BUDGET checks the maximal
forced depth. With affine offset R and debt W kept separate, the updates are
`R_j = 3*R_(j-1) + 2^c_(j-1)` and
`W_j = 3*W_(j-1) + 2^c_j - 2^j`, with both initially zero. Their roles are:

- DIP requires `B = 2^c_n - 3^n > 0` and `x_min*B > R_n`, at the smallest
  supported member. Its left side increases with x, so this certifies every
  member. Depth must satisfy `1 <= n <= 3000` and `n < K`.
- BUDGET requires
  `(W_n*2^100 + (2^(c_n-n)-1)*(2^100-1)*2^(n+1))*T220 > 3^(n+1)*2^100*(x_max*2^220-T220)`
  at the largest supported member, because the right side increases with x.
  Depth must satisfy `1 <= n <= 3000` and `n <= K-172`; the integer tail
  guard is `2^100*2^171 < 3^171`.

It is sufficient to try BUDGET at the maximal forced depth. Put
`d_n = c_n-n`, `D = 2^d_(n+1)-1`, `D0 = 2^d_n-1`, and `eps = 2^-100`.
The change in its normalized left side is
`2^(n+1)*3^(-n-2)*(D*(3-2*eps)-3*(1-eps)*D0)`, which is nonnegative since
`D >= D0 >= 0`. This observation affects discovery only; every emitted
certificate is checked directly at its stated depth.

Once a node contains one integer x, the producer walks that member to its
first firing depth. It then performs every required binary refinement until
`m >= c_n+1`, verifying that exactly one child contains x at each split.
The final modulus never decreases below the node that isolated x. Reducing
it to `c_n+1` when that value is smaller could reintroduce a sibling. The
resulting word is replayed from the final canonical residue before acceptance.

The limits are 3000 odd blocks and 2^22 examined nonempty classes per slice.
Optional smaller caps produce valid partial manifests. On class exhaustion,
the current node and every pending nonempty node become forced residual
leaves. On depth exhaustion, the current support becomes a residual leaf.
The remaining supports retain the same partition argument. A wall-time
interruption is incomplete execution and never implies a residual count or
absence of candidates. Each command has a 1100-second wall-time alarm and
uses one process; no C helper is used.

## Exact coverage and compression

The two retained partitions are:

| h | Odd slice occupancy | PINCH occupancy | DIP occupancy | BUDGET occupancy | Residual occupancy |
| --- | --- | --- | --- | --- | --- |
| 50 | 562949953421312 | 562949953420980 | 0 | 332 | 0 |
| 54 | 9007199254740992 | 9007199254159608 | 2 | 581382 | 0 |

Each manifest lists 73 PINCH classes. Both residual arrays are empty and
both `alpha_annotated` totals are zero. Retained D and B records map to the
same emitted kinds on these particular outputs; this agreement of labels is
not required for validity. The exhaustive cross-check verifies membership,
including records that another engine could classify differently.

Compression below counts represented candidate integers per orbit object.
The JSON byte size is a separate quantity. All counts and ratios can be
recomputed from the retained manifests without repeating discovery.

| h | DIP objects | BUDGET objects | Candidates per orbit object | Manifest bytes | Maximum n | Maximum m |
| --- | --- | --- | --- | --- | --- | --- |
| 50 | 0 | 161 | 332/161 | 43404 | 67 | 84 |
| 54 | 2 | 37025 | 581384/37027 | 8900110 | 138 | 200 |

The maximum modulus exponent among supports with at least two members is
49 for h = 50 and 53 for h = 54. Singletons with larger moduli remain in
the count. This implements the finite occupancy requirement described in
[[research/g0_cycles/corner_slice_2e58_l369/doors/_index|the finite-cylinder counting discussion, including clipped endpoints and singleton supports]].

## Replay, discovery and controls

Run from the repository root with its local `.venv`. Allow a minute for the
full replay on typical hardware; all commands retain the fixed wall-time
bound. The default entry point replays both sufficient manifests and every
control without rerunning discovery:

```sh
uv run --no-sync python collatz/theory/g0_cycles/L369_corner_slice_2e58/evidence/symbolic_certificates/producer/main.py
```

`--quick` replays only h = 50 and still runs all controls. Each replay prints
`ACCEPT COMPLETE` for residual zero, or `ACCEPT PARTIAL residual=<N>` for a
valid positive residual. The author validator follows the nine stages in
order: format; fresh constants and slice; forced words; certificates;
occupancies; disjointness; partition; PINCH cutoffs; retained witnesses. An
error reports `REJECT <stage> <object> <reason>` and a nonzero exit. Mathematical
and accounting failures exit 1; malformed manifests exit 2. No production
flag relaxes constants, forcing or slice bounds.

Fresh discovery uses the required producer interface; outputs and optional
diagnostics can go under ignored repository scratch:

```sh
uv run --no-sync python collatz/theory/g0_cycles/L369_corner_slice_2e58/evidence/symbolic_certificates/producer/produce.py --h 50 --out tmp/producer_2e50.json
uv run --no-sync python collatz/theory/g0_cycles/L369_corner_slice_2e58/evidence/symbolic_certificates/producer/produce.py --h 54 --out tmp/producer_2e54.json
```

`--class-limit N` accepts 0 through 4194304 and `--max-depth N` accepts 1
through 3000. Every completed output is self-checked before writing, including
positive-residual outputs. `--report PATH` saves exact search counts and
compression diagnostics outside the manifest schema. Without that flag the
same diagnostics are printed on stderr.

[The author validator](util/validate.py) recomputes the word from a and derives
R and W by separate backwards sums. It also walks each certified extremal
member in Python. Disjointness checks every residue-compatible pair using
the finer class on the intersection of clipped intervals; all other pairs
are residue-incompatible. Following the earlier partition and PINCH checks,
the retained-witness leg enumerates only the 332 or 581384 supported candidate
members and matches each retained record exactly once. It never enumerates
the PINCH-excluded population or substitutes totals for membership.

Complete production fixtures are retained under `producer/assets/` and are
generated by [the control constructors](util/controls.py). The actual tests
load those retained bytes and compare them with fresh constructions before
checking their first rejection:

| Fixture | Expected first check |
| --- | --- |
| `valid.json` | ACCEPT COMPLETE |
| `valid_clipped_split.json` | ACCEPT COMPLETE; same residue, disjoint intervals |
| `overlapping_clipped_supports.json` | 6, overlap despite valid individual certificates |
| `occupancy_off_by_one.json` | 5 |
| `underforced_prefix.json` | 3, m = recomputed c_n with an otherwise matching word |
| `budget_depth_3001.json` | 4, cap named |
| `raised_pinch_cutoff.json` | 8; accounting and disjointness remain correct |
| `budget_largest_endpoint.json` | 4; smallest member passes, largest fails |
| `residual_modulus_coarsened.json` | 6; an enlarged partial leaf meets a sibling |

The underforcing control removes exactly one bit from a forced cylinder.
Its canonical residue still has the stated word and `m = c_n` after
recomputation. The first supported member has that word, but the next member
does not. The test asserts these facts and rejection at stage 3: accepting
`m >= c_n` in place of `m >= c_n+1` would instead reach an endpoint-word
failure at stage 4 and fail the test. Thus a word mismatch at the canonical
residue cannot hide the missing-bit regression.

Semantic depth caps are checked at stage 4, as required by the depth-3001
control. Two additional tests are explicitly named primitive exceptions:
the contract's DIP interval `(0,9]`, residue 1 modulo 8, word `(2)`, fails at
its smallest member even though its largest dips; the isolated depth validator
reports both the cap and `n <= K-172` violations for depth `K-171`. Tiny
constants are passed only to isolated validators in that test module. The
independent checker owns its own corresponding primitive tests.

Additional tests distinguish W from R in an actual failing BUDGET endpoint,
check forcing at both endpoints, count singleton supports at strict/inclusive
boundaries, reject empty orbit objects, reject booleans as counts, and verify
partial partitions under smaller class and depth caps. All checks remain
active under Python optimization.

```sh
uv run --no-sync python collatz/theory/g0_cycles/L369_corner_slice_2e58/evidence/symbolic_certificates/producer/test_controls.py
```

To regenerate the retained control inputs from the h = 50 manifest, run the
same command with `--write-fixtures`. It then executes the full control suite.


## Matching lower bounds and residual comparison

[[theory/g0_cycles/L721_clipped_fixed_word_partitions/_index|L721's separately retained incompatible basis proves that the h55 family's122317 objects and 6045462 letters attain the fixed-word minima]].
The original numerical asset and its construction metadata remain unchanged.
A frozen clipped alternative attains the same costs with 102337 singleton
objects instead of 103896, without a singleton optimality claim. The
[[research/g0_cycles/corner_slice_2e58_l369/doors/rung_2e60/leads/symbolic_prefix_certificates/combined_result|combined result retains the shared basis, exact binding, separate storage sizes and actual consumers]].
It also retains the exact capped family with 2969225 residual candidates;
those candidates keep their residual ownership even though the input pair
contains pointwise witnesses. None of these author checks supplies an
independent tier or changes the historical construction provenance.
