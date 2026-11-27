---
name: research/models_computation/source_sensitive_nonvanishing/selection_limits
title: "Selection limits and the direct separation repair"
desc: "Squarefree classification is refuted; direct geometric separation survives its finite tests but needs a binary-lattice evaluation estimate."
tags: []
sources: []
created: 2026-10-28T22:54:28Z
updated: 2026-10-29T02:16:28Z
---

# Selection limits and the direct separation repair

***

The direct factor-four target is L10900. For a minimum primitive
recurrence F of a binary word, degree h>=1 and B>=4h, it asks

```text
lambda^(B-h)|F(lambda)|>||F||_1, lambda=243/128.
```

It improves a restricted consumer only. It neither assumes nor supplies
low recurrence complexity for every hypothetical integer survivor.

For any monic polynomial all of whose roots have modulus at most one,
H<=2^h and |F(lambda)|>=(lambda-1)^h. This proves the displayed
inequality because lambda^3(lambda-1)>2. Multiplicities cost their
full number of factors. L10897 refutes squarefree classification at
every fixed linear B/h threshold; the weaker classification allowing
multiplicities is open here.

## Exact first tests and failed deductions

The exhaustive test considers 17062 length-2h seeds of minimum degree h,
1<=h<=7. Of these, 1235 extend to 4h binary entries, giving 58 distinct
filters across the degrees. Each passes the exact strict inequality.
Numerical-semigroup examples (8,9), (11,13), (31,37), (61,67) pass at
all three chart ratios. A separate 8000 binomial transformations of
the noncyclotomic degree-five example produce no multiplicity-allowed
classification counterexample; their largest binary length-to-degree
ratio is three. None of these finite counts proves a classification.

The word 010001001010110 has minimum recurrence
F=X^5+X^4-X^2-X-1 and next value two. Thus 3h binary terms do not
force cyclotomy. The sequence
b_n=1_(n=10 mod11)+1_(n=12 mod13) has degree 23 and stays binary
through 142 terms before becoming two. It already has a squarefree
cyclotomic recurrence. A statement about the recurrence's roots is
different from a claim that its extension remains binary forever.

At B=4h, the proved height theorem gives approximately
H<=2^h(3h)^(1/4), but rational evaluation only guarantees
|F(lambda)|>=128^(-h). The resulting exponential rate
3log2(lambda)-8 is negative. It does not prove the proposed separation.

Moreover small Mahler measure without the binary-word constraint cannot
repair that loss. Centered successive reductions modulo p=243 construct
primitive integral degree-h polynomials F_h with

```text
128^h F_h(243/128)=1, max_i |(F_h)_i|<=137,
Mahler(F_h)<=137 sqrt(h+1).
```

At stage i choose the coefficient in [-121,121] to remove the current
remainder modulo 243, then divide that remainder by 243. The final
coefficient is nonzero because the homogeneous value is one, and the
geometric bound with ratio 128/243 gives the stated coefficient bound.
The value one also forces primitivity. Jensen's inequality bounds
Mahler measure by coefficient Euclidean norm. These polynomials fail
the unconditioned factor-four inequality for every h.

They do not refute L10900. Every tested h=1,2,4,8,16,32,64,128 violates
the necessary binary convolution-volume condition det(TT^t)<=(3h+1)^h.
The h=128 log2 determinant is about 4768.30 against the limit 1099.36.
Exhausting binary initial states for h<=8 yields no minimum-degree
binary extension of length 4h. A general theorem converting that
volume constraint into separation remains missing. One root near
lambda charges only constant Mahler measure, which does not close it.

Exact homogeneous division is
128^h F=(128X-243)G+V, with integral G and V=128^h F(lambda).
Filtering a fitted word makes G(S)b obey a new affine recurrence with
deposit -V b. The factor 128^h is a real coefficient price. An original
zero source form remains that same relation after this division; it
does not become a new nonzero form. L9258 bounds one primitive repair,
not every combination of relations.

## Next mathematical link

The live question is a binary convolution-volume bound for evaluation,
or a weighted spanning selector for the high-degree branch of L10901.
The exact adverse polynomials are useful rejection tests: a proposed
argument must use the independent binary shift lattice, not merely
polynomial Mahler height. The all-unit-root argument and finite searches
leave the direct separation proposal unrefuted. The full target remains
open even if that restricted proposal is proved.


## Other source constraints that do not supply selection

The real tail alone allows every binary word delta: set

```text
beta_n=(115/243) sum_(j>=0) delta_(n+j)(128/243)^j in [0,1],
f_n=(106+beta_n)/115.
```

Then243f_n-128f_(n+1)=106+delta_n. Real boundedness by itself therefore
adds no missing word restriction. Matching a periodic rational
approximation to the rational2-adic source gives the already paid
repetition inequality, not a forced-repetition theorem. An
irrational-target subspace theorem cannot simply be applied to that
rational target. This leaves other auxiliary-coordinate arguments open.

For an infinite ordinary source, Y(z)=sum y_j z^j is meromorphic in
the complex unit disc and2-adically analytic in the unit disc.
Infinitely many digit ones give infinitely many odd y_j, so the
available2-adic radius is exactly one. Multiplication by q-pz leaves
the bounded binary numerator. No larger product of continuation radii
is supplied by the endpoint cancellation

```text
q y_0+R(q/p) sum_(j<B) epsilon_j(q/p)^j=q(q/p)^B y_B.
```

A continuation argument requiring a strict radius gain is consequently
unproved here. No continuation theorem is imported, and no general
impossibility for arithmetic real-place or subspace methods is claimed.
