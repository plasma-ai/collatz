---
name: theory/g0_cycles/L12361_paid_orbit_band_descent/_proof
desc: "Odd-state pigeonhole, actual unit rows and the original primitive excess give the conditional descent."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T15:16:49Z
---

# theory/g0_cycles/L12361_paid_orbit_band_descent/_proof

[[theory/g0_cycles/L12361_paid_orbit_band_descent/_index|The precise conditional statement]]

***

Suppose the source is ordinary and globally least as stated. Ordinarity
is $D\mid N_0$ for the original complete source, so its actual $c=D/G$
equals one. The source-paid integer seed and its forward rows are
therefore actual rows of the positive unit-three map, not a rational
trajectory rescaled to a different forcing.

There are exactly $\lfloor(B-1)/2\rfloor$ odd integers in $(1,B]$.
All $h+1$ states lie in this set. By the strict capacity inequality,
$Y_r=Y_s$ for some $0\le r<s\le h$. The intervening rows form a
nonempty positive shortcut cycle, every state greater than one.

Write $k=s-r$ and $a=\sum_{j=r}^{s-1}f_j$. Every $f_j\ge1$, hence

$$
a-k=\sum_{j=r}^{s-1}(f_j-1)
 \le\sum_{j=0}^{h-1}(f_j-1)<E_s.
$$

Multiplying the actual return rows gives

$$
2^a=\prod_{j=r}^{s-1}\left(3+\frac1{Y_j}\right)>3^k>2^k.
$$

Thus $a-k>0$. If the return is a proper power, its primitive root has
positive excess $(a-k)/d\le a-k$ for the repetition count $d$.
In either case there is a primitive nontrivial ordinary positive cycle
with excess strictly smaller than the source's original $E_s$. This
contradicts the first coordinate of the globally least rank $(E,b,m)$.
No target minimum comparison or restriction to binary targets is needed.

If the entire prefix has excess zero, the hypothetical repeated segment
would also have excess zero, immediately contradicting the displayed
product. Such a band is a direct unit exclusion, not a construction of
a positive-excess target.

## Payment and limits

One explicit seed language is $Y_0=U/G$, where $U>0$ is the difference of
two complete rotated numerators after all powers of two and three have
been divided out. The full-divisor calculation in
[[theory/g0_cycles/L12360_binary_first_floor_coverage/separation|the pair transport lemmas]]
shows that $G\mid U$, since $G$ is prime to six. This proves payment for
that language; the pigeonhole argument itself needs only the actual
positive odd seed and unchanged forcing. It does not assert that any
such seed has the required orbit band.

For a repeated presentation, $N_i=Q N_i^{\rm root}$,
$D=Q D_{\rm root}$ and $G=Q G_{\rm root}$, with $Q$ prime to six.
The paired numerator also scales as $U=Q U_{\rm root}$.
Consequently $Y_0$ and $c$ are unchanged, but the excess budget must
still be that of the primitive source. Repetition cannot enlarge the
permitted rank charge.

At native forcing $c>1$, the interval $(c,Bc]$ contains many more odd
integers than $(1,B]$. Its scaled inequalities supply no native
pigeonhole contradiction. Actual unit integrality is essential.
All intermediate states must remain above one after specialization;
a seed above one alone is insufficient.

The general pigeonhole mechanism also finds actual cycles for $3x-1$
and $5x+1$ when the excess budget is deliberately enlarged. The exact
controls retain those cycles, the negative $3x+1$ cycles, positive one
and the native forcing-five cycle $49,19,31$. The original rank charge
and least-source hypothesis cannot be omitted. Positive unit three
enters the displayed return product and the specific supplier problem;
no uniform supplier for that map or for the controls is proved here.
