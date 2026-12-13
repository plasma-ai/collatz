---
name: theory/models_computation/tao_power_rate/L13834_tail_of_the_greatest_offset
desc: |
  The largest inverse offset has an inverse square
  tail. Its constant is determined by the limiting
  increment of the second moment at finite depth.
  Distinct inverse words of equal length have
  integrable overlap at the critical exponent.
tags: []
sources: []
id: L13834
statement: |
  Use M_n and M of L13832 with ternary Haar
  probability m. Let U_n be the integral of M_n^2,
  and put mu=ln(3)-(4/3)ln(2). There is a constant
  C in (0,infinity) such that U_(n+1)-U_n tends
  to 2 mu C and Y^2 m{M>Y} tends to C. For each
  fixed j>=1 the sum of the squared contributions
  from the j-gap words, less their largest square,
  is integrable. A word acts on M by its affine
  slope times M at its inverse, set to zero unless
  the inverse is a ternary unit.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13779, L13832, L13833]
created: 2026-12-13T11:35:55Z
updated: 2026-12-13T11:40:47Z
---

# theory/models_computation/tao_power_rate/L13834_tail_of_the_greatest_offset

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13834_tail_of_the_greatest_offset/_proof|_proof]]: Stop forward slopes to get a lower bound.
Control intersections by fixing the shorter
word. The integrable excess of squares on
inverse branches gives the signed error in
a renewal equation.

***

**The cost of a large inverse offset has an exact
leading constant.**

## Statement

Use the shortcut $T(2x)=x,T(2x+1)=3x+2$. Let $m$
be Haar probability on the ternary integers, with
$m$-mass $3^{-n}$ per residue modulo $3^n$.
As in [[theory/models_computation/tao_power_rate/L13832_odd_threshold_crossings/_index|L13832]],
write $M_n(z)$ for the largest real affine offset
of a word of $n$ odd returns admitted at $z$. A word
acts by a succession of maps $u\mapsto(3u+1)/2^g$
with positive integer gaps $g$. It is admitted if the
inverse at $z$ is a ternary unit. Use zero for an
empty list. Put $M=\sup_n M_n$, $M_0=0$ and
$$
 U_n=\int M_n^2\,dm,\qquad \mu=\ln3-\tfrac43\ln2.
$$
There is a constant $0<C<\infty$ such that
$$
 \lim_{Y\to\infty} Y^2 m\{M>Y\}=C,\qquad
 \lim_{n\to\infty}(U_{n+1}-U_n)=2\mu C.                       \tag{1}
$$

For a word $w$ with slope $L_w$ and inverse $I_w$
write $J_w(z)=L_w M(I_w z)$ on its admitted set
and zero elsewhere. At each fixed length $j\ge1$,
$$
 \int\left(\sum_{|w|=j} J_w^2-
                  \sup_{|w|=j} J_w^2\right)\,dm<\infty.       \tag{2}
$$
Define the excess in (2) at each terminal by integrating
the number of squares above a level, less one and
truncated below at zero, over all positive levels.
This gives the displayed difference almost everywhere.
In particular the smaller square of any distinct pair
of words of that length is integrable.

## What it says

The tail and the growth of the second moment have
one common coefficient. For distinct fixed histories
of the same length, the leading tail contributions add
when the threshold tends to infinity.

## What it does not give

The histories in (2) have fixed length. The bound
does not control an arbitrary growing list of
shifts on the ternary integers.

## Comparison

[[theory/models_computation/tao_power_rate/L13779_sharp_ternary_density_tails_and_collision_growth/_index|L13779]]
treats a density given by a sum of branches.
Here the recursion takes a maximum with a separate
additive term on each branch. Its renewal equation
has a signed error.

The search covered greatest offsets, maximum offsets,
critical squares and inverse square tails in the ledger,
theory, research and library.

## Standing

Proved, tier 0, recorded by Plasma AI. L13832 supplies
integrability below order two. The branch rule is
from L13833. The renewal argument uses the log steps
of L13779.

## How to verify

Check both stopping rules, the count of intersecting
longer words at each depth difference, and the sign
of each term in the renewal integral. Integrate the
excess before taking limits of the second moments.

## Roadmap

- [x] Determine the tail constant from second moments.
- [ ] Independent adversarial verification for tier 1.
- [ ] Obtain an error term in the tail asymptotic.
