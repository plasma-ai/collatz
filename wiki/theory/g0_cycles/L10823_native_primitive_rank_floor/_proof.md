---
name: theory/g0_cycles/L10823_native_primitive_rank_floor/_proof
desc: "Complete period and count reduction for the forcing-14303 primitive-rank floor."
tags: []
sources: []
created: 2026-10-29T11:00:00Z
updated: 2026-10-29T11:15:22Z
---

# theory/g0_cycles/L10823_native_primitive_rank_floor/_proof

For a positive exponent word e of length k and total a, write

\[
 \rho(e)=\sum_{j=0}^{k-1}3^{k-1-j}2^{e_0+\cdots+e_{j-1}},
 \qquad D(e)=2^a-3^k.
\]

Composition gives the fixed point c rho(e)/D(e). A positive odd integer
cycle wholly above c has

\[
 3^k<2^a=\prod_j(3+c/x_j)<4^k.                         \tag{1}
\]

The displayed source word in L10823 has D=5077565=355·14303. Its
complete ordered states are

```text
16480051, 6181807, 4639931, 870881, 1313473, 1977361,
2973193, 4466941, 6707563, 629281, 951073, 1433761,
2157793, 3243841, 4872913, 7316521, 10981933.
```

Each equation 3x_j+c=2^(e_j)x_(j+1) holds with an odd successor,
including the last-to-first seam. Its nonconstant word has prime length
17, so it is primitive. Its rank, minimum and density have the claimed
values.

Suppose a lower-rank cycle exists and use its primitive counts (k,a).
Then a-k<=10. By (1), 3^k<2^(k+10). At k=18 the reverse strict
inequality holds, 3^18>2^28, and (3/2)^k increases thereafter. Thus
k<=17. The upper inequality in (1) also gives a<2k. There are exactly
34 cells satisfying

\[
 1\leq k\leq17,\quad k<a\leq\min(k+10,2k-1),\quad2^a>3^k.
                                                               \tag{2}
\]

In 33 cells gcd(14303,2^a-3^k)=1. Admission D|c rho then forces D|rho,
so dividing every state by c gives an ordinary integer cycle wholly
above one. For every one of these cells, the exact inequality

\[
 97^k<2^a32^k                                                   \tag{3}
\]

holds. If the ordinary minimum were at least 32, its product identity
would give 2^a<= (3+1/32)^k, contradicting (3). Its minimum is
therefore one of 3,5,...,31. Direct accelerated ordinary iteration of
these fifteen starts for each of the first seventeen steps never
returns to its start. This excludes all 33 cells. No published
computational convergence bound is used.

The exceptional cell is (17,27), with gcd(c,D)=14303. Admission is
exactly 355|rho(e). Lower rank here requires at most three high letters.
Rotate a high letter to position zero. The ten excess exponents are
positive on the high positions and zero elsewhere. For mu=1,2,3 the
complete counts are

\[
 {16\choose\mu-1}{9\choose\mu-1}=1,144,4320.
\]

None of the resulting 4465 numerators is zero modulo 355. The
[[research/g0_cycles/ordinary_cycle_surgery/source_profiles/integer_returns/joint_selection/evidence/_index|exact replay]]
generates the words recursively from this domain and checks each residue;
it does not read a cached elimination list. Rotation preserves admission,
so this covers every word in the exceptional lower-rank cell. Together
with (2), it excludes lower primitive rank at every period.

This use of integrality is essential: the coprime cells give actual
ordinary integers, and the exceptional cell requires full divisibility
by 355. Rational fixed points remain plentiful. The conclusion concerns
this positive native forcing only; it excludes neither the signed
3x−1 controls nor the multiplier-five cycles, and it does not resolve
ordinary 3x+1 cycles.
