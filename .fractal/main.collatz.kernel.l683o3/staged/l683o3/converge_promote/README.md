89.1

# CONVERGE promotion drafts — Tier 0 throughout

**Every label in this directory is Tier 0 (author-recorded by the CONVERGE
seat). This seat asserts no tier and promotes nothing.** Tiers are the tree's;
`GT6Dyadic`, `GT6DyadicEventual`, and `GT6Census` were HYPOTHESES in the seed
and are now compiled theorems in scratch — a rung, not a tier. REVIEW judges
and moves; RESOLVE audits.

## What is here

| File | Contents | Provenance |
|---|---|---|
| `O3dFundamental.lean` | Garcia–Tal Fundamental Lemma 3 at `(m,d) = (3,2)`, both interval pigeonholes, both source repairs, the affine/carry identity, the parity-word↔residue bijection, the direct image census, `o3d_dyadic_card_le` | ATTACK 89.1, byte-identical (`a516e8a2…`) |
| `GT6CensusAssembly.lean` | absorption of the linear window factor into the geometric ratio; `o3d_gt6Census : GT6Census`; `o3d_garciaTalFloor : GarciaTalFloor` | ATTACK 89.1, byte-identical (`b49f4783…`) |
| `ConvergeGT6Dyadic.lean` | **CONVERGE 89.1 new work.** `cvg_gt6Dyadic : GT6Dyadic` — the strongest of the three seed targets — and `GT6DyadicEventual`, `GT6Census`, `GarciaTalFloor` derived from it through the seed's own pinned implications | this seat |
| `ConvergeFidelityProbe.lean` | independent inline restatement of `GT6Census` and `GarciaTalFloor` in primitive Core + Mathlib vocabulary, typechecked against ATTACK's terms | this seat |
| `ConvergeDyadicProbe.lean` | the same for `GT6Dyadic` | this seat |
| `check.sh` | runnable check: purged clone → build → compile chain → axiom verdict | this seat |
| `DIGESTS.sha256` | digests of everything above | this seat |

Two files are consumed but NOT copied here, because they are custody-pinned
elsewhere and must be read from their pins:

- `.fractal/main.collatz.kernel.l683/staged/l683/L683CensusCore.lean`
  (the probability-free binomial upper tail), verified against the parent's
  `DIGESTS.sha256`;
- `.fractal/main.collatz.kernel.l683o3/seed_material/L683QualitativeTarget.lean`
  (the target definitions and the reductions), sha256
  `154a5c0e2ec8d450c7117bcc83b5dff9cc61f0168ec6b645c97f2a9a71c368bb`.

`check.sh` re-verifies both pins before compiling.

## Claims, at the rungs the artifacts support

All four are **proved statements** in the math layer's sense — kernel-checked,
`sorry`-free, axioms exactly `[propext, Classical.choice, Quot.sound]`, with
their statements independently transcribed by this seat (the two probe files).

1. `Collatz.cvg_gt6Dyadic : GT6Dyadic` — for every
   synchronized-collision-free `S ⊆ ℕ`, every `j ≥ 29`, and every finite
   `F ⊆ S` inside `[2^j, 2^{j+1})`:
   `|F| ≤ 2^j · 2(j+1)((39/40)^j + 3(399/400)^j)`.
2. `Collatz.cvg_gt6DyadicEventual : GT6DyadicEventual` (from 1).
3. `Collatz.cvg_gt6Census : GT6Census` (from 1); ATTACK's independent
   `Collatz.o3d_gt6Census : GT6Census` proves the same target by the
   qualitative route.
4. `Collatz.cvg_garciaTalFloor : GarciaTalFloor` (from 1 through
   `garciaTalFloor_of_gt6`); ATTACK's `Collatz.o3d_garciaTalFloor` reaches the
   same conclusion through `garciaTalFloor_of_gt6Census`.

**What (4) does and does not say.** It is the filed positive content of L683:
*if* a positive `T`-orbit diverges, its reciprocal sums converge. Its
hypothesis is satisfied by no known `n`; if the Collatz conjecture holds the
statement is vacuously true. **Nothing here proves, disproves, or bears
directly on the Collatz conjecture.**

## Proposed tracked home

`.fractal/main.collatz.kernel.l683o3/staged/l683o3/` — the node's own staged
directory, with `DIGESTS.sha256` and a per-component
statement-correspondence note, per the node's DISCHARGED clause. **No tracked
`lean/` path.** The claim surface rides the parent's staged-triple protocol
under the root grant; this node writes no `Collatz.L683.*` name anywhere, and
the compiled closure is `Collatz/Core/` + Mathlib only (Seam B satisfied —
verified by reading the full import closure).

## Runnable check

```sh
bash check.sh <repo-root> [workdir]
```

Exits 0 only if every printed `#print axioms` line lies within
`[propext, Classical.choice, Quot.sound]`, every one of the ten named
declarations printed such a line, and no compiler error appeared. It clones
fresh, so it verifies against the repository rather than against any
pre-existing build.
