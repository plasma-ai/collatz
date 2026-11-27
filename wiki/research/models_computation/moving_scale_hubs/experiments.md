---
name: research/models_computation/moving_scale_hubs/experiments
title: "Finite first-exit tests and their limits"
desc: "Complete finite graphs, explicit unresolved eventual-hit cases, and exact counterexamples for the hub sketch."
created: 2026-10-26T17:05:24Z
updated: 2026-10-26T17:05:24Z
---

# Finite first-exit tests and their limits

The [[research/models_computation/moving_scale_hubs/evidence/_index|executable evidence]]
recomputes every retained fixture from integer orbits. The tests below are
finite observations; they do not establish either open uniform estimate.

## Eventual hits versus finite horizons

For every initial integer through 256, the eventual-hit probe follows the
shortcut maps \((q,c)=(3,1),(3,-1),(5,1)\), with odd step \((qn+c)/2\).
It stops on the first repeated integer, or explicitly leaves the start
unresolved after 10000 steps or a value exceeding 512 bits. Each initial
integer contributes once to a target, at its first hit. For \(3x+1\) and
\(3x-1\), all starts resolve. The largest \(E(a)\) for \(a\le256\)
is respectively 68 and 42, whereas the maxima truncated at
\(j\le\log_2 a\) are respectively 15 and 14.

For \(5x+1\), the observed maximum is 42 and the truncated maximum is
14, but the eventual counts are lower bounds: the program prints the
full list of unresolved initial integers. For each target \(a\), adding
the number of unresolved starts at most \(a\) gives a valid upper bound.
This may overcount unresolved starts already seen to hit \(a\).
No unresolved path is asserted divergent.

The probe also divides every observed hit according to whether some value
strictly before its first hit is below \(\sqrt a\). Integer squaring makes
the strict threshold exact. The two classes sum to the observed count.
This is a check of the partition, not a uniform estimate for either class.

## Finite graphs and exact witnesses

First-exit graphs have no unresolved starts: every path exits the finite
interval or repeats within it. Memoized labels and first-repeat times are
checked against direct walks at the small heights specified in the evidence
index. All three maps satisfy the checked first-dip, two-scale and energy
identities on the declared dyadic domains.

The following witnesses are retained as exact inputs and recomputed:

- The sterile last-low root \(2^{160}-1\) reaching \(3^{160}-1\), with
  fibre count 94 and a complete 1143-step target tail to 1, refutes the
  [[theory/models_computation/moving_scale_hubs/L5402_last_low_fibre_floor/_index|per-fibre power floor]].
- The \(A=183\) energy polynomials refute pure all-scale contraction for
  [[theory/models_computation/moving_scale_hubs/L5409_minimum_weight_contraction_barrier/_index|the entire useful minimum-power family]].
- The component \(A=2048,b=2294\) has five odd starts and two selected
  leaves, saturating the
  [[theory/models_computation/moving_scale_hubs/L5405_primitive_return_leaf_recurrence/_index|half-pairing bound]].
- The old label 689 at height 512 goes to 1034 at height 1024 with minimum
  459 unchanged, refuting the
  [[theory/models_computation/moving_scale_hubs/L5410_arbitrary_cohort_transport_bound/_index|arbitrary-input contraction]].
- The short-horizon survival lower bound at \(A=2^{64},h=32\) is checked
  by exact arithmetic through its written reduction, without enumerating
  that interval.

## What the residue fitting says

For full-integer cohorts weighted by
\(q^{\lfloor\log_2\mu\rfloor}\), \(q=9/8\), a positive mod-27
correction \(v=(1,1,160,1,1,6,1,1,5)\) satisfies the finite
old-transport inequality with factor \(97/40\) on 2128 heights. The
fitting domain is

\[
\{32,\ldots,511\}\cup\{2^k:9\le k\le17\},
\]

of size 489. The held-out domain is the following union minus the fitting
domain, of size 1639:

\[
\{512,\ldots,2048\}\cup
\{j2^k/16:11\le k\le17,\ 16\le j\le31\}.
\]

These weights were selected after exploratory finite fitting; the retained
check uses the fixed integers and no optimization solver. A prior mod-9
vector \((4024884,5410939,564177)\), retained as a comparison input, fails
at eleven held-out heights. Neither finite fit yields an eventual estimate.

The large coefficient 160 has a structural qualification. At any height
\(A\ge4\), a nonempty full fibre with \(b\not\equiv8\pmod9\) is a
singleton. Its unique internal predecessor \(n=(2b-1)/3\) lies near the
top of the interval and has no internal even predecessor; unless
\(n\equiv2\pmod3\) it has no odd predecessor either. If
\(b\equiv8\pmod{27}\), then \(n\equiv5\pmod9\) and its odd child
\(u=(4b-5)/9\) is divisible by three. That child's only predecessors are
doublings: \(u<A\), and \(4u\ge A\). Thus the full fibre has two or
three members, according as \(2u\) lies below \(A\). The highly weighted
class already has bounded fibres and contributes only
\(O(A^{1+\log_2(9/8)})\) to its energy.

The live estimate (P_o) concerns **odd** cohorts. Its separate tests are
at the twelve dyadic heights \(2^6\) through \(2^{17}\), all satisfying
the exact inequality. The broader full-integer fitting domain is not
claimed as testing (P_o). The selected-leaf source is computed on those
same dyadic heights; finite size or an apparent exponent does not supply
the uniform constant in (L_o).

## Remaining arithmetic issue

The selected-leaf pairing controls the number of selected rays in an old
component, but transport may merge several such components. The missing
quantity counts pairs of selected leaves whose actual upper exit is the
same, with weights from the entire upper component. The finite boundary
graph resolves that event exactly at each tested height; its uniform
quadratic estimate is open. Independent branch laws, annealed tree
averages and density-only landing laws do not supply it.
