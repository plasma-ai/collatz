---
name: theory/g0_cycles/L1081_integral_sum_half_target_supplier/_refutation
desc: "An integral changing-height sum coordinate alone does not supply an affine literal half target; an exact positive rational word fails the difference lift. Argument and scope."
tags: []
sources: []
created: 2026-10-25T01:09:27Z
updated: 2026-10-25T01:09:27Z
---

# theory/g0_cycles/L1081_integral_sum_half_target_supplier/_refutation

***

Take $w=(1,2,2,2,4,1,1,1,1,1)$, with $t=5,a=8$,
$D=13,M=499$. Its primitive positive rational cycle has numerator
list

```text
41297,62195,46771,35203,26527,5005,7757,11885,18077,27365
```

over 499, so every value exceeds ten. The height sequence is
$(3,3,2,1,0,-3,-3,-2,-1,0)$. The normalized sum is the integer
loop $(163,249,189,143,108)$, with exponents $(1,2,2,2,1)$
and forcing $(9,9,5,3,2)$. Direct substitution verifies the full
loop. The corresponding normalized difference over the first half is

$$
U=(1257,139,-769,-951,-838)/499,
$$

and the second half is its negative. The missing original integer
lift is therefore explicit, not hidden by the integral sum.

There are exactly $\binom74=35$ positive words of length five and
total eight. Their numerators, in composition order, are

```text
211,227,259,323,251,283,347,331,395,491,287,319,383,367,431,
527,439,503,599,743,341,373,437,421,485,581,493,557,653,797,
601,665,761,905,1121.
```

None is divisible by 13. Any affine expression in integer $S_i$
with coefficients whose denominators are prime to 13 has reduced
denominator prime to 13. A literal target at $(t,a)=(5,8)$ has
denominator dividing 13. Equality would force an integer target,
contrary to the complete list. This refutes the statement even with
arbitrary coefficients of either sign and without size bounds.

Scaling the source by 499 gives an actual positive integer $3x+499$
cycle with the displayed numerators. Since $\gcd(499,13)=1$, the
same target list excludes a $3x+499$ half target. Thus a uniform
forcing-equivariant half descent would also fail. This is not a
positive integer $3x+1$ cycle and does not refute a supplier that
uses the full sum, difference and inverse-lift conditions.
