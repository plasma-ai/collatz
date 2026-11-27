---
name: theory/models_computation/L9245_cofactor_jet_descent_window/_proof
title: "Proof: Cofactor jets and the literal descent window"
desc: "Exact valuations of truncated cofactor expansions quantify the common itinerary, while inflation excludes fixed-order windows as eventual literal descent suppliers."
tags: []
sources: []
created: 2026-10-28T11:10:00Z
updated: 2026-10-28T11:10:00Z
---

# Proof: Cofactor jets and the literal descent window

***

Since \(9^{2^h}=\exp(2^{h+3}L)\), the convergent 2-adic expansion is

\[
A_h=\sum_{j\ge1}\frac{2^{(j-1)(h+3)}L^j}{j!}.
\]

The valuation of its \(j\)-th term is
\((j-1)(h+2)-1+s_2(j)\). For \(j>J+1\), its difference from the first
omitted valuation is at least
\((j-J-1)(h+2)+1-s_2(J+1)>0\). The first omitted term is uniquely
minimal, proving the exact valuation. Multiplication by \(3^H\) preserves
it. Congruence modulo \(2^{\nu_J}\) determines each common complete
literal word whose total binary count is at most \(\nu_J\).

For a nonnegative index set \(\phi(x)=x+2/3\). Direct substitution gives
\(\phi(o(x))\ge\phi(x)/2\), \(\phi(u(x))\ge\phi(x)/4\), and
\(\phi(p(x))=\phi(x)/4\). Hence a word of binary count \(b\) has
\(\phi(S^w(x))\ge2^{-b}\phi(x)\).

Packet boundary values from \(q8^r-3\) increase, and each intermediate
\(o\) value exceeds the preceding boundary. Individual \(u\) steps need
not increase. Thus no packet prefix descends below the original. A smaller
endpoint after the packet requires

\[
b_{\rm post}>\log_2\frac{q9^r-7/3}{q8^r-7/3}
>r\log_2(9/8).
\]

The available post-packet count for the stated jet window is
\(H+3+\nu_J=h+5+\nu_J\). This proves the necessary inequality; fixed
\(J\) gives only linear growth in \(h\), whereas \(r=2^h-1\).
For the stated \(J=1,h\ge8\) example, \(\log_2(9/8)>1/6\), since
\(9^6>2\cdot8^6\); \((2^h-1)/6>2h+7\) holds at eight and increases
thereafter. These are real size bounds, not exclusions of donor meetings.
