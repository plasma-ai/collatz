---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/prefix_coverage
title: "Prefix payment and moving transformed targets"
desc: "Exact prefix constructions, a fixed-tail barrier, an entry counterexample and the finite residual tree for later transformed targets."
tags: []
sources: []
created: 2026-10-26T14:56:58Z
updated: 2026-10-26T20:22:08Z
---

# Prefix payment and moving transformed targets

***

The prefix problem is distinct from tail contraction. If a large later
state $x$ has a smaller transformed value $B(x)$, that value can still
exceed the original $n$. The consumer requires an integer $0<m<n$ whose
literal orbit inherits the transformed future.
[[theory/g2_divergence/L4501_original_prefix_phase_pullback/_index|L4501 proves five conditional source formulas]], and
[[theory/g2_divergence/L4502_fixed_tail_dyadic_prefix_bound/_index|L4502 bounds all whole-cylinder dyadic pullbacks to a fixed tail map]],
even with arbitrary output length. The bound uses $h(-1/2)<-1$ and
finitely many allowable reverse zeros, not a finite search cutoff.

## Odd arithmetic state

The dyadic theorem does not cover an additional odd congruence on $n$.
The formulas $(544n-1081)/729$ and $(68n-77)/81$, on their specified
congruences, give exact repairs beyond its fixed-entry bounds. Their
finite first test fixes the input prefix $1^D0\,1^e0\,110$, writes
$n=r+2^K(t+256\cdot3^R)$ for its parity residue $r$, and tests every
$t\bmod3^R$. It permits at most $D+R$ reverse odd steps and every
zero count compatible with a contracting leading factor. This is a finite
test on the stated representatives, not all sources in those residues.

| initial $D$, next $e$ | extra-odd allowance $R$ | covered / tested |
| --- | --- | --- |
| 5,2 | 2 | 0/9 |
| 5,2 | 4 | 0/81 |
| 5,2 | 6 | 1/729 |
| 6,2 | 4 | 0/81 |
| 6,3 | 4 | 1/81 |
| 8,2 | 4 | 0/81 |

The nonempty cases lead to the uniform conditional formulas in L4501;
the negative rows do not exclude greater inverse depths or other targets.
[[theory/g2_divergence/L4503_finite_prefix_exact_entry_supplier/_index|L4503 refutes a stronger finite-prefix exact-entry supplier]]:
$n=3487$ has depths $5,2,2$, but no $1\le m<3487$ ever reaches
$B(T^6(n))=7033$. Every such smaller source is checked to converge to 1.
The infinite-tail-conditioned supplier remains open.

[[theory/g2_divergence/L4509_arithmetic_later_target_pullback/_index|A later target admits two exact arithmetic repairs]]:
if the initial depths are 5,2,2, the following return starts with two
odd steps, and n=29 mod81, then $m=(68n-109)/81$ reaches $B(T^9(n))$
through 1111101011110010. This gives $0<m<n$ at the original source.
With the same parity prefix and n=558 mod729, the formula
$m=(544n-1017)/729$ reaches that target through 1111110101011110010.
The first guard has n=2 mod3, so a least H2 source already fails it by
the smaller odd-predecessor test. The second has 3 dividing n and escapes
that immediate exclusion.
An infinite depth-two/three future makes the output divergent H2; the
finite prefix by itself does not.

## Refine the original ternary guard only when needed

An inverse search can preserve the original integer symbolically instead
of fixing an odd modulus before searching. Represent a source progression
as $n=n_0+Mt$, $t\ge0$, and its current inverse image as
$z=z_0+ct$, with all four coefficients integral. The inverse even
branch replaces $(z_0,c)$ by $(2z_0,2c)$.

For the inverse odd branch $(2z-1)/3$, if $c=0\pmod3$, it is
available exactly when $z_0=2\pmod3$ and replaces the pair by
$((2z_0-1)/3,2c/3)$. If $c\ne0\pmod3$, there is one digit
$u=(2-z_0)c^{-1}\pmod3$. Restrict $t=u+3t'$ and replace

\[
 (n_0,M,z_0,c)\longmapsto
 \left(n_0+Mu,\ 3M,\ \frac{2(z_0+cu)-1}{3},\ 2c\right).
\]

Thus each refinement selects an explicitly stated original-source guard.
It does not change a fixed input integer or claim to cover rejected
digits. If $0<c<M$ and $0<z_0<n_0$, the whole resulting progression
has an integer inverse source with $0<z<n$. Exact inverse branch
composition supplies its literal word.

[[theory/g2_divergence/L4511_refined_ternary_source_pullbacks/_index|L4511 gives two source-wide formulas found by this refinement]]:

| original guard | required parity prefix | smaller source | target |
| --- | --- | --- | --- |
| $n=37502676\pmod{43046721}$ | 11111011011 | $(35651584n-69920577)/43046721$ | $B(T^6(n))$ |
| $n=32076\pmod{177147}$ | 11111011011011 | $(139264n-270459)/177147$ | $B(T^9(n))$ |

Both guards lie in $n=0\pmod{729}$, outside L4509's nontrivial
guard $n=558\pmod{729}$, and neither is removed by the smaller odd
predecessor test $n=2\pmod3$. Their source inequalities hold for
every positive integer satisfying the displayed conditions. A whole
depth-two/three future supplies divergent H2 output. The formulas do not
infer that entire future from the finite prefix.

The retained refinement procedure reproduces the two rules with inverse
extra-odd allowances 16 and 12. It also reproduces the second source
formula at targets following five and eight depth-two returns and a
depth-three lookahead. This keeps the same original formula and ternary
guard; appending the B code accounts for the later output word.

Each finite search bounds its inverse odd count and its zero count using
the contracting leading factor. A state cap is reported separately from
finite exhaustion. Neither outcome excludes deeper inverse words or a
different progression, and accepted guards do not eliminate the joint
residual tree. The exact two formulas have independent symbolic and
ordinary replay checks, so their warrant does not depend on the search
being complete.

## Move the target inside the transformed orbit

Allow the output source to join any later $B$ endpoint. This still pays
the prefix at the original $n$; it does not replace that requirement
with descent at a later input state. If the incoming word has length $K$,
weight $A$ and zero count $Z=K-A$, the target is $B_e(T^K(n))$.
A dyadic affine pullback through an output with $B$ odd and $G$ even
steps has

\[
\rho=\frac{17}{2^{5+Z}}(3/2)^{A-B}2^G<1.
\]

Dyadic integrality forces $B\le A$, and contraction forces $G\le Z$.
These give a finite complete reverse tree for each specified incoming
word, without an arbitrary inverse-length bound. After checking slope
and offset on the whole relevant parity cylinder, the evidence literally
replays an accepted source at $n=r+256\cdot2^M$, where $M$ includes
the next return and a depth-two guard. Negative results exhaust this
dyadic affine model for that prefix; positive samples do not by
themselves settle all small sources. The formulas in L4501 have separate
source-wide positivity proofs.

For an initial depth $D$, then $t$ depths from $\{2,3\}$, and a
specified next depth, the exact finite coverage is:

| $D$ | $t=0$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 5 | 1/2 | 3/4 | 7/8 | 15/16 | 31/32 | 62/64 | 124/128 | 249/256 |
| 6 | 0/2 | 1/4 | 3/8 | 6/16 | 13/32 | 28/64 | 57/128 | 115/256 |
| 8 | 0/2 | 0/4 | 0/8 | 0/16 | 0/32 | 0/64 | 0/128 | 0/256 |

The algorithm recomputes every failure prefix and witness; counts are
only summaries. For initial depths $6,2$ and next depth three,
$m=(459n-373)/512$ reaches the later transformed target via 110111.
This explicitly escapes the fixed-entry dyadic bound for depth six.

Accepted dyadic pullbacks in this model persist to all later transformed
targets. Append the intervening B code to the accepted output word.
Each added return contributes the same length and odd count on input and
output, so the source slope and offset stay fixed and the inequalities
$B\le A$, $G\le Z$ persist. The later input cylinder refines the earlier
one, preserving its integrality and any uniform source descent. Thus the
complete later-target search contains every earlier accepted pullback;
within these hypotheses its rejection is already cumulative. This does
not extend automatically to searches with a separate length cutoff, a
different clock, or a varying original arithmetic guard.

**Open link.** No uniform horizon is proved. Nor is it proved that the
infinite tree of prefixes failing all earlier transformed targets has no
positive ordinary integer realization. Extending this supplier to arbitrary
H2 return profiles remains a further gap. The extension argument supplies
cumulativity in the complete dyadic model, not exhaustion of its residual
integer histories or of other operation classes.

There is integer information absent from a full symbolic tree. If $L$
consecutive returns have depth two and one even step, then
$x_L+5=(9/8)^L(x_0+5)$, so $8^L\mid x_0+5$ and
$L\le\log_8(x_0+5)$. The infinite constant-two path has no positive
integer realizer. Other uncovered paths remain, and the permitted finite
length can grow with the original source. The next open link combines
the cumulative residual prefix tree, these height divisibilities, and the
adaptive ternary refinement above: prove that a surviving path cannot
remain compatible with the height of the same ordinary source forever.
The refined guards establish new accepted cases; no residual-height
theorem or uniform stopping horizon is known.
