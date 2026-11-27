---
name: research/g0_cycles/coupled_height_excursions/two_run_macros
desc: "Full-conductor exclusion for two grouped return families and an every-cut size obstruction motivate the uniform recursive-pair invariant."
tags: []
sources: []
created: 2026-10-26T08:59:22Z
updated: 2026-10-26T10:22:00Z
---

# research/g0_cycles/coupled_height_excursions/two_run_macros

***

The local integer cone does not cover seed intervals with earlier negative
heights. Two such intervals give a concrete global test of the
[[research/g0_cycles/coupled_height_excursions/_index|remaining selector link]].
Both begin at the seed pair $(8Y+1,Y,3)$ and end with physical coordinates
$(F(Y),8F(Y)+1)$ and signed height $-3$.

| Macro | First physical word | Second physical word | Light map |
|---|---|---|---|
| A | $(2,1,2,1,2,3,1,3,1,1,2,1)$ | $(1,1,1,1,1,2,2,1,1,1,1,1)$ | $(531441Y+607537)/131072$ |
| B | $(2,1,2,1,3,1,1,3,4,1)$ | $(1,1,1,1,2,2,1,2,1,1)$ | $(59049Y+70025)/65536$ |

These identities follow by unrolling the two literal affine words. The
ordinary examples $Y=703$ for A and $Y=31$ for B have exact valuations and
no intermediate seed; their next light values are 2855 and 29. The expanding
example has no intermediate physical value below 703. Therefore allowing an
intermediate minimum does not rescue universal local seed-return descent.
These local examples do not claim a closed ordinary source.

After each macro interchange the roles of the two paths. A positive fixed
point of a composition with an odd number of macros then gives one closed
rational source by following the first physical path and the second in
succession. An ordinary source would require ordinary $Y$. The half height
is three at the initial cut, changes along the paths, and the difference
coordinate remains integral. None of these facts alone gives ordinary
integrality of the sum coordinate.

## A global repair that closes the two-run test

For a grouped composition $B^\ell\circ A^k$ set
$D=2^{17k+16\ell}-3^{12k+10\ell}$ and $C=31976931744$.
In the coordinate $Z=6487Y-70025$, B has zero forcing and A has
constant forcing C. The fixed-point identity is

$$
D Z=3^{10\ell} C\frac{531441^k-131072^k}{400369}.
$$

An ordinary $Y$ makes $Z$ an integer. Since $\gcd(D,3)=1$, it forces
divisibility by $D$ of the positive numerator after cancelling
$3^{10\ell}$. [[theory/g0_cycles/L2107_two_run_seed_macro_nonintegrality/_index|L2107 proves that numerator is strictly smaller than D]],
using L328's effective irrationality measure with its published-source
qualification. Thus no member of this two-run family has an ordinary
positive fixed point. This conclusion is uniform in both run lengths and
does not assume a bound on source values or a primitive presentation.

The local expanding examples survive: their starts meet only finite inverse
congruences and do not satisfy the fixed-point equation. This is precisely
where the successful arithmetic uses global closure.

## Separated expanding runs

For any word over A and B, put $(a_j,b_j)=(17,12)$ at A and $(16,10)$ at B,
$u=\sum a_j$, $v=\sum b_j$, and $D=2^u-3^v>0$. At a fixed point,

$$
D Z=C T,\qquad
T=\sum_{j:\,A}3^{\sum_{i>j}b_i}2^{\sum_{i<j}a_i}.
$$

If the word ends in $L$ copies of B, write $T=3^{10L}\widetilde T$.
Then ordinary $Y$ requires $D\mid C\widetilde T$. With one A run,
$\widetilde T$ is the geometric quotient used above. With separated A runs,
it contains extra powers of two. For example, the chronological word
$A B^{13} A B^{14}$ gives

$$\widetilde T=531441\cdot59049^{13}+131072\cdot65536^{13}.$$

It cannot be replaced by $(531441^2-131072^2)/400369$.
The following first tests compute the exact affine fixed point and check
the complete conductor identity; the listed run lengths are the B runs
after each single A.

| B-run lengths | Binary digits of $D$ | Binary digits of $C\widetilde T$ | $D>C\widetilde T$ |
|---|---:|---:|---|
| $(13,14)$ | 460 | 261 | yes |
| $(13,14,15)$ | 721 | 503 | yes |
| $(13,14,13,14,13,14,13,14,15)$ | 2119 | 1902 | yes |

These are exact finite controls, with no primitive-period inference from
their displayed lengths. They do not establish uniform size dominance.

## Every-cut size obstruction and a complete-block repair

[[theory/g0_cycles/L2108_uniform_macro_cut_size_dominance/_index|L2108 refutes uniform dominance even after choosing the best cyclic macro cut]].
Its explicit compressed source is
$(AB^{13})^k(AB^{14})^\ell$, with $k,\ell$ specified in its evidence.
It is primitive and positive rational, has integral U and bounded heights,
and has every seed light value greater than
$(3^{140}+70025)/6487$. Every B run has length at most 14, so at each cut

$$C\widetilde T/D=(6487Y-70025)/3^{10L}>1.$$

The counterexample consumes no numerical logarithm oracle or unverified
source: exact rational logarithm intervals certify the compressed parameters.
It does not assume ordinary S-integrality. A size argument using only those
retained rational/ordinary-difference hypotheses therefore cannot supply the
integer selector.

Keeping each complete block changes the available cancellation. Set
$\mathcal C=B^{13}\circ A$ and $\mathcal E=B^{14}\circ A$; their slopes
are $3^{142}/2^{225}>1$ and $3^{152}/2^{241}<1$.
[[theory/g0_cycles/L2107_two_run_seed_macro_nonintegrality/_index|L2107 also excludes every positive fixed point of $\mathcal E^\ell\circ\mathcal C^k$ from ordinary integrality]],
under its qualified L328 premise. In the coordinate centered at the complete
contracting block's fixed point, each E has zero forcing. Cancellation now
removes $3^{152\ell}$, not merely the last original B run's factor. The
uniform tail starts at $\ell=2$; the only remaining case is $k=\ell=1$,
whose exact fixed point is nonintegral. This repairs the whole counterfamily
of L2108, not just its one compressed member.

The [recursive-pair invariant](recursive_pairs.md) controls arbitrary depths
of four explicit pair concatenations. Centering at both blocks gives two
divisibilities, and [[theory/g0_cycles/L2109_recursive_pair_nonintegrality/_index|L2109 proves uniform exclusion with no remaining finite exception]].
This extends the two displayed families. It does not supply a decomposition
of arbitrary return words: the primitive rational control with B runs
$(12,14,16)$ lies outside the grammar even when block powers are allowed.
Ordinary source integrality is the unprovided extra premise for a coverage
argument.

Even an exclusion of every word over the two original macros would
leave coverage of arbitrary source seed intervals and the original changed
target selector unresolved. This family is a test of the global arithmetic,
not an asserted reduction of the selector to an easier problem.
