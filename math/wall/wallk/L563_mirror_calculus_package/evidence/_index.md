---
name: wall/wallk/L563_mirror_calculus_package/evidence
desc: |
  Machine evidence for L563: the follower class brute-forced over
  every odd residue, both signs; the SI identity, Q_w >= 0, the
  telescope, tight bound and exact epsilon window to tau = 7 over
  letters 1..6; the LD tail at every threshold to tau = 16; the
  general-c_0 letterwise enablers, epsilon windows and both tails
  with the wider-alphabet witness family; exact departure class
  counts plus the mod-32 refinement failures; and the rational Gibbs
  certificate with its integer log2(3) audit.
tags: []
sources: []
created: 2026-07-27T12:31:08Z
updated: 2026-07-28T10:09:56Z
---

# wall/wallk/L563_mirror_calculus_package/evidence

[[wall/wallk/L563_mirror_calculus_package/_index|..]]

[[wall/wallk/L563_mirror_calculus_package/evidence/main.py|main.py]]: exact
integer and `Fraction` arithmetic throughout, standard library only. No
floating point enters any assertion; the only floats are in the exploratory
print of clause (f)'s saddle and in separating the sum from the product reading
of the `eps` split.

***

- **Follower class.** For every word to `tau = 4` over letters `1..3`, both
  signs, the check enumerates **every** odd residue in `[1, 2^(A+1))` and walks
  the exact valuations, confirming that exactly one residue follows the word,
  that it equals the closed form, that the endpoint identity holds, and — by
  testing every smaller odd start — that it is the least positive follower
  **over the integers**, not merely within one modulus.
- **SI.** On every word to `tau = 7` over letters `1..6`: the shifted identity,
  `Q_w >= 0`, the term-sum form, the telescope (T) as an exact rational
  identity, and, on the prefix drift-subcritical words, both
  `Q_w <= 2 tau 3^tau` and the epsilon window in its logarithm-free form
  `3^tau(r+1) + Q <= 2(tau+1) 3^tau r`. The run prints the worst observed
  `Q_w/(tau 3^tau)`, which is exactly 2 — the bound is attained.
- **The epsilon split.** The exact rational identity
  `2^(eps) = (3^tau(r+1) + Q)/(3^tau r)` is confirmed on every word, and the
  competing product-of-logarithms reading is shown to fail on every nontrivial
  case, so the claim's `+` is not a convention choice.
- **EP.** On every binary word to `tau = 12`: `gamma_w` is a unit, the
  follower's endpoint lands in it, and peeling the last letter reconstructs
  the word — exhaustively. The collision `gamma_(1) = gamma_(3) = 2` is
  exhibited, and `w -> (gamma_w, excess pattern)` is checked injective on all
  21,844 words to `tau = 7` over letters `1..4`.
- **LD.** For every threshold `T` and every `tau <= 16`, the count of
  prefix-subcritical binary words with `delta_2 >= T` is compared against the
  claim's own right-hand side; the run prints the tightest case.
- **General-`c_0` tails.** For `c_0 in {2, 3, 4}`: the letterwise enablers
  `Q_w <= tau 2^(c_0) 3^tau` (all words to `tau = 6` over letters `1..6`) and
  `Q_w <= tau 2^(c_0-1) 3^tau` (binary words to `tau = 16`), both epsilon
  windows in their logarithm-free forms, the binary tail at every threshold,
  and — for `c_0 in {2, 3}`, grouped by total excess `E` — the excess-weighted
  tail against `(1 + 2^(tau log2 3 + eps_X - T)) binom(tau+E-1, tau-1)` for
  every `T` and every `E`. The witness family `(c_0 + 1)`, `c_0 in {3..8}`, is
  checked to be subcritical and to violate the binary-strength enabler, `(4)`
  with `Q_w = 14 > 12` at `c_0 = 3` in particular.
- **NK.** Departure-class counts over a plain arithmetic interval of entries
  `x == 3 (mod 8)` below `2^20`, giving the exact tail `4 * 2^(-3j)` for
  `j <= 4` and exactly `(4,1,1,1)` at every `k <= 3`. Then the same counts on
  the four refinements modulo 32, which print the failure: pure `L` on
  `x == 11 (mod 32)` and no `L` at all on `x == 27 (mod 32)`.
- **Stem closed forms.** `c(2^tau) = c(2^(tau-1)1) = 4^tau - 3^tau` and the two
  off-stem representatives `1 + 3^tau`, `2 + 2*3^tau`, for every `tau < 40` —
  the shared interface with L564.
- **Gibbs certificate.** `ln 2` and `ln(3/2)` from positive-term series with
  explicit tail bounds, `log2 3` coarsened to a denominator small enough for the
  printed integer audit `2^1584963 >= 3^1000000`, then `2^x` bounded by the
  exponential series with a Lagrange remainder, all composed with directed
  rounding so the reported `Z` is a genuine upper bound. The run prints the
  witness `lambda`, the exact rational `Z`, and the fact that `theta = 0.35919`
  admits no certificate.

`--quick` runs the same legs on shortened SI, EP, LD, and general-`c_0` grids
(~25 s); the full mode runs the grids above (~30 s). Both print every number
the claim states.
