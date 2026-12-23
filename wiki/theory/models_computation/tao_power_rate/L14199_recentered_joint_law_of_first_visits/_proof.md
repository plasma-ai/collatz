---
name: theory/models_computation/tao_power_rate/L14199_recentered_joint_law_of_first_visits/_proof
desc: |
  Bound the signed source uniformly at large heights. At small
  heights only finitely many starts occur, so their first dates
  to common sites differ by a bounded amount. Shift the binomial
  comparison and use a second target set to recover the minimum.
tags: []
sources: []
created: 2026-12-22T23:03:43Z
updated: 2026-12-22T23:06:07Z
---

# theory/models_computation/tao_power_rate/L14199_recentered_joint_law_of_first_visits/_proof

***

Use the notation of
[[theory/models_computation/tao_power_rate/L14199_recentered_joint_law_of_first_visits/_index|L14199]].
Assume (1). The first label law for each $A$ follows from
[[theory/models_computation/tao_power_rate/L14114_joint_arrivals_in_prescribed_classes/_index|L14114]].
We use this law only to identify the coefficients. Uniformity
comes from the distribution of the signed errors in the
one-step comparison of L13807.

## 1. The signed source

For each $z\in A$ let
$$
 \begin{aligned}
 E_z(s,i)&=F_z(s,i)-\tfrac12 F_z(s-1,i)-\tfrac12 F_z(s-1,i-1),\\
 b'&=\log z+s-\theta i .
 \end{aligned}
$$
Let $p_k(n)=2^{-k}\binom{k}{n}$ for $0\le n\le k$, zero
otherwise, including $k<0$. Iteration from negative times gives
$$
             F_z(h,j)=\sum_{s,i} E_z(s,i)p_{h-s}(j-i).            \tag{4}
$$
On every first visit from $x$ at $(z,h,j)$ we have
$$
   x\le 2^b=2^h3^{-j}z\le C_0x,\qquad b=\log z+h-\theta j .       \tag{5}
$$
This is [[theory/models_computation/tao_power_rate/L13807_sharp_joint_first_arrivals/_proof|L13807, proof (1)]].
The visited sites through first entry are distinct. Their
reciprocal sum is absolutely bounded, so the product of the
factors $1+1/(3T^l x)$ over odd departures is bounded by an
absolute $C_0$.

Each first visit contributes to three source entries, with heights
$b,b+1,b+1-\theta$. In particular $b'\ge1-\theta$ on the
support. Write
$$
 U_R(A)=\sum_{z\in A}\sum_{s,i:\ b'\ge R}
              \sqrt{1+|b'|}\,|E_z(s,i)|.
$$
We will show
$$
       \sup_{A\in\mathcal A} U_{1-\theta}(A)<\infty,\qquad
       \lim_{R\to\infty}\sup_{A\in\mathcal A} U_R(A)=0.           \tag{6}
$$
For any fixed $R$, entries with $b'\le R$ cost a bounded
amount uniformly in $A$. Indeed (5) restricts contributing
starts to $x\le 2^{R+1}$, each with just one first visit.

## 2. Uniformity of the tail

First delete all targets in intervals whose ternary class
requires a multiple of three. Write $\mathcal D$ for their
indices and $A'$ for the remaining set. Extend its arrays by
zero on the deleted targets. We compare sources before using
any delays. For example, deleting $3$ from $\{3,5\}$ changes
the least visitor to $5$ from $5$ to $3$ even though the
affected starts have density zero.

An odd departure gives a unit modulo three, and subsequent
steps preserve this property. Thus a start whose record
changes has the form $x=2^n z$ for a deleted $z$, $n\ge0$.
It loses or gains at most two records in total. By (5) its
contribution to the weighted absolute difference of sources
is $O(\sqrt{1+\log x}/x)$. For $b'\ge R$ we need
$x\ge 2^{R-1}/C_0$. In $I_a$ the number of targets divided
by $2^a$ is at most $q_a+2^{-a}$, allowing for an incomplete
binary period. Thus for an absolute $C_1$ the difference
on the tail costs at most a constant times
$$
 \sum_{a\in\mathcal D}(q_a+2^{-a})
       \sum_{\substack{n\ge0\\ a+n\ge R-C_1}}
                       2^{-n}\sqrt{1+a+n}.
$$
The sum without the cutoff converges by (1) since $s_a=q_a$
on $\mathcal D$. Its tail tends to zero uniformly.

For $A'$ we need the dependence on the lower cutoff in
[[theory/models_computation/tao_power_rate/L13807_sharp_joint_first_arrivals/_proof|L13807, proof §2, (3)]].
Let $V_a$ be the variation there truncated to at most
$\lceil2a^{1/8}\rceil$ odd departures. We use two properties
from [[theory/models_computation/tao_power_rate/L13807_sharp_joint_first_arrivals/variation|L13807, variation (1) and (3)]].
It has period $P_a=3^{\lceil2a^{1/8}\rceil+1}$, and the
fraction of a period with $V_a>u$ is $O(u^{-2})$ for $u\ge1$.
It bounds, up to a constant, the sum of the absolute signed
weights over the comparison times and odd counts in (3)
of that proof.

For large integer $R$ the strip comparison gives
$$
 \begin{aligned}
 U_R(A')\ll{}&
 \sum_{\ell\ge R}\sqrt{1+\ell}
        \left(\ell^{-4}+2^{\lfloor\ell^{1/8}\rfloor-\ell}\right)\\
 &+\sum_{a\ge R/2}\sqrt{1+a}\,2^{-a}
                     \sum_{v\in A'\cap I_a}(1+V_a(v)).
 \end{aligned}                                                   \tag{7}
$$
To see the restriction on $a$, use that proof only on strips
$\ell\le b'<\ell+1$ with $\ell\ge R$. The comparison on each
strip uses starting intervals at size comparable to $2^\ell$,
by (5), also for the two shifted records. At delay
$\lfloor\ell^{1/8}\rfloor$ its unrestricted error is
$O(\ell^{-4})$ and the interval endpoint errors summed over
words are $O(2^{\lfloor\ell^{1/8}\rfloor-\ell})$. These
bounds apply before testing the continuing labels. Immediate
hits contribute the unweighted count in the second line.
At an intermediate time $r$ with $j$ odds, removing the
offsets puts the tested targets between fixed positive
multiples of $2^\ell 3^j2^{-r}$. A target in $I_a$ then has
$$
       a=\ell+\theta j-r+O(1),\qquad
       |a-\ell|\le\ell^{1/8}+O(1).
$$
In particular $a\ge R/2$, $j\le 2a^{1/8}$ and there are
only boundedly many $\ell$ per $a,r,j$. The normalized
weight $2^{-\ell}2^r3^{-j}$ is $O(2^{-a})$. Thus the
variation bound sums all such tests. Partial summation
to obtain reciprocal weights on the strip costs a constant
as in the cited comparison. This accounts for the terms in
(7) without a fixed error left over from the low strips.

Apply [[theory/models_computation/tao_power_rate/L14114_joint_arrivals_in_prescribed_classes/_proof|L14114, proof §2]]
to the second line. When $d_a\le a/2$ the binary progression
has length $2^a t_a$ and runs through many full periods of
$V_a$ since $P_a$ is odd. Among targets with $V_a>u$ the
count divided by $2^a$ is $O(\min(q_a,t_a/u^2))$ for $u\ge1$.
Below one use $q_a$. Integrating in $u$ costs
$O(\sqrt{t_a q_a})$. When $d_a>a/2$ use the bounded period
mean and allow one extra period for a bound
$O(2^{-a/2}+2^{-a}P_a)$. These errors are summable even
with the square root weight. Since $q_a\le s_a$, (1) makes
(7) tend to zero uniformly, proving (6).

## 3. The coefficient at one target

For each fixed $A,z$ we have
$$
                      \sum_{s,i}E_z(s,i)=c\mu_z.                 \tag{8}
$$
Indeed the normalization in
[[theory/models_computation/tao_power_rate/L13807_sharp_joint_first_arrivals/_proof|L13807, proof §4]]
requires just absolute summability and the lower bound on $b'$.
Sum (4) over $b\le B$ and divide by $B\ge1$. For a source
entry the multiplier is
$$
       \frac1B\sum_{k\ge0}\Pr(b'+k-\theta Y_k\le B),
       \qquad Y_k\sim{\rm Bin}(k,1/2).
$$
It is bounded uniformly and tends to $1/\gamma$ for fixed
$b'$. Indeed the range $k>2(B+1)/\gamma$ has an exponentially
small binomial tail. In the remaining range split at
$(1\pm\epsilon)B/\gamma$ and use binomial concentration,
then let $\epsilon$ decrease to zero. Thus (6) permits
passage to the limit. By (5) the sum of $F_z$ before
division differs from the reciprocal weight of starts
through $2^B$ with label $z$ by $O(1)$. Its normalized
limit is $\mu_z\ln 2$ by partial summation. This gives (8)
without any uniform rate for the label law.

## 4. Centering the binomial law

Fix $R$ and consider a nonzero source entry with $b'\le R$.
A contributing $x$ visits $z$ first in $A$ at $s$ or $s-1$.
Both $x$ and $x_z$ are at most $2^{R+1}$. For two fixed
inputs, the differences of first times to common sites are
bounded. Indeed, once they meet, the two forward lists agree
after a time shift. Outside their two finite prefixes the
first times differ by this shift. Common sites in the prefixes
give just finitely many other differences. This includes a
periodic continuation. The visits in question are first visits
to $z$ itself, so taking the maximum over the finitely many
input pairs gives
$$
                         |s-r_z|\ll_R 1.                        \tag{9}
$$
No bound on $s$ or $r_z$ separately is required.

Put $B=b/\gamma$, $v=(h-r_z-B)/(\sigma\sqrt B)$,
$k=h-s$ and $n=j-i$. Then
$$
       k=B+\sigma\sqrt B\,v+r_z-s,\qquad
       2n-k=\frac{2}{\theta}(\gamma k-b+b').
$$
Uniformly for the entries just considered as $b\to\infty$,
$$
                     \sqrt B\,p_k(n)=2\phi(v)+o_R(1).            \tag{10}
$$
For bounded $v$, (9) gives $k/B\to1$ and
$(2n-k)/\sqrt k=v+o_R(1)$. In particular $0\le n\le k$
eventually. The binomial local limit from Stirling's formula
gives (10), with factor two from the spacing of $2n-k$.
If $|v|\to\infty$, only nonzero kernels need attention.
These have $k\ge b-b'$ since $b-b'=k-\theta n$. For
$k\le2B$ we have $k\asymp B$ and
$|2n-k|/\sqrt k\to\infty$. For $k>2B$ we have
$|2n-k|\gg k$. In both ranges the bound
$p_k(n)\ll k^{-1/2}\exp(-c_1(2n-k)^2/k)$ for $k\ge1$
with absolute $c_1>0$ gives the limit. These alternatives
suffice by passing to subsequences.

For every source entry, including $b'>R$, we have
$$
          \sqrt B\,p_k(n)+2\phi(v)\ll\sqrt{1+|b'|}\quad(b\ge1).
$$
If $b'\le b/2$, use $k\ge b/2$ for a nonzero kernel and
the binomial maximum. Otherwise use $p_k(n)\le1$.

By (4) and (8) each difference in (2) before absolute values is
$$
     \sum_{s,i} E_z(s,i)
          \left(\sqrt B\,p_{h-s}(j-i)-2\phi(v)\right).
$$
Take absolute values and the supremum over the count pair
separately for each $z$. On $b'\le R$ the resulting total
is at most $o_R(1)\sup_A U_{1-\theta}(A)$ as $L\to\infty$.
The remainder is $O(\sup_A U_R(A))$. Letting $R\to\infty$
proves (2).

## 5. Sharpness and the delay

On divergence use the set supplied by
[[theory/models_computation/tao_power_rate/L14114_joint_arrivals_in_prescribed_classes/_index|L14114, divergence conclusion]].
It has a limiting label law and infinite error sum with
zero shifts at every positive cutoff. Changing the shifts
costs at most $4c\|\phi\|_\infty\sum_z\mu_z$ in the sum,
so the same example works here.

Even when (1) converges, a bound on its value alone
does not suffice. Take a single large index $a$, with
$m_a=\lfloor 2^a/\sqrt a\rfloor$ and all other quotas zero.
Use no binary restriction and require multiples of three
in $I_a$. The series is bounded independently of $a$.
Take $m_a$ such targets, possible for all large $a$.
Each target has mass zero since only its successive doubles
and the target itself can visit it. At $L=a$ the time-zero
terms alone contribute at least
$m_a2^{-a-1}\sqrt{a/\gamma}$, bounded away from zero.

All singletons fit one choice of data in (1), with $m_a=1$
and no residue restrictions. If all orbits are bounded,
each of the finitely many small inputs used in (9) visits
only finitely many sites. Its first visits have bounded
dates. Hence $s\ll_R1$, and the proof of (10) and (2)
works with zero shifts.

Conversely, an unbounded orbit never repeats and tends to
infinity. After an odd departure take its new site $u$,
prime to three, and take the site $v$ at the first minimum
of $2^{i/128}T^i u$ over $i\ge0$. Restarting at $v$ gives
its own tilted minimum at time zero. It is odd since an even
input improves immediately, and it remains prime to three.
By [[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778 (a)]]
the starts with this tilted minimum site $v$ have positive
density. For the singleton targets $z=T^l v$ as $l\to\infty$
we therefore have $\mu_z\gg_v1$. Also $x_z\le v$ implies
$r_z\ge\log z-\log v$ since $Tx\le2x$.

Choose $h=r_z+\lfloor(\log z)/(2\gamma)\rfloor$ and round
$j$ to the nearest integer to $(h+(\log z)/2)/\theta$.
Then $b=(\log z)/2+O(1)$. The argument of the shifted
Gaussian tends to zero, whereas with zero shift it tends to
positive infinity. By (2) the scaled reciprocal mass stays
bounded away from zero. Thus the unshifted uniform estimate
fails.

## 6. Marking the exact minimum

Use the power bound on $A$ in (3). We have
$$
 W_A=\{w\mid H(w)<\infty,\ T^i w\ge w
                         \text{ for }0\le i\le H(w)\}.
$$
Indeed a minimum through entry has this property, and each
such $w$ realizes the mark by starting there. Since $A$
is contained in $W_A$, visiting either set implies visiting
both. On a hit, every site before the first occurrence of
the minimum drops to a smaller value by entry. Thus the
first site in $W_A$ is the mark itself. This proves also
that the remainder of the path to $A$ is fixed by the mark.

Let $K_A$ consist of the $z$ with $H(z)<\infty$ and
$2^{i/128}T^i z\ge z$ for every $0\le i\le H(z)$. These
are the retained origins in
[[theory/g2_divergence/L14006_first_entry_clocks/_proof|L14006, proof §2, (8)]].
In particular $W_A\subset K_A$, and uniformly for this
family, with some $0<\eta<1$,
$$
       \sum_{z\in K_A,\ z\ge D}1/z\ll_{C,d} D^{-\eta}.            \tag{11}
$$
This gives $\#(W_A\cap I_a)\ll_{C,d}2^{(1-\eta)a}$.
Choose common integer quotas by rounding this upper bound
up and capping it at $2^a$. They satisfy (1) without
prescribing any classes.

Apply (2) to $W_A$. It gives the limiting mark law and the
estimate with first target $w$, first-visit array
$F^{W_A}_w$ and delay zero, since no smaller start can
have minimum $w$. Let $j_w=J_{\tau_w}(w)$. For every integer
pair, including impossible indices,
$$
             G_w(h,j)=F^{W_A}_w(h-\tau_w,j-j_w).
$$
For $b=\log y_w+h-\theta j$ the height on the right is
$$
 \begin{aligned}
 b_0&=\log w+h-\tau_w-\theta(j-j_w)=b-\Delta_w,\\
 \Delta_w&=\log y_w+\tau_w-\theta j_w-\log w .
 \end{aligned}
$$
By (5) on the suffix from $w$, $0\le\Delta_w\le\log C_0$.
For $b\ge L$ use (2) at cutoff $L-\log C_0$ and multiply
each approximation by $\sqrt{b/b_0}=1+O(1/L)$.
To replace $b_0$ by $b$ in the Gaussian put
$$
        u(t)=\frac{h-\tau_w-t/\gamma}{\sigma\sqrt{t/\gamma}} .
$$
Its derivative is $-1/(\sigma\sqrt{\gamma t})-u(t)/(2t)$.
Both $\phi'$ and $u\phi'(u)$ are bounded. Thus the total
change in the main term, including the prefactor, is
$O(\nu_w/\sqrt L)$ uniformly in $h,j$. Sum over the marks
using $\sum_w\nu_w\le1$. This proves the limit in (3).

## 7. The mass of large minima

For a hit from $x\le X$ with mark $w\ge D$, cut at the
first minimum of $2^{i/128}T^i x$ through entry. If the
cut has time $r$ and site $z$, the remaining inequalities
give $z\in K_A$ and $z\ge w$. The prefix satisfies
$$
    r\le128\log X,\qquad
    T^i x>2^{(r-i)/128}z\quad(0\le i<r).
$$
The time bound follows by comparison with $x$ at time zero.
By [[theory/g2_divergence/L14006_first_entry_clocks/_proof|L14006, proof §1, (4)]]
with both step costs equal to one, the sum of $z/x$ over
strict arrivals to $z$ at each $r$ is bounded absolutely,
including $r=0$ and even terminals. Hence the reciprocal
weight through $X$ of hits with these marks is
$$
            \ll (1+\log X)\sum_{z\in K_A,\ z\ge D}1/z
            \ll_{C,d}(1+\log X)D^{-\eta}
$$
by (11). For each fixed $A,D$ the natural density of these
hits equals $\sum_{w\ge D}\nu_w$ by total variation convergence.
Divide by $\ln X$ and use partial summation as $X\to\infty$.
The bound is independent of $A$, proving the second part of (3).
