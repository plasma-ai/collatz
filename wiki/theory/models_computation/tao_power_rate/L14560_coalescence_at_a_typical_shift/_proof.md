---
name: theory/models_computation/tao_power_rate/L14560_coalescence_at_a_typical_shift/_proof
desc: |
  Compare the energies of dyadic averages and Fourier bands.
  The limiting arcsine law has no atoms, so the high frequencies
  cancel for most shifts. Use a slowly increasing ratio of the
  two logarithms to identify the pair constants.
tags: []
sources:
  - "H. P. Schlickewei, On products of special linear forms with algebraic coefficients (1976), p. 395, Theorem 4.1, (4.1)"
created: 2026-12-24T09:48:43Z
updated: 2026-12-24T09:48:43Z
---

# theory/models_computation/tao_power_rate/L14560_coalescence_at_a_typical_shift/_proof

***

For [[theory/models_computation/tao_power_rate/L14560_coalescence_at_a_typical_shift/_index|L14560]]
use the shortcut map and write $d(f)$ for the limiting mean
of a mark. Extend $f$ by zero at nonpositive inputs.
The variance is $V=d(f^2)-d(f)^2$. We assume the finite-place
rational Subspace Theorem through the mark and pair laws.

## From leading digits to frequency bands

Put $N=2^n$. On the cyclic grid $0,\ldots,N-1$ subtract from $f$
its grid average, obtaining $A$. Use normalized counting measure
and the orthonormal characters $e^{2\pi i r x/N}$ with
$-N/2\le r<N/2$. Let $\mu(r)=|\widehat A(r)|^2$. By
[[theory/models_computation/tao_power_rate/L14136_joint_mark_law_after_binary_erasure/_index|L14136]], the total mass tends to $V$ and the squared norm
of the averages on $2^{\lfloor un\rfloor}$ consecutive equal cells
tends to $(2V/\pi)\arcsin\sqrt{u}$ for $0<u<1$. The zero
frequency has mass zero.

Let $D_i$ be the difference between those averages at levels
$i$ and $i-1$ ($1\le i\le n$). Write $Q_j$ for projection
to the band $2^j\le |r|<2^{j+1}$, $0\le j<n$. We claim

$$
 \|Q_jD_i\|_2\ll2^{-|i-j|/2}\|D_i\|_2 .
$$

For $j>i$ translate by $t=\max(1,N2^{-j-2})$ grid points.
The translation multiplier differs from one by at least an
absolute constant on the band. The squared norm of the change
of $D_i$ is at most $4t2^i\|D_i\|_2^2/N$, by summing the squared
jumps at cell boundaries. For $j<i$, pair $D_i$ with a function
$B$ of norm one in the band. Subtract the averages of $B$ on
the parent cells, on each of which $D_i$ has mean zero. By
Jensen's inequality the squared norm of the remainder is at most
twice the largest squared translation difference of $B$ for
translations shorter than $N2^{1-i}$ grid points. That difference
in norm is $O(2^{j-i})$ by Parseval. At $i=j$ use contraction.

Let $P_v$ project to cell averages at level $\lfloor vn\rfloor$
and $B_u$ to $|r|<2^{un}$. For $0<\delta<\min(u,1-u)$,

$$
 \|P_{u-\delta}A\|_2-o(1)\le\|B_u A\|_2
                  \le\|P_{u+\delta}A\|_2+o(1).
$$

For the upper bound apply $B_u$ to $P_{u+\delta}A$ and to the
remaining differences. For the latter, the bands have
$i-j\ge\delta n-1$, so the total norm is exponentially small
even after summing $O(n^2)$ pairs. For the lower bound apply
$1-B_u$ to $P_{u-\delta}A$ and its remainder. The projected
averages are negligible by $j-i\ge\delta n-1$. Subtract squared
norms from $\|A\|_2^2$. Let $\delta\downarrow0$. On the scale
$\log_2|r|/n$, the masses converge weakly to the arcsine law
of total mass $V$. This measure has no atoms.

## The energy of a shift

Pass to a subsequence on which $\log_2 K/n\to v\in[0,1]$.
Writing $R(r)=\log_2|r|/n$ for $r\ne0$, we have by Parseval

$$
 \frac1N\sum_{x=1}^N(f(x+k)-f(x))^2
 =2\sum_{r\ne0}\mu(r)(1-\cos(2\pi kr/N))+O_f((K+1)/N).
$$

The error accounts for the ends of the interval. Below
$R=1-v-\delta$ the summands have total $o(1)$ uniformly in
$k\le K$. The limiting mass within $\delta$ of $1-v$ becomes
arbitrarily small as $\delta\downarrow0$.

For $R>1-v+\delta$ the cosine sum is $o(1)$ in mean square.
Indeed expand the squared modulus of the corresponding
exponential sum. For $|R(r)-R(s)|\ge\eta>0$, the circular
distance between $r$ and $s$ modulo $N$ is at least half the
larger magnitude for large $n$. Thus

$$
 \left|\frac1K\sum_{k=1}^K e^{2\pi i k(r-s)/N}\right|
           \ll \frac{N}{K\max(|r|,|s|)}=o(1).
$$

The other pairs carry arbitrarily small limiting product mass
as $\eta\downarrow0$, by the absence of atoms. Let
$\delta\downarrow0$. Twice the mass above $1-v$ is
$(4V/\pi)\arcsin\sqrt v$. The subsequence argument proves (a).

## A diagonal choice of the length

Use the indicator of visiting five. The sets of starts visiting
five and visiting 32 are disjoint, as is seen by iterating both
to the cycle $1,2$. Both have positive density by
[[theory/models_computation/tao_power_rate/L14132_predecessors_in_every_dyadic_interval/_index|L14132]], so $V>0$. Write $h=\log_2 K$.

Choose $n/h\to\infty$ slowly enough that the root mean square
error in (a) is $o(\sqrt{h/n})$. Indeed for each $q\ge2$ take
$n=\lceil qh\rceil$ and choose increasing thresholds in $K$
beyond which the error is at most $1/q$. Increase $q$ by one at
each threshold.

Uniformly over $1\le k\le K$ we have $L(0,k)\ll\sqrt h$ by
the bound $L-d\ll\sqrt{\ln(2+|I|/(1+3^d))}$ in Section 1 of
the proof of [[theory/models_computation/tao_power_rate/L14401_two_labels_on_permanent_disagreement/_index|L14401]]. Use its label law with
$d=0$, $I=k$ and the completed label with defect set $\{5\}$,
invoking the finite-place rational Subspace Theorem. It gives
the shift energy
as $2VP+o(P)$ with $P=\operatorname{erf}(L(0,k)\sqrt{\gamma/n})$.
Indeed the two labels on permanent disagreement tend to
independent copies of the natural law, and pairs coalescing
with different labels have probability $o(P)$. These estimates
apply along every sequence $1\le k\le K$, since $h=o(n)$.
Expanding the error function at zero gives

$$
       4V L(0,k)\sqrt{\gamma/(\pi n)}+o(\sqrt{h/n}).
$$

Divide (a) by $\sqrt{h/n}$ and use $\arcsin t\sim t$ at zero.
Cancel $4V$ to obtain (b). In the range of (c) the same pair
law gives $D_X(k)\sim 2L(0,k)\sqrt{\gamma/(\pi\log_2 X)}$
uniformly. The normalized variables in (b) have bounded second
moments, so the uniform relative error preserves their mean
square limit. This gives (c).
