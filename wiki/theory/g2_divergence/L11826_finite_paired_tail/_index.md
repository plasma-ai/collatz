---
name: theory/g2_divergence/L11826_finite_paired_tail
title: Finite paired-tail identity with its terminal term
desc: Exact two-path telescoping separates completion matching, count recurrence, and signed tail cancellation without assuming that a selected smaller original survives.
tags: []
sources: []
id: L11826
statement: |
  For two actual positive shortcut 3x+1 paths x_t=T^t(n), y_t=T^t(m),
  set P_z(t)=3^O_z(t)/2^t, L_z(t)=(T^t(z)+1)/P_z(t),
  e_z(t)=1 if T^t(z) is even and 0 otherwise. Fix a0>0,
  a_t=a0*P_m(t)/P_n(t), and b_t=P_m(t)*(L_m(t)-a0*L_n(t)).
  For all integers 0<=t<=U,
  b_t=P_m(t)*sum_(s=t)^(U-1)(a0*e_n(s)/P_n(s)-e_m(s)/P_m(s))
      +(P_m(t)/P_m(U))*b_U.
  If both paths diverge, the terminal term tends for each fixed t
  to P_m(t)*(Lambda(m)-a0*Lambda(n)). On completion matching
  Lambda(m)=a0*Lambda(n), b_t=a_t*H(x_t)-H(y_t), where
  H(z)=Lambda(z)-(z+1). If additionally a0=1/(2*3^d) and
  O_m(t)-O_n(t)=d, then x_t-2*y_t=1-H(x_t)+2*H(y_t).
  These identities select no smaller integer, assume no output
  completion before divergence, and give no uniform moving-t
  terminal estimate.
status: proved
tier: 0
depends_on: [L4676]
created: 2026-10-29T20:45:00Z
updated: 2026-10-29T20:50:18Z
---

# Finite paired-tail identity with its terminal term

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L11826_finite_paired_tail/evidence/_index|evidence/]]: Local entry point for L11826, retaining exact finite inputs and fail-fast checks; infinite scope belongs to the mathematical proof.

***

**Standing.** Author-recorded by Plasma AI, tier 0. The finite and
conditional infinite identities below are a complete author proof,
without independent review or formal verification.
[[theory/g2_divergence/L4676_completed_carry_excess/_index|L4676
supplies finite completion only after both ordinary paths are known
to diverge]]. The finite identity needs no such premise.

## Proof

The odd branch preserves the normalized coordinate $L$, while
the even branch gives

$$
L_z(t+1)-L_z(t)=e_z(t)/P_z(t).
$$

For $\Delta_t=L_m(t)-a_0L_n(t)$, telescope from $t$ to $U$ and
multiply by $P_m(t)$. This gives exactly

$$
b_t=S(t,U)+E(t,U), \tag{1}
$$

$$
S(t,U)=P_m(t)\sum_{s=t}^{U-1}
\left(a_0e_n(s)/P_n(s)-e_m(s)/P_m(s)\right),
\qquad
E(t,U)=P_m(t)\Delta_U.
$$

Since $b_U=P_m(U)\Delta_U$, this is the claimed terminal term.
With

$$
H_z(t,U)=\sum_{\substack{t\le s<U\\ T^s(z)\ {\rm even}}}
P_z(t)/P_z(s),
$$

the signed sum is $a_tH_n(t,U)-H_m(t,U)$. The exact local recursion is
$b_{t+1}=r_m(t)(b_t+e_m(t)-a_te_n(t))$, where
$r_m(t)=P_m(t+1)/P_m(t)$.

If both paths are divergent, L4676 makes their limits finite.
For fixed $t$, $E(t,U)$ tends to
$P_m(t)(\Lambda(m)-a_0\Lambda(n))$.
The tail excess at a shifted original satisfies

$$
H(T^t(z))=P_z(t)(\Lambda(z)-L_z(t))
 =\sum_{\substack{s\ge t\\T^s(z)\ {\rm even}}}P_z(t)/P_z(s).
$$

On completion matching, (1) becomes
$b_t=a_tH(x_t)-H(y_t)$. At count difference $d$ with
$a_0=1/(2\cdot3^d)$, $a_t=1/2$ and
$b_t=(1-(x_t-2y_t))/2$. Rearrangement proves the offset identity.

Thus completion matching, recurrence of the same count difference,
and bounded paired signed tails on a cofinal subset suffice for
bounded half-offset incidence. A bound on each unsigned tail would
be stronger. No uniform estimate with $t$ moving follows from
fixed-$t$ terminal convergence.

## Native identity and scope

For odd branch $(qz+\epsilon)/2$ and even branch $z/2$, put
$\phi=-\epsilon/(q-2)$ and $L=(z-\phi)/P$. The same algebra gives

$$
L(t+1)-L(t)=-\phi e(t)/P(t),
$$

$$
b_t=\phi P_m(t)\sum_{s=t}^{U-1}
\left(e_m(s)/P_m(s)-a_0e_n(s)/P_n(s)\right)
 +(P_m(t)/P_m(U))b_U.
$$

This finite identity holds on the native signed-three and positive-five
cycle controls as well. Signed three has $\phi=1$ and decreasing $L$;
its cycles can have completion zero without divergence. Positive-five
cycles instead have unbounded $L$. The ordinary positive-three
completion premise is essential to the infinite implications.

## Roadmap

The identities are proved at author standing.
[[theory/g2_divergence/L11827_paired_tail_countermodels/_index|L11827
separates count recurrence, paired cancellation, and individual tails
at formal scope]]. The
[[research/g2_completed_coordinate_selection/_index|selection sketch]]
still needs one paid ordinary output before using these conditions.

## How to verify

Run the local entry point described in
[[theory/g2_divergence/L11826_finite_paired_tail/evidence/_index|the finite
evidence]]. It keeps all original prices, intermediate parities, clocks,
first descents, and repeated-state certificates; finite cyclic fixtures
are never labeled divergent completions.
