---
name: theory/models_computation/moving_scale_hubs/L5437_linear_packet_amplification/_refutation
title: "One largest-packet factor does not bound post-dip forks \u2014 argument"
desc: "Actual first-low odd packets give an aggregate counterexample to constant-one linear amplification."
created: "2026-10-27T01:20:00Z"
updated: 2026-10-27T01:22:07Z
---

# One largest-packet factor does not bound post-dip forks — argument

[[theory/models_computation/moving_scale_hubs/L5437_linear_packet_amplification/_index|Claim and standing]]

For every exiting source \(b\in S_A^-\), retain its odd path before
the first upper exit at \(H=2A\). If its first odd vertex below \(R\)
has age at most \(K\), place \(b\), its age, and its incoming odd child
in the packet rooted at that vertex \(u\). Distinct sources occur once.
Write \(P_{\max}\) for the largest number of sources in a packet.

For two distinct packet roots with the same complete upper label, let
\(v\) be their first common odd vertex and \(j,k\) their odd distances
to it. A proper fork requires \(1\le j,k\le K\). Its ordered unit
contribution is \(2\omega(v)\). Its weighted contribution multiplies
this by the numbers of original sources in the two packets whose ages
plus \(j,k\), respectively, do not exceed \(K\). Sum these terms
over unordered packet pairs to define the two statistics in the statement.

Reconstruct the complete graph with \(A=32768,R=2144\). The resulting
statistics are

\[
 P_{\max}=12,\quad V_{\rm unit}=1/256,\quad
 V_{\rm weight}=9/128>12/256.
\]

The contributing roots 937 and 2111 have usable masses 12 and 4. They
first meet at 3007 after 8 and 6 further odd edges, and share upper label
74222. The checker reconstructs all packets and all pairs, not just that
local product. This is an aggregate counterexample on literal integers.

## The separate boundary-port failure

Even an arbitrary multiplicative factor on unit *post*-dip proper forks
does not recover forks already occurring at the packet boundary. For
\(A=16384,R=2048\), selected starts 18157 and 17245 first enter the
lower support at 6809 and 6467. Their first odd vertex below \(R\) is
1819, reached through different children 2425 and 9701 at ages 7 and 2.
Their complete upper label is 34991. Their ordered fork contributes
\(2/1024\), but a unit source placed at 1819 has no incoming arm.
For the whole instance the collapsed unit proper-fork statistic is zero,
while the original bad-path fork mass is \(1/16\).

The exact-age repair retains the ports. On the exiting odd forest let
\(h_0=s\), \(h_j(v)=\sum_{u\to v}h_{j-1}(u)\). Define

\[
 \begin{aligned}
 g_0(v)&=1_{v\ge R}s(v),&
 g_j(v)&=1_{v\ge R}\sum_{u\to v}g_{j-1}(u),\\
 d_0(v)&=1_{v<R}s(v),&
 d_j(v)&=1_{v<R}\sum_{u\to v}g_{j-1}(u).
 \end{aligned}
\]

Then \(b_j=h_j-g_j\) satisfies
\(b_j(v)=d_j(v)+\sum_{u\to v}b_{j-1}(u)\) for \(j\ge1\).
Each source enters the first-dip injection once. Boundary fork terms must
still use the distinct incoming children, and subsequent terms keep the
remaining clock. These weighted sources with outer height \(2A\) are
not the canonical inputs of \(W(R)\).

Even if those interfaces were supplied, a proposed quadratic-packet
recurrence \(U(A)\le\operatorname{polylog}(A)(A/R)^2U(R)+\text{good}\),
with \(R=A^\gamma\), turns a putative exponent \(\beta<2\) into
\(2-2\gamma+\gamma\beta>\beta\). This particular closing calculation
fails; it is not an impossibility theorem for other weighted recurrences.
