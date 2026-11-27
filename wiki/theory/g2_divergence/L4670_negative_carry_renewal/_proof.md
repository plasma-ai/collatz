---
name: theory/g2_divergence/L4670_negative_carry_renewal/_proof
title: Proof of the negative-carry renewal criterion
desc: A positivity argument for divergence followed by a bound for every future output odd
  run.
tags: []
sources: []
created: '2026-10-27T18:00:00Z'
updated: '2026-10-27T18:00:00Z'
---

# Proof of the negative-carry renewal criterion

***

For the positive shortcut map $T$, write $x_t=T^t(n)$,
$y_t=T^t(y_0)$, $z_x(t)=x_t+1$ and $z_y(t)=y_t+1$. Let $O_x(t)$ and
$O_y(t)$ count odd steps before clock $t$, and put $\Delta_t=O_y(t)-O_x(t)$.
For any fixed $a_0>0$ define the actual coordinates

$$
a_t=a_0 3^{\Delta_t},\qquad z_y(t)=a_tz_x(t)+b_t.
$$

These coordinates always refer to the same two ordinary positive integers.
With their actual parities $\epsilon_t,\eta_t$, substitution into
$z'=3^\epsilon z/2+(1-\epsilon)/2$ gives

$$
a_{t+1}=a_t3^{\eta_t-\epsilon_t},\qquad
b_{t+1}=\frac{3^{\eta_t}b_t+1-\eta_t-a_{t+1}(1-\epsilon_t)}2.
$$

Set $d(x)=v_2(x+1)$, $J(x)=2^{d(x)}\operatorname{oddpart}(x+1)^9$, and
$D(x)=\sup_{s\ge0}(3d(T^s(x))-2s)$. The last supremum is finite:
$z(T^sx)\le(3/2)^sz(x)$ and $27<32$. H2 means cofinal pd clocks of
bounded depth; a clock at $x$ is pd when $D(x)=3d(x)$.

## Divergence from cofinal negative carry

Let x_t and y_t be the same two ordinary positive orbits throughout, with
any fixed a0>0 and the actual carry relation

    y_t+1 = a0 3^(O_y(t)-O_x(t)) (x_t+1) + b_t.

If x_t diverges and b_t<=0 at cofinally many clocks, then y_t diverges.
There is **no count-defect bound** in this assertion.

Proof. Put P_x(t)=3^O_x(t)/2^t and L_x(t)=(x_t+1)/P_x(t).
At an input odd step L_x does not change; at an input even step it is
multiplied by `1+1/(x_t+1)`. Since x_t tends to infinity,

$$
\log L_x(t)=\log(n+1)
+\sum_{\substack{s<t\\\epsilon_s=0}}\log\left(1+\frac1{x_s+1}\right)=o(t).
$$

If y did not diverge, ordinary positive-integer recurrence would make it
eventually periodic. Its positive z-coordinate cycle has an even step and
a positive affine deposit. Consequently its multiplier
`mu=3^o/2^l` is strictly less than one. Thus P_y(t) decays exponentially,
and

    a_t (x_t+1) = a0 P_y(t) L_x(t) -> 0.

But y_t+1>=2, so b_t is eventually greater than one, contradicting the
cofinal negative cuts. The argument actually rules out any cofinal cuts with
b_t<=1. It needs no assertion that P_x tends to infinity, or that the
carry-series L_x has a finite limit. Its subexponential growth is enough.

## The complete gap envelope

Suppose one original positive pair has selected clocks t_i tending to
infinity and fixed real constants `0<beta<=B` such that

    -B <= b_(t_i) <= -beta.

The slopes and the count defects at those clocks may be unbounded. Choose
an integer h>=1 satisfying `(3/2)^h beta>B`, and define the **whole future**
gap envelope

    ell_j=t_(j+1)-t_j,
    E_i=sup_(j>=i) [8 ell_j - 2(t_j-t_i)].

Then

    D(y_(t_i)) <= (15/4) h + (27/32) E_i.

If the input diverges and `liminf_i E_i<infinity`, the original output is
divergent by the preceding divergence lemma and is H2 by this estimate. An original J_9-paid cut
therefore contradicts the proper minimum. There is no finite-state or
finite-denominator assertion hidden in this formulation.

Proof of the estimate. During an output-odd step, positivity of a gives

    b_(t+1)=(3/2)b_t - (a_(t+1)/2)(1-epsilon_t)
             <= (3/2)b_t.

After a negative cut, an uninterrupted output odd run therefore cannot
reach another selected cut h or more clocks later: its intercept would be
less than -B. For any u>=t_i, let t_a be the first selected cut at or after
u, and let t_b be the first selected cut at or after t_a+h. Whether the
output odd run ends before or after t_a, this proves

    d(y_u) <= t_b-u.

When E_i is finite, the definition gives, with q=5/4,

    t_(j+1)-t_i <= q(t_j-t_i)+E_i/8.

Writing v=u-t_i, the two successor-cut bounds give

    t_a-t_i <= q v+E_i/8,
    t_b-t_i <= q(t_a-t_i+h)+E_i/8
              <= q^2 v+q h+(q+1)E_i/8.

It follows that

    3d(y_u)-2v <= -(5/16)v+(15/4)h+(27/32)E_i.

Take the full future supremum. Infinite E_i makes the claim vacuous, not
an exit certificate. If the selected gaps are all at most G, the simpler
uniform consequence is `D(y_(t_i)) <= (15h+27G)/4`.

**Integrality and controls.** A positive integer orbit that does not tend to
infinity revisits a finite set and is eventually periodic. This step cannot
be transferred to arbitrary rational or 2-adic orbits. A positive cycle in
the $z=x+1$ coordinate has a positive even deposit, which forces its
multiplier below one. For $3x-1$, the coordinate $z=x-1$ has negative even
deposit; the native cycles have multiplier above one, so that proof step
fails. For $5x+1$, $z=3x+1$ has a positive deposit and the divergence lemma
has an analogue. Its native cycles lack the divergent-input hypothesis;
the ternary full-envelope and original-price arguments are not supplied
for that map. The complete $E_i$, not a truncated maximum, is essential.
