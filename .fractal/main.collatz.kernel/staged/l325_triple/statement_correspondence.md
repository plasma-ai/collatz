139.3

# L325 rigid-triple statement correspondence

This is an author-recorded correspondence instrument, not a tier assertion.
The statement authority is the `statement:` block of
`math/g2_divergence/div/L325_divclose_equivalence_package/_index.md` and its
named `| L325 |` row in `math/lemmas.md`. The generated row is cited by name,
not by a mutable line coordinate.

## Surface and completeness

`Collatz.L325.statement` is definitionally

```lean
partA ∧ partB ∧ partC ∧ partE
```

in the filed order. There is deliberately no `partD`: the source statement
uses label (d) only for cited context, not claim content. The claim declaration
has type `Collatz.L325.claim : Collatz.L325.statement`.

| Filed clause | Rigid part | Exact content |
| --- | --- | --- |
| (a) | `partA` | For every positive start, unboundedness of the actual shortcut orbit is equivalent to `Tendsto ... atTop atTop`; every positive non-eventually-periodic actual orbit is injective. |
| (b) | `partB` | For every positive start and `j ≥ 1`, the odd-point residue is `(-1)^v` in `ZMod 3`; divisibility by three forces `j = 0`; every half-open positive-index window excludes divisibility by three. |
| (c) | `partC` | Under positivity and odd-point injectivity, the five filed conditions form the four adjacent equivalences; the `3` and `18/5` finite log bounds, `y_p=x_0P_p`, the reciprocal-`R` identity, and the dyadic bracket are included. |
| (e) | `partE` | The universally quantified reciprocal floor implies, at every base `s₀` and width `W`, finiteness of the shifted tame-time set plus distinct/positive/bounded tame values; the base-point contrapositive gives both reciprocal and occupancy nonsummability. |

The parenthetical “in particular any divergent orbit” in clause (c) is exposed
separately in `Fidelity.lean` by
`divclose_five_way_equivalent_of_diverges`; it follows from actual-orbit
injectivity and does not add a sixth condition.

## Vocabulary and rendering pins

- The map is resident `collatzT`, the positive shortcut map. Actual times are
  `collatzT^[k] n`; successive odd values are `oddPointNat n j`.
- `divcloseExponent`, `divcloseR`, `divcloseP`, and `divcloseY` expand to the
  filed finite sum, ratio, correction product, and normalized value.
- Conditions (2) and (3) are common finite upper bounds for strictly
  increasing partial coordinates. `Fidelity.lean` pins the resident theorems
  equating those formulations with convergence to a finite real limit.
- Occupancy is total `Nat.card`; the explicit odd-point injectivity hypothesis
  is load-bearing when it is interpreted as the filed finite block count.
- The real-valued infinite dyadic bracket carries condition (1). An
  unconditional `ENNReal` rendering is possible but is deliberately not used;
  the unconditional per-block machinery proves the (1) iff (5) link.
- The resident clause-(b) lemmas are stronger because they need no positivity
  premise. The rigid wrapper retains `1 ≤ n`, exactly the filed positive-orbit
  binder.
- In clause (e), elapsed time is `k-s₀` on the tail based at
  `collatzT^[s₀] n`; “below” is rendered as `≤`, the order relation supplied by
  the exact telescope and consumed by the finiteness argument.

## Sign-site

The affine `+1` enters at every odd actual step through

```lean
1 + 1 / (3 * (collatzT^[i] m : ℝ))
```

in `tclockP`. `Fidelity.lean` unfolds this factor inside the exact T-clock
identity. The rigid wrapper adds no sign-blind transfer route.

## Fidelity instruments

`Fidelity.lean` contains an independently written whole-row proposition with
the named vocabulary unfolded to map, filter, sum, product, occupancy, and
tameness primitives. It elaborates from `claim`. It also checks by kernel
reduction that `statement = partA ∧ partB ∧ partC ∧ partE`, checks each named
part and the divergent-orbit specialization, pins `5/6`, `18/5`, both exact
identities, the dyadic bracket, the shifted tame consequence, and both halves
of the contrapositive.

Three external negative controls mutate independent rigid sites:

1. the middle relation of the five-way chain;
2. `18/5` to `17/5`;
3. the positive-start binder `1 ≤ n` to `2 ≤ n`.

Each must fail elaboration with the changed type printed.

## Claim-local custody

These digests pin only the three claim-local sources:

```text
2ddd11c9fed6687de8c213af7aca05344f0f70b900ef49d7467001e854684449  Statement.lean
21d2b9fc0bb558146e4456c3b5fb565eb4ff5148a54a978a21e4dc7d06185871  Proof.lean
182ccea353941646a8d0ee18750ad3cc0cded19bf2f02acf6e223aefb05ca1fd  Fidelity.lean
```

No digest of the regenerating global manifest is recorded here. The expected
invariants are a one-claim delta, an L325 entry with exactly `statement` and
`claim`, `depends: []`, the standard axiom trio, and a present unfolded
statement fingerprint. Kernel certification and any tier change require the
separate landing and non-author fidelity gates.

# Addendum to the L325 rigid-triple statement correspondence

Tier-0, author-recorded (the 139.3 verification chain's disclosure notes,
adopted whole). Nothing here changes the rigid statement or the proof; it
closes disclosure gaps a non-author fidelity auditor would otherwise have to
rediscover.

## The dyadic bracket's condition (1) is faithfulness, not narrowing

The existing note says the real-valued dyadic bracket "carries condition (1)" and
that "an unconditional `ENNReal` rendering is possible but is deliberately not
used". The stronger and more useful statement is that the unconditional **strict**
reading is not merely untaken — it is unavailable:

- per block, `2^{-(j+1)} < 1/x_p ≤ 2^{-j}`, so
  `Σ_j V_j 2^{-(j+1)} ≤ Σ_p 1/x_p ≤ Σ_j V_j 2^{-j} = 2·Σ_j V_j 2^{-(j+1)}`;
- hence the two outer sums are finite together, and in the non-summable case all
  three quantities are infinite, where the filed strict inequality
  `Σ_j V_j 2^{-(j+1)} < Σ_p 1/x_p` is false as an extended-real statement.

So the filed sentence holds exactly on condition (1), and that is exactly where
`partC` asserts it. The rendering is the faithful one.

## Clause (e) binds `P_∞` of the tail at `s₀`

`partE` bounds a `W`-tame value by
`((collatzT^[s₀] n : ℕ) : ℝ) * 2^W * divclosePInf (collatzT^[s₀] n)` — the
correction product of the **tail orbit based at `s₀`**, where the filed prose
writes an unsubscripted `P_∞`. Because the tail's odd points are a suffix and
every factor exceeds 1, the tail's `P_∞` is at most the whole orbit's, so the
rigid bound is at least as strong as either reading of the filed prose. Safe
direction, but it is a place where the rigid part may be strictly stronger than
filed, and the existing note discloses only the elapsed-time half of it.

## The filed `x_{s₀}` is a T-clock value, not an odd point

The row overloads `x`: `x_j` denotes odd points throughout the setup, but clause
(e) opens "on the T-clock write, for `s_0 < k`", so the `x_{s_0}` in its tame
bound is the shortcut-clock value at time `s₀`. `partE` takes that reading
(`((collatzT^[s₀] n : ℕ) : ℝ)`), which is what the clause's own framing dictates
and the only reading under which the bound is true.

## The whole-statement pin closes by `simpa`, not `rfl`

`Fidelity.lean`'s whole-row transcription is discharged with
`simpa [statement, partA, …] using claim`, so it certifies equality **up to simp
normalization** — weaker than the definitional `rfl` used for
`statement = partA ∧ partB ∧ partC ∧ partE`. The distinction is worth stating
where the auditor reads it. The bridge's slack was measured, not assumed: the
same transcription with a single non-equivalent mutation (`18/5` → `19/5`) is
rejected with `Type mismatch: After simplification, term claim has type …`.

## Vacuity profile, and a heading that overstates it

`partA` and `partB` are unconditionally contentful. `partC` and `partE` are
conditional on an object nobody can exhibit, and their non-vacuity is
**equivalent to the existence of a divergent positive orbit**:

- `partC`'s hypothesis `Function.Injective (oddPointNat n)` fails on any orbit
  reaching 1 (the odd points are eventually constantly 1) and on any cycle;
  conversely injectivity forbids both. So it is satisfiable iff some positive
  orbit diverges.
- `partE`'s `TOrbitDiverges n` is the same condition outright.

On every start that can be exhibited the hypothesis is false: over all
`n ∈ [1,59]` together with `27, 703, 9663, 77031, 106239, 837799`, the odd-point
sequence repeats by index 196 at the latest (`n = 837799`: `x_195 = x_196 = 1`).

This is faithful, not defective — the filed row carries the same conditional
character, and the page states that the floor is open. The landed
`Fidelity.lean` heads its final section `## Base cases and vocabulary
non-degeneracy` with a disclosure sentence recording exactly this: the five
examples there (`collatzT 1 = 2 ∧ collatzT 2 = 1`, `oddPointNat 1 0 = 1`,
`divcloseP 1 0 = 1`, `divcloseY 1 0 = 1`, `TClockTame 1 0 0`) pin base values
of the vocabulary, and genuine non-vacuity is unavailable for clauses (c) and
(e) short of refuting the Collatz conjecture. (As authored the section carried
the overstating heading `## Non-vacuity and base cases`; the retitle landed
under the comment-only license with its executed proof — single pure-comment
hunk, build green, emitted manifest byte-identical.)
