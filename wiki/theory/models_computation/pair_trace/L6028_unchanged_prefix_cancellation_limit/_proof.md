---
name: theory/models_computation/pair_trace/L6028_unchanged_prefix_cancellation_limit/_proof
desc: "The original endpoint places the correction on an integer lattice; bounded completion forces late clearing and loses the fixed gain."
tags: []
sources: []
created: 2026-10-27T02:50:00Z
updated: 2026-10-27T02:50:00Z
---

# theory/models_computation/pair_trace/L6028_unchanged_prefix_cancellation_limit/_proof

***

For a chronological word a=(h,Q,C_a),
\(F_a(z)=(3^Qz+C_a)/2^h\). The local gain-two identity for
\(1^k00\) and \(1^{k-1}01\) takes a local source X to the
same endpoint from (X-1)/2. Inverting the unchanged prefix a gives

\[
 q_v=\frac{n-\chi}{2},\qquad
 \chi=\frac{C_a+2^h}{3^Q}=J_h-n,
 \qquad J_h=\frac{T^h(n)+1}{A_h}.
\]

The candidate has the same odd count as the original and one fewer
symbol, so its formal relative clock is two. The formula retains
the full incoming conductor of a, not merely the local identity.

Write chi=u/3^e in lowest terms. Since e<=Q and J_h=n+chi,

\[
 3^e J_h=2^h\frac{T^h(n)+1}{3^{Q-e}}.
\]

The left side is integral. Coprimality of two and three makes the
remaining quotient a positive integer. Hence 3^e J_h>=2^h.

For finite completion \(L=\lim T^t(n)/A_t\), the integer orbit
cannot repeat: a positive plus-map cycle has multiplier below one
and makes completion infinite. Thus T^t(n) tends to infinity, and
A_t tends to infinity because completion is bounded. The quantity
J_t=(T^t(n)+1)/A_t is unchanged on odd steps and increases by 1/A_t
on even steps. It tends to L, so J_h<=L and 3^e>=2^h/L.
The denominator exponent therefore tends to infinity with h.

The source q_v has that same ternary defect e: division by two adds
no denominator because it is the formal 2-adic source of v. L6023
puts the first integral cut at its e-th odd symbol, within a because
e<=Q. This cut position tends to infinity. Every legal cut occurs
after it. Candidate prefix clocks through position h+k-1 equal the
original prefix clocks. Its last two prefix clocks are
\((4/3)A_{h+k+2}\) and \(2A_{h+k+2}\). They all eventually
exceed two, uniformly in k, because A_t tends to infinity.
An integral suffix has relative clock two divided by its removed
prefix clock. Every such relative clock is therefore eventually
below one.

The priced score itself obeys
\(E=2(2/3)^e\leq2(L/2^h)^{\log_3(3/2)}\), but E<1 alone
would not exclude a legal suffix: its extra factor
\(2^{\text{cut length}-e}\) must be retained.

At actual source 27, maximal odd-run opportunities through time 59
have splice/endpoint pairs (23,26),(33,41),(41,47),(52,55),(56,59).
Their defects are 17,23,28,35,36 and their best actual suffix sources
are 111,159,455,81,15. Only the last gains: suffix 1 takes 15 to 23
with relative clock 2^58/3^36. This uses the actual common endpoint
without assuming original descent. The claim does not assert that
these suffixes exhaust all possible changed heads.

The cancellation is specific to three. For multiplier a and carries
C_w,C_b of w=1^k00 and b=1^(k-1)01,

\[
 (a-2)(C_w-2C_b)=-a^k-(a-3)2^k.
\]

For a=5 the candidate full guard already fails modulo five on every
actual realization of w. At k=4, the five-map source 5 reaches 52,
but candidate 11101 needs source 1453/625. Generic carry calculus
does not transfer this specialized gain family.
