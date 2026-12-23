---
name: theory/g2_divergence/L14447_sharp_meeting_lag_at_a_middle_minimum/_proof
desc: |
  Seven parity words produce the meeting sites. Eight
  small inverse sets obstruct shorter lags. Split a strict
  row by odd count and source residue, then count possible
  tilted minima by their parity words.
tags: []
sources: []
created: 2026-12-23T03:06:42Z
updated: 2026-12-23T03:06:42Z
---

# theory/g2_divergence/L14447_sharp_meeting_lag_at_a_middle_minimum/_proof

***

Use the notation of the [statement](_index.md). The meeting
construction and the obstructions are elementary. For the
weights use the strict arrival estimates in L14099 and
L13814, the residue comparison in L13897 and the cut of
L14020. Put $\theta=\log_2 3$ and $\gamma=1-\theta/2$.

## 1. The nine steps

For a chronological parity word of length $r$ with $l$ ones
at positions $i_1<\cdots<i_l$ starting at zero put
$$
 C=\sum_{a=1}^l 3^{l-a}2^{i_a}.
$$
If it takes $z$ to $y$, then $2^r y=3^l z+C$. Conversely,
a positive integral $z$ from this equation realizes the word.
Indeed the parity of the right hand side forces the first
bit of $z$ to be the prescribed one. Taking that step and
dividing out the factor two gives the equation for the
remaining word.

Choose the row for $y$ below and put $z=(512y-C)/3^l$.
The last column lists the residues of $z$ in the order of
the residues of $y$.

| Modulus | Residues of $y$ | Word | $C$ | $z\bmod9$ |
| --- | --- | --- | --- | --- |
| 9 | 1, 7 | 000000000 | 0 | 8, 2 |
| 27 | 5, 14 | 000010000 | 16 | 2, 8 |
| 27 | 13, 22 | 000100000 | 8 | 2, 8 |
| 81 | 4, 31 | 110000000 | 5 | 2, 8 |
| 81 | 23, 77 | 000110000 | 40 | 8, 2 |
| 81 | 50 | 100000100 | 67 | 2 |
| 81 | 58 | 001000010 | 140 | 8 |

For classes $4,5\bmod9$ the second and third rows leave
just $4,23\bmod27$. Their six lifts appear in the last
four rows. In each row the modulus is $9\cdot3^l$, so
substitution of the representatives proves integrality
and the indicated residues for the entire classes.

Every nonempty suffix starts above $y$. A suffix with no
ones starts at $2^r y$. One with a single one has $r\ge2$
and offset at most $2^{r-1}$. With two ones it has $r\ge4$
and offset at most $3\cdot2^{r-2}+2^{r-1}$. Thus the two
lower bounds on the starting site are respectively
$4(y-1/2)/3$ and $16(y-5/4)/9$, both greater than $y$
since $y\ge4$.

In particular $z\ge(512y-140)/9$ gives $2z-1>3y$. Its
residue ensures that $u=2z$ and $v=(2z-1)/3$ are distinct
unit parents above $y$. Since two has order six modulo nine,
some $g\in\{2,\ldots,7\}$ gives $2^g u\equiv4,7\bmod9$.
These are exactly the choices giving an odd unit $w$.
Use the least such $g$. Then $w>u$, and $Tw=2^{g-1}u$
is followed by $g-1$ halvings to $u$. Both $w,v$ are
comparable to $y$ with absolute constants.

After the two strict arrivals, the paths are at distinct
$u,v$ at date $N-10$. They coincide at $z$ one step later.
An earlier equal-date meeting would force equality at
$N-10$. All sites before date $N$ exceed $y$, and
retention gives the required comparisons after $N$.
Each appended suffix contributes exactly $1+J_9(z)$ odd
departures, counting from $w$ and $v$ respectively.

## 2. Failure at each shorter lag

Suppose two odd starts in the row $A_N(y)$ first agree
at $N-k$, $0\le k\le8$. The common site $z'$ has two
distinct parents above $y$. Both are units since the only
ancestors of a multiple of three at positive distances are
its successive doubles, and $N-k-1>0$. Thus
$z'\bmod9\in\{2,8\}$, as $z'\equiv2\bmod3$ is needed for
an odd parent and $z'\equiv5\bmod9$ would make that parent
a multiple of three. For $k=0$ the odd parent of $y$ would
be below $y$.

For $k\ge1$ the immediate predecessor of $y$ must be
$2y$. Allow every earlier inverse step, ignoring further
size tests. For a set $E$ write
$$
 D(E)=\{2a:a\in E\}\ \cup\
       \{(2a-1)/3:a\in E,\ a\equiv2\bmod3\}.
$$
For $y\equiv r\bmod3^{k+2}$ the possible residues of $z'$
modulo nine lie among those in $D^{k-1}(\{2r\})$.
Indeed at most one factor three in the input congruence
is lost per inverse step. Here are the sets before reduction
modulo nine.

| $k$ | $r$ | $D^{k-1}(\{2r\})$ |
| --- | --- | --- |
| 1 | 5 | 10 |
| 2 | 1 | 4, 1 |
| 3 | 4 | 32, 10, 3 |
| 4 | 1 | 16, 5, 4, 1 |
| 5 | 14 | 448, 149, 148, 49 |
| 6 | 7 | 448, 149, 148, 49, 144 |
| 7 | 5 | 640, 213, 212, 70, 23, 208, 69, 68, 22, 7 |
| 8 | 124 | 31744, 10581, 10580, 3526, 1175, 10576, 3525, 3524, 1174, 391, 10560 |

For example, the last row starts at $248$ and the first
three applications give $\{496,165\}$, then $\{992,330\}$,
then $\{1984,661,660\}$. The next three give
$$
 \begin{aligned}
 &\{3968,1322,1320\},\\
 &\{7936,2645,2644,881,2640\},\\
 &\{15872,5290,1763,5288,1762,587,5280\}.
 \end{aligned}
$$
One more application gives the listed set. No entry in
any final set is $2$ or $8$ modulo nine.

Each $r$ has an allowed residue modulo nine. Put
$a=\lceil N/\theta\rceil$ and impose also $y\equiv-1\bmod2^a$.
The two moduli are coprime and their product is $o(2^N)$,
so a solution lies in $(2^{N-1},2^N]$ for all large $N$.
The first $a$ steps are odd since
$T^i y+1=3^i(y+1)/2^i$ through $i=a$.
They strictly increase the site. Even with only halvings
afterwards, $T^i y\ge3^a y/2^i>y$ for $a\le i\le N$,
since $3^a>2^N$. This supplies actual retained minima.
For lag zero the same construction with $r=5$ modulo nine
suffices.

## 3. Mass on a single branch

Write $G_a(h,k)$ for the sum of $a/x$ over strict arrivals
at $a$ in $h$ steps with $J_h(x)=k$, allowing even starts.
Put $G_a(h)=\sum_k G_a(h,k)$ and $p_h(k)=2^{-h}\binom hk$,
zero off the count range. By
[[theory/models_computation/tao_power_rate/L14099_strict_arrivals_skipping_a_height_band/_proof|L14099, proof (4)]],
uniformly over all positive terminals and counts,
$$
 G_a(h,k)=\kappa_a p_h(k)+O((1+h)^{-1}),\qquad
 G_a(h)=\kappa_a+O((1+h)^{-1}),                                  \tag{3}
$$
with bounded $\kappa_a$. For odd units $a$, (3) gives
$\kappa_a\asymp1$ using
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814 (2)]].
Indeed all strict arrivals from odd $x\le a2^{H/128}$
take at most $H$ steps. Thus
$$
 \sum_{h=0}^H G_a(h)\ge b_a H\ln(2)/128-O(1)
$$
with $b_a\gg1$. Divide by $H$ and let $H$ grow.

The even sources at positive duration $h$ are exactly
the doubles of sources at duration $h-1$ with the same
count. The added first step preserves strictness since
$2>2^{1/128}$. Hence the odd part is
$$
 G_a^{\rm odd}(h,k)
 =G_a(h,k)-\tfrac12 G_a(h-1,k)
 =\kappa_a\frac{k}{h}p_h(k)+O(h^{-1}).                           \tag{4}
$$

### Prescribing an odd modulus

Take $a=w$ or $v$, $h=N-10-g$ or $N-10$ respectively,
and $k=j_i-1-J_9(z)$ on the corresponding side.
Set $L=2^h/3^k$, so $\log_2 L=\gamma N+O_K(\sqrt N)$.
We show that restricting (4) to $x\equiv b\bmod q$ and
multiplying the result by $q$ changes it by $O_K(N^{-4})$.
This is the localization used in
[[theory/models_computation/tao_power_rate/L14375_source_recovery_at_a_strict_arrival/_proof|L14375, proof (6)]].
We give the argument for odd starts directly.

Read a strict arrival backwards from $a$, writing $u_r$
for the site $r$ steps earlier and $m_r=3^{J_r(u_r)}/2^r$.
Then $m_r u_r\le a$, so $m_r<2^{-r/128}$ for $r>0$.
The additive and multiplicative formulas for $T$ give
$$
 a-\frac{x}{L}=\frac13\sum_{1\le r\le h,\ u_r\ {\rm odd}} m_r,
 \qquad
 \frac{aL}{x}=\prod_{1\le r\le h,\ u_r\ {\rm odd}}
                  \left(1+\frac1{3u_r}\right).
$$
Put $C_0=\frac13\sum_{r\ge1}2^{-r/128}$. The sum with its
factor is at most $C_0$ and the natural log of the product
is at most $C_0/a$. Thus all sources lie in
$$
 L\max(a-C_0,e^{-C_0}a)\le x\le La .                             \tag{5}
$$
This interval has length comparable to $L$ uniformly in
$a$, and $a/x\ll1/L$ throughout.

For $t=\lfloor N/64\rfloor$ all sites through $t$ pass
the strict tests throughout (5), since $T^i x\ge2^{-t}x$
there for $i\le t$ and $\gamma>1/64+1/128$. The pair
$(T^t x,J_t(x))$ therefore decides membership in the row
on this interval.

Index the $D\asymp L$ odd integers in (5) by $x=2n-1$.
Prescribing $b$ fixes a single index class modulo $q$.
On each prefix of $D'\ge\sqrt D$ indices use
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897 (1)]]
with step two, error exponent four and time coefficient
$1/256$. With its exponent $\delta\in(0,1)$ take
$\epsilon=\delta\gamma/8$. Then $2q\le(D')^\delta$
and $t\ge(\log_2 D')/256$ for all large $N$.
The restricted count times $q$ differs from the whole
count on the prefix by $O_K(D'N^{-4}+q)$, including
rounding the class size. Shorter prefixes cost at most
$O(\sqrt D+q)$ by counting all indices in the class.
The maximum absolute discrepancy is $O_K(DN^{-4})$.
Partial summation against the decreasing weight $a/x$
now gives the claimed error.

### Multiplying the branches

The shifts in the durations and counts are bounded, so
$k=h/2+d_i\sqrt h+O_K(1)$. Stirling's formula gives
$$
 p_h(k)=\sqrt{\frac{2}{\pi N}}\exp(-2d_i^2)+O_K(N^{-1}).
$$
Divide the restricted odd mass times $q_i$ by $G_a(h)$.
By (3), (4) and the positive lower bound on $\kappa_a$,
the resulting ratio is
$$
 \frac{\exp(-2d_i^2)}{\sqrt{2\pi N}}+O_K(N^{-1}).
$$
The two starts are chosen independently within the fixed
branches. Their unrestricted product mass is
$$
 P_N(y)=\frac{G_w(N-10-g)G_v(N-10)}{wv}\asymp y^{-2}.
$$
Multiplying the two ratios gives (1). There is no factor
for interchanging the branches.

## 4. Comparison with the whole square

The leading factor in (1) is bounded above and bounded
away from zero for fixed $K$. Since the ordered pairs
are included in the square, summing gives $B_N\ll_K S_N$.

Let $Y$ be the least unit in $(1,2^N]$ staying at least
as high as itself for the next $N$ steps. Such a unit
exists. For the largest odd $m\le N$, the unit $2^m-1$
rises to $3^m-1$ in $m$ steps, and one more halving still
leaves it above its start. The least $Y$ is odd since an
even start drops immediately. If
$Y\equiv2,8\bmod9$, then $(2Y-1)/3$ is a smaller unit
above one whose first step reaches $Y$, so it also passes
the test. Thus $Y$ is retained, and (1) gives
$$
 B_N\gg_K Y^{-2}.                                                \tag{6}
$$

For every start contributing to a unit row of $S_N$ take
the first minimum of $2^{i/128}T^i x$ through $2N$, as in
[[theory/g2_divergence/L14020_middle_minimum/_proof|L14020, proof sections 1 and 2]].
Its date $i$ is at most $N$ because all later sites are
at least $y$. Put $U=T^i x$ and $j=N-i$. Then
$$
 Y\le y\le U\le 2^{j/128}y\le2^{N+j/128}.
$$
The first ordinary minimum in the next $N$ steps from
$U$, including the start, is at date $j$. Indeed this
window contains date $N$ of the original path and ends
by $2N$. Hence $U$ determines $j$ and the prefix length
$i$. The prefix arrives strictly at $U$ by the choice of
the first tilted minimum. All starts charged to this $U$
therefore cost at most $G_U(i)/U\ll1/U$ by (3).

Write $h=\lfloor\log_2 U\rfloor\le N+j$ and $l=J_h(U)$.
The remaining tilt test and the affine word formula give
$$
 2^{-h/128} U\le T^h U\le 2\cdot3^l2^{-h}U .
$$
Indeed the word offset divided by $3^l$ is below $2^h\le U$.
Thus $l\ge ph-1/\theta$ with $p=127/(128\theta)>1/2$.
On $[2^h,2^{h+1})$ the length-$h$ parity words occur
once each. Induct on the length, since adding $2^r$ to
a source preserves the first $r$ bits and changes the
site at date $r$ by the odd number $3^{J_r}$.
For $b=p/(1-p)>1$ the number of possible $U$ in this
octave is at most
$$
 b^{-ph+1/\theta}(1+b)^h\ll 2^{hH_2(p)} .
$$
Summing the reciprocal costs from $h=\lfloor\log_2 Y\rfloor$
up gives total unit row mass $O(Y^{-\rho})$. The sum of
its squares is $O(Y^{-2\rho})$. Each multiple of three
has only the source $2^Ny$ at depth $N$, so those rows
add $O(4^{-N})$ to the square. Since $Y\le2^N$, (6)
proves $S_N\ll_K B_N^\rho$.

Finally, if some start misses one, there is a missed
unit, since the first odd step lands at a unit. The least
missed unit stays at least as high as itself, since units
map to units. The same smaller predecessor argument puts
it in the retained classes, so (1) gives a fixed positive
lower bound on $B_N$ for all large $N$. Conversely, if all
starts reach one, each fixed $y>1$ eventually fails the
forward test. The summable majorant $O_K(y^{-2})$ in (1)
then gives $B_N\to0$.
