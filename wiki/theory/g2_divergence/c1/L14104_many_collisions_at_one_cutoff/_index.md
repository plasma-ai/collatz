---
name: theory/g2_divergence/c1/L14104_many_collisions_at_one_cutoff
desc: |
  One cutoff gives many keys with more than one inverse
  transition. This holds both for the affine key with two
  generations of data and, at any fixed lattice depth,
  for the pure lattice key with one generation.
tags: []
sources: []
id: L14104
statement: |
  Use the positive C-map (n/2 on evens, 3n+1 on odds)
  and its odd inverse tree. At cutoff X take all odd y
  prime to three with 5<=y<=X and a nonempty child window.
  Count each key with at least two distinct outputs once.
  Let F(X) use sigma_1 and the two-generation record D2
  of L163. Let G_d(X) use (y mod 27,T,kappa,B_d) and
  the one-generation child multiset of L133, with full
  window length T and both cuts through depth d.
  For odd a>=7 put 3X+1=(8^a-1)/7. Then F(X)>=a-4.
  For every integer d>=1, G_d(X) is at least the number
  of integers j in [2,a-3] with 8^(a-j)>1800*3^d.
  Thus G_d(X)>=a-O_d(1) for each fixed d. Both separate
  lower bounds persist on pooling the records computed at
  X, X+1234 and 2X+1 with unchanged keys.
  [map: C backward tree]
status: proved
tier: 0
depends_on: [L133, L163]
created: 2026-12-19T01:56:51Z
updated: 2026-12-19T02:01:05Z
---

# theory/g2_divergence/c1/L14104_many_collisions_at_one_cutoff

[[theory/g2_divergence/c1/_index|..]]

[[theory/g2_divergence/c1/L14104_many_collisions_at_one_cutoff/_proof|_proof]]: Use two paths with exponents one and two.
One drop changes in the first child's multiset.
The first children also witness a lattice collision.

***

**Both collision counts can grow at least logarithmically
in the cutoff. All pairs used for the lower bounds
occur at the single cutoff $X$.**

## Two counts

Use the positive map $C(n)=n/2$ for even $n$ and $3n+1$
for odd $n$. At cutoff $X$ take all odd $5\le y\le X$
prime to three with at least one odd inverse child at most
$X$. Count a key once if its set of outputs contains at
least two distinct records.

* $F(X)$ uses the full affine key $\sigma_1$ and the
  ordered two-generation record $D_2$ of
  [[theory/g2_divergence/c1/L163_affine_filtration_growth/_index|L163]].
* $G_d(X)$ uses $(y\bmod27,T,\kappa,B_d)$ and the
  one-generation child multiset of
  [[theory/g2_divergence/c1/L133_boundary_consumption_transitions/_index|L133]].
  Here $B_d$ keeps both pure lattice cuts at each
  depth from one through $d$.

Both keys keep the full window length $T$ and slack
$\kappa$. Both outputs retain scale drops even for
children divisible by three at the last generation.

For odd $a\ge7$ take $3X+1=(8^a-1)/7$. Then
$$
 F(X)\ge a-4,\qquad
 G_d(X)\ge\#\{2\le j\le a-3:8^{a-j}>1800\cdot3^d\}
$$
where $j$ runs over integers and $d\ge1$ is integral.
In particular $G_d(X)\ge a-O_d(1)$ for each fixed $d$.
Pooling the records from $X,X+1234,2X+1$ preserves
each bound. Compute each record at its own cutoff and
take the union of output sets per unchanged key.

## Significance

The [[research/g2_divergence/c1/affine_filtration_growth_l163/doors/census_constancy/_index|affine census]]
and [[research/g2_divergence/c1/boundary_consumption_transitions_l133/doors/census_constancy/_index|lattice census, target (ii)]]
ask whether the small measured counts persist.
The bounds rule out any uniform constant at fixed depth.
The measurements stand. In particular $\sigma_1$ still
determines the one-generation multiset. The two counts
use different keys and different outputs.

## Standing

Proved, tier 0, recorded by the author. L133 and L163
supply the definitions. The proof uses elementary
inequalities. The adjacent-cutoff examples in L163(c)
and the two-cutoff examples in
[[theory/g2_divergence/c1/L152_straggler_nonemptiness/_index|L152]]
give context for the distinction between one and many
colliding keys.

## How to verify

At each scale check every affine bit at both roots.
Compare sums of drops within their first children's
multisets, then bound the distance to the nearest
separating lattice cut. The scale is recoverable from
either key, so different indices count separately.

## Roadmap

- [x] Decide constancy for both censuses.
- [ ] Determine exact counts as functions of the cutoff.
- [ ] Analyze further generations of the affine filtration.
- [ ] Independent adversarial verification for tier 1.
