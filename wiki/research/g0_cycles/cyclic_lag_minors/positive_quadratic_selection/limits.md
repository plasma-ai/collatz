---
name: research/g0_cycles/cyclic_lag_minors/positive_quadratic_selection/limits
desc: "Exact pair and native-coefficient obstructions, corrected valuation scope, and limits of counting and block compression."
tags: []
sources: []
created: 2026-10-29T11:34:01Z
updated: 2026-10-29T11:34:01Z
---

# research/g0_cycles/cyclic_lag_minors/positive_quadratic_selection/limits

***

## Pointwise certificates do not pay their own coefficients

For one source, ordered rows express every integer polynomial in actual
labels as a polynomial in $X=x_0$ with coefficients in $\mathbb Z[1/2]$.
If $X=S/D$ is not integral, a nearest integer $n$ gives a nonzero
certificate

\[
\mathcal N(X-n)=\frac{|S-nD|}{|D|2^{v_2(S-nD)}3^{v_3(S-nD)}}\le\frac12.
\]

Conversely an ordinary root has no nonzero subunit integer-label certificate.
This pointwise equivalence is for unrestricted integer polynomials. The
coefficient cost of $X-n$ is $1+|n|$, already five for $19/5-4$.
It neither supplies a prescribed raw monomial minor nor proves uniform
bounded-cost or structural selection. Choosing $n$ also uses actual closing
arithmetic. No whole-method impossibility follows from this equivalence.

## Structural lower valuations versus exact pair decisions

For primitive odd labels and $\delta_t=x_t-x_{t+d}$, matching exponent
$e$ gives $\delta_{t+1}=3\delta_t/2^e$ and preserves native norm.
At a mismatch the next labels are odd, so
$v_2(\delta_t)=\min(a_t,a_{t+d})$ exactly. Backward transport through
matches determines the exact two-valuation. At a preceding mismatch with
$k=|a_{t-1}-a_{t-1+d}|$, subtraction gives only

\[
v_3(\delta_t)\ge
\min\{1+v_3(\delta_{t-1}),v_3(2^k-1)\},
\]

with equality when the two compared valuations differ. The primitive word
$(1,2,5)$ has $D=229$, $\delta_0=-126/229$; the iterated lower bound
is one but the exact three-valuation is two. Cancellation must be retained.

The complete finite decisions use literal numerators $n_i/D$ and compute
both valuations exactly on every pair, including all intermediate even
shortcut states. Both cyclic seams are checked.

| Source | Odd states | Shortcut states | Number of strict shortcut pairs |
| --- | ---: | ---: | ---: |
| 19/5 | 3 | 5 | 3 |
| bounded range 94 | 94 | 149 | 1585 |
| original 306 | 306 | 485 | 0 |
| modified 306 | 306 | 485 | 0 |
| third 306 | 306 | 485 | 60 |

On the original and modified sources, every nonempty product of phase gaps
has native norm at least one. An integer scalar cannot improve it. This
includes literal Vandermonde products with every factor retained. Sums and
general mixed determinants are outside that obstruction. In particular,
[[research/g0_cycles/cyclic_lag_minors/positive_quadratic_selection/certificates|the positive quadratic sums succeed on both sources]].
These rational words are not counterexamples to an ordinary-source theorem.

## A complete but restricted one-even-form repair

[[theory/g0_cycles/L12280_mixed_circuit_native_coefficient_bound/_index|L12280 supplies the paired nonvanishing and analytic coefficient bound]]
for $F=O+kE$ and $2F^+=\mu O+kE$. It tests every
$k=\pm2^h\mu^\ell$, with both norms separately required to be strict.
Joint nonvanishing does not mean either form is individually nonzero.

The local test uses odd pairs $(t,t+d)$ with $196\le t\le202$ and
$d=7,8,9$. Even pairs are $(2x_p,2x_q)$ for $190\le p<q\le219$
whose preceding odd exponent is at least two, so these are actual phases.
Each source has 21 odd pairs and 15 even pairs. The exact decisions are:

| Source | Base pairs | Signed native coefficients | Jointly strict |
| --- | ---: | ---: | ---: |
| original 306 | 315 | 4928 | 0 |
| modified 306 | 315 | 5258 | 0 |

Keeping the strongest odd pair $(199,207)$ and taking all pairs of the 179
actual even phases gives 15931 pairs. The complete coefficient counts are
36332 and 36592, again with no success. Unequal halving depths are included.
This does not cover arbitrary odd pairs with all global even phases,
nonnative coefficients, several even differences, or the complete affine
image. The implementation check also tests 70000 synthetic coefficients,
including 2509 jointly strict cases, at multipliers three and five.

## Local zeros do not rule out source nonvanishing

If $P(C)\subset M\mathbb Z$ and $\sup_I|P|<M$, then $P$ vanishes on
$C\cap I$. That spacing fact does not imply failure of all source-aware
certificates. On word $(1,2,2,2,2,2)$, $D=1319,S=1805$, the forms
$F=(1-X)/3$, $G=(1-X)/2$ have respective divisors two and three on
$C=1+6\mathbb Z$. Both paid ratios on
$I=[729/1319,4096/1319]$ equal $2777/7914<1$. Their common local zero
is one, whereas the actual primitive source is not that fixed point.
Primitivity can exclude a common local zero. Neither this example nor the
spacing lemma proves a uniform certificate supplier.

## Fixed-total descent and its controls

[[theory/g0_cycles/L12279_fixed_total_carry_supplier_equivalence/_index|The fixed-total equivalence]]
keeps the conditional descent separate from the unknown supplier. For odd
$1\le c<260$, $3\nmid c$, $2\le K\le9$, $K<A\le2K+1$,
$\gcd(A,K)=1$ and $D>0$, the complete primitive minimum-depth word
census has 36 offset total sets with at least two cycles, 618 ordered
pairs and 304 positive carries. Thirty-one of these sets have $D\mid c$.
The nondegenerate sets are:

| Forcing $c$ | $(A,K)$ | Cycles | Positive edges | Every nonminimal cycle descends |
| ---: | --- | ---: | ---: | --- |
| 95 | (11,5) | 3 | 2 | no |
| 83 | (12,7) | 2 | 1 | yes |
| 233 | (13,8) | 15 | 105 | yes |
| 167 | (17,9) | 2 | 1 | yes |
| 215 | (19,9) | 2 | 0 | no |

The two failures are also reconstructed separately with every actual quotient
coordinate. There is no unit cycle in this finite census. None of this is an
impossibility theorem for a global compensated unit-source construction.

## Fourier absolute mass and block sampling

Let $n_r$ be any nonempty integer residue histogram modulo $D$, with total
$N$, and $A_h=\sum_r n_r\exp(2\pi ihr/D)$. Since $|A_h|\le N$,
orthogonality and integrality give

\[
\sum_h|A_h|\ge\frac{\sum_h|A_h|^2}{N}
=\frac{D\sum_rn_r^2}{N}\ge D.
\]

The triangle estimate for the zero count can therefore never be below one.
The exact histograms at totals $(5,3),(8,5),(13,8)$ check this obstruction.
Floating Fourier magnitudes are diagnostics only. Phase-sensitive cancellation
or a separate renormalized count remains outside the bound; none is supplied.

The blocks $V(x)=(9x+5c)/8$ and $U(x)=(27x+19c)/16$ give

\[
y+5c=(9/8)^r(m+5c),\qquad
11z+19c=(27/16)^s(11y+19c).
\]

The two centered coordinates differ by $11(y+5c)-36c=11y+19c$.
Sampling endpoints preserves ordinary labels and closure but changes the map.
For $r=s=1,b=3$, the unit root is $989/295$. Its ordinary clearing has
forcing 295 and boundaries $(989,1297,2539)$; the odd-label mass 11836
becomes boundary mass 4825, while minimum 989 is unchanged. The compressed
slopes are $9/8$ and $27/16$. Affine conjugacy preserves slopes, so this is
not an ordinary unit Collatz self-map with slope $3/2^a$. The other tested
triples $(2,1,3),(1,2,4),(2,4,5)$ and native controls retain the same exact
block identities. A new cross-total target operation preserving the desired
class, with a well-founded decrease, remains unknown.

These obstructions decide their stated repairs. They do not justify retiring
all selected minors or the full closed-source construction.
