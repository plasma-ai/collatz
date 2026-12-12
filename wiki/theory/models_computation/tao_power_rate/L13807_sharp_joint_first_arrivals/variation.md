---
name: theory/models_computation/tao_power_rate/L13807_sharp_joint_first_arrivals/variation
desc: |
  Retain all lengths and total times. A record selected
  before the last digits gives a sharp tail bound.
tags: []
sources: []
created: 2026-12-12T20:33:42Z
updated: 2026-12-12T20:33:42Z
---

# theory/models_computation/tao_power_rate/L13807_sharp_joint_first_arrivals/variation

[[theory/models_computation/tao_power_rate/L13807_sharp_joint_first_arrivals/_index|..]]

***

The sum of the absolute errors in the next ternary digit
has an inverse-square tail. This includes the sum over
both the number of odd departures and the total time.

## 1. A record chosen without looking at the last digits

Use independent gaps of masses $2^{-g}$ at positive integers.
Put $H_n=\sum_{i\le n}g_i$, $w_n=3^n2^{-H_n}$,
$Y_n=\sum_{i=1}^n w_i/3$. For $v$ in the ternary integers and
$a\in\{0,1,2\}$ set
$$
 D_{n,h,a}(v)=
 \mathbb E\bigg[
  3^n[H_n=h][Y_n\equiv v\bmod3^n]
      \left(3\left[\frac{v-Y_n}{w_n}\equiv a\bmod3\right]-1\right)
               \bigg].
$$
We use $H_0=Y_0=0$ and $w_0=1$. The last test is
used only on the indicated cylinder. Write
$V(v)=\sum_{n,h\ge0}\max_a|D_{n,h,a}(v)|$. Then for Haar
probability $m$ and $t\ge2$,
$$
                         m\{V>t\}\asymp t^{-2}.                  \tag{1}
$$
In this section only use $c$ for the same small positive tilt as in
[[theory/models_computation/tao_power_rate/L13779_sharp_ternary_density_tails_and_collision_growth/_proof|L13779]].
A record $j$ is a strict maximum to date of $L_j=w_j2^{cH_j}$.
Include zero. Define
$$
 Z(v)=\sum_{j\ge0}\mathbb E\left[
        3^j[Y_j\equiv v\bmod3^j][j\text{ a record}]\right].
$$
The proof of L13779 (3)–(7) gives $m\{Z>t\}\ll t^{-2}$.
Indeed the two moment sums there bound the record majorant
itself at every finite depth, and this passes to the limit.

We show $V\ll Z$ pointwise. For fixed $n$ assign each word
to the **first** record $j\le n$ such that there is no further
record through
$$
 k_j=n-\ell_j,\qquad \ell_j=\lfloor c(n-j)/100\rfloor .
$$
Such a record exists since the last record qualifies. The
assignment to $j$ is determined by the first $k_j$ gaps,
because $k_i\le k_j$ for $i<j$. Between $j$ and $k_j$ the
relative tilted multipliers are below one. The last $\ell_j$
gaps are free even though $j$ need not be the final record.

Fix a compatible record prefix of length $j$ and weight $w_j$.
Restart at $v'=(v-Y_j)/w_j$. Write $p=k_j-j$, $\ell=\ell_j$.
By the triangle inequality the cost for this prefix in
$\sum_h\max_a|D_{n,h,a}(v)|$ is at most its weight times
$$
 \sum_{\substack{|g|=p,\ Y_p\equiv v'\bmod3^p\\
                         L_i<1\ (1\le i\le p)}}
            w_p\, U_\ell((v'-Y_p)/w_p),\qquad
 U_\ell=\sum_h\max_a|D_{\ell,h,a}|.
                                                               \tag{2}
$$
Here the gap notation in the sum is restarted. First sum the
free tails before taking absolute values. Totals add, the
next trit at the end is exactly the same test on the new
target, and we only enlarge the remaining sum of nonnegative
terms by ignoring the other conditions on the first $k_j$
gaps. In particular (2) does not require cancellation inside
a family selected using the free tails.

The mean of $U_\ell$ is $O_B((1+\ell)^{-B})$ for every $B$ by
[[theory/models_computation/tao_power_rate/L13756_uniform_absolute_continuity_physical_entrance_laws/_index|L13756 (E2)]]
at one excess digit. For each total the three next classes in
the test permute the three possible higher digits of $v$,
since $2^h$ is a unit. More explicitly, after summing over
$a$ in place of the maximum the integral equals three times
the $\ell^1$ variation from a uniform last digit, retaining
the total. Also $U_\ell$ has period $3^{\ell+1}$.

For large $n-j$, $\ell+1\le cp/4$. The prefix counting
estimate in the proof of L13779 (2) bounds (2) by
$O_c(p)\int U_\ell\,dm$. To see it directly, for each
fixed $H_p\le10p$ the distinct integers $2^{H_p}Y_p$
are bounded by $C_c2^{H_p}$ since $Y_p\le C_c$ and
$w_p\le 2^{-cp}$. Fixing the next target modulo
$3^{\ell+1}$ prescribes this integer modulo $3^{p+\ell+1}$.
Thus the cost per total is at most
$(C_c+3^{\ell+1}2^{-cp})\int U_\ell\,dm$. The larger totals
cost at most $3^{p+\ell+1}\Pr(H_p>10p)\int U_\ell\,dm$,
exponentially small times that integral. For bounded $n-j$
there is a uniform bound by ignoring the tests. In particular
the right side of (2) is $O((1+n-j)^{-2})$ in every case.
Sum first over $n\ge j$, then over compatible records. This
proves the upper bound in (1).

For the lower bound let $R_n(v)=3^n\Pr(Y_n\equiv v\bmod3^n)$.
The next gap modulo the additional trit gives
$$
 R_{n+1}-R_n=\sum_h\sum_a\Pr(2^{-g}=a\bmod3)D_{n,h,a}.
$$
Consequently $V\ge\sup_n R_n-1$. Use the lower tail of L13779.

## 2. Shortcut times

For $r$ shortcut steps and $j$ odd departures let
$$
 C_{r,j}(v)=\sum_{\substack{0\le h\le r}}
              2^{h-r}D_{j,h,a(h,r)}(v),\qquad
              a(h,r)=2^{1+h-r}\bmod3.
$$
Then
$$
                    \sum_{r,j}|C_{r,j}(v)|\le2V(v).             \tag{3}
$$
Indeed the weights sum to two for each $h$. These are exactly
the signed pushforwards from $3[x\equiv2\bmod3]-1$, multiplied
by the slope $3^j2^{-r}$, at time $r$ and count $j$ on the
unrestricted integer row. In reverse order the $j$ ones are at positions
$H_1,\ldots,H_j$ from one through $r$. Each word has weight
$2^{h-r}3^j 2^{-h}=3^j2^{-r}$. The inverse integer is
$2^{r-h}(v-Y_j)/w_j$, giving the displayed trit. The case of
no ones uses $h=0$.
