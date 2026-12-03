---
name: research/g2_divergence/positive_density_constant/entropy_route/s12_clocks
desc: |
  With a seed reached by a bridge of 480000 odd steps and total valuation K,
  every counted source s reaches t within 10.46 log(s/t) ordinary steps and
  3.4881 log(s/t) odd steps.
tags: []
sources: []
created: 2026-12-02T22:38:09Z
updated: 2026-12-03T04:29:09Z
---

# research/g2_divergence/positive_density_constant/entropy_route/s12_clocks

[[research/g2_divergence/positive_density_constant/entropy_route/_index|..]]

***

**Section 12: The original clocks with a fixed-total bridge.** This is one section of
[[research/g2_divergence/positive_density_constant/entropy_route/_index|the entropy route to an explicit density constant]]. The
index page states the standing of the whole argument, author-recorded and not
independently reviewed, and says which page holds each numbered equation and
theorem.

The routing theorem supplies a much shorter valuation budget than the single
primitive-root inverse step. Write

$$
b_{\rm br}=327500,\quad N_{\rm br}=240000,\quad
 \Lambda=2\cdot3^{b_{\rm br}+1},\quad
 m=2N_{\rm br}=480000,\quad K=N_{\rm br}(\Lambda+1).
$$

All bridge words have exactly $m$ odd inverse steps and total valuation $K$.
Their total ordinary forward length is $K+m$. For an even target $t$, the odd
forward path ends at its odd part, while the ordinary path passes through $t$.

We will arrange a favorable nonperiodic odd seed $t_1$ satisfying

$$
2^{K-2m}t\le t_1<2^Kt,\qquad
 K>4p+3m,\qquad K>20002m.
\tag{63}
$$

In particular $t_1/t>16^p$, as required by the global prefix-height proof. Let
$s$ be a counted cap-one source at a reachable generation $j\ge512$. Write $n,A$
for the length and degree of the selected prefix and terminal word from $s$ to
$t_1$, and put

$$
T=S_j+\delta_j,\qquad L=\log(4/3),\qquad
 c_{\rm step}=\log(3+1/4096),\qquad
 c_{\rm gain}=2\log2-c_{\rm step}.
$$

The intermediate values on this word exceed $4096$. Each block of the word,
the terminal block included, starts at a point at least $16^z$ and has at most
$8z/5$ letters, where $z=p$ for the initial block, since $t_1\ge16^p$, and $z$
is the block's scale otherwise, by (49); every legal inverse step has
$I_e(u)\ge2^{e-2}u\ge u/2$ (Section 13), so the block's points are at least
$2^{12z/5}>4096$. Consequently

$$
A\log2\le\log(s/t_1)+n c_{\rm step}.
\tag{64}
$$

The fixed prefix and terminal mask give

$$
A\ge2n-V_j-\delta_j/100.
\tag{65}
$$

The scale estimates remain

$$
T\ge d(j+2),\qquad \delta_j\le T/10+d+j,
 \qquad V_j\le T/25000,
\tag{66}
$$

now with $d=385000$ and $p=3176250$.

The full-prefix identity and lower terminal source bound imply

$$
\log(s/t)>\log(t_1/t)+LT-(V_j+r_{\delta_j}+3)\log2.
$$

The reserve $\log(t_1/t)>4p\log2$ absorbs $((23/100)d+3)\log2$. Using the radius
bound and (66), the coefficient remaining on $T$ is at least

$$
\frac{287682}{10^6}-\frac{7/10}{25000}
 -\frac{23}{1000}\frac7{10}
 -\frac{23}{100}\frac{7/10}{385000}>\frac{27}{100}.
$$

Thus

$$
\log(s/t)>\frac{27}{100}T.
\tag{67}
$$

We will also use $s>t_1$. This follows directly from the same source inequality,
because $r_{\delta_j}\le(23/100)T$ and

$$
\left(\frac{287682}{10^6}
       -\frac{7/10}{25000}-\frac{23}{100}\frac7{10}\right)d
 >3\frac7{10}.
$$

Combining the upper and lower degree inequalities and adding the $m$ bridge odd
steps gives

$$
c_{\rm gain}(n+m)
 \le\log(s/t)+(V_j+\delta_j/100)\log2
          +m c_{\rm gain}-\log(t_1/t).
$$

Since $c_{\rm gain}<\log2$ and $K>4p+3m$, the seed reserve in (63) absorbs
$m c_{\rm gain}+(d/100)\log2$. Also $(j/100)\log2<T/10^6$ by (66). It follows
that

$$
c_{\rm gain}(n+m)
 \le\log(s/t)+\frac{729}{10^6}T.
\tag{68}
$$

The sufficient accelerated-clock residual is unchanged:

$$
\frac{27}{100}\frac{34881}{10000}
 \left(\frac{287682}{10^6}-\frac1{12288}\right)
 -\frac{27}{100}-\frac{729}{10^6}>0.
$$

Thus $n+m\le3.4881\log(s/t)$.

On the bridge itself we use only $3u+1\le4u$ for positive odd intermediate
states. Its exact inverse identities imply

$$
K\log2\le\log(t_1/t)+m\log4.
$$

This remains valid for an even final target, because its last ordinary segment
is stopped at $t$. Combining this inequality with (64), the entire ordinary path
has length $n+m+A+K$ and satisfies

$$
(n+m+A+K)\log2
 \le\log(s/t)+(n+m)(\log2+c_{\rm step})+m c_{\rm gain}.
$$

Since $\log_23<317/200$, $\log(1+1/12288)<1/12288$ and $\log2>0.69314718$, the residual $10.46\log2-1-3.4881\log(6+1/2048)$ of the original ordinary-clock comparison is at least

$$
R_0=
 \frac{693147180}{10^9}\frac{2886523}{2000000}
 -\frac{34881/10000}{12288}-1
 =\frac{43510569153}{400000000000000}
 >\frac1{10000}.
$$

The extra bridge term is smaller than this margin: $c_{\rm gain}<1$ and, since
$s>t_1$ and $K>20002m$,

$$
\log(s/t)>\log(t_1/t)\ge(K-2m)\log2>10000m.
$$

Hence $m c_{\rm gain}<R_0\log(s/t)$, and the full ordinary path has at most
$10.46\log(s/t)$ steps. Both clocks may be floored because their step counts are
integers.
