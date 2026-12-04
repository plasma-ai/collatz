---
name: research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/mixed_drop/normalized_gaps/closing_reduction
desc: "Quadratic closing dependence, paid nonconstant cases and the remaining constant branch."
tags: []
sources: []
created: 2026-10-28T11:08:15Z
updated: 2026-10-28T11:08:15Z
---

# research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/mixed_drop/normalized_gaps/closing_reduction

***

Fixing the two endpoint clusters' types and permutations leaves independent
fair exterior type bits. Their number is M-O(L); k=k_fixed+2T remains
binomial. **This conditioning interface is proved.** The finite eight-bit
test gives k=100,102,...,116 with counts

```text
1,8,28,56,70,56,28,8,1.
```

However, the actual canonical coefficients depend on k. A triangle of heights
B,B+d,B+d+m, with Q'=2^m and g0=2^gcd(m,d)-1, has coefficients

```text
(Q'-1, 1-2^d Q', (2^d-1)Q')/g0.
```

If the first two states have local multiplier M, its lower slope is
[Q'(1-2^d M)+(M-1)]/g0. The upper coefficient is Q'(2^d-1)/g0.
For M=3/2,d=1 their ratio is 2Q'/(1-4Q'), of height m+O(1),
although both clusters are local. Unit normalization does not remove this
ratio height. A locality bound for the rational coefficient height is
therefore not automatic. The finite actual BOD recipes (4,16,304) and
(4,16,305) have coefficient bit lengths97..113 as k varies100..116,
with small actual normalizers; the combined slope-ratio heights are 116..136.
These examples test the coefficient assertion, not a quiet-only exclusion.

Thus W1's proposed `Q*s2 + fixed constant` argument is **unproved as an
argument for the actual family**. Fixing all displayed integer coefficients
would in general condition on or enumerate the closing parameter itself.

### Repair: retain the complete closing polynomial

Restrict first to both forms nonaligned, using the logarithmic truncation event. Suppose every active
label lies in the first or last L=O(log K) rows. Fix their local words,
proposed height offsets, units and primitive-divisor branches, leaving
realization in the event. For Q=2^k,

```text
x_i = mu_i*x0+b_i              in the initial cluster,
x_i = Q*v_i*x0+a_i             in the terminal cluster.
```

All coefficients on the right depend only on the fixed endpoint words and
have O(L) bits. The normalized gap has the exact representation

```text
Z = A(Q)*x0+B(Q),  deg A<=2, deg B<=1.                 (WP)
```

After removing formal common Q factors and pair reductions, each genuine
crossing canonical coefficient has degree at most one. Its actual gcd has
the form of the dyadic common factor times 2^g-1; the same-side height gap
bounds g by O(L). There are only O(L) divisor-exponent choices, and all
remaining rational polynomial coefficients have height
O(L+s1+s2+t1+t2). On the logarithmic truncation event this is O(log K).
Fallback and pair cases have constant primitive coefficients. The preceding
state identities prove (WP) without discarding any affine constants.

The first test checks 2024 original forms and 2000 actual normalized gap
identities on the retained word, with zero failures. Coefficient heights
in this radius-12 test are at most59 bits. **The polynomial identity and
local coefficient accounting are proved at author standing.**

This yields two paid cases:

* If deg A>=1, Q>=2^k0 is exponentially large in K whereas the coefficients
  and their reciprocal lower bounds are polynomial in K. Thus
  |A(Q)|>=Q/(K^C) eventually. In the first small fixed fraction of K
  complete blocks after the initial cluster, nu_B loses at most
  2^((log2(81/16))*number_of_blocks+O(L)). Choose that fraction smaller than
  the k0 growth margin. On the usual type event, linearly many free blocks
  therefore have |A(Q)*dx0/dc_B|>28/25. BRL-3 pays this case exponentially.
* If A=A0 and B=B1Q+B0 with B1!=0, closeness either is impossible (A0=0)
  or forces Q comparable to (A0/B1)*x0. Since
  x0 in [1/(6(1-rho)),64/(1-rho)] and all nonzero coefficient ratios are
  between K^-C and K^C, k lies in an interval of O(log K) integers fixed by
  the exposed recipe and rho. Exterior type entropy pays that event by
  O(log K/sqrt(K)). There are only polylogarithmically many endpoint
  label, relative-height, unit and divisor-exponent recipes. Local words
  are conditioned on and averaged, not separately enumerated.

These deductions **pay the stated nonaligned short-wrap cases**. They do
not pay a degree-zero A,B branch. If A0=0, the alias-spacing argument excludes a distinct
close actual gap. If A0!=0, the residual is

```text
Z=A0*x0+B0.                                          (EA)
```

This is **GAP EA**, a growing endpoint-affine family. A projection to an
original member needs an argument; the endpoint return classification supplies one for a
substantial crossing-triangle class.

The branch is real. Exhaustive grouping by the higher polynomial
coefficients in the 2024-form test gives 718 equal-norm comparisons,
5880 nonzero residuals supported only at low labels, and 32 nonzero
residuals whose upper labels survive. For example the normalized forms on
(0,302,304) and (4,303,305) in the regenerated
`evidence/output/closing_polynomial.json` give

```text
Z=(5*x0-11)/256.
```

Their highest labels differ. The tested gap is larger than two, so this
shows the branch exists, not a counterexample to B-G. In fact it equals
(x1-x4)/12: the positive shift11/5 is a pulled-back fixed point of the
short word from row 1 to row 4. Treating that shift as an obstruction to
ordinary-pair projection is false. A second example gives
-(119*x0+455)/1024 and also has an ordinary-pair projection.

Full polynomial elimination pays its stated nonconstant cases. For the
constant branch, [[theory/g0_cycles/L8602_endpoint_return_classification/_index|L8602
classifies genuine crossings involving two upper labels]] by actual-unit
synchronization. The two-lower/two-lower affine transport identity and reduced
presentations remain open. A direct growing-family tail would still need to
handle coefficient heights O(L+content), while b0 is only known to be at
least log2 K-O(1); fixed-size local tails do not automatically do so. Any
projection must retain the actual units and avoid recounting the same
residual across its presentations.
