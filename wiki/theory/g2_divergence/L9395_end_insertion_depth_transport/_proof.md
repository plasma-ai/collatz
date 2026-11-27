---
name: theory/g2_divergence/L9395_end_insertion_depth_transport/_proof
title: "End-insertion transport — proof"
desc: "The interior of a long output odd run is a source odd run; shifting its start costs at most eight times the endpoint allowance."
tags: []
sources: []
created: 2026-10-28T13:45:00Z
updated: 2026-10-28T13:45:00Z
---

# End-insertion transport — proof

***

Write $e_t=x_t\bmod2$ and $\delta_t=y_t\bmod2$. For the positive
ternary shortcut map, $d_y(t)=v_2(y_t+1)$ is exactly the number of
consecutive odd output clocks starting at $t$. Every such run is finite.
Discard the finite initial output run, if any, meeting the threshold
after which the insertion hypothesis holds.

Consider a remaining output odd run $[a,b)$ and $v\in[a,b)$.
Set $d=b-v$. If $d\le2H$, then
$3d_y(v)\le6H\le D_x(v)+8H$.
Otherwise put

$$
w=\max(v,a+H),\qquad z=b-H.
$$

Then $w<z$ and $0\le w-v\le H$. At every $s\in[w,z)$ both
$a_y(s)+1=s-a+1>H$ and $d_y(s)=b-s>H$ hold.
The insertion hypothesis therefore forces $e_s=1$ throughout this
interval. Hence

$$
\begin{aligned}
D_x(v)&\ge 3d_x(w)-2(w-v)\\
&\ge3(z-w)-2(w-v)\\
&=3d-3H-5(w-v)\ge3d-8H.
\end{aligned}
$$

At an even output clock the same inequality is immediate. Thus
$3d_y(v)\le D_x(v)+8H$ for every sufficiently large $v$.
For all $s\ge0$ the definition gives
$D_x(t+s)-2s\le D_x(t)$. Taking the full future maximum yields

$$
D_y(t)\le D_x(t)+8H.
$$

No finite truncation replaces this maximum.
[[theory/g2_divergence/L4506_depth_envelope_h2_transfer/_index|L4506 identifies cofinally bounded full envelopes with H2]],
which proves the asserted transfer. The case $H=0$ says that no
late insertion occurs and is included in the same proof.

## Sharpness and a causal sufficient condition

For $H\ge1$, let the output tape be $1^{4H}0^\infty$ and the source
tape be $0^H1^{2H}0^\infty$. Every insertion is within $H$ clocks of
one end of the output run. At clock zero their full envelopes are
$12H$ and $4H$, respectively. The difference is $8H$.
These are formal zero-tail tapes, not positive ordinary infinite orbits.

A more restrictive causal condition also suffices: if every late
insertion has $a_y(t)\le H_b$, no source zero can occur in an output
run after its first $H_b+1$ clocks. Taking
$w=\max(v,a+H_b+1)$ and $z=b$ in the proof gives
$D_y(t)\le D_x(t)+5(H_b+1)$ eventually.

## Integrality and controls

The proof uses the positive ternary identity between $v_2(x+1)$ and
odd-run length, and the full-envelope result for that map. It is not
an unchanged statement about $3x-1$ or $5x+1$. As a binary-tape
comparison it does not itself distinguish ordinary from formal paths;
ordinary payment and the eventual guard are separate construction
obligations. A bound verified on one finite prefix supplies neither.
