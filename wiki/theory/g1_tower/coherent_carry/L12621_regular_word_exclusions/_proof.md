---
name: theory/g1_tower/coherent_carry/L12621_regular_word_exclusions/_proof
desc: Repeated-defect source-height bounds exclude two regular H1 test words from positive integer parity itineraries.
tags: []
sources: []
created: 2026-10-29T21:24:49Z
updated: 2026-10-29T21:24:49Z
---

# theory/g1_tower/coherent_carry/L12621_regular_word_exclusions/_proof

***

For a full block $T_v(x)=(px+A)/2^K$, with $p=3^a$, define
$F_v(x)=(p-2^K)x+A$. Direct substitution gives
$2^K F_v(T_vx)=pF_v(x)$. Thus $r$ consecutive integer
repetitions force $2^{rK}\mid F_v(x)$.
If $p>2^K$ and $x>0$, then $F_v(x)>0$, yielding
$rK\le\log_2F_v(x)$. This is the consumed repeated-word
charge of
[[theory/models_computation/growing_burst_arithmetic/L8174_repeated_word_conductor_charge/_index|L8174]].

Fix a hypothetical original $M<2^B$. At clock $n$,
$x_n+1\le2^{B+n}$ because $T(x)+1\le2(x+1)$.
All clocks below refer to this same source and height.

For the first word, level $d$ has block $1^d0$,
$r=2^{d-1}$, $K=d+1$, $a=d$, $A=3^d-2^d$, and start
$n=(d-1)2^{d-1}$. For $d\ge3$ the block expands and
$$
0<F_v(x_n)<3^d(x_n+1)\le3^d2^{B+n}.
$$
The repeated-word charge therefore forces
$B>rK-n-d\log_2 3=2^d-d\log_2 3$, impossible for fixed $B$.

For the second word, put $m_d=\lceil3d/5\rceil$,
$K_d=d+2m_d$, $a_d=d+m_d$, $r=2^{d-1}$ and
$n=\sum_{e<d}2^{e-1}K_e$.
At $d=1$ its multiplier expands since $9>8$.
For $d\ge2$, use $\log_2 3>19/12$ and
$m_d\le(3d+4)/5$ to get
$a_d\log_2 3-K_d>(4d-4)/12>0$.
The loose lower bound $(4d-5)/12>0$ works as well.

Since $K_d-K_e\ge d-e$,
$$
rK_d-n\ge K_d+2^d-d-1.
$$
The full carry satisfies $A<3^{a_d}2^{K_d}$, so
$\log_2F_v(x_n)<a_d\log_2 3+B+n+K_d+1$.
The charge gives
$$
B>2^d-d-2-a_d\log_2 3,
$$
again impossible for fixed $B$.

All carries and all shallow letters are retained. In the second
word the first one of $(10)^{m_d}$ joins the leading run,
whose actual depth is $d+1$, followed by $m_d-1$ depth-one
runs. Its complete depth sum is $d(d+3)/2+m_d$.
At the zero after the deep run, the next deep head gives
envelope at least $3(d+1)-2(2m_d-1)\ge3d/5+1$.
Inside the deep run the remaining depth or that future
head provides a growing envelope, and along the shallow
part the next deep head is closer. Thus it is a formal
H1 word even though its mean run length
$(d+m_d)/m_d\le8/3$ is bounded.
The first word is H1 by the same next-head comparison.
The proof excludes these prescribed words, not the
existence of every integer H1 itinerary.
