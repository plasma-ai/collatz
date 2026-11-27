---
name: theory/g1_tower/L3185_slow_formal_h1/_proof
desc: Exact floor choices give growing clearance, square-root normalized real growth, and a sublinear width bound.
tags: []
sources: []
created: 2026-10-26T15:02:16Z
updated: 2026-10-26T15:02:16Z
---

# theory/g1_tower/L3185_slow_formal_h1/_proof

***

Write $c_i=D_i+G_i$ for the starting time of block $i$, and assign depth
$d_i-r$ at its $r$th one, and zero at each zero. Define pd at time $t$
to mean that $3\operatorname{depth}(t)-2t$ is maximal over all times
at least $t$. This defines a property of the word without presuming
integer realization.

Both $d_i$ and $L_i$ have increments zero or one. Since $d_i\ge4$
and $1/2<\alpha<3/5$, the increment of $\lfloor\alpha D_i\rfloor$
is at least two and at most $\lceil\alpha d_i\rceil\le d_i$.
Subtracting the increment of $L_i$ gives $1\le g_i\le d_i$.
The anchor score $3d_i-2c_i$ strictly decreases: its increment is
$3(d_{i+1}-d_i)-2(d_i+g_i)\le3-10<0$. It tends to minus infinity.
Thus all anchors are suffix records, and the next anchor maximizes the
future scores beyond a run's exit. Its clearance at that exit is

$$Q_i=3d_{i+1}-2g_i\ge d_i\longrightarrow\infty.$$

At remaining depth $r$ inside the preceding run, comparison with that
next anchor is exactly $5r\ge Q_i$. Zero positions are not pd, since
the next anchor's score exceeds theirs by at least $Q_i>0$.
Consequently every late pd depth is at least $\lceil d_i/5\rceil$.
This is tending H1, rather than merely unbounded pd depth.

The multiplier at anchor $i$ is

$$
P_i=\frac{3^{D_i}}{2^{D_i+G_i}}
 =2^{L_i+\{\alpha D_i\}},\qquad
\tfrac12\sqrt{i+1}<P_i<2\sqrt{i+1}.
$$

Within a block it increases through the ones and decreases through the
zeros, so its minimum is at an endpoint. It tends to infinity at all
times. For the positive real auxiliary trajectory let $y_i$ be its
anchor value and $v_i=y_i/P_i$. Direct composition gives

$$
y_{i+1}=\frac{P_{i+1}}{P_i}y_i+1-2^{-g_i},\qquad
\frac1{4\sqrt{i+2}}<v_{i+1}-v_i<\frac2{\sqrt{i+2}}.
$$

Summing gives $v_i=\Theta_Y(\sqrt{i})$ and $y_i=\Theta_Y(i)$.
The all-time trajectory also diverges: it increases on the one-run;
for all sufficiently large states it decreases on the zero-run toward
its next anchor value, which itself tends to infinity.

At a zero step the normalized quantity $y/P$ is multiplied by
$1+1/y$; at a one step it stays constant. Thus the product $\omega$
of these zero-step factors is $v/Y$, so it diverges. If distinct real
states are desired, take irrational $Y$. The value at each time is a
rational affine function of $Y$, and two distinct times have distinct
multipliers $3^o/2^t$ by unique factorization. Equality would force $Y$
to be rational. This still gives no integer realization.

Since $D_i=(i/4)\log_2 i+O(i)$, the block index $I_j$ containing odd
index $j$ is asymptotic to $4j/\log_2 j$. For $a=N-1-n$, $b=N-1$
and $N=\lfloor(19n+5)/10\rfloor$, one has $I_b/I_a\to19/9$.
The complete blocks strictly between them and the displayed increment
bounds give

$$
\frac{\omega_b}{\omega_a}-1\ge
\frac{I_b-I_a-O(1)}
 {4\sqrt{I_b+2}\,(Y+4\sqrt{I_a+2})}.
$$

Taking the lower limit yields
$(19/9-1)/(16\sqrt{19/9})=5/(24\sqrt{19})$.

For completeness, let $E_j$ count zeros before one $j$, set
$c_j=2^{E_j}-2^{E_{j-1}}$, $E_{-1}=0$, and $f=\sum c_jq^j$.
With $W_j=2^{E_j}y_{t_j}/2$, direct iteration gives

$$
(2-3q)\sum_{j\ge0}W_jq^j=Y+f(q),\qquad
W_j=\frac{3^jY\omega_j}{2^{j+1}}.
$$

For $P=\sum_{i=0}^np_iq^i$, $B=[Pf]_{\le n}$, and
$\Lambda=3^n(YP(2/3)+B(2/3))$, it follows that

$$
\Lambda=Y\sum_{i=0}^np_i2^i3^{n-i}\omega_{n-i},\qquad
|\Lambda|\le Y\omega_n D_n(P).
$$

Taking the supremum over any carry-kernel unit ball proves
$b_Y\le Y\omega_n=O_Y(\sqrt{n/\log n})$, uniformly in the cutoff
$N$. The ratio $b_Y/(n+1)$ therefore tends to zero. The bound precedes
any integer assumption; the exact binary-gain equality of L3184 does
require an integer $Y$ and an integral image. Neither proves that the
formal infinite word is the parity word of that integer.

The positivity of the accumulated factors uses the plus sign. For the
minus control the deposits have the opposite sign; for multiplier five
the odd multiplier is $5/2$, so these particular floor choices no longer
balance it. No assertion excluding a control cycle follows.
