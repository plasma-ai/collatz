# Source attribution for L715

The supporting mathematics is adapted from Lech Mazur's *Explicit
Positive-Density Collatz Convergence in Logarithmic Time*, version 2, and its
[public formalization](https://www.proofatlas.ai/formalizations/positive-density-log-time-collatz/).
Research and formalization: Lech Mazur, 2026. The source release is pinned to
`0aef8b0cfaaf6959500063472f2e328c60df8d54`. Its source manifest records the
distinct upstream development origin
`3a4127987027d8fea1aff2327f8d050efa2d39cb`. The
[artifact record](https://www.proofatlas.ai/proofs/artifact.collatz.positive_density_log_time.lean-package.v002.html)
and [source distribution](https://www.proofatlas.ai/sources/positive-density-log-time-collatz/)
identify the original implementation. The upstream project used Lean 4.30.0-rc2;
this adaptation uses this repository's pinned toolchain and dependency lock.

The 383 mapped support modules retain a selected subset of 3,165 authored
upstream declarations, including 227 private declarations. Their statement
text is preserved under the documented namespace relocation. Proof scripts
were adjusted in 85 source files for the pinned toolchain, followed by five
small proof-expression replacements in four of those files. Eighteen retained
source comments or docstrings were rewritten or removed to describe the
excerpt accurately, and 49 more were changed only to American spelling. The
[change record](CHANGES.md) lists the affected files;
[adaptations.json](adaptations.json) gives the exact before/after text, and
[retained-declarations.json](retained-declarations.json) lists the selected
source declarations. These text-preservation checks do not constitute an
independent whole-statement fidelity audit.

The [source map](source-map.json) records original whole-module paths at the
source release alongside their native paths. A mapped module does not imply
that every declaration was retained. Imports and namespace roots are adapted
for the corpus, while source declaration names are kept within their relocated
namespaces. Compiler-generated private names are regenerated. Selection omits
source comparisons to earlier coefficient/cutoff choices that are unnecessary
for the retained public counting bound.

The five new native files `Constants.lean`, `Statement.lean`,
`Correspondence.lean`, `Proof.lean`, and `Section8/ConstantsBridge.lean` provide
the public interface and its correspondence with the adapted source; they are
outside the retained-source statement rule. The public statement uses
`Collatz.collatzC`, ordinary iteration, natural logarithms, and strict counting
below a natural cutoff. The bridge identifies the native arithmetic constants
with the adapted source's unit-seed definitions. This is author-side Lean
correspondence within the adaptation, not independent verification against the
external paper. The claim page records the separate standing of whole-statement
fidelity. The adaptation claims no new positive-density theorem or stronger
constants.

Two further native files, `Fidelity.lean` and `FidelitySpec.lean`, are the
reviewer-authored kernel keepers of the fidelity_v2 examination. They are
neither retained source nor author-side interface: this record's declaration
inventory excludes them along with the five files above, and the claim page
records the standing of that examination under its `evidence/verify/`.

## Original rights and credit

The source's author-owned code is licensed under Apache-2.0. The corrected
release's [LICENSE](LICENSE), [NOTICE](NOTICE), [RIGHTS.md](RIGHTS.md),
[license.json](license.json), and
[UPSTREAM_LICENSES/Apache-2.0.txt](UPSTREAM_LICENSES/Apache-2.0.txt) are retained
verbatim here at the same relative paths used by its rights record. Each is
copied from that exact path at the source release identified above, as listed
in [adaptations.json](adaptations.json). These are original upstream statements
of rights and credit, not a claim that the full source
package, its build scripts, or its other artifacts are included in this folder.

The adapted ordinary-map source preserves the Formal Conjectures Authors' 2025
attribution. No unused universal conjecture or annotation shim is incorporated.
Mathlib and other dependencies retain their own terms. The original notice also
records the source's AI assistance; this adaptation does not remove that credit.
The code grant does not grant rights to redistribute Mazur's paper or
infographic, external dependencies, or unrelated projects.
