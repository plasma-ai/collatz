---
name: theory/models_computation/tao_power_rate/L14125_joint_progression_comparison_for_translated_inputs
desc: |
  A prescribed residue class disappears from a joint list of
  shortcut counts and endpoints at the one-input threshold.
  The comparison also keeps the first entries below a cutoff.
tags: []
sources: []
id: L14125
statement: |
  Let N=log_2 X and nu=1-(log_2 3)/2. Sample x uniformly
  on X consecutive integers, or in one class there modulo
  q<=X^beta supported on fixed odd primes, 0<beta<1.
  Take a fixed list Y_i=s_i x+a_i positive on the interval,
  with arbitrary integer shifts and positive integer slopes
  of log size o(N). Use T(2n)=n, T(2n+1)=3n+2.
  For fixed eta>0, at p>=(log_2 q)/nu+eta N the two joint
  laws of all odd counts and endpoints at p are o(1) apart
  in total variation. One can include each first date, site
  and odd count at entry into [1,X^xi], 0<xi<1-beta, with
  a symbol for no entry. This works for first visits to
  every site of any prescribed set of size at most X^xi.
  For 1-beta<xi<1 the first site alone can have distance
  1-o(1) on a low interval. At p<=(log_2 q)/nu-eta N even
  one endpoint has distance 1-o(1). Including ell low bits
  of x with ell+log_2 q<=beta N shifts the threshold to
  (ell+log_2 q)/nu, with distance 1-1/q+o(1) below. Assume the finite-place rational Subspace Theorem.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13744, L13794, L13860]
created: 2026-12-19T17:42:08Z
updated: 2026-12-19T22:09:17Z
---

# theory/models_computation/tao_power_rate/L14125_joint_progression_comparison_for_translated_inputs

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14125_joint_progression_comparison_for_translated_inputs/_proof|_proof]]: Use a common binary observation for all the inputs in
each interval. Absorb the different carries and resample
the common observation once.

***

**The shift between inputs can be arbitrarily large. The
comparison preserves their dependence.**

## Two samples

All logarithms are binary. Write $T(2n)=n$, $T(2n+1)=3n+2$,
$J_t(y)=\sum_{j<t}(T^j y\bmod 2)$ and
$Z_t(y)=(J_t(y),T^t y)$. Put $\nu=1-(\log 3)/2$.
Assume the [[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]].

Let $N=\log X$ with $X$ a positive integer tending to infinity.
Fix $0<\beta<1$, $\eta>0$ and a finite set of odd primes.
Let $q\le X^\beta$ have all prime factors in that set.
Compare uniform $x$ in any interval of $X$ consecutive integers
with uniform $x$ in any one class modulo $q$ there.
Take any fixed positive number of forms
$$
                Y_i=s_i x+a_i>0
$$
on the whole interval, with $a_i$ integral and $s_i$ positive
integral, $\max_i\log s_i=o(N)$. All estimates are uniform
given any such bound on the slopes. For fixed $0<\xi<1-\beta$,
let $H(y)$ record the first date $h\ge0$ of $T^hy\le X^\xi$,
the site $T^hy$ and $J_h(y)$, using a separate symbol if
there is no such date.

## Joint comparison

If $p\ge(\log q)/\nu+\eta N$, the two laws of
$$
                 \big(Z_p(Y_i),H(Y_i)\big)_i
$$
have total variation distance $o(1)$. The norm is the supremum
over events. If $0\le p\le(\log q)/\nu-\eta N$, the distance
is $1-o(1)$ even for $T^pY_i$ alone, for any one $i$.

In particular the joint first entries and the joint eventual
meeting components forget the class. They can be read from
the displayed list. Coincident arguments still give identical
observations. This extends [[theory/models_computation/tao_power_rate/L13794_progression_forgetting_time/_index|L13794]]
on prescribed progressions using the simultaneous comparison
method of [[theory/models_computation/tao_power_rate/L13860_simultaneous_forgetting_on_a_rational_grid/_index|L13860]].

## Retaining low bits

Suppose $\ell\ge0$ is integral and $\ell+\log q\le\beta N$.
Include $x\bmod 2^\ell$ in the observation. The upper bound
still holds with threshold $(\ell+\log q)/\nu$ in place of
$(\log q)/\nu$, with the same margin $\eta N$.
Below that threshold by the same margin, the distance
is $1-1/q+o(1)$ even for the retained bits and one endpoint.
The bits are observed in both experiments. No assertion
conditional on each individual binary word is needed.

## More general targets

With or without the bits the upper estimates allow replacing
$H$ by all first visit dates and odd counts for **every**
site in a prescribed set of at most $X^\xi$ positive integers,
including absence. Choose the sets before sampling $x$, using the same sets in
both experiments. They can differ across coordinates.

For $1-\beta<\xi<1$ there are examples where the first site
in $[1,X^\xi]$ alone, with the absence symbol, has distance
$1-o(1)$.

## Roadmap

The case of equality at $1-\beta$ remains open.
