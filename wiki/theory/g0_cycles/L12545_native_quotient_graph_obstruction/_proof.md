---
name: theory/g0_cycles/L12545_native_quotient_graph_obstruction/_proof
desc: "Proof and exact scope of L12545."
tags: []
sources: []
created: 2026-10-29T17:32:49Z
updated: 2026-10-29T17:32:49Z
---

# theory/g0_cycles/L12545_native_quotient_graph_obstruction/_proof

Write the affine numerator of a positive exponent word as
\[
 \rho(e)=\sum_{i=0}^{K-1}3^{K-1-i}2^{\sum_{j<i}e_j},
 \qquad D=2^A-3^K.
\]
The input asset is the entire word, not an optimized score. Recompute
\(\rho,D\), and every phase by the exact recurrence. The replay checks
\(\gcd(D,\rho)=1\), so the least positive integral forcing is \(c=D\),
with initial state \(\rho\). It checks the exact exponent at every row
and the final seam. Counts \((306,485)\) are coprime, which alone also
excludes a proper word power.

At a one-cut, the preceding run of twos pays
\[
 u_j=\frac{x_j-c}{2\,3^{t_{j-1}}},\qquad
 2^{2t_j+1}u_{j+1}=3^{t_{j-1}+1}u_j+c.
\]
The replay verifies every division, oddness and the cyclic identity.
The partially stripped seeds \(3^s u_j\), \(0\le s\le t_{j-1}\),
are exactly the odd parts of \(x_i-c\) over all odd phases. These are
integer seeds paid by one complete source. Multiplication by three is
not itself counted as a literal transition.

For any seed, follow its unique actual odd path. Retain an edge to each
seed within strict distance \(2c\) of the endpoint, provided every state
of the prefix is above \(c\). The witness has the following exact counts.

| Seed family | Vertices | Examined rows | Eligible prefixes | Edges |
| --- | ---: | ---: | ---: | ---: |
| Completely stripped | 127 | 6088 | 5961 | 336 |
| Ternary ladder | 306 | 13982 | 13676 | 1223 |

The final examined row for each seed exits strictly below \(c\). Thus
no unexamined later prefix can meet the all-states-above-\(c\) condition.
In particular the result covers all clocks. Each graph is reconstructed
from the word, and a topological deletion removes every vertex. This
proves acyclicity. The code also checks the redundant rank cutoff: a
positive cycle of excess at most 179 has odd period at most 306, since
\(2^{k+179}>3^k\) is necessary.

Every shortcut phase is reconstructed, including intermediate divisions.
The least odd part of a difference between distinct phases lies strictly
between \((100022/100000)c\) and \((100023/100000)c\). The minimum
source state exceeds \(33c\), the minimum \(u_j\) exceeds \(5c\), and
\(5A<8K\). These are simultaneous guards on this source.

At zero-based cuts 32 and 34, source phases 96 and 104, the preceding
runs have lengths 6 and 5. The source pays both quotient divisions.
Their difference has exact dyadic valuation three and is divisible by
three. Therefore
\[
 d=|u_{32}-u_{34}|/24
\]
is a positive odd integer. Direct integer comparison gives
\[
 \frac{71723}{10^6}<\frac d c<\frac{71724}{10^6}<1.
\]
Thus adding a paid difference repairs this particular graph obstruction.
It does not prove that a useful difference always exists.

**Scope and controls.** At ordinary forcing, odd endpoint differences
strictly below two vanish, so a strict-rank graph cycle would close a
literal ordinary target. The native graphs above refute a forcing-uniform
supplier with these seeds and guards. They do not refute a source
condition that uses \(c=1\). The evidence reconstructs the ordinary base,
the positive 3x−1 cycles through 5 and 17, the 5x+1 cycles through 13
and 17, and a negative ordinary cycle. Their different forcing, multiplier
or domain is retained; none is excluded by this finite native calculation.
