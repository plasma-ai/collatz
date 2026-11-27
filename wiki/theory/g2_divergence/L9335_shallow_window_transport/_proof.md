---
name: theory/g2_divergence/L9335_shallow_window_transport/_proof
title: "Shallow-window transport — proof"
desc: "Finite phase normalization and a ternary logarithmic run cutoff convert exact finite windows into full-future depth control."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T03:09:50Z
---

# Shallow-window transport — proof

***

Use the notation of [[theory/g2_divergence/L9335_shallow_window_transport/_index|L9335]].
For each exact edge, equality of slopes implies

$$
k_t=1+v_2(a_t)-v_2(a_{t+1}). \tag{1}
$$

Thus exact windows have one uniform advance bound $K$, including any
zero advances. We first describe explicitly why their finite rational
palette can be normalized to a synchronous finite unit-slope palette.

Choose a fixed $L$ large enough that $L+\min v_2(a)\ge K$.
For the next $L$ input letters $u_t$, express $x_t=R_{u_t}(x_{t+L})$,
where $R_{u_t}$ is the inverse affine branch. The map
$\Phi_t(z)=a_tR_{u_t}(z)+b_t$ has slope valuation
$h_t=L+v_2(a_t)\ge K$. One actual integer evaluation proves that its
intercept is 2-adically integral. Consequently its first $h_t$ output
parities are constant on $\mathbb Z_2$, and
$\Psi_t=T^{h_t}\Phi_t$ is affine with positive unit slope and integral
intercept. Only finitely many $\Psi_t$ occur. The exact edge identities
and (1) give

$$
s_{t+1}+h_{t+1}=s_t+h_t+1.
$$

They therefore give the synchronous exact rule of
[[theory/g2_divergence/L4543_finite_palette_depth_transfer/_index|L4543]]
on the shifted input $x_{t+L}$ and the actual output $y_{s_t+h_t}$.
All normalization lookahead and discarded endpoints cost a fixed number of
steps. A bound $D_x(t_0)\le V$ gives $D_x(t_0+L)\le V+2L$.

Let $N$ bound the number of normalized pairs. L4543's argument is local
to each output odd run: a run longer than $N$ repeats a coefficient pair;
between repetitions there can be no input zero, since that would increase
the slope by three. With fixed slope the intercept's only finite cycle is
the centered value. Thus within $N$ steps the input begins an odd run
covering the remainder of the output run. The resulting score is bounded
by $D_x(t_0+L)+5N$. This argument needs the relevant run inside the
normalized window, but not an infinite extension of its coefficient path.

To see that a logarithmic window contains every relevant run, let
$Z=y_{s_{t_0}+h_{t_0}}+1$ be its shifted output anchor. The finite maps
and bounded normalization offsets give $Z\le A(x_{t_0}+2)$ for a fixed
$A$. At output distance $j$, a run has length

$$
d\le\log_2 Z+j\log_2(3/2).
$$

A run with positive score $3d-2j$ must start before
$(600/49)\log_2 Z$, using $3^{200}<2^{317}$ and hence
$\log_2(3/2)<117/200$. Its end is before
$(1000/49)\log_2 Z<21\log_2 Z$. Within an odd run its score decreases
with distance, so it is enough to cover run starts and the whole run already
in progress at the anchor. After absorbing $A$, normalization, and rounding
into $C$, the stated input window contains all such output runs. The full
output envelope is therefore at most $V+2L+5N$ at a cofinal sequence of
normalized output anchors. L4506 gives H2.

The same conclusion holds if the windows instead have one fixed bound on
their output advances, without an exactness assumption. There are then only
finitely many palette pairs, input parities, and output words. A nonidentity
between their two affine expressions has at most one input solution. A
divergent input eventually leaves all these finitely many exceptional values,
so every sufficiently late window is exact and the preceding argument applies.

For the frequency clause put $\gamma=133/143$. By
[[theory/g2_divergence/L9333_pointwise_transport_variation/_index|L9333]],
there are $o(T^\gamma)$ nonexact edges before time $3T$. Each candidate
anchor in $[T,2T)$ requires only $C_p\log(T+2)$ input steps. One bad edge
can spoil at most $C_p\log(T+2)+1$ integer anchors. All their windows lie
before $3T$ for large $T$, so only $o(T^\gamma\log(T+2))$ candidates
are spoiled. The assumed lower bound leaves arbitrarily late exact windows.
The full bridge makes the output divergent and its clock cofinal, completing
the first clause's hypotheses.

No step turns qualitative H2 into the assumed frequency. The specific
ternary inequality $3\log_2(3/2)-2<0$ is used at the full-future cutoff.
For the quinary map $3\log_2(5/2)-2>0$, so this cutoff proof does not
transfer. The signed ternary map has native odd-run coordinate $x-1$ and a
fixed-point exception; no signed H2 theorem is inferred here.
