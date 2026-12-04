---
name: research/spine_potential/reachable_pair_potential/evidence
desc: "Exact first-hit, source-clock, refund, interval-template and causal-repayment evidence with complete guards and original-source enclosures."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T19:59:47Z
---

# research/spine_potential/reachable_pair_potential/evidence

[[research/spine_potential/reachable_pair_potential/_index|..]]

[[research/spine_potential/reachable_pair_potential/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/spine_potential/reachable_pair_potential/evidence/main.py
```

Allow several minutes with ordinary Python integer and rational arithmetic.
The entry point uses `tools.Checker`; an error or failed comparison produces
a nonzero exit, including under `python -O`. `--quick` currently runs the
same complete checks, with no reduced certificate.

Deterministic constructions are in the source; required rational input
vectors are retained under assets/paid. No cached success output or
external file is needed. The checks cover:

- Pair-energy and trace identities for original sources 1 through 200 at
  depths 0 through 25, with exact rational clocks.
- Complete first-hit paths from sources 1 through 512, first-hit transfer,
  and noncyclic finite-Green cutoff witnesses at depths 1 through 4.
- Exact CRT diagnostic counts on six stated dyadic shells. Decimal and
  floating diagnostic summaries have no proof role.
- The actual record paths of 27 and 82, their rational clocks at 4616,
  and an outward-rounded rational upper bound for the all-depth conditional
  Green mean at ternary level 8, including the 40-step even-resolvent tail.
- The common reciprocal-age counterexample and all-odd guards for the
  declared-class theorem through prefix length 20. The infinite theorem
  is proved in prose; the finite family is only a consistency check.
- The source-age certificate: 18556 first-hit terms, 800 visited inputs,
  exact rounding at denominator \(2^{512}\), and an analytic bound
  for every omitted source. The same proof supplies the explicitly
  noncyclic envelope \(x\le513\cdot2^{256}\).
- The separate 19/56 overlap sources, minus-map cycle growth, five-map
  diagonal and ordinary cycle, and the complete finite-kernel failure of
  the source-age construction on the affine ray \(31\to 63\).


The same entry point also checks:

- Odd and record-clock transfers at six exact fixtures, the aggregate-payment
  counterexample at 27, and integer completion certificates for sources 3
  through 199999. The certificate checks the largest noncyclic odd visit
  against \(2^y\), rather than inferring it from floating-point output.
- The entire first-exit charged families at seven small boundaries and 2002
  record-active terms from sources through 512, with a rigorous omitted-source
  envelope.
- 512 next-record edges against direct bounded-interval paths,1057 marked
  source-record coefficients, ten complete boundary fixtures, and the
  all-odd arbitrary-input resolvent countercontrol.
- Full-source constant-record-discount failures at 11 and 161, using exact
  completed contributions through 4096 and the bound \(1/4096\) on omitted
  endpoint mass.
- The exact scalar boundary through 8192,64 consecutive threshold eliminations,
  the full386 carry-only parity word and singleton interval, and the critical
  ladder decomposition through 80 symbols.
- The minus and five cycles, their distinct boundary constants, and the
  strictly growing affine control.

The six helper modules record_clocks, record_demand, record_forest,
record_discount, record_checks and finite_exit retain all required literal
inputs and reconstruct their exact witnesses. They write no success logs or
other required data outside this evidence tree. No private scratch file is
needed. The added checks use the same declared environment, arithmetic model,
failure contract and full coverage in quick mode.

The finite code does not prove no divergence, the global source-age demand,
the unaged coercivity limit, or any pointwise conclusion from Haar
integrability. Infinite statements rely on the accompanying author-recorded
arguments, not the count of checks.


The refund checks reconstruct the following additional witnesses:

- Constant-cap marked coefficients through 1024, the exact recurrence through
  8192, and the complete \(27\to41\) failure using all original sources through
  65536 plus the analytic \(82^2/65536\) tail. Both own-slack comparison
  constants and 2293 sourcewise carry products are checked.
- Actual one-block guarded donor families, complete finite upper enclosures
  through endpoint 128 with cutoff 262144, and the uniform \(R_*\) comparison
  through 8192, including 1821 shallow and 910 deeper targets.
- Every free donor in the cubic physical interval through endpoint 128
  (780194 visited inverse states), and the \(Y=64z\) supplier through 8192
  (362512 states). The fixed-source reflected budget and distinct overlap,
  persistent-pair and carry-only fixtures are retained.
- Five complete positive inverse templates with all affine exclusion
  thresholds, their exact noncyclic power-of-two transplants, five shifted
  donor families, and the 207739-bit endpoint whose entire inverse tree has
  four vertices and whose certified refund forces a reset. No convergence
  claim for that particular large endpoint is tested or assumed.
- The complete 27-to-4616 repayment ledger, including infinite dyadic tails,
  142 matched original donors, 126 finite outstanding sources, and the
  nonfree 1053/1580/395/1619 interval fixture with its exact discount.
- All source-record contributions below source 64, signed-map ordinary
  cycles and source boundaries, the affine own-slack surviving-mass formula,
  the completion approximation mesh, 32 explicitly generated finite
  mechanical words with forward parity checks, and the finite five-map
  source-7 boundary failure.

The helpers write no required outputs. Literal formulas are in
`util/`; rational witness vectors are in `assets/paid/`. The shared entry
point reads no scratch JSON or cached result.
Large fractions use Python's bounded 100000-digit conversion limit only for
report construction; every comparison remains exact. The mechanical-word
parameters are floating diagnostics: only their generated finite words and
exact residues are checked, with no claim of fidelity to irrational slopes.
The general reset and repayment theorems are proved in their claim pages;
these computations do not prove the open coercivity limit.

## Paid source allocations and escape

The helpers in `util/paid/` reconstruct the complete cap-64 first-hit
census, the original-source payment rows, FULL's nonrecord input slack,
and exact aggregation on the tested noncyclic components. Required
rational primal and dual vectors live in `assets/paid/`; they were produced
by finite linear optimization and then repaired by rational arithmetic.
The checker does not invoke an optimizer or trust a stored success field.
It recomputes every source-order and payment inequality, the forward
physical crossing objective, and the rational dual bounds. The exact
causal optimum is regenerated from integer geometry, without a saved
optimality assertion or a floating solver.

The complete entry point additionally checks:

- Original-cohort certificates at Y=32,N=512 and Y=64,N=512 or 2048,
  for LP and FULL as applicable. The zero-charge witness still has actual
  crossing sources 27 and 31. Source-prefix duals retain each entire
  source order simplex.
- Source-specific endpoint-band certificates on [256,512] with boundary
  2048, and [4096,8192] with boundary 8192, including exact rational
  lower bounds and literal worst endpoints 395 and 4616.
- Endogenous coupled donors through 8192, including the physical source
  1053 fixture and the nonmonotonic proportional discount at record 59.
- LP repayment through 4616, with 142 free and 131 nonfree original labels
  repaid and 203 finite labels outstanding. FULL repayment through 1619
  groups 15130 repeated-charge sources before applying their tail bounds;
  it matches 327 labels, retains 22742 finite outstanding labels, and
  groups 17 infinite dyadic tails by odd part.
- Two-class source expansions and minimizing antichains at Y=64,N=2048
  and Y=256,N=512. The latter paid cut passes a tolerance that the unaged
  cut fails. Exact controls refute N=Y=4096 and generic affine-ray decay.
- Every original-source payment column at boundaries 512, 2048 and 8192,
  with 544, 2766 and 11163 source variables. Causal primal construction
  and complementary reverse prices give exact equality of primal and
  dual objectives. All source weights are explicitly expanded in the
  two smaller cases; the largest uses the proved expansion after checking
  every source column and aggregate inequality.
- Raw forward physical columns at 512 for both LP and FULL, distinct
  from their inverse enumeration; actual integer paths establish the
  finite noncyclic scope through 8192. Extension from 512 to 2048 checks
  the original-source tail bound without silently reoptimizing the stock.

These checks use integer and rational arithmetic and survive `python -O`.
They need only the declared repository Python environment and this evidence
tree. The default and quick modes have the same coverage. Allow several
minutes for the complete run; exact source fractions dominate runtime.
No output file is needed by a later run. Unknown cyclic components are not
silently compressed: a failed source-column identity produces a nonzero
exit. The general original-source polytope in L7828 remains the definition
outside the proved noncyclic aggregation scope. These finite certificates
do not establish L7830's limit.

## Original births and return boundaries

The same entry point reconstructs the complete FULL boundary 512 and checks
every price against its inverse-square bound, five positive endpoint-birth
tail cuts, all six interior quarter descents and the two exact protected-price
fractions. It expands 16271 original birth terms through 32768 and groups the
remaining dyadic tails exactly, checking the constant identity, source bounds,
and six tail cuts. The sparse-selector counterexample retains its actual
83-step orbit into the ordinary cycle. No source label is reset at a merger.

The local forcing checker recomputes complete supplier sums at the 15 specified
odd-block endpoints and the lift 37748480, proves their required stock signs,
checks ordinary-cycle component membership and propagates a strictly positive
terminal price to a strictly negative original birth coefficient. It constructs
no interval LP at that large boundary. All sign decisions are rational.

The horizon checker tests every parity word through source 16384 and the exact
finite escape counts for both signs. The return checker retains complete
original-source CSVs in `assets/returns/`, reruns the C census in
`util/returns_census.c`, and reconstructs all affine paths, counts and rational
mass recurrences independently in Python. It requires a C11 compiler available
as `cc`; unavailable tools, overflow and exhausted step limits fail the check.
Compilation and disposable products use ignored `output/` and are removed at
completion. The two censuses use about 140 MiB and normally finish within a
minute; the full rational suite remains the runtime-dominant work.

The Fourier checker exactly sums the two mod-nine laws, their discrepancy and
the two-geometric tail, then checks rational lower bounds for the unrestricted
block obstruction. It runs no floating FFT. The scalar inverse identity and
conditional thickness deduction are analytic arguments, not numerical premises.
All these checks survive `python -O`, use no scratch files or cached success,
and leave the uniform fixed-source limit, COUNT, TREE and stopped joint-law
suppliers open. L7829's author-recorded hypothesis is not promoted by their
successful execution.
