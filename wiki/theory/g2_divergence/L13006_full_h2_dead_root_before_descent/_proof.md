---
name: theory/g2_divergence/L13006_full_h2_dead_root_before_descent/_proof
title: "Proof of L13006"
desc: "Complete author-recorded proof of L13006, with the finite and source-conditioned scopes separated."
tags: []
sources: []
created: 2026-10-30T12:18:36Z
updated: 2026-10-30T12:18:36Z
---

# Proof of L13006

***

The positive odd integer N has actual prefix(1110)^114. A1110 block sends
x to(27x+19)/16, and11N+19=7*2^456 makes this prefix exact.
The entry point then iterates the ordinary map until1, checking rather than
presuming the entire tail. It finds first descent956 and arrival at1 at3177.
The exact full-pd check is

    max_{0<=t<=3177}(3v2(X_t+1)-2t)=9.

The subsequent1,2 cycle contributes smaller values. Thus the source is
full-pd depth3, and the convergent tail gives infinitely many bounded-depth
full-pd times, hence full H2.

For q0=N, its transported value isP_t N<=X_t by the nonnegative affine carry.
N is odd, so its reduced leading is exactly2^t. Consequently the upper-value
body always holds and the leading body holds exactly when

    2^(2t)<=X_t^3.

The exact trajectory gives precisely cuts0,...,730; every corresponding X_t
is in[2^450,2^601). At later cuts the leading test fails, including forever on
the1,2 cycle. [[theory/g2_divergence/L13004_paid_pair_continued_fraction_windows/_index|L13004 excludes every candidate pair at each possible first cut]].
No choice of incoming divisor, support alphabet, lookahead or number of later
edges can acquire a first edge from this fixed root.

There is no actual descent by730, but there is a genuine later descent at956.
The control has full H2 and only prefix minimumhood, not divergence or global
leastness. Thus it refutes only a deadline-bounded implication using the former
properties. AF is allowed to use the latter properties and to choose its useful
initial root. Neither permission is removed by this control.
