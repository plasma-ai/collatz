---
name: theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima
desc: |
  The state minimizing the tilted orbit has a computable limiting
  distribution. Its mass on each fertile head z is comparable to 1/z.
  Every invariant set has natural density. For an enumerable invariant
  set, the density to b plus a constant bits decides membership through
  2^b. The density of the basin of 1 is not evaluated.
tags: []
sources: []
id: L13778
statement: |
  Let T(x) = x/2 on even positive integers and (3x+1)/2 on odd ones.
  Let P(x) be the state T^h x at the first minimum over h >= 0 of
  2^(h/128) T^h x. A fertile head is an odd z >= 1 prime to three
  satisfying P(z) = z.
  (a) The law of P(x) for uniform x in [1,X] tends in total variation
  to a probability pi on the positive integers. On the integers of
  [2^n,2^(n+1)) weighted proportionally to 1/x the law is within
  O(n^(-1/6)) of pi in total variation. The law pi is computable in
  total variation by finite rational approximations. Its support is the
  fertile heads, with pi(z) comparable to 1/z there by absolute constants.
  (b) Every set B with x in B iff T(x) in B has natural density pi(B).
  Given an enumeration of such a computably enumerable B, the density
  is left computably enumerable. For some absolute integer k >= 1,
  an algorithm given that enumeration, b >= 1 and any rational upper
  bound within 2^(-b-k) of the density decides membership of every
  x <= 2^b. Conversely a membership oracle computes the density to
  arbitrary accuracy. For the basin of 1 the first algorithm can
  also give a common deadline for the finite first times to 1 among
  those inputs.
  [map: shortcut T]
status: proved
tier: 0
depends_on:
  - L13756
created: 2026-12-12T00:20:07Z
updated: 2026-12-12T00:20:07Z
---

# theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_proof|_proof]]: A random number of odd steps makes the output laws from different
heights close. Logarithmic averaging then gives the mass at each
tilted minimum by counting inverse words without fixing their time.
These masses give a finite decoder for an invariant set.

[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/evidence/_index|evidence/]]: Checks the inverse numerator, its uniqueness and packing at fixed
total, translation of a truncated negative binomial clock, and
the arithmetic margins in the block comparison.

***

**One computable probability gives the natural density of every
invariant set, and a bounded amount of information about that
density decides a finite table of membership questions.**

## Statement

On the positive integers use the shortcut map $T$ of the statement.
For $x\ge1$, minimize $2^{h/128}T^h x$ over $h\ge0$ and take the
state $P(x)$ at the first minimum. A fertile head is an odd integer
$z$ coprime to three for which $P(z)=z$.

For uniform input in $[1,X]$ the distribution of $P(x)$ converges in
total variation to a computable probability $\pi$. On the shell
$[2^n,2^{n+1})$ with weights proportional to $1/x$ the error is
$O(n^{-1/6})$. There are absolute constants $a,A>0$ with
$$
                a/z\le\pi(z)\le A/z
$$
at every fertile head. All other points have zero mass.

For every invariant $B$, meaning $x\in B$ exactly when $Tx\in B$,
the natural density exists and equals $\pi(B)$. If $B$ is computably
enumerable, this real is computably approximable from below. Given
an enumeration, a rational upper approximation with absolute error
at most $2^{-b-k}$ suffices to decide membership through $2^b$, for
one fixed integer $k$. Conversely membership as an oracle computes
the density to arbitrary accuracy. For the basin of 1 one can also
give a common time bound for the positive answers on that finite list.

## What it says

Every input $x$ can be mapped by a finite computation to a fertile
head at most $2x$ in its own component. Its mass is large enough
that a short interval enclosing the density of an enumerable union
of components bounds the part of the enumeration still needed to
recognize all members up to $x$. In particular the basin of 1 is
decidable if and only if its density is a computable real.

## What it does not give

An enumeration of visits gives lower bounds on the density. The
decoder needs an upper approximation with the stated precision.
The proof gives no such approximation from the enumeration alone.
It does not prove that every positive integer reaches 1 or that
any one of them fails to do so. The constants in the existence
proof for the algorithms are not evaluated.

## What was on file and what is new

[[theory/g2_divergence/L13707_tilted_head_four_density_equivalence_and_elementary_power_law/_index|L13707(a) compares the densities of survivors with reciprocal sums over tilted heads]].
Its proof gives upper and lower counts per head. Here averaging over
log heights after proving convergence avoids estimating a count at
a prescribed time. Randomizing the number of odd steps removes the
initial height from the output law. The result identifies a single
computable distribution and supplies an algorithm for recovering
finite membership tables from density information.

**The search behind this comparison.** Searches of the ledger, the
theory and research pages and the library cards for “tilted minimum”,
“tilted minima”, “computable probability”, “density of the basin” and
“density of every invariant set” located the tilted heads argument.
The comparison concerns this corpus only.

## Standing

Proved, tier 0, recorded by Plasma AI. The block comparison, harmonic
averaging over reverse words and decoding argument are derived on
[the proof page](_proof.md). Two readers, one from the Astra line and
one from the Sol line, checked the argument line by line and recomputed
the finite bounds. Both took the digit estimates as inputs.
No independent verification record is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13756_uniform_absolute_continuity_physical_entrance_laws/_index|L13756(a1) gives uniform lifting of high ternary digits with the time retained]].
Equation (E2) supplies the block comparison and (E3) controls changes
of inverse weights. No conclusion on hitting 1 from that card is used.

## How to verify

Read [the proof](_proof.md). From the repository root run

```sh
.venv/bin/python -O \
  wiki/theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/evidence/main.py
```

Use `--quick` for smaller ranges.
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/evidence/_index|The evidence page states which finite identities the checks cover]].

## Roadmap

- [x] Convergence in total variation, the mass at each head and the decoder.
- [ ] Independent adversarial verification for tier 1.
- [ ] For a decision procedure one would need upper approximations
  to the density of the basin of 1 with arbitrarily small certified error.
  [[research/kills_and_linear_floor/open_leads|The lead on the set of all orbits describes a separate missing upper estimate for escape]].
