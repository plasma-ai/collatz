---
name: theory/g0_cycles/L2007_reduced_twisted_graph_height_exclusion/_proof
desc: "M-divisibility reduces the forcing to one multiplicative-order bucket, whose reachable graph has no height reversal."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T00:00:00Z
---

# theory/g0_cycles/L2007_reduced_twisted_graph_height_exclusion/_proof

***

Suppose $M\mid\rho(w)$. Set $x_i=\rho(\operatorname{rot}_i w)/(DM)$,
$s_i=\operatorname{sign}(h_i)$, $m_i=\min(h_i,0)$, and

$$
U_i=2^{-m_i}(x_i-2^{h_i}x_{i+t}),\qquad
\alpha_i=w_i+m_{i+1}-m_i,\qquad L=2^H-1.
$$

[[theory/g0_cycles/L1069_half_arc_conductor_split/_index|L1069's integrality equivalence]]
makes every $U_i$ an ordinary integer. The original rational phases are
2-adic units, so $U_i$ is odd and nonzero. Direct subtraction gives

$$2^{\alpha_i}U_{i+1}=3U_i-s_iL,\qquad U_{i+t}=-U_i.$$

At a sign reversal $\alpha_i>H$; normally $\alpha_i\ge1$.
Unrolling a half loop shows $L\mid M U_i$. Therefore, with
$g_M=\gcd(L,M)$, the values

$$V_i=\frac{s_iU_i}{L/g_M}$$

are odd integers and satisfy

$$V_{i+1}=\varepsilon_i\frac{3V_i-g_M}{2^{\alpha_i}},\qquad
\varepsilon_i=s_{i+1}s_i.$$

The forcing $g_M$ is prime to three, so the numerator never vanishes.
Oddness forces $\alpha_i=\nu_2(3V_i-g_M)$. The sign choice $-1$ is
permitted only if this valuation exceeds $H$.
Antiperiodicity of $U$ supplies a positive-to-negative crossing, where
$s_i=1$ and $0<3V_i<g_M$. Also $V_{i+t}=V_i$, and the half loop has
an odd number of sign-reversing edges. Thus the resulting graph walk is
closed, is reachable from one of these odd seeds, and uses a reversal.

If $g_M\mid c$, multiplication of $V$ by the odd integer $c/g_M$
embeds the whole graph walk into the graph with forcing $c$. Its valuations
and allowed reversals do not change.

For odd $H$, every prime divisor $p$ of $L$ has odd order of 2 modulo $p$.
If also $p\mid M$, the 2-primary component of $3^t$ is $-1$. Writing
$k=\nu_2(\operatorname{ord}_p3)$, one must have $k\ge1$ and
$\nu_2(t)=k-1$. All prime factors of $g_M$ must therefore come from a
single value of $k$. The three factorizations here are squarefree; exact
trial division proves each listed factor prime, and modular powering
computes the 2-primary orders.

| $H$ | Factorization of $2^H-1$ | Unavailable $k=0$ factors | Maximal allowed forcings |
| ---: | --- | --- | --- |
| 35 | $31\cdot71\cdot127\cdot122921$ | $71$ | $3937$ at $k=1$; $122921$ at $k=3$ |
| 39 | $7\cdot79\cdot8191\cdot121369$ | $121369$ | $4529623$ at $k=1$ |
| 43 | $431\cdot9719\cdot2099863$ | $431\cdot9719$ | $2099863$ at $k=1$ |

For each maximal forcing the evidence inserts every odd seed
$0<3V<c$, follows both permitted successors, and repeats until the reached
set is closed. It checks closure again by evaluating every reached vertex.
Exceeding the cap of eight million vertices raises an error, never an
exclusion verdict. The exact results are:

| $H$ | $c$ | Reached vertices | Maximum valuation | Maximum absolute vertex | Reversal edges |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 35 | 3937 | 3469 | 12 | 9562001 | 0 |
| 35 | 122921 | 110242 | 19 | 3228744925 | 0 |
| 39 | 4529623 | 4059113 | 24 | 2269580152919 | 0 |
| 43 | 2099863 | 1881234 | 22 | 398559120227 | 0 |

None of these graphs has any reversal edge, contradicting the necessary
closed walk. Divisor forcings are covered by scaling; if $g_M=1$, there
are no crossing seeds at all. This proves the stated conclusion for every
period at these three heights.

At another forcing $d$ the graph has term $3V-dc$ and different seeds.
For negative sources or the other multiplier controls the same derivation
does not supply this graph. The proof is finite in height, not in period;
no conclusion about the large height-37 order bucket is inferred.
