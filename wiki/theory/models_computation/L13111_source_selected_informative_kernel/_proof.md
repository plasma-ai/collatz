---
name: theory/models_computation/L13111_source_selected_informative_kernel/_proof
desc: "Full author proof retaining original sources, native guards and the stated scope."
tags: []
sources: []
created: 2026-10-30T11:04:53Z
updated: 2026-10-30T11:04:53Z
---

# theory/models_computation/L13111_source_selected_informative_kernel/_proof

***

Let $m=\lceil\log_4(G+1)\rceil+1\ge2$ and n=2m.
Set H=2n. The cube $\{0,\ldots,H\}^n$ has more points than Q-images,
because

$$ (H+1)^n>(2nH+1)^m $$

follows from $(2n+1)^2>4n^2+1$. A difference in one fibre supplies a
nonzero integer kernel vector with l1 norm at most $nH=8m^2<8^m$.

The [[theory/models_computation/L11903_cheap_informative_filter_reduction/_index|qualified stripping lemma]] removes all factors $8x-9$ without
increasing that norm or leaving this kernel. To recall why, if
$c=(8x-9)q$, Gauss's lemma makes q integral and
$\|q\|_1\le\|c\|_1$. The quantities $h_t=q(E)\delta_t$ satisfy
$8h_{t+1}=9h_t$ through m steps, hence $8^m\mid h_0$.
But $|h_0|\le\|q\|_1<8^m$, so all these h vanish.
Iteration gives an informative q of degree d<n.

Reprice it on the unchanged source. Since $f_j\le(G+1)r^j/8$,

$$\sum_j|q_j|f_j\le m^2(G+1)r^{2m-1}
\le8^m\frac{2m^2}{9}\left(\frac{81}{128}\right)^m<8^m.$$

Here $G+1\le4^{m-1}$. The final factor is less than one at m=2,3,4;
thereafter its successive ratio is at most $2025/2048$.
For $z_t=q(E)f_t$, the m kernel equations give $8z_{t+1}=9z_t$.
All z are integers, so the strict bill and $8^m\mid z_0$ imply
$z_0=\cdots=z_m=0$.

The characteristic coefficient $A_q=\sum_{j\le d}q_j9^j8^{d-j}$ is a
nonzero integer, with $|A_q|\le8m^2 9^{2m-1}$.
The [[theory/models_computation/L11904_native_integer_state_certificates/_index|native integer-state consumer]] exposes a wrong branch within the
window length plus $\lfloor v_2(A_q)/3\rfloor+1$ updates. These
parameters are O(log(G+2)). The actual native path is not thereby excluded.

## The complete affordable family

Put $H=\lfloor(3/2)^m/(2m)\rfloor\ge1$, and $\rho=\operatorname{rank}Q$.
Every difference in one fibre of $\{0,\ldots,H\}^n$ has
$\|c\|_1\le nH\le(3/2)^m$ and

$$ W(c)/8^m\le\frac1{36}(243/256)^m<1.$$

Counting only rho independent image coordinates, one fibre has at least
$(H+1)^n/(2nH+1)^\rho$ points. If its difference span has dimension d,
projection onto d independent coordinates bounds its size by $(H+1)^d$.
Since $2nH+1\le2n(H+1)$, this proves

$$ d\ge n-\rho-\rho\frac{\log(2n)}{\log(H+1)}.$$

As $\rho\le m$ and $\log(H+1)=m\log(3/2)-O(\log m)$, the unpaid
defect is O(log m). This supplies neither every kernel direction nor
the shifted rank or complete terminating graph. The pigeonhole construction
also makes no matching algorithmic FAST claim.
