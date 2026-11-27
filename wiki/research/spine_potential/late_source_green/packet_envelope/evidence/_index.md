---
name: research/spine_potential/late_source_green/packet_envelope/evidence
desc: "Exact source-tail certificates, unlimited-wait inverse maximization, finite packet boundaries, and complete future controls."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T10:20:00Z
---

# research/spine_potential/late_source_green/packet_envelope/evidence

[[research/spine_potential/late_source_green/packet_envelope/_index|..]]

[[research/spine_potential/late_source_green/packet_envelope/evidence/main.py|main.py]]: ...

***

Run the full check from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/late_source_green/packet_envelope/evidence/main.py
```

The program uses the repository Python environment, the standard library
and tools.Checker. It runs single-threaded within 2 GiB in a few minutes.
All six check groups run by default; there is no reduced mode. The
required parameters and exact finite witnesses are in
`assets/parameters.json`. The comparator inputs and diagnostic outputs
are rebuilt in ignored `output/` on every run. A failed prerequisite
ends the run before any dependent check can read old output. Every
obligation has an explicit failure path, including under python -O.

The [[theory/spine_potential/L8945_dominant_stream_partition/_index|ownership theorem]],
[[theory/spine_potential/L8946_subcritical_maximum_consumer/_index|direct consumer]],
[[theory/spine_potential/L8947_short_backward_domination/_index|infinite short-comparator refutation]],
[[theory/spine_potential/L8948_eligible_packet_retirement/_index|first-exit budgets]] and
[[theory/spine_potential/L8949_first_defect_packet_identity/_index|packet identity and paid head]]
have analytic proofs; their finite checks are supplementary. The
[[theory/spine_potential/L8950_three_defect_flight_contraction/_index|three-flight refutation]]
uses the complete finite inverse computation below to certify that
its four displayed edges are consecutive positive defects.
All claims remain author-recorded, tier 0.

## Arithmetic and complete comparator certificates

The fourth power of each stream lies in Q(sqrt(6)), since
c=4sqrt(6)/9. Helpers represent it as (p+q sqrt(6))/d and decide
signs by integer squares. Ties use least source and then least time.
No logarithm or floating approximation decides a mathematical check.

`util/ownership.py` follows every source n<N to its complete forward
closure, removes incoming trees in topological order and solves each
remaining cycle. All observed cycles are exactly 1,2 with coefficient
3/4; later repeats cannot raise the maximum. Odd-count layers with a
descending even closure compute all paths satisfying the endpoint odd
budget. There is no cap on the number of even waits inside this finite
closed graph. The short window uses (Y,N)=(4096,131072), and the
larger one uses (8192,262144).

For every omitted n>=N, positive carry and u<13(n+1)^(-9/8) give

```text
val(n,t)^8<13^8 y^2/[(n+1)^9 n^2],  T^t(n)=y.
```

The competitor y or 2y gives F_0(y)>=2^(-3/2)(y+1)^(-5/4).
Thus the exact integer inequality

```text
2^12*13^8*(Y-1)^2*Y^10<(N+1)^9*N^2
```

excludes every discarded source at every 1<=y<Y, for K, F_0 and F.
The five full owned segments receive separate tail comparisons at
each of their states, including points beyond Y. The runner checks
the displayed source/time/odd/renewal/end records, not just a success flag.

For external endpoints `util/backward.py` searches the inverse tree
with an exact odd allowance. Even predecessors are 2x; odd predecessors
are (2x-1)/3 only when x mod 3 is 2. At a current inverse node x,
with accumulated t,o and r odd steps still allowed, every further
descendant satisfies

```text
n+1>=(x+1)(2/3)^r,
lambda_remaining<=(3/2)^r,
val^8<13^8 lambda_so_far^2 (3/2)^(11r)/(x+1)^9.          (1)
```

The bound uses only a homogeneous upper bound, not a discarded guard
as an equality. It includes arbitrarily long even waits. Along an
even inverse tail x doubles and lambda_so_far halves, so (1) tends
to zero; a positive incumbent ends that branch. Finite odd allowance
then makes the entire recursively bounded search finite. Pruning
compares (1) with the incumbent's eighth power exactly. A source y or
2y supplies a positive initial incumbent. At completion the maximizing
path is replayed forward. The three-million-node ceiling is a resource
guard: hitting it is a failed check, never a completed certificate.

## Checked clauses and finite scope

1. Complete K and F_0/F windows, all owner initial segments, the five
   complete owner endings and their infinite-source tails. The larger
   window has eleven internal positive defects; below 4096 there are
   nine and 81 endpoints with K>F.
2. The exact F_0(3^J-1) maximizer for the thirteen declared J through
   128, checked by the unlimited-even inverse algorithm. The proof,
   not this finite panel, supplies the infinite refutation.
3. Carry polynomial identities, rational exponent constants, complete
   transported-source controls, resampling counts at source 31's price,
   and native-minus/native-five losses.
4. Signed boundary equality on nine complete control paths; all finite
   paths wholly in 1<=y<8192 for the positive, signed and whole-packet
   envelopes. The cycle is solved with its actual 3/4 coefficient.
   All 8191 packet identities hold, and positive-part replacement
   overspends at exactly 41 endpoints. No path crossing the boundary
   is included in that window conclusion.
5. Full comparator calculation at every point of the complete
   trajectories 703,2047,7527, with no cached winner used as an input.
   There are 4,2,3 positive defects respectively. The four on 703
   yield the exact three-flight inequality in L8950. The evidence
   does not claim a complete defect classification on 63728127.
6. Complete amplification on all 46 declared starting points, including
   every later cycle term, with exact twentieth and fortieth powers.
   These include retained spike and large-source controls, first-exit
   targets, and moving all-odd sources through J=128. The two-renewal
   head inequality is checked as well. Defect targets and extra
   first-exit controls retain separate labels.

No finite successful panel or comparator window proves PACKET or AMP.
The main runner regenerates all data its mathematical checks consume;
no external file, private source, saved session, or success output is
required. The older original-price witnesses and partial Green masses
remain in the parent owner's unchanged evidence.
