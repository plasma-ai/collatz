---
name: theory/models_computation/L11238_adjacent_convergent_tower_price/evidence
title: "Exact adjacent-convergent source prices"
desc: "Four complete sign prefixes test contacts and large degree jumps; 42 transported forms retain all ordinary endpoints, denominators and primitive contents."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T13:59:14Z
---

# Exact adjacent-convergent source prices

[[theory/models_computation/L11238_adjacent_convergent_tower_price/_index|..]]

[[theory/models_computation/L11238_adjacent_convergent_tower_price/evidence/main.py|main.py]]: ...

***

From the repository root run
`uv run --no-sync python wiki/theory/models_computation/L11238_adjacent_convergent_tower_price/evidence/main.py`.
The same command with `python -O` checks every predicate. Runtime is
under a second in the prepared environment; dependencies are the shared
tools package and python-flint already pinned by the project.

The exact inputs in `assets/tails.json` are finite prefixes of the
Thue--Morse and Fibonacci sign sequences, a specified random sign word,
and an eighty-letter constant prefix followed by a change and a specified
random suffix. They are construction fixtures, not infinite ordinary
sources. Polynomial Euclidean arithmetic over Q computes their formal
convergents, retaining only contacts strictly inside the supplied word.

The checker tests 241 contacts and primitive coefficient bounds, with
adjacent monomial determinants whenever both pairs are retained. The
large jumps include degrees 1 to 80 and 89 to 143. Seven selected word
horizons, each at three ordinary source lifts, provide 42 transported
forms. Every native endpoint, actual polynomial denominator degree,
full affine gcd, binary precision and magnitude is checked. Positive
and negative lifts and empty and nonempty prefixes are included.
The four complete cycle controls, including their exact odd counts and
expansion signs, are replayed as well.

Every tested transported value is nonzero. Thus these examples do not
populate the conditional zero-convergent branch of the proof. That
branch, the general useful-pair selection and the infinite tower
conclusion rely on the written proof, not a finite enumeration. No
success here supplies native tower acquisition or independent standing.
