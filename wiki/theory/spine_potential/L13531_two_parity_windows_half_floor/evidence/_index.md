---
name: theory/spine_potential/L13531_two_parity_windows_half_floor/evidence
desc: |
  Exact checks for the claim on two windows of parities: the offsets of
  words and of their pieces, the energy of a cylinder at 12 and 15
  letters, the offsets of regular words, the margins of the separation
  and a small case where it fails, the calculus of the rates, the three
  schedules in fractions, and the exponents of the visits. Clauses (b),
  (c) and (d) are asymptotic and cannot be tested.
tags: []
sources: []
created: 2026-12-01T18:08:51Z
updated: 2026-12-01T18:16:43Z
---

# theory/spine_potential/L13531_two_parity_windows_half_floor/evidence

[[theory/spine_potential/L13531_two_parity_windows_half_floor/_index|..]]

[[theory/spine_potential/L13531_two_parity_windows_half_floor/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/spine_potential/L13531_two_parity_windows_half_floor/evidence/main.py

Exit status 0 means every check passed. The schedules are computed in
fractions, rounded on a grid of `10^-12` against the claim, with binary
logarithms taken from ball arithmetic at 400 bits and rounded outwards
on a grid of `10^-15`. Everything else is exact, or in ball arithmetic
where a logarithm enters. The run takes a few seconds. With `--quick`
the energy is computed at 10 letters only and the regular words have
10 letters.

1. **Words.** On every residue modulo `2^10`: the identity
   `2^r T^r(n) = 3^a n + C(w)`, the bijection between residues and
   words, and `T^t(n + 2^t) = T^t(n) + 3^(a_t)`. On 300 pseudo-random
   words of 60 letters cut into five pieces: the offset of the word is
   the sum of the shifted offsets of the pieces.
2. **Clause (a), exactly.** At 12 letters and the tilts 1, `3/2`,
   `8/5`, `33/20` and `17/10`, the energy is at most `D_z^r`, with
   equality at 1. At 15 letters and `z = 3/2` it is `0.9800905166...`
   of the bound, and with `9/4` on the last seven letters
   `0.8538956983...` The energy is computed by an exact product of
   polynomials with integer coefficients.
3. **Regular words.** Every word of 12 letters that is regular at the
   cutoff `11/1000`, `28/1000` or `70/1000` has `C(w) <= r 2^((1+d) r)`.
4. **The separation.** The margins used in the proof of Proposition
   5.2. And a control: with `h = 90`, `r = 9`, `q = 100`, `M = 2^10`,
   `P = 2^91` and `D = 3^9`, the words of the residues 3, 87, 2 and 289
   modulo `2^9` have offsets 269, 121, 350, 143 and bins 385, 694, 444,
   635. The bins are in additive relation and the offsets are not. So
   the conclusion of Lemma 4.1 fails at this size, as an ineffective
   statement allows.
5. **The rates.** The identity `9 (w + 6)^2 - 32 (6w + 4) = (3w - 14)^2`
   and the derivative `p_E` of Lemma 8.1, and the least value of
   `(e t + k r)^2 / t` of Lemma 6.2 for three pairs.
6. **The elementary schedule**, 43 tests, `sigma = 1241/50000`: the
   height falls at each test and ends at `0.4998845034...`; the clock
   ends at `15.9349213417...`
7. **The first schedule with two windows**, 39 stages,
   `sigma = 101/4000`: final height `499462468363/10^12`, clock
   `15616284440138/10^12`.
8. **The second schedule with two windows**, 39 stages `(m, z, D*)`,
   `sigma = 261/10000`: 1,238 inequalities for the long windows and 39
   for the short one, each at both ends; final height
   `499780954249/10^12`, clock `15872135842069/10^12`; the largest
   `1 + gamma` is `5569/5000` and the largest `A + 2B'` is below
   `0.64008`.
9. **The visits.** At `z = 17/10`, `d = 28/1000`, `t = 6309/10000`:
   `t log2 3 < 0.99996`, the exponents `0.9493193` and `0.948789` of
   Lemma 9.1, and `H_2(1/log2 3) = 0.9499555...`

The program was written from the description of the schedules, not from
the programs of the text the claim derives from or of its reading. The
final figures of checks 7 and 8, and the two quotients of check 2 at 15
letters, are those of the reading recorded on the card, to the last
digit.

**What the run cannot show.** Clauses (b), (c) and (d) are asymptotic.
The schedules certify the arithmetic of the proof: that the heights
fall below one half within 16 odd terms per bit. They do not test the
counts. The size from which clauses (c) and (d) hold is not effective,
and check 4 shows that the separation is false at a small size, so no
computation on small cylinders can test it.
