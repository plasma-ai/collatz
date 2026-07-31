70.5

# L581-PI on actual orbits — correspondence draft (CONVERGE seat)

**Tier 0, author-recorded.** Proposed landing module:
`lean/Collatz/G2Divergence/L581OrbitInstance.lean`. Imports the divergence
bridge and the landed `L581_SupercriticalCountEscape.GlobalCapDischarge`;
plain namespace, zero claim surface.

## The identification discharged

The filed L581 row (row 436) opens: "Setting: positive shortcut orbit
T(x) = (3x+1)/2 (x odd), x/2 (x even); tail at r >= 0; ...". The landed PI
core is premise-form over an abstract integer sequence:

```lean
theorem l581_pi_supercritical_count_escape_of_orbit {x : ℕ → ℤ}
    (hpos : ∀ n, 1 ≤ x n)
    (hT : ∀ n, x (n + 1) = TInt 3 1 (x n))
    (haper : ¬ L581EventuallyPeriodic x)
    {r W : ℕ} (htame : L581TameCofinal x r W) : ...
```

The identification "such a sequence IS a positive shortcut orbit" was carried
outside the kernel. It is now a theorem: for `1 ≤ m` and
`tOrbitInt m n = ((collatzT^[n] m : ℕ) : ℤ)`,

| core premise | discharge |
|---|---|
| `hpos` | `tOrbitInt_pos` (iterate positivity of `collatzT`) |
| `hT` | `tOrbitInt_step`, from `TInt_natCast_collatzT : TInt 3 1 ((y : ℕ) : ℤ) = ((collatzT y : ℕ) : ℤ)` |
| `haper` | `not_l581EventuallyPeriodic_of_diverges` (a period repeats a value; a repeat bounds the orbit; bounded contradicts divergence) |
| `htame` | **retained** — the cell-local cofinal-tameness input, the mathematical hypothesis |

giving

```lean
theorem l581_pi_supercritical_count_escape_actualOrbit
    (m : ℕ) (hm : 1 ≤ m) (hdiv : TOrbitDiverges m) {r W : ℕ}
    (htame : L581TameCofinal (tOrbitInt m) r W) : <the core's three conclusions>
```

The `+1` is literal in `TInt 3 1` and in `collatzT`; the negative control
against `TInt 3 (-1)` (the twin) is rejected.

## Boundaries

- The tail offset `r` and the parity-word machinery are untouched: they are
  the core's own coordinates and pass through unchanged.
- This proves no instance of `L581TameCofinal`, and asserts nothing about
  whether divergent orbits exist.
- No tier asserted; the L581 row's own tier and pins are untouched.
