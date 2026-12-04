---
name: research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/cyclic_transport/cyclic_selection/source_boundaries/boundaries
desc: "Moving a single one within each folded source block yields an exact five-digit content condition; sparse repairs pass all seven rational calibrations."
created: 2026-10-29T19:22:28Z
updated: 2026-12-04T02:12:50Z
---

# research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/cyclic_transport/cyclic_selection/source_boundaries/boundaries

***

Use the [complete actual source](_index.md) and retain $C,D,K,E$ and
$g=\gcd(C,D)$. Set

$$
K_i=\sum_{h<i}(a_h+4),\qquad S_i=\sum_{h<i}(a_h+8),\qquad
G_i=3^{K-K_i-a_i-4}2^{S_i+a_i},\qquad G=\sum_iG_i.
$$

The canonical block numerator is $3^{a_i+4}+2^{a_i+1}$. The usual
telescoping expansion of $D$ has block contribution
$2^{a_i+8}-3^{a_i+4}$ with the same preceding binary and following
ternary weights. Adding these expressions proves

$$
C+D=258G.
$$

The folded literal unit target uses blocks $1^{a_i+4}0000$.
Its block numerator is $3^{a_i+4}-2^{a_i+4}$, so adding the same
telescoping expansion gives

$$
C_{\rm fold}=240G-D.
$$

This is the target of the retained $H_{43}$ fold before admission. In the
missing-43 branch it does not pay the source's complete content.

## Exact boundary modification

In block $i$, move the last one through $j_i$ of the four trailing zeros,
where $0\le j_i\le4$. The new temporal block is

$$
1^{a_i+3}0^{j_i}1\,0^{4-j_i}.
$$

Its bit length and number of ones are unchanged. Only the contribution of
the last one changes, by $2^{a_i+3}(2^{j_i}-1)$. Incorporating the exact
preceding and following weights therefore gives

$$
C_b=240G-D+8\sum_i(2^{j_i}-1)G_i
    =8\sum_i(29+2^{j_i})G_i-D.
$$

Because $g$ is odd and divides $D$, the
[whole-source companion criterion](run_targets.md) is exactly

$$
g\mid C_b
\quad\Longleftrightarrow\quad
\sum_i t_iG_i\equiv0\pmod g,
\qquad t_i\in\{30,31,33,37,45\}.
$$

All weights and choices belong to this same cyclic word. The coefficients
of the resulting integral affine chart are supplied by the companion formula,
and the literal target closes in one source lap. No denominator is cleared.

Uniform boundary shifts cannot remove the missing 43: their coefficients
$232+8\cdot2^j$ for $j=0,\ldots,4$ are $240,248,264,296,360$,
with residues $25,33,6,38,16$ modulo 43. Thus every constant shift has
exactly the same deficient 43-valuation of its weighted sum as $G$.
A successful construction must use nonconstant choices and actual relations
between the $G_i$.

## Complete-source first tests

Search for at most three modified boundaries. Each choice $(i,j)$ contributes
$8(2^j-1)G_i\pmod g$ relative to the folded word. Inspect all single
choices, all pairs on distinct boundaries, and pair residues compatible with
a third distinct boundary. This deterministic procedure finds the following
repairs. Indices start at zero; all unlisted shifts are zero.

| Source | $g$ | $(i,j_i)$ modifications | Target minimum floor | Coefficient bits |
| --- | ---: | --- | ---: | ---: |
| run_zeros_39 | 76153 | (2,4), (8,1), (12,4) | 4 | 400 |
| coprime_contents_61 | 43 | (9,4) | 150 | 659 |
| square_free_179 | 43 | (8,2) | 6814 | 1941 |
| known_grouped_61 | 43 | (1,3) | 267 | 662 |
| late_defect | 43 | (10,3) | 217 | 659 |
| reset_179 | 43 | (3,3) | 3841 | 1948 |
| negative_offset_179 | 3655 | (0,2), (177,3) | 3839 | 1943 |

Each target has content exactly $g$, reduced denominator exactly the original
$q=D/g$, and exactly $E$ distinct binary values. The source denominator bit
lengths in this order are $398,652,1927,652,652,1927,1921$. The replay
reconstructs the weights and target bits, verifies the numerator identity,
chooses the integral companion coefficients, traces the literal unit target,
and checks the transported chart at every block and its coefficientwise return.

These are complete rational sources and preserve the actual forcing. The
smallest target minimum floor is four, but none of these targets is being
asserted integral. Their exact denominators remain nontrivial. Signed
$3x-1$ cycles through 5 and 17, $5x+1$ cycles through 13 and 17,
offset-five and offset-59 cycles, and the ordinary 27 transient are retained
by the replay; the binary numerator formulas here specifically use multiplier
three and literal forcing one.

## The open supplier

For a hypothetical ordinary source, $g=D$. A sufficient next theorem is:
every remaining globally least nontrivial ordinary source in this directed
missing-43 class admits choices $t_i\in\{30,31,33,37,45\}$ with

$$
\sum_i t_iG_i\equiv0\pmod D.
$$

If proved, the companion criterion supplies a positive nontrivial integer
target with a return containing $K$ ones, contradicting the original $2K$
least odd period. This supplier remains unknown. It is not inferred from
the seven successes, the number of choices, or a residue density. The ordinary
source gives $D\mid258G$; it does not by itself supply the required
nonconstant five-digit relation. No bound of three modified boundaries is
proposed for arbitrary sources.

This repair has a concrete first test and remains live. Its next input must
couple the actual cyclic weights and full determinant, possibly using the
ordinary source's complementary-segment height constraints. A local 43-adic
contradiction is already refuted by the complete rational controls. The
selected-minimum integer escape and cross-divisor rejection with a paid
same-prefix image margin remain alternative open suppliers. Neither follows
from this finite construction, and none is silently removed from the
whole-target sketch.

Standing: author-recorded identities, conditional descent and seven exact
rational constructions; the uniform ordinary-source theorem and L526 are open.
