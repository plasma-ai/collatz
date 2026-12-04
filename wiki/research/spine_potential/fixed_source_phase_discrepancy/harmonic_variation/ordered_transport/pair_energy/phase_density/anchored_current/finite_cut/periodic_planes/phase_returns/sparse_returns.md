---
name: research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/phase_density/anchored_current/finite_cut/periodic_planes/phase_returns/sparse_returns
desc: "Exact sparse phase bands, return recurrences, full determinants and finite source prices delimit the confinement argument."
tags: []
sources: []
created: 2026-10-29T10:20:00Z
updated: 2026-10-29T10:20:00Z
---

# research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/phase_density/anchored_current/finite_cut/periodic_planes/phase_returns/sparse_returns

## Formal tapes immediately above the threshold

Let $P>Q\ge2$, $d=P-Q$, $\Delta=c_1-c_0$, $q=Q/P$, and
$\alpha=d/P$. Normalize the tail phase by
$\phi=(r-c_0/d)d/\Delta$. For a formal binary carry tape,

$$
\phi_n=\alpha\sum_{j\ge0}e_{n+j}q^j,\qquad
\phi_{n+1}=(P\phi_n-de_n)/Q.
$$

For any $\alpha<t<d/Q$, choose $K$ with
$\alpha/(1-q^K)<t$. Every tape whose consecutive ones have distance
at least $K$ then satisfies $0\le\phi_n\le\alpha/(1-q^K)<t$.
At a one this is the geometric series bound; at a zero an extra power
of $q$ only decreases the bound. In particular all infinite choices of
gaps $K$ or $K+1$ lie in this band. Their language has at least
$2^{\lfloor(L-1)/(K+1)\rfloor}$ words of length $L$, because those
initial gap choices can all be recovered from that many positions.
Its lower exponential complexity rate is at least $\log2/(K+1)>0$.
This is a formal class, not an ordinary positive integer construction.

At the closed anchored threshold $[0,\alpha]$, a one followed by any
later one would give $\phi>\alpha$. Thus there is at most one one.
An infinite positive integral native history in that band would be
eventually constant-$c_0$. Repeating that block $r$ times requires
$Q^r\mid dx+c_0$ for one fixed positive integer $x$, which is impossible
for all $r$. No assertion about every placement of a band at or above
threshold is made.

For $t=\alpha+(d/Q-\alpha)/20$, exact sufficient gap sizes are:

| Family $P/Q$ | $K$ | Complexity-rate lower bound |
| --- | --- | --- |
| $9/8$ | 44 | $\log2/45$ |
| $243/128$ | 5 | $\log2/6$ |
| $2187/2048$ | 87 | $\log2/88$ |
| $5/4$ control | 20 | $\log2/21$ |

The evidence follows all 64 periodic six-gap choices for each family
with exact rational phases through a full period. The arbitrary-tape
inclusion rests on the geometric bound, not that finite test. In the
unnormalized coordinate the deterministic endpoint band is
$[c_0/d,c_0/d+\Delta/Q)$; its origin must not be dropped.

## Same carry, different original-source planes

Write $Q^n x_n=P^n m+C_n$ for one ordinary history and put

```text
a_n=P^n(P-Q), b_n=(P-Q)C_n+Q^n c_n, t_n=b_n/a_n.
```

The full primitive normal is $(b_n,-P^n c_n,a_n)$ divided by its
complete integer gcd. Direct subtraction gives

$$
t_{n+1}-t_n=q^{n+1}(c_{n+1}-c_n)/d.
$$

At an isolated high carry at $j$, with low carries on both sides,

$$
t_{j+1}-t_{j-1}=(\Delta/d)q^j(1-q)>0.
$$

The two low-carry planes are therefore distinct. A return to the same
carry type does not identify their complete primitive source planes.

## Exact odd source bank

For $9/8$ with odd native endpoints, $z=(x+5)/2$ is integral and
$8z_{n+1}=9z_n+e_n$. Let $s_i$ be successive one positions,
$k_i=s_{i+1}-s_i$, and $z_{s_i+1}=8^{k_i-1}h_i$.
The next pre-one state is $9^{k_i-1}h_i$, so a complete return has

$$
h_i\equiv7\pmod8,\qquad
8^{k_{i+1}}h_{i+1}=9^{k_i}h_i+1.
$$

Set $D_i=8^{k_i}h_i$, $B_0=1$ and
$B_j=\prod_{i<j}(9/8)^{k_i}$. Then

$$
\frac{D_j}{B_j}=D_0+\sum_{i<j}\frac1{B_{i+1}}.
$$

The terminal value is present. A bounded positive sum is compatible with
$D_j$ growing at rate $B_j$. For equal successive gaps the quotient
$h$ increases. If $8^l>9^k+1$, sufficiently large allowed $h$ gives
decrease instead. Both signs occur in the same finite ordinary source
with gaps $44,47,47,44,45,44,47,44$. A separate single source realizes
the mixed $K=10,20,40$ fixture. No infinite ordinary tail is inferred.

A bank $h^sQ^{tk}$ with $s\ge0$ cannot pay the growing quarter weight
on same-gap transitions. Negative $s$ loses a uniform positive lower
bound as $h$ grows. This is a failure of that global separable payment,
not of every source-dependent corrector.

## Return determinants and all content

For two complete consecutive $9/8$ gaps $k,l$, the local rows in $z$ are

```text
Y0=(1,1,0),
Y1=(9^k,8^k,-8^(k-1)),
Y2=(9^(k+l),8^(k+l),-9^l*8^(k-1)-8^(k+l-1)).
```

Expansion gives

$$
\det(Y_0,Y_1,Y_2)=8^{k-1}(9^k8^l-8^k9^l).
$$

For $k\ne l$ its full 2- and 3-primary divisor is
$M=8^{k+\min(k,l)-1}9^{\min(k,l)}$, and the residual is
$\operatorname{sgn}(k-l)(9^{|k-l|}-8^{|k-l|})$,
coprime to both primes. Adjacent gaps have residual $\pm1$; equal
gaps have determinant zero. Reattaching a prefix of $a$ native blocks
multiplies the determinant by $9^a8^{2a}$. The original carry relation
$C_x(n)=5(9^n-8^n)+2C_z(n)$ contributes another factor two upon returning
to $x$. These exact column factors do not disappear in a source payment.
[[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/phase_density/anchored_current/finite_cut/periodic_planes/phase_returns/basis_transport|The coherent basis retains their expanding source coordinate]].

## Finite-scale source price and its limit

If all gaps are at least $K$, length-$K$ factors contain at most one one,
so there are at most $K+1$ possibilities. Applying the distinct-integer
count over $2K+2$ phase positions shows that such a window requires

$$
\log_Q\theta+k n_0>(1-2k)K-2k,\qquad k=\log_Q(P/Q).
$$

Indeed the contrary inequality puts all $K+2$ starting integers below
$Q^K$ in at most $K+1$ residues. This prices the current source; it does
not give a uniform bound as that source grows along a hypothetical orbit.

An exact cylinder search for $1\le m\le2^{30}$ in the $9/8$ family
uses the word's single residue modulo $8^n$ at every depth. For anchored
normalized width $79/720<1/9$ the longest compatible history has ten
native blocks. At widths $161/1440,9/80,17/144,1/8$ the maximum is eleven
blocks; each search visits 68 cylinders. The extremal words are
$00000000100$ and $00000010000$. Direct searches through 256 and 4096
agree on the three declared comparison widths. These are histories with
some compatible finite phase, not actual infinite centres.

The individual weight of a hypothetical native contribution is
$(P/Q)^{n/4}$. Its excess over a fair block step is positive, while
the real pole increments, even quarter weighted, have a convergent
geometric budget. Phase spread therefore does not supply the full
discounted-current inequality. The missing bank is the retained terminal
source value, including any critical tied companions.

## Restricted ties and original-source tests

For the same aligned family, a limiting centre is $m+S$ with
$S\in[c_0/d,c_1/d]$. In the two longer native families this tail interval
has widths $36/115$ and $128/139$, less than one, so distinct integer
starts cannot tie. In $9/8$ the starts are odd and the interval is $[5,7]$.
A tie at distance two would force the two constant extreme carry tapes,
which cannot be infinite positive integral histories. This proves only
within-family injectivity; arbitrary other tied sources remain.

Fixed sources 27 and 31 are tested through horizons 22,55,100,200,400,
with 184 matching native three-step segments for each through horizon
400. The endpoints are actual shortcut endpoints. Translated all-odd
fixtures $2^H-1$, at $H=22,55,100$, end at $3^H-1$; those sources differ
between fixtures and establish no fixed-source asymptotic statement.

The generalized-Z interfaces of L10708 remain only at their filed scope.
No implication to the classical $3/2$ Mahler problem is asserted. The
minus cycle defeats distinct increasing values; the five-map fair mean
lacks decay. All statements here are author derivations or explicitly
finite checks, with no independent tier.
