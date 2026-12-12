---
name: theory/models_computation/tao_power_rate/L13808_losses_on_ternary_lifts/records
desc: |
  After each record, leave one block unrestricted.
  Bound the error for each total at every later lift.
tags: []
sources: []
created: 2026-12-12T21:26:53Z
updated: 2026-12-12T21:42:25Z
---

# theory/models_computation/tao_power_rate/L13808_losses_on_ternary_lifts/records

[[theory/models_computation/tao_power_rate/L13808_losses_on_ternary_lifts/_index|..]]

***

Use the notation of [[theory/models_computation/tao_power_rate/L13808_losses_on_ternary_lifts/_index|L13808 (1)]].
For $b$ a small positive rational define $W_i=w_i2^{bH_i}$.
Choose $b$ as in
[[theory/models_computation/tao_power_rate/L13779_sharp_ternary_density_tails_and_collision_growth/_proof|L13779 (7)–(8)]]
so $\log_2(3)/(1-b)<2$. A record $j$ is a strict maximum of
$W_0,\ldots,W_j$ at the last index. There are no ties by
unique factorization. Include $j=0$. Let $Z_j(v)$ be the
part of $R_j(v)$ coming from records at $j$ and put
$B(v)=\sum_{j\ge0}Z_j(v)$. This is the record majorant in
L13779. We show, for all three choices and every $A>0$,
$$
        D_q(v)\ll_A\sum_{j=0}^q(1+q-j)^{-A}Z_j(v).              \tag{1}
$$

## 1. A free block after the prefix

Projection to $q$ trits gives $P_q*\pi_n$ from $P_{q+n}$.
Consequently all summands in the last loss on the card
are nonnegative, and that loss dominates the other two.
Work with this largest loss.

Fix $\xi=b/100$ and assign each list of length $q$ to the
first record $j$ with no further record through
$k_j=q-\lfloor\xi(q-j)\rfloor$. The last record always
qualifies. The assignment is decided at $k_j$ since $k_i\le k_j$
for $i\le j$. Use the same assignment on all extensions.

Fix a compatible record prefix of length $j$. Its contribution
has factor $w_j$ and target $(v-Y_j)/w_j$. Totals are translated
by $H_j$. Restart the notation for multipliers and offsets at
the end of this prefix. Write $s_0=k_j-j$ and $s_1=q-j$.
The eligible lists through $s_0$ have
$$
             w_i\le2^{-bi}\quad (1\le i\le s_0),
             \qquad Y_{s_0}\le\sum_{i\ge1}2^{-bi}/3 .
$$
All gaps from $s_0+1$ through $s_1$ are free. We will bound
the loss for this prefix before multiplying by $w_j$. For
bounded $q-j$ simply use the bound $3^{q-j}$ for the initial
suffix density.

Take $q-j$ large. Define $s_{i+1}=s_i+\lfloor\xi s_i\rfloor$
for $i\ge1$. At length $d$ with $s_{i+1}\le d<s_{i+2}$ keep
the eligible heads through $s_0$ and require $w_s\le2^{-bs}$
at $s=s_1,\ldots,s_i$ only. In the first block $i=0$,
$s_1\le d<s_2$, this list of additional tests is empty.
Denote the resulting density at total $h$
by $F_d(v',h)$, using the new target $v'$. The restriction
depends only on the first $s=s_i$ gaps. All retained heads
at length $s$ have $Y_s\le K_b$ for a fixed constant $K_b$.
Indeed each block beginning after $s_a$ has length at most
$2\xi s_a$, so its contribution is bounded by a constant times
$2^{-b s_a}(3/2)^{2\xi s_a}$. These bounds are summable.

## 2. Spacing at fixed total

Let $U$ be any nonnegative function of the residue modulo $3^r$
with $r\le1+4\xi s$. For each $G\ge s$ sum over retained
heads of length $s$ and total $G$.
$$
 \sum_{Y_s\equiv v'\bmod3^s} w_s U((v'-Y_s)/w_s)
   \le B_s(G)\int U\,dm,\qquad
 B_s(G)=
 \begin{cases}
 K_b+3^{1+4\xi s}2^{-bs},&G\le10s,\\
 3^{s+1+4\xi s}\Pr(H_s=G),&G>10s .
 \end{cases}                                                   \tag{2}
$$
At fixed $G$ the integers $2^G Y_s$ are distinct. Subtract
$3^{s-1}$, recover the last gap by the binary valuation and
divide out that power of two. At length one use the remaining
total. These integers lie between zero and $2^G K_b$.
Prescribing the argument of $U$ modulo $3^r$ fixes a residue
modulo $3^{s+r}$ for the integer. Thus each residue contributes
weight at most $K_b3^{-r}+w_s$. The second case uses just
$\max U\le3^r\int U\,dm$. We have $\sum_G B_s(G)\ll_b s$,
since $\mathbb E 2^{g/2}=1+\sqrt2$ gives an exponentially
small sum in the second case.

## 3. All higher precisions

Write $l=d-s$, so $\xi s/2\le l\le4\xi s$. In the free tail
of length $l$, put
$$
       U(y,t)=|P_{l+1}(y,t)-(P_l*\pi_1)(y,t)|.
$$
Then $\int\sum_t U(y,t)\,dm(y)\ll_M l^{-M}$ for every $M$,
by [[theory/models_computation/tao_power_rate/L13756_uniform_absolute_continuity_physical_entrance_laws/_index|L13756 (E2)]]
at length $l+1$, retaining $l$ trits and the total. Indeed
the last added term vanishes on those $l$ trits.

Before applying a new restriction, the pointwise absolute
error at total $h$ in comparing the next density with
$(F_d*\pi_1)(v',h)$ is at most
$$
                \sum_G B_s(G)\int U(y,h-G)\,dm(y)
$$
by (2). At $d+1=s_{i+2}$ the extra test at $s_{i+1}$ can
discard only tails whose relative multiplier at
$u=s_{i+1}-s$ exceeds $2^{-bu}$. Add to $U$ the density
at length $l+1$ restricted to this event. Its integrated
sum over totals is exponentially small in $s$, by the
geometric lower tail at $H_u<(\log_2 3+b)u$.

This gives nonnegative errors $e_d(h)$ independent of $v'$
with
$$
 F_{d+1}(v',h)\ge(F_d*\pi_1)(v',h)-e_d(h),
 \qquad \sum_h e_d(h)\ll_M s^{1-M}.
$$
There are $O(s)$ steps in a block and the $s_i$ grow at
least geometrically. Taking $M>A+3$ gives
$\sum_{d\ge s_1,h}e_d(h)\ll_A(1+q-j)^{-A}$.
Iterate by nonnegative convolution, which preserves the
mass of each error. The restricted densities are lower
bounds on the corresponding unrestricted extensions of
the assigned family. At $s_1$ the density depends only on
the original trits in that family. Thus the bound applies
even with a different lift for each final total. Restoring
the record weights and adding proves (1).

In particular $\sum_q D_q\ll B$. Also
$\int Z_j\,dm$ is exponentially small in $j$, since a record
at $j>0$ requires $H_j<j\log_2(3)/(1-b)$. Integration of (1)
gives the stated first norm bound. Use $D_q\le R_q$ and the
uniform moment bounds below two in L13779 (1). Interpolation
of the first norm with any moment strictly between $p$ and
two gives the claimed rate for $1<p<2$.
