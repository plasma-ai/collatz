---
name: research/g0_cycles/full_u_weighted_selection/cut_selection
desc: "Conditional two-sided cuts, complete same-type smooth-weight failure, all-root positive and mixed repairs, and a complete positive-triple decision method."
tags: []
sources: []
created: 2026-10-28T16:25:57Z
updated: 2026-10-28T21:26:26Z
---

# research/g0_cycles/full_u_weighted_selection/cut_selection

***

Use the notation of the [selection sketch](_index.md). At every candidate
minimum root write the literal physical phases
$x_i=\lambda_i m+\beta_i$. All $\beta_i\ge0$. A globally least
nonfixed ordinary positive source has $m\ge3$. Its scalar product gives
an upper bound $B$, the least positive integer satisfying
$(3B+1)^{2t}<2^{2a}B^{2t}$. Each minimum inequality with
$\lambda_i<1$ gives $m\le\beta_i/(1-\lambda_i)$.

Put $n=2t$, $s=2a$ and
$C_r=\sum_i\min(1,\lambda_i^{-1})$ at this root. Since
$x_i\ge\max(m,\lambda_i m)$, the product identity and
$\log R>2(R-1)/(R+1)$ for $R>1$ give

$$
\log(2^s/3^n)=\sum_i\log(1+1/(3x_i))<\frac{C_r}{3m},
\qquad
m<\frac{C_r}{6\epsilon},\quad
\epsilon=\frac{2^s-3^n}{2^s+3^n}.
$$

Let $U_r$ be the minimum of these upper bounds. A root with $U_r<3$
is impossible. All others must be covered; selecting only a favorable
root is insufficient. The actual minimum root survives.

For distinct phases let $l$ be their common forward context length,
$d$ its exponent total plus the smaller first differing exponent, and $b$
their common backward context length. Exact oddness at the first differing
forward exponent and backward transport give the smooth divisor $2^d3^b$
of $x_i-x_j$ in the localization away from 2 and 3. For an ordinary source,
a nonzero quotient after this valid removal has absolute value at least one.
Writing $A=\lambda_i-\lambda_j$ and $B'=\beta_i-\beta_j$,
the envelope at this root is

$$
E_{r,ij}=\frac{\max(|3A+B'|,|U_rA+B'|)}{2^d3^b}
\le U_r\frac{|A|}{2^d3^b}+\frac{|B'|}{2^d3^b}.
$$

Thus $\max_r\min_{i<j}E_{r,ij}<1$, or a strict paired coefficient
majorant at every surviving root, would exclude the ordinary source.
These are conditional consumers, not proved universal inequalities.

For every nonzero rational $z$ define
$H_6(z)=|z||z|_2|z|_3$. Removing all 2- and 3-parts gives this norm.
Any valid partial removal is at least $H_6(z)$, and every nonzero
$z\in\mathbb Z[1/6]$ has $H_6(z)\ge1$. This is the precise
ordinary-integrality step. Rational conductor equations alone do not give
the integer spacing.

Allowing arbitrary integer coefficients makes strict-certificate existence
automatic at every nonordinary rational cycle. If $d>1$ is its least
common denominator and $R_i=dx_i$, then $\gcd_i R_i$ divides d by
$2^{e_i}R_{i+1}-3R_i=d$. Minimality of d makes that gcd one.
Bezout therefore supplies integer weights with $\sum_iw_ix_i=1/d$,
whose norm is below one because d is prime to 6. This does not supply
small coefficients, an all-root coefficient bound, or a strict form on
an ordinary source. Those are separate selection requirements.

The unrestricted rational physical-pair supplier fails on the 58- and
82-letter inputs in `evidence/assets/weighted_repairs.json`. Their minimum
physical norms are strictly greater than one; each still has the recorded
weighted pair and positive (2,1,1) repair. They omit full U as well as
ordinary S. The retained 82-letter *forward-context* stress input is a
different word, named `word_82_130_1` in `source_controls.json`. It defeats
forward-only and unweighted interval bounds but has a weighted all-root
bound below $11/40$. The evidence keeps the two examples distinct.

[[theory/g0_cycles/L2722_full_u_physical_pair_obstruction/_index|L2722 makes the physical-pair failure compatible with full U]],
and [[theory/g0_cycles/L2723_full_u_expanded_cut_obstruction/_index|L2723 extends it to the unweighted union of physical, P and S differences and positive physical pairs]].
At either example's actual minimum root every allowed complete norm is at
least one. No envelope, coefficient majorant or subdivision by those same
pairs can be strictly below one there. Ordinary S is missing, so the
ordinary conjunction is not refuted.

The surviving finite repairs are substantive: L2723 has
$H_6(x_{372}-2x_{225})<1/3$ and
$H_6(2x_{520}+x_{512}+x_{355})<1/2$. Its S repair is just the first
expression times $128/243$; it does not add an independent mechanism on
that input. For the complete weighted family, P adds no point type because
$P_i=2^{\ell_i}x_i$ and its power can be absorbed into the coefficient.
S forms can add four physical terms. U-only weighted expressions cannot
fire on a full-U source: they already lie in $\mathbb Z[1/6]$.

[[theory/g0_cycles/L2726_full_u_all_weighted_pair_obstruction/_index|L2726 excludes the entire signed smooth-weight pair family within x or within S on a full-U input]].
The proof handles both axes and mixed exponent tails, using the published
Bugeaud–Laurent and Matveev bounds and exact logarithm reductions. Its
same-type norm minima are one, so paired coefficient bounds and interval
subdivision by those forms cannot help at its actual minimum. Its positive
three-point and mixed x/S forms still have strict all-root bounds.

The open supplier selects a mixed x/S cut, possibly supplemented by positive
three-point cuts, uniformly from the complete same-source equations. The
union remains unrefuted on full U; positive triples alone fail as described
below. The ordinary S premise
could also support a same-type supplier that the rational counterexample
does not address. No strict logical separation from the least-source target
is claimed. Substituting both closures fixes the closed point; the extra
strict estimate for a selected form is still missing.

## All-root finite repairs

Normalize S by $\bar S_i=S_i/f_i$, where $f_i$ is the full 2,3-part
of the integer $D S_i$. All listed full-U words have physical and S
denominators D. For an ordinary source with that word, $\bar S_i$ would
also be integral, since D is prime to 6. The normalization preserves the
unrestricted smooth-weight family.

The driver recomputes every root, prunes only $U_r<3$, and checks a
selected paired bound $U_r|A|+|B|$ for the following fully normalized forms.
Different roots may choose different members of the indicated union.

| Input | Surviving roots | Uniform strict upper bound |
| --- | --- | --- |
| L2722 | 37 | $1/100$ |
| L2723 | 32 | $4/25$ |
| L2725 | 19 | $27/1000$ |
| L2726, positive repair | 4 | $283/500$ |
| L2726, mixed repair | 4 | $17/500$ |
| L2728, three mixed forms | 6 | $3/1000$ |
| Half cell $(793,1257)$, one mixed form | 59 | $29/1000$ |
| Quotient-tour input at $(306,485)$ | 37 | $959/1000$ |
| Quotient-tour input at $(971,1539)$ | 62 | $381/1000$ |

For L2722 the single form is $(x_{177}+x_{467})/(2^8 3^9)$.
For L2723 the union is

$$
\frac{x_{269}-8x_{216}}{3^7},\qquad
\frac{\bar S_{154}-\bar S_{210}}{2^2 3^9},\qquad
\frac{2x_{514}+x_{203}+x_{513}}{2^{12}3^3}.
$$

For L2725 use $(x_{66}+x_{76})/(2^{22}3^3)$ or
$(x_{277}-x_{567})/(2^{20}3^5)$. The two L2726 forms are

$$
\frac{2x_{156}+x_{144}+x_{455}}{2^3 3^9},\qquad
\frac{216x_{462}+x_{195}+x_{501}}{2^9 3^{12}}.
$$

The latter is the smooth normalization of $x_{462}+\bar S_{195}$.
These are bounds over the full relaxed intervals, not just strict norms
at the closed source. The all-root consumer is conditional and exact;
the universal supplier remains open.

## Positive-triple obstruction and its mixed repair

[[theory/g0_cycles/L2728_full_u_positive_triple_obstruction/_index|L2728 supplies a primitive full-U source at half totals (82,130)]].
All physical exponents are odd, the minimum lies between 116 and 117,
and ordinary S is absent. Exhausting all 2,218,920 presentations with
arbitrary i and $j\le k$ gives

$$
\min H_6(2x_i+x_j+x_k)
=\frac{42777368376730355897641146245439327763}
{30850002954640544008749537869623167415}>1.
$$

Repeats are allowed. The minimum occurs at $(109,121,129)$ with the
full smooth factor $2^{19}$. All-odd exponents force every physical
phase to be $-1$ modulo 3 in the localization, so these positive sums
are never divisible by 3. Both direct exhaustion and the complete residue
decision check the obstruction. No same-form interval subdivision can give
a strict bound at the actual minimum.

The three forms

$$
\frac{9x_{48}-S_{55}}{2^{17}},\qquad
\frac{9x_{48}-S_{54}}{2^{18}},\qquad
\frac{S_{54}-9x_{103}}{2^{18}}
$$

have a selected paired bound below $3/1000$ at every surviving root:
27, 28, 45, 82, 136, 137. Here $S_{55}=x_{55}+16x_{137}$ and
$S_{54}=x_{54}+16x_{136}$. The actual minimum root is 136.
This is a repair of the selected family, not an ordinary-S source.

The larger input `evidence/assets/odd_793.json` has half totals
$(793,1257)$, all physical exponents odd, full U, missing ordinary S,
and minimum greater than 280. A complete binary residue decision also
finds no strict positive triple. Because ternary divisibility is absent,
it suffices to scan powers of two in $(4\min(R/D),8\max(R/D)]$;
there are fourteen, from $2^{11}$ through $2^{24}$. The single mixed form

$$
z=\frac{9x_{48}-S_0}{2^{17}}
=\frac{9x_{48}-x_0-16x_{793}}{2^{17}}
$$

covers all 59 surviving roots with paired bound below $29/1000$.
The two quotient-tour inputs and their expanded physical coefficients are
in `evidence/assets/quotient_repairs.json`. Their displayed all-root
bounds are independently recomputed from these literal words; they are
finite tests, not an exhaustive source census or a uniform supplier.

## An absolute-mass bound for mixed forms

For a selected nonzero smooth-normalized form $z=\sum_i c_i x_i$, put

$$
T(z)=\sum_i|c_i|x_i,\qquad
K=\max_{r\text{ surviving}}\max(1,U_r/x_r).
$$

At root r, positivity of both $\lambda_i$ and $\beta_i$ gives

$$
\begin{aligned}
U_r\left|\sum_i c_i\lambda_i\right|
+\left|\sum_i c_i\beta_i\right|
&\le \sum_i|c_i|(U_r\lambda_i+\beta_i)\\
&\le \max(1,U_r/x_r)\sum_i|c_i|x_i
\le K T(z).
\end{aligned}
$$

Thus $KT(z)<1$ is a sufficient all-root certificate even when some
relaxed roots do not contain their closed-source phase. For the displayed
$(793,1257)$ form, $223/1000<T(z)<224/1000$ and $KT(z)<1/4$.
This bound favors small absolute mass, avoiding the false inference that
a small real norm alone controls the paired coefficients. No theorem
supplies such a mixed form on every source.

## Failure of an unweighted aggregate valuation budget

On each of the four 612-letter full-U inputs below, there are
$N=114797736$ positive-triple presentations. Residue histograms modulo
$p^e$ count divisibility exactly, and summing these counts gives total
valuation. The common denominator D is prime to 6.

| Input | Total 2-adic valuation | Total 3-adic valuation |
| --- | --- | --- |
| L2722 | 236143335 | 35183119 |
| L2723 | 235408194 | 35455722 |
| L2725 | 233123079 | 38942245 |
| L2726 | 237389321 | 35069613 |

In every row the totals are less than $3N$ and $N$, respectively, while
each positive real form is at least $4m>24$. Consequently

$$
\prod_{i,j\le k}H_6(2x_i+x_j+x_k)
> (4m/24)^N>1.
$$

The unweighted aggregate cannot prove a negative total budget on these
controls, although individual triples have strict norms. Weighting or
selecting the rare useful forms needs additional structure. This failure
does not refute an ordinary-S-dependent selection law.

## Complete positive-triple decision

Suppose physical values are $R_i/D>0$ with D prime to 6, and let C be
a positive threshold on the smooth-free numerator. A complete decision for
$\operatorname{core}_6(2R_i+R_j+R_k)<C$ allows repeated indices.
If $4\min R<C$, the repeated minimum already supplies a certificate.
Otherwise, for $Z=2R_i+R_j+R_k$, the full smooth factor F of a strict
certificate satisfies $F>Z/C\ge1$. Multiply its prime factors one at
a time until the product first exceeds $Z/C$. The resulting divisor Q
satisfies

$$
Z/C<Q\le3Z/C,\qquad
4\min R/C<Q\le12\max R/C.
$$

Enumerate every smooth Q in that finite interval. For each residue modulo Q,
retain the smallest sum $R_j+R_k$, including $j=k$. For every i query
the residue $-2R_i$; a total below $CQ$ supplies a certificate. If a
certificate exists, its Q is in the range and replacing its pair by the
smallest pair in the same residue keeps divisibility and the strict bound.
Thus the procedure is complete for the positive $(2,1,1)$ family.

Restricting Q to $[4\min(R/D),4\max(R/D)]$ is false even at C=D:
the two values $17/5,19/5$ give $Z/D=72/5$ with norm $1/5$, while
there is no smooth Q between $68/5$ and $76/5$. The enlarged range
detects Q=18. On L2726 the complete method finds indices $(156,144,455)$
with Q=$157464=2^3 3^9$. Its existence does not imply that every
full-U word has such a triple. Counting available forms without proving
their residue distribution supplies no uniform conclusion.

The norm lower bound preserves native integer cycles for $3x-1$ and
$5x+1$ (using primes 2 and 5 for the latter). The positive-forcing product
estimate above does not apply unchanged to negative forcing. Absence of
the full primitive even-even antecedent in those controls is not a sign or
multiplier separation result. The named small controls, including
$(10,16)$, $(23,37)$, forcing 59/2741 and
[[theory/g0_cycles/L1077_padded_excursion_integer_descent/_index|the closing padded excursion]],
remain in the retained inputs.
[[theory/g0_cycles/L1078_common_one_padding_obstruction/_index|The nonclosing padding control]]
is a local obstruction and is not treated as a closed product source.
