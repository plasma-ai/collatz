---
name: theory/models_computation/L9657_bounded_crude_supplier_counterexample/_proof
desc: "Complete source data, compressed exhaustive coverage, and a surviving literal residual."
tags: []
sources: []
created: 2026-10-28T17:15:00Z
updated: 2026-10-28T17:15:00Z
---

# theory/models_computation/L9657_bounded_crude_supplier_counterexample/_proof

***

## Source and certificate conventions

For a positive exponent word e of length K and weight A, put
D=2^A-3^K>0 and

    rho_0 = sum_(j=0)^(K-1) 3^(K-1-j) 2^(e_0+...+e_(j-1)).

Recover every rotation by 2^e_i rho_(i+1)=3 rho_i+D. The full list a
contains x_i=rho_i/D and q_s=(x_s+1)/2^k_s at every maximal block start s;
k_s counts its consecutive exponent-one edges plus its final edge. Each
full numerator n_i=D a_i is odd. Here D is prime to six. For a nonzero
literal form F=v.a, define

    M(F)=2^v_2(F) 3^v_3(F),
    sigma(F)=|F|/M(F),
    C(v)=sum_i |v_i| a_i / M(F).

A crude certificate means C(v)<1. It suffices for sigma(F)<1, but is
strictly stronger. Pair differences have even coefficient sum; odd-sum
forms have odd original numerator and cannot be zero.

## Exact finite counterexample

The complete input is the [971-letter exponent word](../../../research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/evidence/assets/mountain_word.json).
It is reconstructed by the formula above, without reduced denominators
or separately chosen congruences. The exact replay checks

    K=971, A=1539, D=2^1539-3^971>0, gcd(D,rho_0)=1,
    4A<7K, 409 maximal blocks, 1380 full coordinates,
    min x_i>2033, min q_s>6, and primitivity.

It exhausts all 951510 unordered pair differences. None is zero; their
minimum sigma exceeds two. It also decides every odd-sum vector with
support at most three and nonzero coefficients in {-2,-1,1,2}. There are

    n+2n(n-1)+16 binom(n,3)=6996771580

such vectors up to overall sign, for n=1380. Every one has C(v)>=1.
These are exact integer comparisons. Decimal minima, when displayed by
exploratory calculations, are not the criterion for acceptance.

The decision uses a compressed exhaustion rather than visiting seven
billion triples. Singletons and support-two forms are direct. Every
remaining pattern, up to overall sign and permutation, has a coefficient
+1 and two coefficients either both of magnitude one or both of magnitude
two. At depth b, enumerate the latter signed pair and ask for a distinct
third coordinate with the required residue modulo 3^b. Retain the three
cheapest indices of each residue. At most two indices are forbidden, so a
valid third coordinate can always be replaced by a no-more-expensive
retained one. Positivity permits discarding coordinates or pairs whose
cost already cannot fit below D*3^b.

Depths begin at one: all coordinates exceed one, so depth zero cannot
give a crude certificate. Stop after the first b with D*3^b>5 max_i n_i.
Every tested form has total positive numerator cost at most 5 max_i n_i.
A success at larger valuation would therefore already be detected at the
stopping depth. The depth cap for this source is 103; the implementation
visits 282312896 signed residue-pair cases and finds no certificate.
This proves coverage of the specified finite family. It does not bound
any larger coefficient class.

## Surviving norm and literal compilation

The same unchanged list has

    F=q_970-x_11+x_968=N/D<0,
    v_2(N)=0, v_3(N)=3, s=|N|/27, 0<s<D.

The exact replay reconstructs N from the word. Its crude ratio exceeds
1600, although sigma(F)=s/D<1. This is why the crude obstruction does not
refute the combined pair-or-odd-triple norm supplier.

Orient c so c.a=-F=27s/D. At any actual exponent-one edge h the literal
vector u=-3 E_h+2 E_(h+1) has image one. Let m be the centered inverse of
27 modulo D and k=(27m-1)/D. Then

    v=(1+ks)u-mc,
    v.a=(D-s)/D in (0,1).

The source numerators are odd, so the displayed even numerator D-s
implies that v has even coefficient sum. Its mass is at most
5|1+ks|+3|m|, its height is at most 3|1+ks|+|m|, and its support is at
most five. Exact reconstruction gives support five, mass below 2^1531
and height below 2^1530. No cached coefficient vector is a premise.

## Controls and scope

The [[research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/evidence/_index|full replay]] also compares the bucket decision with direct
enumeration on all positive words of length at most four with exponents
in {1,2,3}, and tests the four complete native 3x-1/5x+1 cycles and
terminal repetitions. Native coordinates are positive odd integers, so
every nonzero native {2,p} norm, and hence every crude ratio, is at least
one. Exact zeros are kept separate.

The displayed source is nonintegral. This is a counterexample to a
proposed rational-source supplier; it neither supplies a residual on an
ordinary integral source nor refutes cycle exclusion.
