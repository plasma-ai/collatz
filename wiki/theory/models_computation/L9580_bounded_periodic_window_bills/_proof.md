---
name: theory/models_computation/L9580_bounded_periodic_window_bills/_proof
desc: "Original-source periodic-window divisibility bills are bounded on almost every fair binary code."
tags: []
sources: []
created: 2026-10-28T22:56:33Z
updated: 2026-10-28T22:56:33Z
---

# theory/models_computation/L9580_bounded_periodic_window_bills/_proof

***

Let r=p/q. Nonnegative offsets give

    B(U,V,N) <= r^(-u) q^(N ell)/(p^ell-q^ell)
             <= [r/(r-1)] r^(-u-ell) q^j,
    j=(N-1)ell.

The discount r^(-u) is retained at the original source. To see why B
is an actual necessary bill when the code comes from one positive
integer, set D_V=p^ell-q^ell. Iterating the V block and multiplying
by D_V shows

    q^(N ell) divides D_V g_u+C_V >0.

Coprimality of p and q is used in this divisibility. Substituting
g_u=(p^u g+C_U)/q^u gives g>=B(U,V,N).

For formal independent fair digits the event that the substring at
position u consists of N equal length-ell blocks has probability
2^(-j). For fixed j>=K, requiring

    j >= (u+ell)/a+K

leaves at most a j(j-K) pairs (u,ell): ell divides j, hence there
are at most j possible ell, and u+ell<=a(j-K) leaves at most
a(j-K) possible u for each. The union bound over all positions,
lengths and repetitions is

    sum_(j>=K) a j(j-K)2^(-j)=a(2K+6)2^(-K).

Outside this union every N>=2 has j<(u+ell)/a+K. Since r^a>q,
the displayed upper bound on B is at most [r/(r-1)]q^K.
The same bound includes N=1 directly, with j=0. An eventually
periodic tail would violate the avoidance condition for arbitrarily
large N at a fixed u and ell, so every avoiding code is nonperiodic.
As K tends to infinity the union bounds tend to zero, proving the
almost-sure assertion.

For p=243,q=128 one may take a=16, by the exact inequality
(243/128)^16>128. With K=9 the exceptional probability bound is 3/4,
so at least one quarter of the codes have every bill at most
(243/115)128^9.

This disproves a proposed repetition-only gain on every formal
nonperiodic code. It does not put any such code on the orbit of an
ordinary positive integer, and it does not refute the hybrid that
also uses all native endpoint histories. No density-to-integer
inference is made. The proof is a combinatorial statement for any
coprime p>q>=2; it therefore supplies no special exclusion of the
3x-1 or 5x+1 control orbits.
