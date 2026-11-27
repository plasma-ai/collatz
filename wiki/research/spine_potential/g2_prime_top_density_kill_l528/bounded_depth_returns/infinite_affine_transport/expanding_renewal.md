---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/infinite_affine_transport/expanding_renewal
title: "Expanding pole renewal on one paid finite source"
desc: "Exact expanding return cylinders, a paid renewal after seed exhaustion, and an arbitrary-wait family whose failed guards leave ordinary completion open."
tags: []
sources: []
created: 2026-10-28T10:18:00Z
updated: 2026-10-28T10:18:00Z
---

# Expanding pole renewal on one paid finite source

***

The [general renewal sketch](pole_renewal.md) needs literal returns
paid by one ordinary source. An expanding self-return supplies a
useful test of that requirement; it does not supply coverage.
[[theory/g2_divergence/L9390_expanding_pole_grammar/_index|L9390 gives its exact word identities, conditional whole-future bound, and finite paid witness]].

Put $P_3(s)=(27s-1,7s-1)$ and

~~~text
U = 0101101101100101111
V = 0111110110111010100.
~~~

Both words have twelve ones. The paired branches return to $P_3$
by the exact partial maps

$$
R_0(s)=\frac{531441s+194439}{524288},
\quad s=384265\pmod{524288},
$$

$$
R_1(s)=\frac{1594323s+388878}{1048576},
\quad s=605702\pmod{1048576}.
$$

The latter prepends one common odd step. Both slopes exceed one.
The domains are disjoint: the first requires odd $s$, the second
$v_2(s)=1$. They are guards on the current integer, not choices
available at will.

## Conditional full-future consequence

Every infinite literal concatenation of these blocks has insertion
bound four, including all junctions, and maximum odd-run length five
in each tape. If one positive integer $s$ realizes such a path,
the boundary parameters and both whole orbits tend to infinity.
Their full depth envelopes are at most fifteen. Thus
[[theory/g2_divergence/L4506_depth_envelope_h2_transfer/_index|the envelope criterion gives H2]]
on both orbits, yielding a counterexample to L528. Positive ordinary
completion is the unresolved premise; no such counterexample is
asserted.

The formal paths exist in the 2-adics. For independently chosen
blocks with probability $\alpha$ of the longer block, both parity
densities are $(12+\alpha)/(19+\alpha)>\log_3 2$. The levels remain
between zero and three, and there is no identity gauge.
These correlated tapes refute an unrestricted assertion that only
merger can transmit supercritical bias. They do not contradict the
[iid-input theorem](bernoulli_limits.md).

The words avoid $000$. Their finite coefficient bank therefore
fails the word-completeness hypothesis of
[[theory/g2_divergence/L4539_finite_algebraic_transport_rigidity/_index|L4539's finite nonvertical rigidity theorem]].
It is not an unbounded coefficient construction. One must neither
apply that theorem without its hypothesis nor call this finite bank
a solution of the unbounded-family obligation.

## A literal post-seed return

L9390 retains the exact 349-bit parameter and code

~~~text
W = 1110010101000010010.
~~~

With one payment $n=8s_0-1$, $m=7s_0-1$, the comparison
$x_t=T^{t+3}(n)$, $y_t=T^t(m)$ reads nineteen blocks. The
least initial residues after eighteen and nineteen blocks are
identical, despite precision increasing from 350 to 369. The
original has 352 bits, so the last block occurs after its digits
are exhausted as well. It stays above the original floor.

This disproves a fresh-nonzero-digit cost at every return. It does
not supply an all-length source: the returned parameter satisfies
neither next guard. The first original descent is clock 408; the
complete pair converges with maximum insertion depth twelve.
The finite bound four cannot be carried past the failed guard.

The simpler one-block payment $s=605702$,
$(n,m)=(4845615,4239913)$, returns at comparison clock 20 to
$s'=920949$, also outside both domains. That finite first
failure is already enough to rule out automatic iteration.
The least homogeneous source-prefix multiplier within $U$ is
$6561/32768$; one initial common odd pays the strict floor margin
$531441/524288>1$. The floor alone does not replenish a guard.

## All common-odd waiting lengths

At $P_3(s)$, the forced common-odd waiting length is $r=v_2(s)$.
Write $s=2^r u$ with $u$ odd. After those steps the parameter
is $3^r u$, so $U/V$ is available exactly when

$$
3^r u=384265\pmod{2^{19}}.
$$

If available, the return is

$$
R_r(s)=\frac{3^{12+r}s+2^r194439}{2^{19+r}},
\qquad
u=384265\,3^{-r}\pmod{2^{19}}. \tag{1}
$$

All these blocks have insertion bound four. Common waits add no
insertions and the output word ends with zeros. Thus an infinite
ordinary realization retains the full-future insertion consumer
of
[[theory/g2_divergence/L9387_short_insertion_amplitude_transport/_index|L9387]].
With unbounded waits, source H2 must still be supplied; a maximum
odd-run length five is no longer available.

Cofinal pole returns also give the amplitude comparison needed by
L9387 for a divergent source. To see the fixed-shift convention
explicitly, let $P_n(t)=3^{q_n(t)}/2^t$ and
$F_n(t)=(T^t(n)+1)/P_n(t)$. At a comparison pole, equal block
odd counts give $F_y(t)=(7/8)F_n(t+3)$. The constant remains
fixed through every return; no gauge or output is repaid.

Equation (1) does not repair the paid nineteen-block endpoint:
its forced wait is one, after which its residue is $412969$
modulo $2^{19}$, instead of $384265$. The exact one-block tests
$r=0,1,2,3,8,16,32$ retain their different positive initial
parameters and all fail their next guards. Every positive-wait
test pays its source floor; the zero-wait test does not.

Arbitrary waits leave the coefficient at its pole, followed by
the same finite excursion. The family has unbounded word lengths,
not unbounded coefficients. A further repair must follow the
actual failed-guard excursion or construct genuinely new
coefficients. The [ordinary-completion problem](ordinary_completion.md)
records the exact remaining arithmetic and tested alternatives.
