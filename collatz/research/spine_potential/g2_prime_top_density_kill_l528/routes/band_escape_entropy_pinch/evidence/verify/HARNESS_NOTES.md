---
name: research/spine_potential/g2_prime_top_density_kill_l528/routes/band_escape_entropy_pinch/evidence/verify/HARNESS_NOTES
title: Pinch-route verifier harness
desc: |
  How to run the structurally disjoint verification harness
  (verify_band_escape.py) — target-first code-automaton paths, an
  adversarial de Bruijn prefix with exact-integer band recovery,
  and independent series enclosures of h0 and c* — and the
  catalog of inputs that make each leg fail, from the de Bruijn
  count mutation to the collapsed h0 interval.
tags: []
sources: []
created: 2026-08-05T00:00:00Z
updated: 2026-09-05T00:54:50Z
---

# Pinch-route verifier harness

Run from the repository root (stdlib only, exact `int`/`Fraction`
arithmetic; the full run takes about 90 seconds):

```sh
python3 collatz/research/spine_potential/g2_prime_top_density_kill_l528/routes/band_escape_entropy_pinch/evidence/verify/verify_band_escape.py \
  --debruijn-order 12 --parser-max-factor 24 --recovery-steps 12000
```

Exit 0 with the printed JSON verdict `REFUTATION_WITNESS_CONFIRMED` is the
record; a failing leg exits nonzero and prints its exact refuting input.

## Structural disjointness

This leg is structurally disjoint from the route's author evidence. The
author generates one source depth word forward and slices its encoded
T-word. This leg instead:

1. enumerates target-bit paths in the three-state automaton for the code
   `1 -> 10`, `2 -> 110`, proving the four-boundary-letter constant without
   enumerating source words;
2. uses a binary de Bruijn word as an adversarial finite depth prefix, then
   appends the exact-integer `c = 2` threshold rule; and
3. re-encloses `h0` and `c*` with the exact positive series
   `-log(1-z) = sum(z^k/k)` after power-of-two range reduction, rather than
   the author leg's atanh series.

## The counterexample the harness carries

An eventually band-locked word may have an arbitrary finite prefix. For
every `m`, choose an order-`m` de Bruijn prefix: it contains all depth
factors of length `m`, and the `binomial(m, floor(m/2))` words with exactly
`floor(m/2)` depth-two letters encode to distinct T-factors of the common
length `2m + floor(m/2)`, all before the eventual band start. Thus ramp
factors are not `O_c(N)` uniformly over all words at fixed `c = 2`.

Every finite prefix has an eventually band-locked continuation. With
`rho_j = (log_2 3 − 1)D_j − j` and `tau_j = 2 log_2(j+2)`, the exact
threshold rule chooses depth two when `rho_j < tau_j` and depth one
otherwise. Below the target, the error rises by
`log_2(9/8) − (tau_{j+1} − tau_j)`; above it, the error falls by
`log_2(4/3) + (tau_{j+1} − tau_j)`. The first increments are eventually
positive with divergent sum, the second are bounded away from zero, and
both crossing overshoots are eventually less than one, so the rule reaches
and thereafter stays in the strict unit band. The harness supplies a long
exact-integer finite certificate; this paragraph supplies the infinite
argument.

The repair is local and preserves the route's entropy conclusion: replace
`O_c(N)` for ramp factors by `O_{c,J}(N)` (or per-word `O_w(N)`) and carry
the band-start inventory in the displayed counting bound.

## Inputs that make legs fail

```sh
# Exact de Bruijn-count mutation: exits nonzero.
python3 collatz/research/spine_potential/g2_prime_top_density_kill_l528/routes/band_escape_entropy_pinch/evidence/verify/verify_band_escape.py \
  --debruijn-order 12 --expected-debruijn-count 4095

# Three-letter parser mutation: exits nonzero on an exact boundary-four path.
python3 collatz/research/spine_potential/g2_prime_top_density_kill_l528/routes/band_escape_entropy_pinch/evidence/verify/verify_band_escape.py \
  --claimed-boundary-max 3

# Certified-interval mutation: exits nonzero when the h0 upper endpoint is
# collapsed onto the registered lower endpoint.
python3 collatz/research/spine_potential/g2_prime_top_density_kill_l528/routes/band_escape_entropy_pinch/evidence/verify/verify_band_escape.py \
  --h0-upper-numerator 3208518

# Recovery mutation: exits nonzero because this exact adversarial prefix has
# no certified tail within 1000 appended anchors.
python3 collatz/research/spine_potential/g2_prime_top_density_kill_l528/routes/band_escape_entropy_pinch/evidence/verify/verify_band_escape.py \
  --recovery-steps 1000
```

File names. The verifier's legs retained under `evidence/verify/` keep the
checks they had when frozen and are filed under names that say what they check:
`verify_lot1.py` as `verify_band_escape.py`. This is path maintenance only,
recorded in Git; no check, datum or verdict was edited.
