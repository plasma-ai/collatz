70.5

# L683 odd-time/odd-point reindex — correspondence draft

## Standing and scope

**Candidate correspondence awaiting adversarial audit.**  This note covers only
the indexing bridge needed between the L683 reduction draft's first conjunct
and the filed L683 odd-point sum.  It proves no summability estimate, no
Garcia--Tal window theorem, and no instance of `GarciaTalFloor`.

## Coordinate identity

The candidate module defines, verbatim in the reduction draft's vocabulary:

```lean
def TOrbitDiverges (n : ℕ) : Prop :=
  Tendsto (fun k => collatzT^[k] n) atTop atTop

def OddTOrbitTime (n : ℕ) :=
  {k : ℕ // Odd (collatzT^[k] n)}

noncomputable def tOrbitReciprocal (n k : ℕ) : ℝ :=
  ((collatzT^[k] n : ℕ) : ℝ)⁻¹
```

For `1 ≤ n`, `oddPointTimeEquiv n hn` is an equivalence

\[
\mathbb N \simeq
\{k:\mathbb N\mid T^k(n)\text{ is odd}\}.
\]

Its forward map sends \(j\) to the actual shortcut-clock time of
\(\operatorname{Syr}^j(\operatorname{oddPart}(n))\).  Completeness is not
assumed: it is proved by showing

1. all times before the initial \(v_2(n)\) endpoint are even;
2. all times strictly inside an odd-to-odd block of length
   \(v_2(3x+1)\) are even;
3. the declared endpoints are odd, strictly increasing, and cofinal.

Thus no actual odd time is skipped or duplicated.

## Summability bridge

`summable_oddTimes_iff_oddPointValues n hn` proves exactly

```lean
Summable (fun k : OddTOrbitTime n => tOrbitReciprocal n k.1) ↔
  Summable (fun j : ℕ => (oddPointValue n j)⁻¹)
```

by reindexing along `oddPointTimeEquiv`.  The companion theorem
`summable_oddTimes_iff_l393ReciprocalConvergent` rewrites the right-hand side
as the already-landed L393 coordinate predicate:

```lean
L393ReciprocalConvergent (oddPointValue n)
```

This is the exact correspondence between:

- the first conjunct used by the L683 reduction draft, whose domain is the
  subtype of actual odd shortcut times; and
- the live L683 row's series over successive odd points in Syracuse form.

## Boundaries

- The bridge is an equivalence of indexings, not a proof that either series is
  summable.
- The full actual-orbit reciprocal series is not derived here.  The reduction
  draft proves it directly from the Garcia--Tal majorant and then restricts to
  odd times; this module neither duplicates nor imports that leaf territory.
- The optional L581-PI probe was not constructed: its filed interface uses a
  full integer-valued shortcut-clock sequence, tail offset, parity word, and
  `TInt 3 1`, not the odd-point coordinates here.  Connecting those premises
  would require a separate cross-module integer-orbit bridge and is not a
  definitionally aligned free corollary.

## Verification record

The build, purged-clone audit, type/axiom probe, exact \(n=27\) computation, and
negative recurrence control are listed in
`l393_odd_point_discharge_correspondence.md`.  In particular, the independent
Python trace and kernel-decided Lean certificate agree on the first ten triples
`(odd time, odd value, valuation)` for start 27.

This candidate adds one ordinary module and zero claims to the generated
manifest; it asserts no verification tier.
