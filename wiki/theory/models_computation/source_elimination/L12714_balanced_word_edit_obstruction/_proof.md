---
name: theory/models_computation/source_elimination/L12714_balanced_word_edit_obstruction/_proof
title: "An all-clock obstruction to balanced word edits: proof"
desc: "The terminal charge of 27 excludes every smaller input from balanced mergers and forces any paid affine-slope repair to delete at least 29 odd steps."
tags: []
sources: []
created: 2026-10-29T16:23:09Z
updated: 2026-10-29T16:23:09Z
---

# An all-clock obstruction to balanced word edits: proof

***

Use shortcut T, with O(n)=(3n+1)/2 and E(n)=n/2 on their native parities.
For a positive integer n whose literal orbit reaches1, let tau(n) be its
first hitting time and omega(n) the number of odd steps before that hit.
Define phi(n)=2omega(n)-tau(n). This is used only for the explicitly
certified finite inputs below, never presumed defined on every integer.

For any finite literal prefix of length t with a odd steps,

    phi(n)=2a-t+phi(T^t(n)).                         (1)

This remains true after the first hit because the native cycle
1 ->2 ->1 has two steps and one odd step. Therefore two certified
terminating inputs n,m have a merger at equal clocks and equal odd counts
only if phi(n)=phi(m). The converse also holds: equal phi forces their
first-hit times to have the same parity; pad both to a sufficiently late
common time at1 by copies of that cycle, obtaining equal counts.

The retained literal trajectories of every integer1<=n<=27 give

    (tau(27),omega(27),phi(27))=(70,41,12),
    max(phi(m):1<=m<27)=0.                          (2)

Thus the canonical original R=28 has no strictly smaller positive donor
at any common clock with the same odd count. This is an all-clock
counterexample to any universal scheme that replaces a source prefix by
a word of the same length and odd count while decreasing its positive
starting integer. It covers arbitrary finite combinations of such edits.
Later canonicalization cannot rescue the architecture: its pre-normalized
positive edited integer would already contradict(2).

## Unbalanced insertion also has a precise limit

Let the source and donor words have lengths t,l and odd counts a,b,
respectively, and the same endpoint. Write d=l-t and e=b-a. Their affine
relation between starting integers has slope

    lambda=2^d/3^e,
    phi(n)-phi(m)=d-2e.                             (3)

At n=27 and0<m<27 the right side is at least12. If e>=0 and lambda<=1,
then d<=2e, strictly for e>0 since3^e<4^e. This contradicts(3).
Consequently adding odd work with affine slope at most1 cannot cover this
input either. The alternatives are negative e, or lambda>1 whose negative
constant pays only on an appropriately bounded source domain.

In fact every lambda<=1 edit paying at27 must have e<=-29. Put
delta=d-2e>=12; then lambda=2^delta(4/3)^e, while
2^12*3^28>4^28. The least charge difference already requires deletion
of at least29 source odd steps. This is a necessary bound, not a claim
that such a deletion is always native.

The complete finite trajectories also prove a stronger fact at this one
input: the first source value lying on ANY smaller positive input's
trajectory is23 at source time59. Thus no cheap donor, of any word type,
meets27 at an earlier actual source cut. Q=16 realizes that first cut:

    T^59(27)=23=T(15).



## A weighted version and the scope of the obstruction

For two certified terminating exits x=3^E-c and z=3^F-d, put
J(E,x)=2E+phi(x). Equal-clock affine-zero merging occurs if and only
if J(E,x)=J(F,z). Necessity follows by continuing a merger to the
terminal cycle. Conversely equal J gives first-hit times of the same
parity; at a sufficiently late common clock L both endpoints are 1 and
their homogeneous exponents are (L+J)/2. Their constants therefore also
agree. This is conditional only on the two finite termination certificates.

[[theory/models_computation/source_elimination/L12434_positive_affine_power_obstruction/_index|The power-exit obstruction applies a related terminal charge to 719]],
but it restricts the donor entrance, whereas the counterexample here
restricts the edit's length and odd count and quantifies over every
smaller positive input. Neither obstruction refutes ordinary mergers.
For example the explicitly native unbalanced family in
[[theory/models_computation/source_elimination/L12716_unbalanced_native_merger_cylinder/_index|L12716 deletes source work and pays at R28]].

The four control cycles have circuit charges 1 and 3 for 3x-1 through
5 and 17, and -1 and -1 for 5x+1 through 13 and 17. They do not have
the zero-charge terminal padding used here. Every input used in the
finite counterexample is an ordinary positive integer with a retained
complete path; no convergence assumption for an untested input is used.
