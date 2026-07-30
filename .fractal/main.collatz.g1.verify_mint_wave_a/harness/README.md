# L591 independent verification harness

This directory preserves the verifier-written legs for the pinned L591 audit.
Both legs use exact integers and `fractions.Fraction` only for every decisive
comparison. Decimal-looking output is derived by integer scaling of certified
rational intervals; no binary floating-point value participates in a verdict.
Every capped enclosure routine raises if its cap is insufficient.

Run from this node directory:

```sh
python3 harness/l591_source_constants.py
python3 harness/l591_source_constants.py --mutate height_factor2
python3 harness/l591_interface_stress.py
python3 harness/l591_interface_stress.py --mutate fake_cap10
```

The first and third commands must exit 0. The mutation commands must exit
nonzero.

## Structural disjointness

The author's pinned `evidence/main.py` obtains logarithm enclosures by the
forward atanh series and checks demanded valuations by forward enumeration of
rectangular `(b,m)` boxes. The verifier's source-constant leg instead inverts a
certified Taylor enclosure for `exp(x)` by rational bisection and recomposes
the source specializations backward from their branch conditions. Its
logarithm direction and analytic primitive therefore do not share the author's
atanh-series truncation or forward-evaluation bug classes.

The verifier's interface-stress leg does not scan exponents. It starts from a
target congruence and lifts an exponent one 2-adic bit at a time, then certifies
the resulting valuation with capped modular arithmetic. Thus it is also
disjoint from the author's forward `(b,m)` enumeration.

Both legs include the standing boundary family
`2^N - 1, 2^N - 3, 2^N - 5` for `N in {50,100,500}`.

## Inputs that make the legs fail

- `l591_source_constants.py --mutate height_factor2` replaces the safe
  `A_1 A_2 A_3 < 4H` absorption by the false factor-2 version. The first
  named failing boundary input is `2^50 - 1`.
- `l591_interface_stress.py --mutate fake_cap10` replaces the certified lower
  floor for the right side of (I.3) by the false cap 10. The backward lift at
  `m = 2^50 - 5` constructs an exponent with valuation greater than 10, so the
  leg goes red.

The printed green and deliberately red runs are preserved in `logs/`.
