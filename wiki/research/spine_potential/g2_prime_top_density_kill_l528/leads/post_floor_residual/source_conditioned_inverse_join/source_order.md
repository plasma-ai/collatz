---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/source_order
desc: "Noncontracting transport and exact source-order exclusions leave two separate gaps: compare larger realized heads beyond the carry thresholds, then force a first strict gain."
tags: []
sources: []
created: 2026-10-26T17:00:00Z
updated: 2026-10-26T20:04:31Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/source_order

***

The target is an actual improving join on a fixed positive integer
backbone. Counts, lengths, and early source bits may all change.
Source ordering is a possible comparison tool inside that construction;
it is not a replacement target and does not supply a first gain.

## Argument and remaining obligations

Use shortcut \(T\), \(x_t=T^t(n)\), \(A_t=3^{O_t}/2^t\),
\(L_t=x_t/A_t\), and \(S(n)=\min\{t\geq1:A_t<1\}\).
Write NE for \(S(n)=\infty\). A head with length \(M\), odd
count \(P\), and carry \(C_v\) has clock \(k=3^P/2^M\).

1. [[theory/models_computation/pair_trace/L6001_coefficient_stopping_divergence_bridge/_index|L6001 reduces absence of divergence to absence of NE positive sources]].
   The nontrivial positive-cycle obligation remains separate.
2. [[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000 bounds reciprocal carry on a nonrepeating positive orbit]],
   so a divergent orbit has finite completion \(L(n)>n\) and
   \(A_t\to\infty\).
3. In its joining class choose a minimum-completion positive
   representative, and, if necessary, the least numerical source
   among ties. There are finitely many candidates below any given
   completion bound because \(L(y)>y\).
4. [[theory/models_computation/pair_trace/L6008_inverse_clock_calculus/_index|L6008 attains the maximum inverse clock]]
   \(\kappa(x)\). Every minimum representative is tight:
   \(\kappa(x_t)=A_t\) for all \(t\). A strict gain would reduce
   its completion. A gain-one join from a smaller source would
   contradict the optional numerical tie-break.
5. [[theory/models_computation/pair_trace/L6012_noncontracting_join_transport/_index|L6012 transports any noncontracting improving head]]
   to an NE source below \(L(n)\). Every prefix of an attaining
   head is itself optimal. No independent NE-membership oracle is
   needed after a guarded head has been constructed.
6. [GAP COMPARISON] Prove an actual carry exchange or an exclusion
   when the sufficient tests below do not decide
   [[theory/models_computation/pair_trace/L6015_noncontracting_source_order/_index|source order]].
   Its assertion is that some attainer is at most \(n\); an exchange
   must preserve the endpoint and supply at least the competing clock.
7. [GAP FIRST GAIN] Force a head with \(k>A_t\) on a tight
   minimum-completion representative, or an actual smaller tie.
   Source order alone is compatible with \(\kappa(x_t)=A_t\)
   indefinitely. No implication from step 6 to this step is proved.
8. A successful no-divergence supplier would still need the separate
   cycle argument for full convergence. The original all-start
   smaller-source JOIN, centered-prefix bound, and signed
   survival-transport estimate remain open.

Steps 1 through 5 are author-recorded consequences at their cited
standing. Neither gap is declared refuted. There is no claim here
that source order is a strictly weaker keystone.

## Full source and incoming-head guard

Every candidate must satisfy

\[
 3^P\mid 2^M x_N-C_v,\qquad
 y=\frac{2^M x_N-C_v}{3^P}>0.
\]

For an incoming head \(a=(h,Q,C_a)\) followed by \(v\), the
complete condition is

\[
 3^{P+Q}\mid
 2^{h+M}x_N-3^P C_a-2^h C_v.                    \tag{1}
\]

With \(\Theta=k/A_N\), the exact physical source identity is

\[
 \Theta y=L_N-\frac{C_v}{2^M A_N}\leq L(n).       \tag{2}
\]

Local integrality of a replacement suffix does not imply (1).
For a source bound \(L\), two positive sources below \(L\) cannot
keep the same first \(h\) bits once \(2^h>L\); an improvement
then has to change an early bit. L6011's fixed periodic pumping
bound still allows unbounded, nonperiodic choices of complete heads.

At a fixed actual source cylinder, changing the endpoint by
\(3^{O_N}j\) changes its original source and physical height by
\(2^Nj\). When positivity and bounded height select the zero
lift, no fresh ternary phase is available. The binary progression
certificates below concern each fixed lifted integer separately;
they do not resample it along its orbit or transfer the result
to a different prescribed source.

## What the noncontracting transport decides

For \(t<S(n)\), a noncontracting head with \(k>A_t\) and
\(\gamma=k/A_t\) satisfies

\[
 y<L_t,\quad
 S(y)=M+\min\{u\geq t:A_u(n)<1/\gamma\}-t,\quad
 (3/2)^P>A_t.
\]

On an NE backbone its source is NE. The finite pool of improving
attainers implies that \(\kappa(x_t)/A_t\) eventually stabilizes:
each supplier has one first entrance and a constant future clock
ratio. There is no effective last-entrance bound. Deciding all
future entries by simply waiting for every possible source either
to contract or to hit the backbone is not a proved terminating
algorithm.

The named long fixtures delimit the hypotheses.

| Backbone endpoint | Actual source | Length, count | Role |
| --- | --- | --- | --- |
| \(T(81)=122\) | 71 | 50, 32 | Improving noncontracting head; not a maximum |
| \(T(81)=122\) | 27 | 55, 36 | Attains the maximum |
| \(T(81)=122\) | 54 | 56, 36 | Improves, but its first edge contracts |
| \(T(511)=767\) | 447 | 23, 15 | Unique improving source |
| \(T^{24}(31)=251\) | 27 | 27, 19 | Pre-contraction gain \(9/8\) |
| \(T^{59}(27)=23\) | 15 | 1, 1 | First gain, at the coefficient dip |

The complete source pool certifies that 27 is tight through time 58.
Its visits to 31, 47, and 251 at times 3, 4, and 27 are valid and
are not gains from those endpoints as empty sources. In particular
the empty source 31 at time 3 of the 27 orbit has relative
clock \(8/9\). Conversely the actual three-step head from 27
into 31 already gives 31 an incoming gain \(9/8\) at time zero.

The retained 39-symbol source \(1065252552699\) joins
\(33289142271\) at \(1641776823974\), with lengths 39 and 34,
counts 25, gain 32, and \(C_w-32C_v=-27\cdot3^{25}\).
Its shorter head is not deep under \(2^M>2y\).
Conversely \(268435455=2^{28}-1\) at time 30 joins
\(134217727=2^{27}-1\) in 29 steps at \(5719198113740\),
with both odd counts 28 and gain two. It is deep under that test
and is still an initial-run identity. Depth does not exclude
source-dependent run constructions.

## Carry exclusions and their failed forcing repair

For odd \(n\), let \(R=L_t-n\). An actual larger noncontracting
strict-gain source satisfies the exact equation

\[
 R=(\gamma-1)n+\gamma(y-n+R_v),\qquad
 R_v\geq1-(2/3)^P.
\]

The ordinary integer gap \(y-n\geq2\) gives \(R>7/3\).
For an attainer, prefix optimality implies \(\kappa(y)=1\),
so \(y\equiv1,3\pmod6\). The refined criterion (3) of
[[theory/models_computation/pair_trace/L6013_source_order_certificates/_proof|L6013]]
uses this source restriction and \(\kappa(n)\geq3/2\) when
\(n\equiv5\pmod6\). It proves source order at all the named
small fixtures and at the long tight source 1827397567.
For the 39-symbol fixture it leaves times 36 through 39 undecided.

These are exclusions, not arrival estimates.
[[theory/models_computation/pair_trace/L6014_tight_prefix_carry_bound/_index|The tight-carry bound of five is false]]:
183067 is tight at every time before its contraction at 92, yet
\[
 \max_{t<92}(L_t-183067)
 =\frac{25431785689039568041150438381}
        {4710128697246244834921603689}>5.
\]
Likewise 19567, in residue one modulo six, is tight through 42
with excess \(24448226040299/7625597484987>3\).
The completed source pools through 183072 and 19570 certify
tightness across all inverse lengths. These finite-prefix
counterexamples do not refute a bound restricted to infinite NE
sources, a larger threshold, or universal source order.

The binary progression test in L6013 repairs some cases beyond
these carry thresholds. It freezes the coefficient glides of the
finitely many larger nearby sources and solves every possible
endpoint equation. Eleven displayed families pass, including
\(27+2^{58}j\) through time 58 for every fixed \(j\geq0\).
[[theory/models_computation/pair_trace/L6016_shifted_completion_comparison/_index|Monotone completions allow an earlier all-length rejection]],
and a known gain bounds every maximizing source more strongly.
Together they certify the entire 39-bit progression of the
39-symbol fixture without fixing its later dip.
[[theory/models_computation/pair_trace/L6017_dense_run_source_order/_index|The dense-run potential also proves source order for every finite concatenation of \(1^d0\), \(d\geq2\)]].
Universal comparison outside these certificates remains open.

## Counterexamples to shortcuts and control boundaries

Equal-clock noncontracting heads need not have distinct endpoints.
The two length-56, count-36 heads from 311291 and 311295 meet at
648425, with carry difference \(4\cdot3^{36}\). Both sources
first contract at 67. These heads are not maximum heads:
\(T(207527)=311291\) prepends an improvement. Thus this collision
refutes noncontracting injectivity, not uniqueness of an attaining source.
Its eleven equal-clock continuations persist in the corresponding
binary progression and are retained by the certificate.

Ordinary integrality cannot be removed. The positive rational
sources
\[
 n=\frac{941051}{1048577},\qquad
 y=\frac{609736803343}{557256809457}>n
\]
follow noncontracting words
\[
 w=11011011010110110101,\qquad v=1111111111111000000
\]
to \(6661207/1048577\), with gain two. Their denominators are
odd, so parity is defined, but \(v_3(y)=-12\). This does not
give an ordinary integer source or a counterexample to L6015.
It refutes the stronger all-head source comparison using only
positive rational affine identities and noncontracting clocks.

The \(5x+1\) cycle through 13 passes the binary source-order
certificate through time six. The source-7 control has \(A_t\geq1\)
and \(L_t<8\) through the checked 20000 steps; the completed
orbits from 1 through 6 are disjoint from that segment. Neither
fact proves divergence. For \(3x-1\), the cycle \(5,7,10\)
has multiplier \(9/8\), negative affine carry, and unbounded
inverse maxima. The positive-source arguments do not remove
either control by themselves.

The original pair-trace tests are unchanged:
[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/literal_survival_transport|literal survival transport]]
keeps 115 survivors at time 231 and 57 at time 259 in the original
annulus, defeats the fair-word constant-three model, and has the
\(N=16\) removal deficit \(41/32\). The stopped minus-map
\(Z_4/H^2\) tends to \(1/36\); the plus-five control has
\(\liminf Z_8/H^2\geq1/9800\). No new estimate changes their
starts, weights, stopping rules, or complete source guards.

## Next arithmetic attempt

Use all already constructed gains in the completion comparison
before treating an unresolved larger source as an obstruction.
The
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/completion_comparison|joint-survival construction]]
retains the original noncontracting prefix while extending the
side source or its incoming conductor. It must produce a guarded
gain or smaller tie, exclude the entire competing head, or force
an actual original descent. Counts and lengths may be unbounded.
The 44-symbol example defeats the original-horizon alternative;
the specific twice-bit-length forward policy also fails, but
its same sources descend at time 46 through a coupled identity.
The next missing implication concerns both fixed integer
trajectories, rather than a longer side-only census.

At the same time the construction must address why an exchange
or exclusion forces a first strict gain on a tight representative.
The upper budget from L6009, finite-source stabilization, and
Haar estimates do not supply an occupied improving branch.
A finite absence of late gains is no refutation of an adaptive
integer construction. No lower-arrival conclusion, empirical
independence assumption, or extra NE-classification oracle is
used here.
