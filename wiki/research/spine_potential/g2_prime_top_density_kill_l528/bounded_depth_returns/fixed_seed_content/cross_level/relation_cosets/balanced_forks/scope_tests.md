---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/relation_cosets/balanced_forks/scope_tests
title: Exact failure scopes for balanced forks and coupled_shifts eliminants
desc: |
  Formal-input, pair-dominance, polynomial-zero and rational-consumer counterexamples leave the actual moving-bank height obligation explicit.
tags: []
sources: []
created: 2026-10-26T22:00:00Z
updated: 2026-10-26T22:00:00Z
---

# Exact failure scopes for balanced forks and coupled_shifts eliminants

**Standing.** Author-recorded identities and explicit finite
counterexamples, with open implications named separately.
Every orbit computation uses one ordinary source for all its prefixes.
The [evidence](evidence/_index.md) reconstructs the inputs and full
contents; no finite example is asserted divergent.

## A balanced next value need not come from a genuine initial form

For source 4092, globally-pd cuts $(0,1,3,4)$ and coefficients
$(-3,2,3,-2)$ have zero mass on both branches of their first split.
Their initial polynomial is identically zero. The complete next form
has content 36, primitive pair $(1,4)$ and evaluation 4096, exactly
the direction supplied by the constituent pair forms. Thus zero
branch mass and a nonzero next value do not certify genuineness.

The canonical crossed bank of
[[theory/g2_divergence/L4315_cofinal_genuine_pd_forks/_index|L4315]]
repairs this by an odd last coefficient. Taking two whole adjacent
pairs instead leaves the formal identity $(3,-2,-3,2)$ available.

## Domination by the two separate pairs is false

Source 28 has globally-pd cuts $(5,6,7,21)$, common length one,
split values $(108,162,243,891)$ and vector $(-12,12,1,-1)$.
Its initial multiplier is 747711. Its next value sum is 648,
complete content 81 and primitive first-failure pair
$(2386989,273172)$, evaluating to $2^{26}$.

The constituent primitive pairs are $(-9,-4)$ and
$(-1151955,-1299692)$, with ratios $256/13$ and
$33554432/2451647$. The new pair's ratio is
$67108864/2660161$, exceeding the better one by a factor
$3407872/2660161>1$.

Source 704, cuts $(3,13,37,42)$, common length two, gives split
values $(5346,34263,29322,74223)$ and vector $(-5,3,5,-3)$.
Its initial multiplier is 123315718005, content 405, primitive pair
$(14779695800745,9668294569792)$ and precision 48. Its improvement
factor over the better constituent is $712823132992/660756496501$.

These counterexamples retain all initial-prefix costs. They refute
pair dominance for this repair, not the integer consumer. The generic
infinite bounded-depth set $\{2+2^j:j\ge2\}$, whose first split in
every finite subset isolates its smallest exponent, refutes set-only
fork occurrence. L4315 supplies the additional pd-orbit input.

## Evaluated proportionality is not polynomial identity

For a fixed coefficient class and fixed shifts,

$$
\sup_c\max(Q_1(c),Q_2(c))
=\max\bigl(\sup_cQ_1(c),\sup_cQ_2(c)\bigr).
$$

This compares selections from two images. It puts no bound on a new
mixed form, determinant or deflated quotient. A bounded mixture can
beat both images' chosen individual rows, as the main page shows.

When one cut separates from a group still following a common word,
each shifted evaluated sum on the balanced relation space is the
singleton coefficient times its deviation from the common affine map.
The evaluated rows are proportional. Before evaluation they instead
have the form
$a_j\lambda(c)(Z-z_0)+c_iH_j(Z)$. Their determinant may contain
$Z-z_0$ without being the zero polynomial.

For source 28, cuts $(0,3,4,24)$ have two-step words $11,11,11,00$.
The primitive two-shift polynomial determinant is

$$
(Z-28)(129140163Z+125394604),
$$

nonzero as a polynomial and zero at the source. The source-704
cofactor-95 bank $(21,31,37,41)$ also has a nonzero source-vanishing
determinant at shifts $(5,7)$, although its shifts $(5,6)$ have an
identically zero determinant. One shift pair does not settle all pairs.

## Exact deflation is a valid but incomplete repair

For a nonzero $\Delta\in\mathbb Z[Z]$ vanishing at $z_0$, divide
by its maximal power of the monic factor $Z-z_0$. The quotient is
an integer polynomial nonzero at $z_0$. Its full content and degree
must be recomputed before the polynomial consumer is applied.

The exact test covers 96 shift choices in six banks: six polynomial
zeros, 90 nonzeros, and eight nonzeros needing source-root deflation.
The following quotients have explicit identifications:

* The source-28 example above gives the ordinary primitive prefix at
  times 23 and 24, with ratio $16777216/254534767$.
* Source 28, cuts $(11,14,36,42,59)$, shifts $(3,4,5)$, gives
  $(6561Z+4708)(59049Z+50564)$. Both factors are ordinary primitive
  prefixes; the product ratio is $1073741824/1235228897$.
* The cofactor-95 bank at shifts $(5,7)$ and $(6,7)$ gives the same
  primitive pair $(3486784401,1018442048)$, a pullback of $2z-1$
  at time 27 and of small local forms at neighboring times.

Other tested quotients contain a fixed prefix factor and a larger
mixed linear factor. Absence of a match in the tested small-local-form
list is not a classification theorem. A useful same-source selection
estimate for these mixed quotients is open. The tests prove neither
a supplier nor a universal eliminant barrier.

## The rational consumer uses rational height

For $z=n/b>0$ with $\gcd(n,b)=1$, $b$ odd and $3\nmid b$, the
branches transport to $n\mapsto3n/2$ for even $n$ and
$n\mapsto(n+b)/2$ for odd $n$. Division by $b$ preserves parity,
two-valuation and the pd inequalities. The coordinate $x=n-b$ gives
the shortcut $3x+b$ map; its positivity is a separate condition.

For a nonzero integer linear evaluation,

$$
2^{v_2(An+Bb)}\le|An+Bb|
\le\max(n,b)(|A|+|B|).
$$

Its two-valuation equals that of $A(n/b)+B$, but the consumer constant
is $\max(n,b)$, not $n/b$. For $z=12/5$ and primitive form $Z+4$,
the normalized ratio is $32/5>12/5$, while the correct allowance is 12.

The primitive zero direction is $(b,-n)$. An integer form
$\lambda(Z-z)$ requires $b\mid\lambda$. Thus all-content and
stabilized-tail formulas must be reformulated with this primitive
direction and the integer evaluation $An+Bb$. A verbatim transfer of
the integer normalization chain is invalid; its complete rational
reformulation is not supplied here. The signed comparison map is
retained in its own coordinate and is not a positive-rational case
with denominator $-1$.

For integer $z_0$, the inequality $Q\le z_0$ is already the consumer.
Rewriting it in real-shadow coordinates is not a theorem that
divergence cannot force a contradictory height bound. Nor does L876
alone supply a finite shadow on every divergent H2 history.

## Controls and exact open implication

The signed map retains the shifted cycle $(4,6,9,4)$ and its zero
form $Z-4$. For the quinary map, $z=3x+1\equiv1\pmod3$ and growth
is $5/2$. The full-row algebra changes its powers and its internal
correction to $((p-1)P,(p-1)R-\sigma)$.

The finite signed source 64, starts $(5,8,12)$, $d=0$, contacts
$(2,4)$ has two-failure precisions $(17,16)$. Quinary source 22,
starts $(0,3,18)$, $d=0$, contacts $(4,6)$ has precisions $(26,24)$.
These are same-source algebra checks with no global-pd assertion for
the control banks. They do not inherit the base-three occurrence proof.

The remaining implication is useful complete primitive height on
moving banks of one hypothetical divergent positive H2 history.
Large contact, a finite improvement, unrestricted saturation and a
generic set argument each fail to supply that implication. None of
these failures refutes the target or every possible content supplier.
