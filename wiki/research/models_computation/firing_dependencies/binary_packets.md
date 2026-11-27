---
name: research/models_computation/firing_dependencies/binary_packets
desc: FIFO color projections carry an exact extra-unit phase credit; full binary packet expansion conjugates the native-complement descent.
tags: []
sources: []
created: 2026-10-27T09:29:21Z
updated: 2026-10-27T09:29:21Z
---
# research/models_computation/firing_dependencies/binary_packets

***

This analysis uses the literal input and notation of
[[research/models_computation/firing_dependencies/_index|the firing-network
sketch]]. Its identities are author-recorded; neither is a cycle exclusion.

## Two colors and the missing processor state

For odd input \(k\), the source \(S=Q+(k-1)\mathbf1\) is even.
Color each site's ordered FIFO arrival stream alternately upper and
lower. Every dyadic \(Q_i\)-packet consumes \(Q_i/2\) chips of each
color. Each color starts with exactly \(S/2\) chips.

A native packet of odd size \(m\) emits \((m+1)/2\) upper chips on odd
firings and \((m-1)/2\) on even firings; lower chips have the opposite
phase. At firing count vector \(v\), the lower counts are

\[
 \left\lfloor
   \frac{S_i+m v_{i-1}-Q_i v_i}{2}
 \right\rfloor,
\]

and the upper counts use ceilings. A lower processor is enabled exactly
when the original source-\(S\) processor is enabled; an upper processor
is enabled exactly when the source-\(S+\mathbf1\) processor is enabled.
Their complete odometers are therefore \(u(k)\) and \(u(k+1)\).

At unit return \(x=u(1)\), all \(x_i\) are odd. After \(x\) firings,
the upper system has its initial chip counts \(Q/2\) again, but every
processor's output phase has flipped. From this state it performs the
lower-phase avalanche, ending at \(Q/2-\mathbf1\); its complete
odometer is \(2x\). Repeating the first phase for free would restore
the missing extra input unit. Chip-count equality alone is not equality
of processor states.

These identities hold for every even threshold and odd production,
including both positive production-five controls and the threshold-10
production-three control. On the rational fixtures at input \(d\),
the upper channel represents input \(d+1\), not another unit return.

## Full binary packet expansion

Replace a site of threshold \(Q_i=2^a\) by a chain of \(a\) processors,
each with threshold two. Internal firings merge two size-\(2^j\)
packets into one size-\(2^{j+1}\) packet. The final firing consumes a
size-\(Q_i\) packet and emits \(m\) singletons at the next site's first
processor.

Initially place one packet at every level. These are disjoint groups
of the original \(Q_i-1\) chips, of sizes \(1,2,\ldots,2^{a-1}\).
Retain the \(k\) external input chips as \(k\) additional singletons
at the first level. Thus no new input is hidden in the representation.

Decode stable bits by \(c_i=\sum_j2^j\beta_{i,j}\). Internal mergers
preserve the original site's chip total, and an enabled final processor
exhibits \(Q_i\) available chips there. Every binary legal execution
therefore collapses to an original legal execution. Conversely, normalizing
the binary packets permits any enabled original firing. Stabilization
decodes exactly and the last processor's odometer is the original
odometer.

For unit return all final bits are one. A production-\(m\) edge with
\(m\ge3\) forces the successor's last firing to occur later: the new
packet cannot fit in its final bit. Production-one edges interrupt
these directed requirements. The condition holds on the terminal and
positive controls and supplies no contradiction.

A proposed proper prefix with an all-even remaining quota and current
counts at most two is impossible. All expanded productions are odd,
so the current counts must have the parity of the final counts, namely
one. Being nonnegative and at most two, they must all equal one.
That state is already stable and cannot have a positive legal remainder.
This pinpoints the failed bounded parity-normalization transfer.

## Conjugacy of the native-complement operation

The expanded native box has entries \(0,\ldots,m-1\) at first
processors and zero at internal processors. These are exactly the
original native input vectors placed at the singleton levels.
Stabilization correspondence intertwines the native involution \(G\)
of [[theory/models_computation/cyclic_firings/L5772_native_cube_successor/_index|L5772]].

Bitwise stable complement also intertwines \(F\), since

\[
 \sum_j2^j(1-\beta_{i,j})=Q_i-1-c_i.
\]

Therefore the entire expanded \(H=GF\) chain decodes to the original
chain. Retaining the internal binary packets and then applying the
same native-complement operation supplies no additional states or
ordering condition. This is a conjugacy of one specified operation,
not a general impossibility theorem about binary ancestry.

## Evidence scope

The [[research/models_computation/firing_dependencies/evidence/_index|exact
driver checks both color projections and two binary legal orders]] for
terminal \((2)\), both rational fixtures at inputs \(1,d\), both
positive production-five controls, and the parity witness \((1,2,2)\).
It checks native complementation on every native vector for those
fixtures. The threshold-10 control checks the one-bit phase identity;
it has no full power-of-two chain expansion.
