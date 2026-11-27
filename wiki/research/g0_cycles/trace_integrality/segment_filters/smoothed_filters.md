---
name: research/g0_cycles/trace_integrality/segment_filters/smoothed_filters
desc: "Full-determinant localization admits polynomial repairs beyond smooth scalar substitutions."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# research/g0_cycles/trace_integrality/segment_filters/smoothed_filters

***

## General filter certificate, failure of a stronger restriction, and repair

### Proved admission lemma

Let e be any actual positive integer source in the paired-one class
`11 2^t`, t>=2, with b odd, and let W',C' be its rational first-smoothed
forcing and cofactor. The scalar boundary law and cyclic denominators prove

```text
5C' has integer coordinates,
(Y+2)C' = (Y-3)C'+5C' = bW'+5C' has integer coordinates.
```

Let R be the rational localization whose allowed denominators are coprime
to the *full* D. Suppose a polynomial F has coefficients in R and
`F(-2)/5` belongs to R. Then polynomial division at -2 gives

```text
F(Y)=(Y+2)Q(Y)+5h,       Q in R[Y], h in R,
F(Y)C'=Q(Y)((Y+2)C')+h(5C') in R^K.
```

If `V=F(Y)W'` consists of positive powers of two and their cyclic adjacent
exponent differences are positive, normalize one power to one and call the
resulting word v. Its rational states have denominators dividing D by literal
closure, and also have denominators coprime to D by the displayed source
identity. Their denominators are therefore one. Positivity and oddness
follow as before. Full source support is automatic from the polynomial
action on W' and Gamma_1; W' need not be invertible.

This lemma pays the integrality cost *before* target admission. Its missing
input is a useful F: literal powers, positive adjacent letters, nontriviality
and lower original rank. Those requirements have not disappeared.

For coefficients restricted to denominators 2 and 3, the sufficient test
reduces to `F(-2) in 5 Z[1/6]`. The two-tail construction uses Gamma_2, with
`Gamma_2(-2)=5/8`. This is the first universal successful construction in
the restricted tail grammar.

### Universal local filters: exact finite negative test

`evidence/util/local_filters.py` tests F of bounded degree on every finite window of
the intermediate language `(21)^2 2^r`, r>=0. The window automaton has five
states; it includes arbitrary tails and arbitrary concatenations. If a
length-d window has prefix powers `(1,2^{a_0},...,2^{a_0+...+a_{d-1}})`,
its dot product with the coefficient vector is `FW'_i/W'_i`. A full-rank
row basis determines F. Enumerating powers on that basis therefore gives
a complete finite test for the specified height alphabet, with dependent
rows and every adjacent positive-letter condition checked exactly.

Results:

* Tails restricted to r=0,1, degree five and normalized heights {0,1}:
  one absorbing filter, `2 Gamma_2`, as expected.
* Arbitrary tails, degrees 2 through 8, heights {0,1}: no absorbing filter.
* Arbitrary tails, degrees 4 through 7, heights {0,1,2}: no absorbing filter.

The test permits denominators 2 and 3, checks the condition at -2, and
does not assume integrality of an output. It rules out only the finite
degree/height classes stated. It does not rule out larger heights, a
source-dependent polynomial, full-D unit denominators, or a different
source shape. In particular it does not justify an entropy barrier.

### Source-dependent repair: denominator 83 is safe at full D

To test whether the local-filter failure is merely the overly strong
denominator restriction, rebuild every admitted lower two-height repair
of the two retained missing-fifth fixtures. This reproduces 70 legal
profiles and two descending words for E=5, and 1,306 profiles and eighteen
descending words for E=25.

For these two regular intermediate words only, solve exactly in the full
cyclic algebra

```text
F rho_w = rho_v mod (Y^K-2^A).
```

No such inversion is licensed for a singular source; the general lemma
needs only a polynomial solution, not this particular solver.

At E=5 both filters already have coefficients in `Z[1/6]`, and both pass
the condition at -2. For example, the target word `(3,1,2,1,2,1)` has

```text
F = 4/3-Y/3+Y^2/12-Y^3/48+Y^4/192+Y^5/384,
F(-2)=5/2,
target rank=(6,559).
```

At E=25 none of the eighteen unique filters is 6-local: each coefficient
denominator has 6-free part exactly 83. This is an exact failure of the
stronger certificate for those eighteen words, not a failure of full-D
admission. In fact

```text
gcd(83,1856180682775)=1,
```

and every one of the eighteen filters has both its coefficient denominators
and the denominator of `F(-2)/5` coprime to D. Therefore **all eighteen pass
the proved full-D admission lemma**. For the best target,

```text
coefficient common denominator = 616001389461504,
F(-2) = 8035315/6119424,
target rank = (26,1876991080463),
source rank = (26,2186371203503).
```

`evidence/util/source_filters.py` stores every coefficient and word and checks
`FW'=V` and `FC'=H` at every coordinate, all literal rows, original rank,
and the full-D denominator gcd. These checks do not substitute E=25 for D.

The finite test initially finds words by actual changed-forcing admission;
it then verifies an independent sufficient source certificate. It does not
establish a rule that selects such a word for an arbitrary ordinary source.
Nevertheless it is a successful first test of source-dependent, full-D-unit
filters and escapes the exact five-center scalar failure in the scalar absorption test.
