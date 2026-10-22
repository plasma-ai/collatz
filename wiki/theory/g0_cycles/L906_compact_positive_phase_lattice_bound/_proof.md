---
name: theory/g0_cycles/L906_compact_positive_phase_lattice_bound/_proof
desc: |
  Cut before the last m odd symbols, retain the exact prefix law and
  positive integer suffix predecessors, and sum the resulting lattice
  envelope with the original fixed-count coefficients.
tags: []
sources: []
created: 2026-10-21T09:40:05Z
updated: 2026-10-21T09:40:05Z
---

# theory/g0_cycles/L906_compact_positive_phase_lattice_bound/_proof

***

This proves the
[[theory/g0_cycles/L906_compact_positive_phase_lattice_bound/_index|stated
compact upper bound]] at author standing. Write `r=1-p`. The assumptions
give `3/5<=p<pc=ln2/ln3<16/25`, so `0<r<1/2` and
`1<sigma=-log2(r)<3/2`. For the last bound one can use
`r>9/25` and `(9/25)^2>1/8`.

## The actual positive suffix formula

Let `F_0(t)=t/2`, `F_1(t)=(3t+1)/2`, with letters applied from left
to right. For any word `v` of length `b` and weight `m`,

\[
 F_v(t)=\lambda_vt+\beta_v,
 \qquad \lambda_v=3^m/2^b,\quad \beta_v=S(v)/2^b.
 \tag{1}
\]

Cut each full word uniquely just before its last `m` ones: `w=uv`,
where `v` begins with one. Put `a=A-b`, `k=K-m`. Its prefix has
`lambda_u=3^k/2^a`, `beta_u=S(u)/2^a`. For a fixed `b`, the original
probability of that cut is

\[
 \pi_b=\frac{\binom{A-b}{K-m}\binom{b-1}{m-1}}N.
 \tag{2}
\]

Both factors are uniform and independent before any event is imposed.
Equivalently every pair `(u,v)` carries weight `1/N` throughout.
The range is `m<=b<=A-K+m`, with zero-size prefix allowed.

Modulo `q=3^m`, the full fixed point has residue
`r_q(w)=beta_v`: indeed

\[
 x(w)=\frac{\lambda_v\beta_u+\beta_v}{\delta},
 \qquad \delta=1-\lambda_u\lambda_v=1\pmod q.
 \tag{3}
\]

All rational denominators here are units modulo three. This residue
is nonzero modulo three, since the final odd summand of `S(v)` is
its only summand not divisible by three. A lattice endpoint `y` with
nonzero tent value and `0<x(w)<=A` therefore satisfies

\[
 1\le y\le A,\qquad 3\nmid y,\qquad
 y=\beta_v\pmod q.
 \tag{4}
\]

An endpoint `A+1` is at distance at least one and contributes zero;
zero is not in the residue class. There is at most one nonzero
endpoint since `q>=3` and `tau<=1`.

Define

\[
 z_v(y)=\frac{2^b y-S(v)}q,\qquad
 H_b=\frac{\delta\tau}{\lambda_v},\qquad
 U_v=\frac{\delta A-\beta_v}{\lambda_v}.
 \tag{5}
\]

The congruence in (4) makes `z_v(y)` an integer. The identity
`2^b y=3^m z+S(v)` modulo two forces the parity of `z` to be the
first bit of `v`, because `S(v)` has that parity. Apply this literal
first step. Dividing the identity by two gives the same affine identity
for the remaining suffix and the new integer input. Induction therefore
forces every specified branch parity and proves
`T^b(z_v(y))=y` with word `v`.
Negative integers stay negative under `T` and zero is fixed. Since
`y>0`, its predecessor is positive and, since `v` begins with one, odd.
For fixed `b,y`, two suffixes cannot have the same predecessor: an
integer has a unique literal itinerary of length `b`.

The fixed-point equation gives the exact signed difference

\[
 x(w)-y=\frac{\lambda_v}{\delta}\bigl(F_u(y)-z_v(y)\bigr).
 \tag{6}
\]

With `phi_H(t)=(1-|t|/H)_+`, the original average is consequently

\[
 G_\tau=\frac qN\sum_b\sum_{u\in\mathcal W_{a,k}}
 \sum_{\substack{v\in\mathcal W_{b,m}\\v_0=1}}
 \sum_{\substack{1\le y\le A\\ y=\beta_v\ (q)}}
 \phi_{H_b}\bigl(F_u(y)-z_v(y)\bigr)
 \mathbf1_{\{0\le\beta_u\le U_v\}}.                   \tag{7}
\]

There is no replacement of the formal value `F_u(y)` by `T^a(y)`.
The latter generally has another parity word.

## Summing an upper envelope

For fixed `b,u,y`, the actual predecessors in (7) form a subset of
the positive odd integers. An interval of length `2H_b` contains at
most `H_b+1` odd integers. Since every tent has height at most one,
their total is at most `1+H_b`. This holds at the actual prefix
location and needs no independence after conditioning.

Every actual suffix also satisfies
`y=lambda_v z_v(y)+beta_v>=lambda_v`, since `z_v(y)>=1` and
`beta_v>=0`. Hence its length obeys

\[
 b\ge B_y:=\max\{m,\lceil\log_2(q/y)\rceil\}.
 \tag{8}
\]

Dropping the real cut and including endpoints divisible by three only
increases the sum. Write `R_b=binom(A-b,K-m)/N`, the coefficient of
the uniform prefix expectation for each suffix. Its exact Bernoulli tilt is

\[
 R_b=p^m r^{b-m}
 \frac{\Pr[\operatorname{Bin}(A-b,p)=K-m]}
      {\Pr[\operatorname{Bin}(A,p)=K]}
 \le(A+1)p^m r^{b-m}.                                  \tag{9}
\]

Here `K` is a mode of `Bin(A,K/A)`, so its probability is at least
`1/(A+1)`. This includes deterministic prefix fibers.
Using `H_b=delta*tau*2^b/q` and extending the allowed lengths to
all `b>=B_y`, two convergent geometric sums give

\[
 \begin{aligned}
 q\sum_{b\ge B_y}R_b(1+H_b)
 &\le(A+1)(p/r)^m
 \left(\frac{q r^{B_y}}p+
       \frac{\delta\tau(2r)^{B_y}}{2p-1}\right)\\
 &\le(A+1)q^{\beta(p)}
 \left(\frac{y^\sigma}p+
       \frac{\delta\tau y^{\sigma-1}}{2p-1}\right).
 \end{aligned}                                         \tag{10}
\]

The second line uses `B_y>=log2(q/y)`, both bases `r,2r<1`, and
`1-sigma+log3(p/r)=beta(p)`. Summing (10) proves the first
asserted bound. More generally, restricting the endpoint sum to
`1<=y<=M` replaces both sums by sums to `M`, with all other
constants unchanged.

Finally `A+1<=2A`, `1/p<=5/3`, `1/(2p-1)<=5`,
`delta*tau<=1` and `sigma<3/2` give

\[
 G_\tau\le\frac{40}3 A^{\sigma+2}q^{\beta(p)}
             \le14A^4q^{\beta(p)}.                     \tag{11}
\]

## The exact unpaid exponent

Since

\[
 \alpha(p)=1+\log_3p+(1/p-1)\log_3r,
 \qquad \eta=\ln2/p-\ln3>0,
\]

direct subtraction gives

\[
 \beta(p)-\alpha(p)
   =(\log_2 3-1/p)\log_3r
   =\frac{\sigma\eta}{\ln3}>0.                         \tag{12}
\]

For comparison only, `q^beta(p)=Lambda(p)^m`, where
`Lambda(p)=3p(2/3)^sigma` is exactly the critical factor in
[[theory/g0_cycles/L902_positive_inverse_green_potential/_index|the
positive inverse Green estimate]]. This equality is algebraic; no
conditional-law transfer from that claim is assumed or used in the proof.
