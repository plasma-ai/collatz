---
name: theory/models_computation/tao_power_rate/L15087_moving_the_root_with_the_history
desc: |
  One may prescribe a logarithm squared number of bits
  at arbitrary positions after a growing cut, and many
  more if they are spread out.
tags: []
sources: []
id: L15087
statement: |
  Under the inputs below, in L15083 one may observe
  eta ln^2 m prescribed bits anywhere after the cut.
  The bound can also be local as specified below.
  The same whole record conclusions hold for positions
  chosen successively from earlier bit answers under
  the global bound.
  [map: shortcut and ordinary]
status: proved
tier: 0
depends_on: [L15075, L15076, L15083]
created: 2026-12-25T03:00:54Z
updated: 2026-12-25T03:00:54Z
---

# theory/models_computation/tao_power_rate/L15087_moving_the_root_with_the_history

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15087_moving_the_root_with_the_history/_proof|_proof]]: Before changing roots remove histories on which a few
changes can create many intervals with large counts.
The positive Fourier estimate handles the others.

***

**The positive sum over frequencies on a restricted
set of histories allows a different root at each history.**

## Statement

Take the signed input of L15075 and the positive sum and
separated interval bounds below. Use the conventions of
[[theory/models_computation/tao_power_rate/L15083_counts_and_scattered_bits/_index|L15083]].
All three estimates hold for any prescribed set of
$\le\eta\ln^2m$ bits in the last $N$ positions. There
is no condition on their locations. This includes
the projection assertion with its original error.
The full record estimates also hold if each successive
position depends only on previous bit answers.

For a fixed set of positions one can replace the total
limit on their number by the following local condition.
Fix $0<\delta<1$. At each boundary $s=m+kB\le H$
put $R=B\lfloor s^\delta/B\rfloor$. At most
$\gamma\ln^2s$ of the positions may lie in
$(s-2R,s+B]$. Here $\eta,\gamma$ are sufficiently
small in terms of $\delta$. The exponent in $E$ may also
depend on $\delta$.

## Standing

See [[../library/bobcik_2026_uniform_exact_depth_limits/histories|the history estimates]]
for the external inputs. We use the bound of singletaps
on the sum of nonnegative terms for a restricted set of
histories. Bobčík gives the parameters and uses this
bound in his signed estimate at a fixed root.

## How to verify

Read `ph_moving_root` in
`paper/parts/p04_backward_tree/prescribed_histories.tex`.
Check that the bad event is tested before translation and
that the translated count history and the concatenation
of replaced words determine the original count history.

## Roadmap

For $H=2m$ the local condition allows a bit every
$\lceil\sqrt m\rceil$ positions with $\delta<1/2$.
Keeping the entire suffix has the separate obstruction
of L15084.
