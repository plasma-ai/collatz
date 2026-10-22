---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/bounded_climb_exit_rank/cyclic_returns
desc: The exact cyclic switch identity, signed and rational controls, and the unresolved well-foundedness and integer-zero obligations of adaptive return words.
tags: []
sources: []
created: 2026-10-21T04:42:46Z
updated: 2026-10-21T04:42:46Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/bounded_climb_exit_rank/cyclic_returns

## Why the cyclic product has no strictness

Suppose a cycle has been split into maximal repetitions of raw types
$\sigma_i=(k_i,e_i)$, with $r_i$ copies between entrances $x_i$ and
$x_{i+1}$. Assume that none of the coordinates used is zero. Define

$$
R_\sigma(x)=\frac{|N_\sigma(x)|}{3^{\nu_3(N_\sigma(x))}},\qquad
C_i=\frac{R_{\sigma_{i+1}}(x_{i+1})}
          {R_{\sigma_i}(x_{i+1})}.
$$

The same-type identity gives

$$
R_{\sigma_i}(x_{i+1})
=2^{-r_i(k_i+e_i)}R_{\sigma_i}(x_i).
$$

Multiplying around the cycle cancels all the entrance norms and yields

$$
\prod_i C_i=2^{\sum_i r_i(k_i+e_i)}.                \tag{1}
$$

Thus a proposed strict upper bound by the right side would exclude the
cycle, but it is not a consequence of the identity: the exact switch
prices repay every same-type decrease. Counting 3-adic gains in both the
run and the switch does not create a second independent budget.

At a switch the full relation remains

$$
d_\sigma N_\tau=d_\tau N_\sigma+D_{\sigma\tau}.
$$

Both $d$ factors are units at 3. Unequal ternary depths on the right give
the smaller depth; equal depths may cancel. For distinct types with the
same $e$, direct factorization gives

$$
\nu_3(D_{(k,e),(l,e)})
=\min(k,l)+\nu_3(2^e-1).
$$

This describes resets exactly in that case, but it does not impose the
strictness missing from (1).

## Controls that keep the hypotheses visible

The actual negative cycle through $-17$ has run entrances $-17,-41$ and
types $(4,1),(3,3)$. Its switch product in (1) is $2^{11}=2048$.
The constant-type negative cycle through $-5$ has a zero coordinate and
is outside (1), as is the trivial positive cycle through 1. The fixed
point $-1$ has no finite odd climb and is outside the run convention.

There is also a positive rational cycle with odd denominators and raw
run entrances

$$
\frac{319}{13}\ \xrightarrow{(2,1)}\ \frac{367}{13}
\ \xrightarrow{(2,1)}\ \frac{421}{13}
\ \xrightarrow{(1,1)}\ \frac{319}{13}.
$$

Parity here is numerator parity after reduction to an odd denominator.
The minimum exceeds 3, every climb is at most two, and the switch product
is $2^8=256$. Multiplication by 13 gives the literal integer cycle

```text
319, 485, 734, 367, 557, 842, 421, 638, 319
```

for the map with odd branch $(3x+13)/2$. Neither is a nontrivial positive
integer cycle of $3x+1$. They show exactly why positivity, the local
valuation guards and the switch identity alone do not isolate the desired
integer model. The L865 evidence reconstructs both controls.

**Post-mortem.** The attempted cyclic bound is an identity with the desired
strict inequality left unproved. This rejects that argument, not every
cycle-specific bound. A repair must use the integer closing condition in
a way that excludes the rational control; a sign-blind derivation also
has to face the negative cycle.

## Adaptive words: what is held

For any chosen word $w$, retain its entire affine triple $(p,q,c)$ and
the full integer coordinate

$$
N_w(x)=(p-q)x+c.
$$

This includes every switch offset inside the word. L865 computes its
exact maximal repetition and gives a positive integer 3-free norm that
decreases by $q$ on each repetition when $N_w(x)\ne0$. The $WV$
example in the rank-failure account demonstrates a concrete repair of a
fixed-word failure by enlarging the actual word. It does not prove that
successive enlargements terminate.

L865 also gives the exact size restriction

$$
2^{ar+1}<3^a(x+1)                                  \tag{2}
$$

whenever $x>0$, $N_w(x)\ne0$, $a=|w|$, and $r$ copies with an odd
endpoint are actual. In particular, two copies with

$$
2^{2a+1}\geq3^a(x+1)
$$

force $N_w(x)=0$. Equivalently, a nonzero double copy must have
$a<\log_{4/3}((x+1)/2)$. This bound depends on the integer at the
entrance. It explains a concrete distinction from a fixed finite
catalogue: enlarging the catalogue with the entrance height can capture
patterns that evade every fixed catalogue in L866.

## A tested merge normalization fails

Changing the word also changes its affine coefficients. A natural attempt
to remove their size is, at a fixed origin $n$, the integer quantity

$$
Q(w,n)=2^{-|w|}\operatorname{free}_3(N_w(n)).
$$

If the actual word ends at $y\ne n$, its defining identity gives
$N_w(n)=2^{|w|}(y-n)$, so

$$
Q(w,n)=\operatorname{free}_3(y-n)=R_w(y).             \tag{3}
$$

The last equality is the same-word identity: multiplication by $p$ adds
only powers of 3 and division by $q$ removes $2^{|w|}$. Thus this also
tests the unscaled 3-free rank at the current endpoint, with the word
adapted to the complete prefix.

This normalization fails on an actual merge. With $W=(110)^3 10$ and
$V=(110)^4 10$, the exact segment has

$$
n=193616891,\qquad T^{11}(n)=206757883,\qquad
T^{25}(n)=248389615.
$$

It follows $WV$, all its positive-time values exceed $n$, and the climbs
are at most two. Also $n\equiv2\pmod3$, so the witness does not depend
on an initial multiple of 3. Both displayed displacements are prime to 3,
and (3) increases from 13140992 to 54772724. The L866 evidence checks
every shortcut step.

**Post-mortem.** Dividing by the full word denominator removes the
coefficient growth but leaves an actual displacement that can increase.
The coordinate at the origin before normalization also increases. Enlarging a
word can repair its future same-word dynamics without paying for the
change itself. A strict lexicographic reward for arbitrarily increasing
word length would instead lose well-foundedness. Neither is the missing
amortized control.

## Open deciding steps

An adaptive candidate must keep the literal word, its anchor and the full
signed quotient in the exact switch equation. Incorporating an entire
return is algebraically exact, but (3) shows that its endpoint 3-free norm
alone remembers only displacement from that anchor. The simple rule of
retaining the whole prefix with this norm has failed. A revised selection
rule can use proper return words at moving anchors and amortize changes
against the full state. The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/bounded_climb_exit_rank/height_selected_returns|binary-height selection rule]]
has a complete local theorem in L867, while its full amortization remains
open. The generic adaptive construction has the following obligations.

1. **Well-founded changes of word.** Give a rank or a finite bound, allowed
   to depend on the fixed initial minimum and climb cap, that survives
   every change of word along actual reachable states. Formula (2) bounds
   repetitions of one word at one height. It does not bound the heights,
   the number of different words, or the number of changes. Treating an
   increasing dictionary length as decreasing progress would not be a
   well-founded argument.
2. **Contracting zero coordinates.** If a selected word has $q>p$, its
   zero coordinate is the positive rational point $x=c/(q-p)$. If that
   point is an integer, endpoint integrality makes the whole word an
   actual positive cycle. Positivity excludes zero coordinates for
   expanding words, but gives no such exclusion for arbitrary contracting
   words. L867 closes this obligation for its specific height selector,
   using a minimum split, the qualified L328 measure and a finite
   reduction. Other selectors require their own arguments.

The second obligation includes the original cycle equation for a whole
period. Merely selecting that whole period and naming its coordinate zero
does not advance the proof. The height selector supplies a genuine
restriction: its selected word cannot be a nontrivial positive integer
period, even at an anchor away from the minimum. It does not force a
whole longer period to be selected. A procedure depending only on a fixed
finite catalogue and magnitude-monotone labels is already excluded by
L866; the live candidate retains the unbounded information specified
above, with its cross-word inequality still to be proved.

The current supported choice is therefore to abandon the finite-coordinate
monotone rank architecture. The complete bounded-climb theorem and the
cycle-specific replacement remain open. The local zero case is closed
for the specified selector; a global switch budget is still missing.
