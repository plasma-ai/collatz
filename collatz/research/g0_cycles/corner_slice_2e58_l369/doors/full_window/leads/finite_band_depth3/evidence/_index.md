---
name: research/g0_cycles/corner_slice_2e58_l369/doors/full_window/leads/finite_band_depth3/evidence
desc: |
  Exact evidence for the depth-three count: third-level residue classes,
  an adaptive cylinder union with sound tail-stopping and exhaustion
  identities, a bounded recount, brute-force blocks at three depths,
  odd-map walks at every occupied leaf, the uniform threshold bound, the
  nu = 3 identity on small cells and endpoint-correction bounds, with five
  planted controls.
tags: []
sources: []
created: 2026-09-13T04:20:00Z
updated: 2026-09-13T04:20:00Z
---

# research/g0_cycles/corner_slice_2e58_l369/doors/full_window/leads/finite_band_depth3/evidence

[[research/g0_cycles/corner_slice_2e58_l369/doors/full_window/leads/finite_band_depth3/_index|..]]

[[research/g0_cycles/corner_slice_2e58_l369/doors/full_window/leads/finite_band_depth3/evidence/main.py|main.py]]: ...

***

[main.py](main.py) recomputes the finite construction underlying
[[research/g0_cycles/corner_slice_2e58_l369/doors/full_window/leads/finite_band_depth3/_index|the
depth-three lead's exact certificate-firing count]]. All counting and
threshold decisions use Python integers and `Fraction`; the shared
`tools.Checker` harness reports failures by a nonzero exit. There is no random
sampling, Python `assert` or cached success input. The driver reads its
own exact partition witness and does not import another evidence driver. The exact inputs are the cell constants and the two
tie-audited band edges of L369, pinned in the source. The recorded `C_1`,
`C_2` (L718), `C_3`, residual and cylinder counts are comparison targets, not
substitutes for their recomputation.

## Coverage

1. Reconstruct the phase endpoints and first-order population from the two
   band edges, against L369's certified count.
2. Check the closed-form residue classes for `g, d, h, e` (L718's Lemma 1)
   and for the new levels `t, f` (Lemma 1') against the profile definitions
   on 15,000 deterministic phases inside and outside the band, and check
   that the `f`-level class fixes `(g, d, h, e, t)` exactly on its members.
3. Construct the adaptive cylinder union with sound tail-stopping, computing
   every class by closed form and by binary lifting with agreement at every
   node; check the hard cylinder cap, the exhaustion identities per
   prefix, per exact `d` class and per delay class, pairwise disjointness of
   all retained leaves by modulus indexing, the integer `f_0` formula against
   rational search on every leaf, and the recorded witnesses for `C_1`,
   `C_2`, `C_3`, the residual and the leaf counts. Store each exact-prefix
   support as well as its firing subcylinder, and check their inclusion,
   endpoint counts and disjointness. The nonfiring cylinder differences
   have the stated residual occupancy and leave no unclassified member.
   Small-cap constructions are checked against direct evaluation of a
   complete block of 8,192 phases.
4. Recount by closed forms only on the bounded grid `g <= 39`,
   `d <= dmax(g)`, `h <= 108`, `e <= e_0 - 1`, `t <= 171`, skipping empty
   cells without breaking any loop, with complete firing/residual
   accounting; every total must agree with the adaptive construction.
5. Compare the partition with direct phase evaluation at depths one, two and
   three on five fixed blocks of one million phases. Quick mode uses three
   blocks of 200,000 phases.
6. Walk the first and last member of every occupied depth-three leaf by
   direct odd-map iteration to the horizon 339: the located profile must
   equal the closed-form profile, match the leaf, fire at depth three and
   survive at depth two. Quick mode walks a tenth of the leaves.
7. Check the global integer bounds `g <= 39`, `d, h <= 108`, `e <= 172`,
   `t <= 171`, `f < 272`, `D_3 + 2 E_3 <= 1190 <= (K - 20)/2` and
   `j_3 <= 339 < K`; that the retained depth-two-complement prefixes have
   `t` and `f_0` inside the box; parity impossibility of `alpha_3 = 1`; and `f_0` minimality with
   `alpha_2 <= 1` on every depth-three leaf. The sketch explains why these
   bounds cover every member of every valuation tail.
8. Compare the word-based depth-three partial sum, closed form and
   displacement identity on 27,355 small algebraic instances, including 211
   instances with an alpha pass, a failing threshold and no resulting kill;
   check `P_3 <= S(w) - N` and the band inequality on 37 small real-cell
   candidates.
9. Check that the exact depth-three firing count differs from the retained
   family's periodic prediction by less than the number of cylinders and
   that every per-cylinder correction is below one. The comparison with
   L620's displayed `sigma_3` bracket is printed for information; no check
   depends on it.
10. Compare every exact record in the retained witness with the freshly
    rebuilt partition. The witness has 141,355 firing records; including
    the exact-prefix support in each of its 137,670 depth-three records
    gives 279,025 cylinder descriptions.

The sketch supplies the exhaustive reduction and the certificate
implication. Finite blocks and endpoint witnesses check that reduction; they
are not a per-candidate scan of the band. This driver does not clear the
residual candidates, certify another band or audit the repaired whole L620
statement.

## Run and controls

From the repository root:

```sh
uv run --no-sync python collatz/research/g0_cycles/corner_slice_2e58_l369/doors/full_window/leads/finite_band_depth3/evidence/main.py
```

The default run takes approximately a minute, depending on the machine,
and exits 0 only when every check passes. Add `--quick` for smaller direct-evaluation
blocks and a tenth of the walks; the exact whole-band counts, the recount and
the threshold checks remain in that mode.

Each of the following commands must exit 1:

```sh
uv run --no-sync python collatz/research/g0_cycles/corner_slice_2e58_l369/doors/full_window/leads/finite_band_depth3/evidence/main.py --quick --control break-on-exact
uv run --no-sync python collatz/research/g0_cycles/corner_slice_2e58_l369/doors/full_window/leads/finite_band_depth3/evidence/main.py --quick --control wrong-residue
uv run --no-sync python collatz/research/g0_cycles/corner_slice_2e58_l369/doors/full_window/leads/finite_band_depth3/evidence/main.py --quick --control omit-upper
uv run --no-sync python collatz/research/g0_cycles/corner_slice_2e58_l369/doors/full_window/leads/finite_band_depth3/evidence/main.py --quick --control small-K
uv run --no-sync python collatz/research/g0_cycles/corner_slice_2e58_l369/doors/full_window/leads/finite_band_depth3/evidence/main.py --quick --control split-automatic
```

`break-on-exact` stops the `h` chain at an empty exact `(g, d, h)` class
instead of an empty tail class; it drops 141 occupied candidates of this
band, and the exhaustion identities and recorded totals must fail.
`wrong-residue` takes the third-level inverse `3^{-t}` modulo `2^{w-1}`
instead of `2^w`; the grid check, the node-by-node class comparison and the
closed-form recount must fail, while the lifted tree stays correct. `omit-upper` drops the inclusive last phase from the
adaptive construction, so whole-band accounting must fail. `small-K`
substitutes 500 in the sufficient threshold guard, which must fail at
`1190 > 240`. `split-automatic` inserts spurious splits at the automatic
first levels of `d`, `h`, `e`, `t` and `f`; in this control the closed-form
comparison is disabled and prints `[skip]`, and exact counts, accounting and
direct evaluation detect the defect.

## Witness format and bounded runs

The exact input [assets/band20_depth3.json.gz](assets/band20_depth3.json.gz)
is deterministic gzip-compressed JSON. Its cell and closed phase interval
pin the domain. Each leaf stores `kind`, the fixed profile, residue `c`,
modulus `M` and exact occupancy `n`. A depth-three leaf additionally stores
`whole_c`, `whole_M`, `whole_n` for its exact `(g,d,h,e,t)` prefix. Its
nonfiring support is the band's intersection with the whole cylinder minus
the firing cylinder. The known nonfiring count sums those differences;
the unclassified count is the band population minus all processed
supports. The complete witness has unclassified count zero.

To regenerate this mathematical witness deliberately, use:

```sh
uv run --no-sync python collatz/research/g0_cycles/corner_slice_2e58_l369/doors/full_window/leads/finite_band_depth3/evidence/main.py --write-witness collatz/research/g0_cycles/corner_slice_2e58_l369/doors/full_window/leads/finite_band_depth3/evidence/assets/band20_depth3.json.gz
```

The driver writes atomically after all other checks pass. Normal runs read
and check the retained witness; they never accept a saved PASS banner.

`--max-cylinders` sets a hard limit from 1 through 1,000,000, counting
both a firing cylinder and its whole-prefix support when applicable.
`--max-seconds` defaults to 300; a positive `STEP_LIMIT_SECONDS` further
clamps it to 90% of that launch allowance. The clamp does not deduct time
already spent by the caller. A caller starting later must set `--max-seconds`
below its actual remaining allowance, reserving time for the partial-state
write. A cap, wall-clock limit or SIGTERM exits 2 and saves complete records to
`--partial-output` (default `evidence/output/partial.json.gz`, ignored).
The file identifies the exact unclassified set as the phase interval
minus the union of the processed supports, and marks validation incomplete.
An interrupted validation may retain a complete construction with zero
unclassified occupancy; it still exits 2, not PASS. A checkpoint from a
planted defect remains labelled with that control and is not validated data.

For example, these commands must exit 2 and preserve partial data:

```sh
uv run --no-sync python collatz/research/g0_cycles/corner_slice_2e58_l369/doors/full_window/leads/finite_band_depth3/evidence/main.py --max-cylinders 10
uv run --no-sync python collatz/research/g0_cycles/corner_slice_2e58_l369/doors/full_window/leads/finite_band_depth3/evidence/main.py --max-seconds 0.001
```

The first retains at most ten cylinder descriptions. In either case every
unprocessed candidate remains in the explicitly defined unclassified set;
none is removed by a Haar tail estimate.
