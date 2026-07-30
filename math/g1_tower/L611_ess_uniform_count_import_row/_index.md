---
name: g1_tower/L611_ess_uniform_count_import_row
desc: |
  L611 (the ESS/Evertse-Győry uniform-count import row): the
  coefficient-uniform bound for nondegenerate solutions of a linear
  equation in a finite-rank multiplicative group, with the exact
  exp((6n)^(3n)(r+1)) constant, source pins, a primary-source
  transcription, and the bridge-count specialization constants.
  Imported as published; no height or location bound. Map: none.
tags: []
sources:
  - "J.-H. Evertse, H. P. Schlickewei, W. M. Schmidt, Linear equations in variables which lie in a multiplicative group, Annals of Mathematics 155 (2002), 807-836, Theorem 1.1; frozen library SHA-256 6d73f72b..."
  - "J.-H. Evertse, K. Gyory, On the numbers of solutions of weighted unit equations, Compositio Mathematica 66 (1988), 329-354, Theorem 1 for G^n with G a finitely generated subgroup of F^*; frozen-source pin 2b2f0a19..."
  - "J.-H. Evertse, Linear equations with unknowns from a multiplicative group whose solutions lie in a small number of subspaces, arXiv:math/0312235v1, p. 2; self-citation carrier pin faff4f88..."
id: L611
statement: |
  THE ESS/E-G UNIFORM-COUNT IMPORT. Let `K` be an algebraically closed
  field of characteristic zero, let `n >= 1`, let
  `Gamma <= (K^*)^n` have finite rank `r`, and fix nonzero coefficients
  `a_1, ..., a_n in K^*`. A solution `x in Gamma` of

      a_1 x_1 + ... + a_n x_n = 1

  is nondegenerate when every nonempty left-hand subsum is nonzero.
  Evertse-Schlickewei-Schmidt (Annals 155 (2002), Theorem 1.1) gives,
  uniformly in the coefficients,

      # {nondegenerate solutions in Gamma}
        <= A(n,r) := exp((6n)^(3n) * (r+1)).

  Separately, let `F` be a finitely generated extension of `Q`, let
  `G <= F^*` be finitely generated, and take nonzero coefficients
  `alpha_1, ..., alpha_n in F^*`. Evertse-Gyory (Compositio 66 (1988),
  Theorem 1) bounds the nondegenerate solutions in `G^n` of the weighted
  unit equation by `C_1(n,G)`, uniformly in the coefficients; this
  qualitative precursor is not explicit for general `n > 2`. For the
  endpoint-only `W`-hop bridge consumer, the ESS parameters
  `n = r = 2W+1` therefore give

      B_W := exp((6(2W+1))^(3(2W+1)) * (2W+2));

  in particular `B_1 = exp(4*18^9)`. These are solution-count bounds
  only: neither theorem bounds coordinate heights, the last solution,
  an onset index, or the location of any exceptional solution.
  [map: none consumed -- pure Diophantine import row]
status: proved
tier: 0
depends_on: []
created: 2026-07-30T07:20:00Z
updated: 2026-07-30T07:37:07Z
---

# g1_tower/L611_ess_uniform_count_import_row

[[g1_tower/_index|..]]

[[g1_tower/L611_ess_uniform_count_import_row/evidence/_index|evidence/]]: Runnable checks for the ESS/E-G import row: manifest and source
digests, exact count-constant instantiations, normalized real-hop
instances, nondegeneracy scans, and planted wrong-sign/rank controls.

***

## Primary transcription and seam audit

The frozen Annals PDF is
`math/library/diophantine/s_unit/evertse_schlickewei_schmidt_2002_linear_equations_multiplicative_group.pdf`,
SHA-256
`6d73f72b5860feb0f9a8cf2b22f886c744d3c47779c9ecfaed1bf2b5bb7b9308`.
On PDF page 2 (journal page 808), Theorem 1.1 reads:

> “Suppose Γ has finite rank r. Then the number A(a₁,…,aₙ;Γ) of
> non-degenerate solutions x∈Γ of equation (1.1) satisfies the estimate”

\[
A(a_1,\ldots,a_n;\Gamma)
\le A(n,r)=\exp((6n)^{3n}(r+1)).
\]

The definitions immediately preceding the theorem give exactly the field,
group, equation, and nondegeneracy convention in the statement above.
The paragraph immediately following it says that the bound depends only
on \(n\) and \(r\), so coefficient-uniformity is source-literal.  The
Evertse 2004 self-citation carrier gives the same formula and
nondegeneracy convention.  Its convention allows an arbitrary
characteristic-zero field whereas the Annals introduction first replaces
the field by an algebraically closed one.  This is harmless: embed the
field and group in an algebraic closure and apply the same bound there.
The row states the primary's algebraically closed normalization.  No
formula or hypothesis discrepancy remains.

Evertse–Győry Theorem 1 on journal page 331 works in its own, narrower
notation: \(F\) is a finitely generated extension of \(\mathbb Q\),
\(G\le F^\times\) is finitely generated, and each unknown belongs to
\(G\).  It states that the number of nondegenerate solutions of the
weighted equation is at most \(C_1(n,G)\), depending only on \(n\) and
\(G\), not on the coefficients.  Its introduction and the paragraph
following the theorem say the general \(n>2\) bound is not explicit.  It
is recorded as the coefficient-uniform precursor, never conflated with
ESS's general subgroup \(\Gamma\le(K^\times)^n\) and never substituted
for the ESS constant.

## Specialization interface

For a \(W\)-hop endpoint-only bridge, the consumer must separately prove
that its normalized tuple lies in a fixed group of rank at most
\(2W+1\), is nondegenerate in ESS's exact sense, and is injected by its
word.  This row supplies only the numerical substitution
\[
n=r=2W+1,\qquad
\log B_W=(6(2W+1))^{3(2W+1)}(2W+2).
\]
Those three corpus-side obligations are discharged on L612 rather than
hidden in the import.

## Source pins and provenance

The manifest at `evidence/assets/SHA256SUMS` pins all three sources.
`evidence/main.py` always checks the manifest and the on-shelf ESS bytes;
`--frozen <dir>` additionally verifies the two pins whose source files
are not yet carried on the library shelf.  Without `--frozen`, the driver
prints a `SKIPPED` line for those optional byte checks, following the
surviving frozen-source discipline modeled by L591.

L591 is a discipline model only, not a mathematical dependency.  Its
non-author audit adjudicated that row refuted as stated while preserving
the source-pin and specialization-checking clauses copied here; none of
L591's mathematical assertions is consumed.

The imported theorems themselves are not proved or numerically tested by
the finite evidence.  The evidence checks source identity, transcription
constants, the consumer's algebraic instance shape, and negative controls.

## Significance and scope

The coefficient-uniformity is the load-bearing feature: endpoint
mantissas may ride in the coefficients without changing the solution
bound.  The estimate counts but does not locate.  In particular it
cannot yield an effective last exceptional hop or a pointwise onset rate.

**Novelty embargo.** No novelty is claimed for the import, its
specialization, or the downstream assembly.  The fleet-wide
Steiner/Simons–de Weger prior-art sweep remains owed.  Two published
lower bounds fence what this uniformity can be strengthened to, and they
are distinct.  (i) ESS p. 3 records the Erdős–Stewart–Tijdeman
construction giving \(\tilde A(2,r)\ge\exp(c(r/\log r)^{1/2})\), extended
to \(\tilde A(n,r)\ge\exp(c(n)(r/\log r)^{(n-1)/n})\): the dependence on
the rank \(r\) cannot be removed.  (ii) The 2004 carrier, pp. 2–3,
records Győry–Stewart–Tijdeman–Evertse: for every sufficiently large
\(r\) there is a rank-\(r\) subgroup of \((\mathbb Q^\times)^n\) and
infinitely many \(\Gamma\)-equivalence classes of coefficient tuples with
at least \(\exp(2r^{1/2}(\log r)^{-1/2})\) nondegenerate solutions, so
for \(n\ge3\) there is no bound independent of \(\Gamma\) valid outside
finitely many coefficient classes.  Neither contradicts
coefficient-uniformity at fixed \((n,r)\), which is what this row
imports.  A later Amoroso–Viada sharpening is named in L580's source
lead but is not imported or used here because its primary source is not
pinned on this row.  The pinned carrier also records, on the same page,
Rémond's sharper special case (\(n\ge3\)): at most
\(2^{n^{4n^2}(r+1)}\) nondegenerate solutions, by a Vojta–Faltings
method rather than the quantitative Subspace Theorem.  It applies at
this row's consumer parameters \(n=r=2W+1\ge3\) and would replace
\(B_W\) by a smaller constant.  It is named, not imported: its primary
source (Rémond) is not pinned on this row, and the named-substitute pin
is owed before any consumer switches to it.

The walled
[[g0_cycles/L5_real_relaxation_barrier/doors/s_unit_subspace_recast/_index|L5
S-unit/subspace recast]] remains standing.  It concerns a cycle-side
emptiness argument whose unknown minimum is neither an S-unit nor a fixed
coefficient.  Here the deliverable is only a count in a fixed
multiplicative group, with the endpoint mantissas in coefficients; no
cycle emptiness or minimum bound is inferred, so that wall is not
reopened.

## How to verify

From the repository root:

```sh
python3 math/g1_tower/L611_ess_uniform_count_import_row/evidence/main.py \
  --root "$PWD"
```

Pass `--frozen <directory>` to verify all three frozen sources
byte-for-byte.

The source theorems remain imported facts; a fresh-context steward must
audit the transcription and every hypothesis before this row is consumed
outside its authoring chain.

## Current standing

Proved, tier 0 — author-recorded import row.  The source bytes and finite
specializations are checked; the published theorem is consumed as
published and has not been independently proved in this corpus.

## Roadmap

- [x] Primary ESS transcription, carrier reconciliation, source pins,
  specialization constants, and runnable seam checks assembled.
- [ ] Independent source-fidelity and whole-statement audit.
- [ ] Place the Evertse–Győry and Evertse 2004 frozen bytes on the
  library shelf if the parent elects to carry them.

**Next:**

1. A fresh-context steward audit of the statement against all three
   frozen sources.
2. Consume the interface only through a separately proved fixed-group,
   nondegenerate, injective normalization.
