89.2

# L683 GT(6) discharge package — statement correspondence

This is the staged package of the node's GT(6) discharge, filed by REVIEW
from the digest-verified staging mirror. It is an author-recorded package: no
tier is asserted or promoted here. At the mathematical claim ladder the
compiled terms below are **Lean-verified terms**: the rung is *candidate
proof* as authored; the independent full-depth adversarial verifications and
the three independent purged-clone reproductions at the merged HEAD recorded
below and in this node's iteration records are the warrant that raises it —
a warrant those verifications carry, not one this package asserts for itself.

## Result represented by the package

All three seed targets are discharged:

- `Collatz.o3d_gt6Census : Collatz.GT6Census`;
- `Collatz.cvg_gt6Dyadic : Collatz.GT6Dyadic`;
- `Collatz.cvg_gt6DyadicEventual : Collatz.GT6DyadicEventual`;
- independently, `Collatz.cvg_gt6Census : Collatz.GT6Census`.

The filed positive content is then obtained by two compiled routes:

\[
\mathtt{GT6Census}
\xrightarrow{\mathtt{garciaTalFloor\_of\_gt6Census}}
\mathtt{GarciaTalFloor},
\]

through `Collatz.o3d_garciaTalFloor`, and

\[
\mathtt{GT6Dyadic}
\xrightarrow{\mathtt{garciaTalFloor\_of\_gt6}}
\mathtt{GarciaTalFloor},
\]

through `Collatz.cvg_garciaTalFloor`.

## Component-to-mission correspondence

| Component | Exact role in the chain |
|---|---|
| parent-staged `L683Reduction.lean` | Defines the reduction core. After the qualitative target's 12-line provenance header, its lines 1–294 occur byte-for-byte as lines 13–306 of the pinned target; the target then supplies a replacement/addition tail. Thus the shared reduction body consumed below is pinned parent-staged text rather than a rewritten statement. |
| `seed_material/L683QualitativeTarget.lean` | Defines `GT6Dyadic`, `GT6DyadicEventual`, `GT6Census`, and `GarciaTalFloor`; carries `garciaTalFloor_of_gt6`, `garciaTalFloor_of_gt6_eventual`, `garciaTalFloor_of_gt6Census`, `gt6Census_of_gt6Dyadic`, and `linGeom_le_tsum`. It is imported, not restated, by the assembly. A byte-identical copy sits in `consumed/`. |
| parent-staged `L683AffineCarry.lean` | The custody-pinned affine/carry base. It is not compiled by this chain's driver (`check.sh` never builds it); its content is re-proved deterministically inside `converge_promote/O3dFundamental.lean` — `o3dCarry`, `o3d_two_pow_mul_iterate_eq` (\(2^N T^N(n)=3^{q(n,N)}n+c(n,N)\)), `o3d_carry_add_two_pow_le_three_pow` (\(c(n,N)+2^N\le3^N\)) — a strictly stronger deterministic refinement that subsumes the parent component and supplies the parity/residue bijection and low-image estimate. The parent file therefore stands as a statement-correspondence input, not an unused imported assumption. |
| parent-staged `L683CensusCore.lean` | Supplies `binomial_upper_tail_le`, the probability-free bound \(\sum_{20q\ge11N}\binom Nq\le2^N e^{-N/200}\). It is imported directly by the census assembly. A byte-identical copy sits in `consumed/`. |
| `converge_promote/O3dFundamental.lean` | Carries Fundamental Lemma 3 at \((m,d)=(3,2)\), both interval-translation pigeonholes, the \(z_1=0\) anchor repair, the source-window membership repair, synchronized collision transport, affine/carry, parity/residue bijection, and the direct fixed-time image census. Its terminal estimate is `o3d_dyadic_card_le`. |
| `converge_promote/GT6CensusAssembly.lean` | Absorbs the linear window factor into a geometric ratio, proves `o3d_gt6Census`, and composes it with the pinned qualitative reduction to prove `o3d_garciaTalFloor`. |
| `converge_promote/ConvergeGT6Dyadic.lean` | Strengthens the qualitative assembly to the explicit `GT6Dyadic` majorant and threshold \(j\ge29\), then derives the eventual and census forms and the second `GarciaTalFloor` route. |
| `converge_promote/ConvergeFidelityProbe.lean`, `ConvergeDyadicProbe.lean` | First independent inline transcriptions of the census, dyadic, and FLOOR statements, typechecked against the compiled terms. |
| `resolve_promote/ResolveProbe.lean` | Second independent inline transcription of all three targets and both FLOOR routes, plus concrete map and affine/carry guards. |
| `resolve_promote/ResolveAntiProbe.lean` | Must-fail negative control: changing the threshold \(29\) to \(28\) is rejected with `Type mismatch`; it documents that the fidelity probe is not vacuous and is never part of a passing build. |
| `component_correspondence.md`, `o3d_obligation_map.md` | Digest-pinned 89.1 correspondence records, copied byte-for-byte. They map every geometric and census obligation to the relevant declarations and identify the two repairs. |
| `converge_promote/check.sh` | Reproducible purged-clone build and seven-file compile chain. It fails on a missing named target, any compiler error, or any axiom outside the permitted trio. |
| `CVG892ScopeNote.lean`, `CVG892_README.md`, `CVG892_DIGESTS.sha256` | Kernel-checked scope note (see Scope fence below) with its own README and digest file; an addition beside the package, pinned separately so the inherited digest sets stay byte-stable. |
| `consumed/` | Byte-identical copies of the two build-consumed external sources (`L683CensusCore.lean`, `L683QualitativeTarget.lean`), so the mission's "as consumed" clause is satisfied by bytes inside the package; `check.sh` (digest-pinned) continues to read the tracked originals and asserts the same pins. |

The Heppner-free route is explicit: the Proposition-2 interface is discharged
by the affine/carry identity plus the Hoeffding binomial tail through
`o3d_collisionCore_two_pow`; no imported hypothesis of the form
\(g(k)=O(k^\delta)\) occurs in the proof closure. The corpus import record for
L683 already records the removal of the unread Heppner dependency at prose
level; what this package adds is its machine-checked form.

## Source custody

Pinned external inputs:

| File | SHA-256 |
|---|---|
| `seed_material/L683QualitativeTarget.lean` | `154a5c0e2ec8d450c7117bcc83b5dff9cc61f0168ec6b645c97f2a9a71c368bb` |
| parent-staged `L683Reduction.lean` | `27f7610703539e21db840bf93c084c39c3fc5e0562732c1bfe0a47940ccb223b` |
| parent-staged `L683AffineCarry.lean` | `5b9e6043803f04c177dbcbf1f747a95779d73505f60081777ad1e5227db12113` |
| parent-staged `L683CensusCore.lean` | `8afdeb679eacc67ed8ea3073449c40ce1ff40095e93bb75aef4ff912451665d4` |

Package-internal pins:

| File | SHA-256 |
|---|---|
| `converge_promote/DIGESTS.sha256` | `7f5bbf2d2e64cec9fc176b47790893ce4c4cdb815835d20d8dc479ddda059887` |
| `resolve_promote/DIGESTS.sha256` | `29e792dbf8c200329233340e06ee6db7a6b85b65cc35a4ed7963d00051dff51b` |
| `component_correspondence.md` | `96063565f4539c1fedbbf4d61a22bfc9d9a775edbc76a112ab47444dd533800c` |
| `o3d_obligation_map.md` | `2463dcee06d42a1fe7c5d2e4845df23157bbd768ee6785d3dc9d11d4ea931cdf` |

The top-level `DIGESTS.sha256` pins every other file in this package,
including both nested digest files and the `consumed/` copies. It was
regenerated at filing to cover the additions and this README's amendments;
the pre-amendment mirror digest recorded by the attack record
(`c3c6ae84…a552b`) refers to the scratch mirror the package was filed from,
which the nested digest files and per-file pins above tie to these bytes.

## Rechecks and axiom inventory

The 89.1 chain was checked at repository HEAD `4f6b768f`: the purged-clone
driver produced 37 declaration lines, each depending on
`[propext, Classical.choice, Quot.sound]` or a strict subset, and the RESOLVE
probe produced six further full-trio lines; the wrong-threshold anti-probe was
rejected.

At merged repository HEAD
`7be0bafcc858aca72dae76a59148ad4947571b15` the same driver was independently
re-run to completion by three seats of iteration 89.2 (attack, converge,
resolve) and by its review seat — four purged clones — each reading the
printed output:

- `lake exe cache get` and `lake build` completed in each fresh clone;
- the seven-file compile chain exited 0;
- 37 axiom lines were read: 35 exactly
  `[propext, Classical.choice, Quot.sound]` and two
  (`o3d_exists_anchor`, `o3d_interval_residual_dichotomy`) exactly
  `[propext, Quot.sound]`;
- `ResolveProbe.lean` compiled with six further lines, all exactly the full
  trio;
- `ResolveAntiProbe.lean` exited 1 with `Type mismatch`, as required;
- the repository audit reported 3,840 constants in 115 modules and 27 claims,
  with no axiom-policy failure.

Re-run the passing chain from this staged directory:

```sh
bash converge_promote/check.sh <repo-root> <workdir>
```

Then, from `<workdir>/clone/lean`:

```sh
LEAN_PATH="<workdir>/olean:$(lake env printenv LEAN_PATH)" \
  lake env lean <repo-root>/.fractal/main.collatz.kernel.l683o3/staged/l683o3/resolve_promote/ResolveProbe.lean
```

Run `ResolveAntiProbe.lean` by the same command only as a must-fail control.
`CVG892ScopeNote.lean`'s own runnable check is documented in
`CVG892_README.md`.

## Dependency fence and sign-site

The compiled source closure is `Collatz/Core/` plus Mathlib only.
`O3dFundamental.lean` and the qualitative target import `Collatz.Core` and
Mathlib modules; `L683CensusCore.lean` imports Mathlib; every remaining module
imports only these files or another file in this package. A fresh source scan
found no numeric `Collatz.L<m>` reference, `sorry`, `native_decide`, `admit`,
custom axiom declaration, or `unsafe` declaration. Thus Seam B introduces no
cross-claim dependency.

The \(+1\) sign enters at the affine carry recurrence
\(c_{N+1}=3c_N+2^N\): after clearing \(2^N\), the odd shortcut step contributes
the positive \(2^N\). The carry bound is then spent in the low-image census.
The same shortcut sign underlies the fixed-time translation identity used by
the synchronized pigeonholes; this is the transfer sign-site, not a sign-blind
orbit-counting argument.

## Scope fence

Nothing here proves, disproves, or bears directly on the Collatz conjecture;
`GarciaTalFloor`'s hypothesis is satisfied by no known `n`. The precise reason
finite computation can neither corroborate nor refute the census bound is
kernel-checked in `CVG892ScopeNote.lean`: every synchronized-collision-free
set of integers that reach 1 has at most two elements, so every configuration
a computation can ever exhibit is capped at 2 points — astronomically below
the bound at any scale — and under the Collatz conjecture `GT6Census` would
hold trivially (`C = 2`, `r = 1/2`, `J = 0`). That cap refutes nothing and
cannot prove `GT6Census`: it is conditional on the elements reaching 1, which
is the open conjecture. Its content is to locate the census bound's substance
entirely on sets disjoint from the reachers-of-1 — exactly the hypothetical
divergent configurations the reduction feeds it. (Secondary numeric fact: the
compiled witness constants make the bound non-trivial, `C·rʲ < 1`, first at
`j = 8209 ≈ 8.2×10³`.)
