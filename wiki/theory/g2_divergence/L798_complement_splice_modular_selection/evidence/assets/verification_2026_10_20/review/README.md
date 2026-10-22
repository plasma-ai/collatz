# Reconstructing the examination

The verdict and scope are in [report.md](report.md). Independent mathematical
arguments are in [derivations.md](derivations.md). The exact frozen selections
are preserved under [assets/subject](assets/subject), with their original
repository paths, extraction ranges and read depths in
[subject_map.json](subject_map.json). A selection is not a copy of the
entire original page. Runtime and environment files in the map were executed
or used for custody only; they were not read as mathematical source.

The three independent keepers are:

| Keeper | Exact inputs | Independent route |
| --- | --- | --- |
| [check_ac.py](check_ac.py) | All eight bit strings of length three; later choices zero; three infinite choice rules zero, one and alternating; lengths 10000, 9000 and 18000, all specified in the code | Base letters from the quadratic zero-position formula; segment-to-source coordinates including inherited flips; suffix ordering and longest-common-prefix minima for all previous matches |
| [check_seed.py](check_seed.py) | All 256 eight-depth codes; 14 length-700 source words with the stated deterministic LCG; six length-900 general pair cases; explicit finite block and periodic controls | Reverse affine composition of literal shortcut branches, followed by honest integer simulation; reverse Horner evaluation of the series |
| [check_linear.py](check_linear.py) | [jump_height_table.json](assets/jump_height_table.json), [defect_inputs.json](assets/defect_inputs.json), and the displayed EF28 pattern and vector retained in the code | Recurrence orders from exact augmented-rank consistency; saturated kernels from a certified unimodular HNF transformation of the transposed matrix; exact cofactor and inverse-column calculations |

The jump table is an input to challenge, not a success receipt. Its six exact
prefixes are independently regenerated, its complete level list is recomputed,
and every saved witness is checked. The defect JSON retains the exact seven
seed-specified patterns; the checker also verifies their stated generation.
LLL proposes short vectors but proves nothing by itself. Membership, rank,
unimodularity and equal Gram determinants certify the resulting lattice bases.
If \(H=UM^{\mathsf T}\) with \(U\) unimodular, the rows of \(U\) corresponding
to the zero rows of \(H\) form a full integer-kernel basis: expansion in the
unimodular basis forces every coefficient on a nonzero independent row of
\(H\) to vanish. Equal Gram determinants then certify that a proposed
independent sublattice has index one.
The bounded alternative-proposal search raises if it cannot attain a claimed
upper bound. It never reports a failed search as a disproof of a height bound.

From an ordinary clone with its declared Python environment already prepared,
set `review_dir` to the directory containing this README. At the intended filing
location, the independent checks are:

```sh
review_dir=wiki/theory/g2_divergence/L798_complement_splice_modular_selection/evidence/assets/verification_2026_10_20/review
.venv/bin/python -I "$review_dir/check_ac.py"
.venv/bin/python -I "$review_dir/check_seed.py"
.venv/bin/python -I "$review_dir/check_linear.py"
```

The first two use only the standard library. The linear checker additionally
uses the declared `python-flint` package, with one thread. The retained
environment identities are under `assets/subject/environment/`. The review
used Python 3.14.6 and python-flint 0.9.0 and installed or synchronized nothing.
All three keepers were also run successfully
with `-I -O`; their checks use explicit exceptions, not removable `assert`
statements. They do not write reports or caches.

The supplied five evidence programs were read and rerun during the examination
through the commissioned frozen-runtime launcher. For subsequent reproduction,
[replay_subject.py](replay_subject.py) provides the same checkout-path removal
and selects the retained runtime. Run it from the repository root, with `REPLAY_DIR` naming an existing
writable scratch directory:

```sh
.venv/bin/python -I "$review_dir/replay_subject.py" ac
.venv/bin/python -I "$review_dir/replay_subject.py" jump
.venv/bin/python -I "$review_dir/replay_subject.py" u
.venv/bin/python -I "$review_dir/replay_subject.py" confinement "$REPLAY_DIR/confinement.txt"
.venv/bin/python -I "$review_dir/replay_subject.py" steady "$REPLAY_DIR/steady.json"
```

This portable adapter was inspected and syntax-checked, but was not executed
during the sealed examination; the actual review runs used the commissioned
launcher. It is supplementary to the three executed independent keepers.
This adapter requires an explicit
positional confinement path instead of using that program's default beside
its source. The steady path is optional and positional. The U file
is exactly the supplied executable A–C extraction of `resolve_battery.py`,
not the historical complete battery; successful execution is silent.
Do not run supplied evidence under `-O`, since its checks may use assertions.
No command here runs a repository gate, changes standing, or confers a tier.

## Failing controls and finite coverage

| Leg | Concrete failing input or mutation | Observed rejection / limitation |
| --- | --- | --- |
| AC kernel/copy | Replace \(1+X^L\) by \(1-X^L\); flip the output at either endpoint \(2r+1\) or \(3r\) | All 96 sign/endpoint controls rejected; actual copied-tail equations checked with all eight early choices |
| AC match primitive | Constant, alternating and quadratic-source words of lengths 80, 80 and 96, compared with exhaustive direct matching | Suffix results agree at every later start; a wrong match length fails that comparison |
| AC finite placement and scores | Plant the 55-letter target at position 64; use a constant 96-letter word for the score and density predicates | Planted target and constant-word controls rejected; uniform placement and collision conclusions use the derivations |
| Cylinders and U | Move each deposit exponent down one; double a source bit instead of complementing its pair; replace numerator 128 by 64; confuse seed with seed plus one | Each changes the independently inverted residue and is rejected |
| Actual block map | Delete \(2^d\) from the block numerator | Rejected on every one of the 160 actual blocks |
| Recurrence order | Seven zero field elements followed by one nonzero element, with proposed order seven | Rejected; minimum order is eight |
| Table witness and coverage | Add one to the first coordinate of the first saved witness; omit the first row; duplicate it | Corrupted witness rejected; recomputed ordered level list rejects omission and duplication |
| Saturated short-basis certificate | Add one to coordinate zero of its first vector | The independent certifier raises on the corrupted proposal |
| SM congruence/order | Use modulus 113; add one to \(q_0\) of a kernel vector | Wrong modulus fails on the retained inputs; every corrupted vector loses the required tail order |
| CM certificates | Add one to coordinate zero of a cofactor vector | Nonzero matrix product at each of the twenty inputs |
| SH finite bound | Replace the claimed excluded exponent by \(21r+8\) | Exact integer inequality fails; both sides of the height ceiling are also checked |
| EF28 certificate | Add one to \(w_0\) | The exact circulant product fails |
| Denominator selection | All-plus source, versus alternating source | The first is trapped and satisfies the rational forcing identity; the second has a modular witness. The checker accepts the appropriate side of both boundaries |

The concrete mutations above are preserved as code or explicit predicates;
exceptions remain active under optimization. The checks read inputs and
recompute their mathematical conditions each time. None accepts a cached pass
summary. The evidence comparisons are exact and deterministic; there is no
statistical confidence calculation or independence assumption about samples.

## Assessed finite results

- AC: all eight length-10000 early-choice words, four completed selected
  windows per word, and three source/depth prefixes of lengths 9000/18000.
  Suffix matching checks every earlier start, including overlapping windows.
  On each of the three depth prefixes the actual maximum collision score is
  \(441-225\log_2 3\), attained at \((s,t,M)=(70,90,36)\).
  This is a finite-prefix extremum in the stated collision units, not the
  infinite supremum.
- Seed: 7168 prefixes across 256 codes; all 14 U inputs at 96, 288 and 576
  bits; six general inputs at 240 bits; 160 blocks and 488 shortcut steps,
  with a 488-bit seed and 520-bit endpoint. The word-convention comparisons
  cover 131072 paperfolding letters and 65536 Thue–Morse letters.
- Linear: all 268 reference jump rows and 43 EF28-tail rows; 172 distinct
  kernel matrices; all 400 reference J1 implication cases; exhaustive
  trapped counts \(2,6,22,66\) for \(r=1,2,3,4\); 1620 independent
  saturated-kernel vectors for SM; twenty CM and twenty short-spanning
  SE certificates; the three exact SH comparisons.
- The independent SM bases have 1123 vectors with nonzero sum modulo 115.
  The supplied basis-specific count is 1020, reproduced by its own driver.
  Both test the same universal congruence on different bases. No invariant
  count is claimed.
- Independent maximum reference spanning heights by family are
  \(5,8,4,5,2\), in the order PB4, Thue–Morse, pseudorandom, Fibonacci,
  paperfolding. Each is at most the corresponding saved row bound.
  The claimed overall upper bound eight and all saved modular witnesses
  are certified. No generic LLL output is treated as a successive-minimum
  lower bound.
- End-defect and EF28 heights equal \(27,234,6208,13306782\), because a
  denominator lower bound accompanies a certified spanning upper bound.
  All four specified interior cases have height one. The declared EF28
  completion has no \(\mathbb F_5\) jump at 28; its levels 23 through 27
  have the stated upper bounds \(25,57,249,2435,3584407\).
- Witness support depends on the proposal basis. At pseudorandom level 20,
  the independent shortest modular rows have supports 14 through 22,
  whereas the supplied basis-specific observation has minimum support 16.
  The independent shortest heights at levels 20, 30, 36, 40 are
  \(1,1,1,2\). This does not refute the supplied observation and does
  prevent a universal reading of it.

The supplied AC and jump programs each completed their 27 checks; the
confinement driver completed 16770 checks; U A–C and the full supplied steady
driver also completed successfully. The independent routes above are the
retained corroboration. These finite results prove none of the infinite
selection, collision, cardinality, placement, or height assertions by sampling.
