---
name: research/spine_potential/late_source_green/terminal_prefixes/price_barriers
desc: "Fixed-word residue geometry survives, but homogeneous and capped upper prices leave the signed future unpaid."
tags: []
sources: []
created: 2026-10-29T15:01:32Z
updated: 2026-10-29T15:01:32Z
---

# research/spine_potential/late_source_green/terminal_prefixes/price_barriers

***

Use the forward Green notation and source classes from
[[research/spine_potential/late_source_green/class_coarsening/definitions|the guarded transfer definitions]].
The estimates here constrain specified comparison norms, not the actual
uniform Green bound or L529.

## Geometry and rounding

On a fixed length-h parity word with o odd symbols,
T^h(x)=(3^o x+c)/2^h. Inputs congruent modulo 3^j have outputs congruent
modulo 3^(j+o), provided they realize that same word. There is no global
3-adic contraction without the word guard: inputs 2,5 differ by 3, but
their images 1,8 differ by 7. At N=615,h=12, the selected A_1 set has
77 originals realizing 77 distinct words; the stronger terminal congruences
therefore already describe singletons in this finite instance.

CRT supplies full-period counts plus a remainder on arbitrary intervals.
It does not supply exact equal frequencies there: A_1(615) has its two
possible length-2 words occurring 38 and 39 times. Any statistical use of
the image residue must pay this remainder and retain the original sources.

## Homogeneous upper-price test

Suppose fixed positive class budgets price a residue ball at scale N and
depth j by beta_X N rho^(-j). Ignore caps and endpoint rounding in the
favorable direction. Put r=a/2 and z=3b/(2rho). The optimistic R_M row has
coefficient r z^M, so the homogeneous R row uses S=z/(1-z). The E2 and C
rows require

```text
beta_E2 >= r(beta_C+beta_R),
beta_C  >= r(beta_E2+beta_R),
beta_C  >= r/(1-r) beta_R.
```

Thus beta_R>=r S(beta_C+beta_R) requires r+z<=1. A strict closure needs

```text
rho > (3b/2)/(1-a/2) = 2.864321880108484... .
```

For rho<=3^(3/4), r+z>=1.148685865...>1. The sign is already certified
by a>.8408, b>1.1066 and 3^(3/4)<2.28. This rejects that fixed-budget
closure. Retuning rho to 2.9 repairs this coefficient but leaves the
[[theory/spine_potential/L11992_capped_residue_price_barrier/_index|capped moving-atom obstruction]].
Signed comparisons or nonhomogeneous class budgets are outside this test.

## The actual profile is still open

A candidate actual profile is

```text
max_r sum_(x in B_K, x=r mod 3^j) g(x) <= C 2^K rho^(-j),
0<=j<=floor(theta K log_3 2).
```

Its j=0 clause is already a sufficient unweighted band bound for the
[[research/spine_potential/late_source_green/terminal_prefixes/_index|conditional argument]].
Neither the geometric identity nor a finite passing profile constructs its
uniform C. From g(2^(K+1)-1)>=b^(K+1), its elementary necessary restriction
is theta log_3 rho<=1-log_2 b. This is a parameter-dependent restriction,
not a universal numerical cap on theta.

The
[[research/spine_potential/late_source_green/terminal_prefixes/finite_tests|finite profile panel]]
does not refute this actual statement. Its difficulty remains in proving a
uniform arithmetic input that goes beyond the upper-price cone. A finite
list cannot decide an assertion with an unspecified constant C.

Finally, a positive signed terminal coefficient can be arbitrarily small
in a relaxation because of source/comparator cancellation. A charge estimate
does not force every positive endpoint below a fixed size cutoff without
a lower bound on its coefficient. A costly immediate R boundary likewise
does not prohibit a later signed certificate. The exact support inequality
retains both quantities.
