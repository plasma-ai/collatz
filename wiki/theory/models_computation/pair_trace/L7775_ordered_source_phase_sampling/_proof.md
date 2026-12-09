---
name: theory/models_computation/pair_trace/L7775_ordered_source_phase_sampling/_proof
desc: "Complete parity means, literal source phases, ordered Fourier transport, and an analytic refutation of raw endpoint fairness."
tags: []
sources: []
created: 2026-10-27T20:10:53Z
updated: 2026-12-09T08:21:53Z
---

# theory/models_computation/pair_trace/L7775_ordered_source_phase_sampling/_proof

Let $s=1/4$, $a=(3/2)^s$, $b=2^{-s}$, $\kappa=(a+b)/2$, and
$e_Q(u)=\exp(2\pi i u/Q)$. Write $x_v=T^v(m)$ and
$\lambda_v=3^{o_v}/2^v$. Every binary parity word of length $t$ has one
source class modulo $2^t$. This follows inductively: two lifts differing by
$2^{t-1}$ share the first $t-1$ parities, and their next states differ by
the odd integer $3^{o_{t-1}}$. Thus the last parities are opposite. (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.)
Weighted complete-word sums are consequently $(a+b)^t$.

## Source phase and conductor decomposition

The shifted carry identity is

$$
x_t+1=\lambda_t\left(m+1+
       \sum_{v<t,\ x_v\text{ even}}\lambda_v^{-1}\right).
$$

For a prescribed word define, with modular inverses of 3,

$$
P_t=\sum_{v<t,\ x_v\text{ even}}2^v3^{-o_v}\pmod{2^t}.
$$

Multiplication of the shifted identity by $2^t$ shows that its source is
$m=-1-P_t\pmod{2^t}$. The minus one is part of the actual source phase.
For $f_t(m)=\lambda_t(m)^s$, set

$$
F_t(\xi)=\sum_{m\bmod2^t}f_t(m)e_{2^t}(-\xi m),\qquad
\Phi_t(\xi)=\sum_w\lambda(w)^s e_{2^t}(\xi P_t(w)).
$$

Then $F_t(\xi)=e_{2^t}(\xi)\Phi_t(\xi)$. For odd $\xi'$ and $n\le t$,
complete extensions of a prefix give

$$
\Phi_t(2^{t-n}\xi')=(a+b)^{t-n}\Phi_n(\xi').
$$

Let $A_j(t)=\sum_{0\le m<2^j}f_t(m)$ and
$D_{j,n}(\xi)=\sum_{0\le m<2^j}e_{2^n}(-\xi m)$.
For $t\le j$, $A_j(t)=2^j\kappa^t$. For $t>j$, Fourier inversion gives

$$
A_j(t)-2^j\kappa^t
=2^{-t}\sum_{n=j+1}^t(a+b)^{t-n}
  \sum_{\xi\text{ odd}\bmod2^n}
     \overline{D_{j,n}(\xi)}e_{2^n}(\xi)\Phi_n(\xi).
$$

Primitive conductors $2^n\le2^j$ vanish against the complete source block.
With $q_2=a^2+b^2$, Parseval and the even-frequency reduction imply

$$
\sum_{\xi\bmod2^n}|\Phi_n(\xi)|^2=2^nq_2^n,\qquad
\sum_{\xi\text{ odd}}|\Phi_n(\xi)|^2
 =2^{n-1}q_2^{n-1}(a-b)^2.
$$

The second equality subtracts the even-frequency energy
$(a+b)^2 2^{n-1}q_2^{n-1}$ from the first. These energy identities alone
do not refute every norm; the following particular majorant has a direct
counterexample.

## A fixed-block absolute norm necessarily expands

Define $U_j(t)=2^{-t}\sum_{\xi\ne0}|D_{j,t}(\xi)||F_t(\xi)|$.
The reflected sum $A_j^-(t)=\sum_{0\le m<2^j}f_t(-m)$ has the same zero
mode and the same absolute majorant, since the source kernels are complex
conjugates. Under the plus map, the negative integer $-1$ is odd forever.
For every $j\ge1$ it contributes $a^t$ to the reflected sum. Hence

$$
U_j(t)\ge A_j^-(t)-2^j\kappa^t\ge a^t-2^j\kappa^t.
$$

This is a theorem about $U_j$, not a transfer of an arbitrary estimate
proved only for positive sources. The positive representative of $-1$ is
$2^t-1$, outside every fixed positive block for large $t$; exact phases
cancel that contribution in the original pairing. Improved bounds on each
$|F_t|$ still fail if their final use is to upper-bound $U_j$.

## Raw transported images are not uniform

Give the same actual sources $0\le m<M=2^j$ probability
$\pi_j(m)=\lambda_j(m)^s/(M\kappa^j)$. The odd count has the binomial
distribution with parameter $p=a/(a+b)$. Dropping later even halvings in
the positive carry gives

$$
0\le x_j\le\lambda_j m+(3/2)^{o_j}-1,\qquad
x_j/M\le\lambda_j+(3/4)^j.
$$

For $\delta=1/4$, subadditivity and the exact complete-word mean yield

$$
\mathbb E_{\pi_j}(x_j/M)^\delta
\le(\kappa_{s+\delta}/\kappa_s)^j+(3/4)^{\delta j}\longrightarrow0,
\qquad \kappa_u=((3/2)^u+2^{-u})/2.
$$

Indeed, rational root comparisons give
$\kappa_{1/2}<1933/2000<973/1000<\kappa_{1/4}$.
Using $|e(y)-1|\le2(\pi|y|)^\delta$, every fixed nonzero integer $\ell$
satisfies

$$
\left|\mathbb E_{\pi_j}e(\ell x_j/M)-1\right|
\le2(\pi|\ell|)^\delta\mathbb E_{\pi_j}(x_j/M)^\delta\to0.
$$

Thus raw image fairness is false. This tests smooth characters, and does
not decide the highly oscillatory scalar question
$R(j,2j)=A_j(2j)/(2^j\kappa^{2j})\to1$.

The arithmetic rescaling $x_j/3^{o_j}$ does have a controlled carry:

$$
0\le x_j/3^{o_j}-m/M\le2^{-o_j}.
$$

The corresponding character difference is at most
$2(\pi|\ell|)^\delta(1-p+p2^{-\delta})^j$.
This neither proves that the original-source character is small nor
removes its growing frequency factor on a full parity conductor.

The exact replacement is the transported probability
$p_{j,n}(r)=\sum_m\pi_j(m)1_{x_j(m)=r\bmod2^n}$ and its transform
$P_{j,n}(\xi)=\sum_r p_{j,n}(r)e_{2^n}(-\xi r)$. Then

$$
R(j,j+n)-1=\frac1{2^n\kappa^n}
             \sum_{\xi\ne0}\overline{P_{j,n}(\xi)}F_n(\xi).
$$

It is simply Fourier inversion applied to
$\mathbb E_{\pi_j}f_n(x_j)/\kappa^n$, retaining every original incoming
weight. Unequal original cuts require separate such terms, not a fair restart.

## Ordered Fourier recursion

Put $H_n=F_n/(a+b)^n$, $q=b/(a+b)$, and $d_n=3^{-1}\pmod{2^n}$.
The even sources give $bF_{n-1}(\xi)$. For odd sources, changing variables
to $x=T(m)$ modulo $2^{n-1}$ gives
$m=2d_nx-d_n\pmod{2^n}$. Therefore

$$
H_n(\xi)=qH_{n-1}(\xi)+p e_{2^n}(d_n\xi)H_{n-1}(d_n\xi),
\qquad H_0(0)=1.
$$

Reduce child frequencies at each level. For $n\ge2$, write $d=d_n$ and
$c=e_{2^n}(d\xi)$. Expanding twice, the two mixed paths reach the same
frequency and combine before absolute values:

$$
H_n(\xi)=q^2H_{n-2}(\xi)
 +pq(c+c^2)H_{n-2}(d\xi)
 +p^2e_{2^n}((d+2d^2)\xi)H_{n-2}(d^2\xi).
$$

Their coefficient has magnitude $2pq|\cos(\pi d\xi/2^n)|$.
For one input frequency, states $(n,k)$ with frequency $\xi3^{-k}\bmod2^n$
give a quadratic-size computation in the depth. This is an ordered weighted
relation, not an unrestricted span argument. It still does not bound the
joint signed source pairing: applying a final frequencywise absolute sum
returns to the already refuted $U_j$.

## Standing and controls

All identities concern the same ordinary sources at every horizon. On
$3x-1$ the phases are conjugated, and the positive cycle $5,7,10$ has
coefficient $9/8$ per period. For $5x+1$, the fair factor exceeds one.
These controls prevent interpreting the identities alone as a supplier.
The analytic deductions are author-recorded; no infinite-time estimate is
claimed from the finite phase checks.
