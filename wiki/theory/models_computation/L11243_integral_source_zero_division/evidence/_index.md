---
name: theory/models_computation/L11243_integral_source_zero_division/evidence
title: "Exact universal division and nonvanishing tests"
desc: "Forty integral divisions, native and fixed-source zero witnesses, 6793 finite root guards, ten adjacent products and 3057 recurrence continuations."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T21:10:45Z
---

# Exact universal division and nonvanishing tests

[[theory/models_computation/L11243_integral_source_zero_division/_index|..]]

[[theory/models_computation/L11243_integral_source_zero_division/evidence/main.py|main.py]]: ...

***

Run
`uv run --no-sync python wiki/theory/models_computation/L11243_integral_source_zero_division/evidence/main.py`.
Expected runtime is under three minutes, single-threaded. All deductions
use integer and rational arithmetic through Python and python-flint.
The entry point uses `tools.Checker` and explicit inner exceptions,
including with assertions disabled. There is no quick mode.

The polynomial bound in
[[theory/models_computation/L11243_integral_source_zero_division/_index|L11243]]
has an algebraic and pigeonhole proof; these finite checks neither
replace that proof nor establish the open actual-source guard.

- Forty nonzero universal-zero rows at J=4,8,12,16 are divided,
  integrally reconstructed and checked for every contact, triple
  contraction, complete native source identity, original content and
  primitive precision. All forty lose leading cancellation. The
  six native input words are held by
  [[theory/models_computation/L11242_lift_index_and_useful_quotient/evidence/_index|the exact lift evidence]]
  and are read by repository-relative path.
- `assets/native_zero.json` contains the complete J=2 counterexample,
  including the supplied quadratic, all endpoints and its primitive
  original polynomial. The checker uses that retained row; it does
  not substitute a newly discovered lattice basis vector.
- `assets/short_images.json` holds six short native quadratic images
  at J=4,8,12,16,24,32 and five ceiling-3/2 images at J=4,8,16,32,64.
  It retains every coefficient and endpoint. The four ceiling rows
  with J>=8 have nonzero source polynomials but vanish at the same
  ordinary source 7. The native rows are useful at differing finite
  originals. Their displayed norms are recomputed, not read as success.
- Every Hankel-invertible binary word of length 3J+1 at J=1,2,3,4
  is tested: respectively 8,76,624,5744 words. A further 341 guarded
  words arise from 100 draws at each J=5,6,8,12 with seed 1124217,
  rejecting singular Hankel blocks. Each entire divided-image lattice
  is computed and its degree-at-most-two polynomial gcd is tested for
  a positive real root by exact coefficient signs and discriminant.
  None occurs in this domain. At J=4 the ranks are one on 18 words,
  two on 691 and three on 5035; this disproves a universal rank-three
  requirement but proves no infinite root exclusion.
- Ten adjacent products, on the six retained native words and the
  periodic words (0^J 1) at J=4,8,12,16, verify the exact quotient
  identity, contacts and divisibility by the full image gcd.
- The targeted recurrence probe enumerates every binary prefix of
  length 2J+2 at J=3,...,7 with invertible H_J. It solves its rational
  order-J+1 continuation and keeps those remaining binary through
  3J+1. The surviving counts are 46,152,296,828,1735. All 3057 next
  recurrence B-polynomials have no positive source root. This does
  not test every possible A-candidate or arbitrary long binary word.

The fixtures were obtained by exact integer-kernel reduction; their
accepted rows, rather than an implementation-dependent reduction choice,
are the retained witnesses. `util/images.py` also keeps the constructive
short-row experiment as a callable function. No private path, search
output or cached pass is required. These checks confer author standing
only and supply no fixed infinite native source.
