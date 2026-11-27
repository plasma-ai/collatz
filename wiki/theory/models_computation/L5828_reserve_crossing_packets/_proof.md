---
name: theory/models_computation/L5828_reserve_crossing_packets/_proof
desc: "Exact rare ternary guards, literal capture formulas, and complete slope exclusions against saturated continuations."
tags: []
sources: []
created: 2026-10-27T12:45:00Z
updated: 2026-10-27T12:45:00Z
---

# theory/models_computation/L5828_reserve_crossing_packets/_proof

***

Use the literal index map and left-to-right inverses. The packet identity
gives x=q*9^r-3 from the unchanged original n=q*8^r-3.

## Actual crossings

For q=12, after (UV)^(r-2) write Z+3=3^5*u with
$u=4\,8^{r-2}$. The guarded negative-shadow word G=PVPPUVVV has
a=5,b=12 and G(-3)=-41. Its actual endpoint plus one is
$2^{12}u-40$. For r=816 mod1458,

$$u=346\pmod{6561},\qquad 3^8\mid 2^{12}u-40.$$

Hence V^8 is legal on the actual endpoint, and direct composition yields

$$m=\frac{16384n-1251}{19683}<n.$$

The first extra V is not legal at the shadow -41, whose residue is 1 mod3.
It is legal at the actual integer because of its unit. No extension of
shadow transfer beyond its reserve is being used.

For q=60, after (UV)^(r-5) write Z+3=3^11*u with
$u=20\,8^{r-5}$. The guarded head G=PVVPUPVUUVUVVU has a=11,b=22
and G(-3)=-60. For r=147 mod13122,

$$u=53678\pmod{59049},\qquad 3^{10}\mid2^{22}u-59.$$

Thus the actual V^10 tail is legal and gives

$$m=\frac{131072n+34821}{177147}<n.$$

Both heads are fully shadow-guarded through their stated division counts.
Their actual tail guards and endpoint formulas give positive integer
ancestors of x, so S iterated from m returns to the same x. The total
division counts are K+8 and K+10 respectively. The exponent progressions
are checked by modular exponentiation of the base exponent and the period.
Equivalently, 8 has order $2\,3^{e-2}$ modulo $3^e$ for e>=2, and its
image consists of units congruent to +1 or -1 modulo 9.

## Complete finite slope exclusions

Full (UV)^r saturation returns to n. The remaining budgets are 9 and 11.
The two classes respectively give

```text
n=7380 mod19683,    mu=16384/19683, budget 9;
n=84420 mod177147,  mu=131072/177147, budget 11.
```

For each row, the retained finite decision procedure excludes every inverse
word of that budget with multiplier at most mu. At remaining budget k the
residue modulo 3^k determines every future guard. A smaller accumulated
binary cost at the same (residue,k) dominates a larger one for this
slope-only question. A prefix of multiplier alpha is rejected only if
$\alpha(2/3)^k>\mu$, because each remaining division improves multiplier
by at most 2/3. This bounds every P chain and makes the enumeration finite
without a separate depth cutoff.

The complete exclusions visit 34 and 69 nodes. The evidence independently
repeats both by an unmerged affine tree, checks a positive UV control at
residue 6, and compares the two procedures on every ternary residue for
budgets 1,...,6 at three slope thresholds. All inputs are the exact small
integers displayed above. These finite checks establish the two residue
exclusions, not a sampled assertion about arbitrary residues.

## From slope to actual endpoint

At budget e+1 every multiplier belongs to the rational grid with denominator
$d=3^{e+1}$. Write mu=A/d. The exclusions give alpha>mu and therefore
alpha>=(A+1)/d. The normalized-offset bound in
[[theory/models_computation/L5824_negative_reserve_minima/_proof|the negative reserve proof]]
gives, for every saturated continuation,

$$H(n)+1\geq\frac{A+1}{d}(n+1-E_{e+1}),\qquad
E_{e+1}=\frac{3^e}{2^{e+1}}.$$

The displayed alternative has $m=(An+B)/d$. Thus H(n)>m whenever

$$n>(A+1)E_{e+1}+B+d-(A+1).$$

The sufficient bounds are 108550049/512 and 7905402537/2048 in the two
cases. They hold already at r=816 and r=147, respectively, and hence
throughout the increasing positive progressions. This proves both infinite
saturation failures, including arbitrary P depth.

## Necessity of the retained window at the named witnesses

The [[theory/models_computation/L5822_ranked_inverse_budget/_proof|complete finite minimum query]]
compares the displayed residual query with the query after one additional
UV. At r=816, residual reserve 5 and extra budget 8, that additional pair
strictly increases the minimum. At r=147, residual reserve 11 and extra
budget 10, the same strict increase occurs. Actual guarded words attain the
smaller values. The evidence repeats both at the next exponent in each
progression and independently forwards both original and endpoint to x.
These are finite counterexamples to shrinking the respective windows by two.
No assertion that the displayed endpoint is the global minimum at every
exponent is needed for the infinite capture and saturation comparison.

All captures retain one positive original and a real smaller endpoint.
The literal plus-map section identities fail on the separate native control
basins; generic inverse enumeration alone provides no convergence conclusion.
