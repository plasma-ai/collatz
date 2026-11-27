---
name: theory/models_computation/L11203_finite_odd_saturation_lifts/_proof
title: "Proof: Finite complete odd-saturation lifts and their contact"
desc: "Twelve corrected images yield thirty-six fully reconstructed primitive pairs; right-pivot indices overstate source contact."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Proof: Finite complete odd-saturation lifts and their contact

***

The shared `assets/odd_saturation.json` contains twelve cases, exactly
n=2,4,6,8 times the actual left image, profile left image and actual
right image. Each retains three raw integer pairs and their exact
primitive prices, not a discovery log. The checker reads the complete
even-kernel bases retained with L11200. It checks every even row and
compares the free-coordinate index with a reconstructed saturated
integral kernel, so the input basis is complete.

For every input vector it reconstructs the rational correction, checks
every full row, and evaluates both original coefficients from complete
heads. It recomputes the common denominator, whole coordinate content,
image HNF and HNF transformation. The retained two raw rows lie in
the odd saturation, have determinant of magnitude 2^kappa and satisfy

```text
||u||^2<=||v||^2, 2|<u,v>|<=||u||^2.
```

These are exact Gauss certificates; no large reduction search is rerun.
The third vector is one of u,v,u+v,u-v with the ternary guard. The
checker also verifies the squared coefficient bound
3||w||_infinity^2||u||^2<=16*2^(2kappa).

Each raw vector is expressed in the image HNF with an odd denominator
d dividing the odd part of its determinant. The HNF transformation
lifts d times that vector to an explicit combination of the corrected
input vectors. The full preimage is scaled to have exactly this pair,
then cleared and primitively normalized as a coefficient vector. Every
full row is checked again; its entire original pair is evaluated,
cleared and divided by its entire individual gcd. The resulting pair
must equal the retained primitive raw vector and every retained price.
Its dyadic value is resolved before a rigorously bounded omitted tail.
The ordinary conductor bound and the possibly stronger intrinsic source
contact bound are checked separately.

For the right pivots the center rho from the normalized HNF has
v2(xi+rho)=sigma<kappa. This proves the stated counterexamples to an
index-only precision claim. The left image satisfies sigma=kappa, in
accord with the universal theorem. The actual-source pairs with |a|>1
cannot have an integer root: aM+b=0 and gcd(a,b)=1 would force |a|=1.
The ternary pairs have their independent nonvanishing guard.

The fixed-1895 source is the same ordinary integer at every horizon.
Its zero direction has no useful margin; every nonzero value obeys
|1895a+b|>=2^v2(1895a+b). Margin 10 does not pay log2(1896).
The separate native-control leg reconstructs the odd cycles

```text
3x-1: (5,7), (17,25,37,55,41,61,91),
5x+1: (13,33,83), (17,43,27).
```

For each cycle original M and kappa=64,128,256, the generic lattice
L_kappa(M) yields a ternary-guarded primitive pair with coefficient
margin respectively 2,4,3,4, all below log2(M+1). It checks each
nonzero integer value directly. These tests do not represent a native
cycle by the complete quadratic Thue source, a transfer still unproved.
