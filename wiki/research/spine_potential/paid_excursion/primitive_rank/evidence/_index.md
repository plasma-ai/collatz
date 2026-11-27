---
name: research/spine_potential/paid_excursion/primitive_rank/evidence
desc: "Exact primitive-rank, full-admission, repetition, valuation and digit-collision checks, with separate discovery tools."
tags: []
sources: []
created: 2026-10-28T07:13:00Z
updated: 2026-10-28T07:56:22Z
---

# research/spine_potential/paid_excursion/primitive_rank/evidence

[[research/spine_potential/paid_excursion/primitive_rank/_index|..]]

[[research/spine_potential/paid_excursion/primitive_rank/evidence/main.py|main.py]]: ...

[[research/spine_potential/paid_excursion/primitive_rank/evidence/produce.py|produce.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python -O wiki/research/spine_potential/paid_excursion/primitive_rank/evidence/main.py
```

The full deterministic checker uses exact Python integers and fractions,
checked unsigned integer arithmetic in the C enumerators, and a C compiler
available as `cc`. It takes about a minute on a typical development machine,
uses less than 1 GiB, and runs sequentially. All proof checks remain active
under `python -O`; explicit failures and `tools.Checker` determine success.
The optional `--quick` reduces the graph from 2^24 to 4096 and the
cylinder cover from twenty to ten odd steps. All other checks remain.

The result supports the finite statements and controls of L9001-L9012.
It does not verify a universal rank price, a universal source price,
the absence of divergent orbits, or an independent verification tier.
The [[research/spine_potential/paid_excursion/primitive_rank/_index|research sketch]]
and individual proof cards give the mathematical arguments and their gaps.

## Inputs and complete checks

`assets/parameters.json` holds the finite bounds and exact expected counts;
`assets/digit_collisions.json` holds fourteen source/endpoint/feature
specifications. Each collision is replayed from its source. The rank
counterexample chain is written as exact integers in the checker and in
L9007. Necessary inputs are in the corpus; generated output is unnecessary.

| Check | Exact scope |
| --- | --- |
| Independent rank reconstruction | Every endpoint through 4096, literal primitive guards, integer certification of the odd-count threshold table |
| Full rank graph | Every positive endpoint through 2^24; 8,676,589 edges, maximum rank 21, zero capped or overflowing paths; integer 8/5 price comparison |
| Stronger-price failures | The sixteen-edge chain to 2308 and exact power/rational comparisons |
| Fixed-feature failure | The positive family 8R-5 -> 9R-5 for R=6^K at K=3,4,8,16,32,64, preserving the declared residue and both shifted valuations |
| Original controls | The eleven prescribed finite optima, original selected-mass corrections and repeated-core controls from the paid-excursion evidence |
| Native controls | Negative 110 cycle and native-five primitive growth, without reflection or source substitution |
| Primitive first passage | Exact lower sums and a retained martingale upper tail through 256 symbols |
| Cylinder union | All live endpoint cylinders through twenty odd steps, 1,630,863,177 covered residues modulo 3^20=3,486,784,401 |
| Repeated primitives | Forty-one words of bit length at most twelve at seven repeat counts, 287 exact source/endpoint checks |
| Repeated composed blocks | All blocks of one through four letters from the four primitives of bit length at most six, each repeated two, three or four times; 1,020 checks |
| General finite compositions | Every composition of that four-letter alphabet through seven edges; complete carry and least positive source/endpoint |
| Digit collisions | All fourteen retained feature collisions, literal words, strict proper-prefix guards and endpoint heights |
| Repetition-avoiding control | The retained 4096-bit construction, 2048 primitive letters, moving positive original, all detected repeated primitive periods and their boundaries |
| Source-price witnesses | Full live prefixes at five listed ordinary sources; all live aligned prefixes for smooth exponents 1 through 63; exact replay at exponent 18309 and post-run time 47 |

The finite rank enumerator scans each positive starting state through its
first coefficient dip and keeps every primitive endpoint inside the finite
target range. No source above that range can be a predecessor, since every
primitive edge strictly increases positive integer height. A declared time
cap, arithmetic overflow or invalid rank-power range is a failure, not a
truncated passing result. An independent Fraction-based implementation
checks the smaller graph. Floating logarithms in the C output rank
interesting examples only; the price decisions are integer comparisons
after exact certification of the coefficient-sign threshold table.

The original eleven cases and finite repetition-avoiding code are read
from the existing [[research/spine_potential/paid_excursion/evidence/_index|paid-excursion evidence]]
by repository-relative path. Their data and constructors remain in that
owner. This preserves the original selected masses and positive realizers
without a private scratch dependency.

`main.py` compiles retained C sources into `output/`, runs the exact
helper modules under `util/`, and writes its report to `output/results.json`.
This generated directory is ignored. Cached reports warrant nothing;
rerun the entry point to verify the finite statements.

## Optional discovery programs

These commands produce candidate data only:

```sh
uv run --no-sync python wiki/research/spine_potential/paid_excursion/primitive_rank/evidence/produce.py --mode digits
uv run --no-sync python wiki/research/spine_potential/paid_excursion/primitive_rank/evidence/produce.py --mode clock-free
uv run --no-sync python wiki/research/spine_potential/paid_excursion/primitive_rank/evidence/produce.py --mode exponents
```

The digit search tests native edges through 2^24 for feature collisions;
the exact selected inputs are independently replayed by `main.py`.
The clock-free scan uses floating scores and does not certify a universal
or exact all-range source inequality. The exponent scan is bounded by its
512-bit modulus, step limit and early cutoff, and uses floating scores
to select witnesses. Its exact retained witness is checked separately.
The [[research/spine_potential/paid_excursion/primitive_rank/supplier_forms|supplier discussion]]
states these limits. No discovery output is a premise of a proof card.
