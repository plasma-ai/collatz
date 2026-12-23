---
name: theory/models_computation/tao_power_rate/L14191_increasing_averages_of_odd_first_visits/_proof
desc: |
  Prepend one odd parent before cutting at a tilted minimum.
  A uniform fifth moment controls the averaging error. An
  off-cycle parent covers the losses at cycle entry. At one
  the global minimum gives a probability on actual starts.
tags: []
sources: []
created: 2026-12-22T22:25:07Z
updated: 2026-12-22T22:27:06Z
---

# theory/models_computation/tao_power_rate/L14191_increasing_averages_of_odd_first_visits/_proof

***

Use the notation of
[[theory/models_computation/tao_power_rate/L14191_increasing_averages_of_odd_first_visits/_index|L14191]].
All implicit constants in the increment estimates are absolute.
We first estimate strict arrivals with one extra odd step at
the start. This permits a cut at a unit even for an initial
multiple of three. The law at one uses the same rows as the
increment estimate.

## 1. Strict arrivals with one earlier parent

Fix $z\in U$. Let $V_z(i)$ consist of the odd $v>0$ for which
$T^h v=z$ at some $h\ge0$ with $i$ odd departures before $h$ and
$$
 T^t v>2^{(h-t)/128}z\qquad(0\le t<h).
$$
The duration is unique since an earlier visit would violate
strictness. Include $v=z$ for $i=h=0$. Put
$$
 F_{z,i}=\sum_{v\in V_z(i)}\frac zv,\qquad
 K_z(i)=\sum_{v\in V_z(i)}\ \sum_{\substack{Sx=v\\x>1}}\frac zx .
$$
No strict inequality is required at the added parent $x$.

For any odd $v$ the odd parents are $x=(2^g v-1)/3$ for integers
$g\ge1$ with $2^g v\equiv1\bmod3$. There are none for $3\mid v$.
Otherwise the legal gaps have one parity. Hence
$$
 v\sum_{Sx=v}1/x\le\sum_{g\ \mathrm{legal}}6\cdot2^{-g}\le4 .
$$
In particular the mass at any fixed depth $j$ ending at $v$
is at most $4^j/v$, even counting repeated visits. This bounds
the rows above at bounded indices uniformly in $z$.

Use [[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_proof|L13814, proof (7)]]
against the constant function one, with $d=0$, $\ell=1$ and
$n=i-1$. Both $e=0$ and $e=1$ satisfy the digit bound for large
$i$. The comparison convolution preserves total mass. The
restricted row for $e=1$ is multiplied by three, with one odd
class modulo six for each trit. Thus uniformly in $z$,
$$
 \begin{aligned}
 F_{z,i}&=F_{z,i-1}+O(i^{-7}),\\
 \sum_{\substack{v\in V_z(i)\\v\equiv r\bmod3}}\frac zv
   &=\tfrac13 F_{z,i-1}+O(i^{-7})\qquad(r=0,1,2).
 \end{aligned}                                                \tag{5}
$$
By Sections 4 to 6 there, $F_{z,i}$ tends uniformly to
$\kappa_z=(2-\log_2 3)(\ln2)b_z=2cb_z\asymp1$ with $b_z$
the strict arrival constant of L13814.

For $i>0$ every $v\in V_z(i)$ satisfies $v>2^{i/128}z$, so
the parent $1$ is impossible. Replacing $3v/(2^g v-1)$ by
$3/2^g$ in the parent multiplier costs at most
$6\sum_{g\ge1}4^{-g}/v=2/v$. The replacement sums to $0,1,2$
for $v$ congruent to $0,1,2$ modulo three respectively. The
total error in $K_z(i)$ is $O(2^{-i/128}F_{z,i}/z)$. By (5),
$$
 K_z(i)=F_{z,i-1}+O(i^{-7}).
$$
In particular $K_z(i)\to\kappa_z$ uniformly. With $K_z(-1)=0$
put $d_z(i)=K_z(i)-K_z(i-1)$ for $i\ge0$. Taking a difference
and using (5) gives $d_z(i)=O(i^{-7})$ for large $i$.

For a lower bound at the remaining indices, invert $i+1$ gaps
from $z$. At the current unit $v$ choose the legal $g$ in
$\{4,5\}$. If $2^g v\equiv1\bmod9$, increase $g$ by two to
give residue four. The parent is then a unit with ratio to
$v$ between $5$ and $128/3$. Since $5>2^{7/128}$, the first
$i$ inverse steps give a strict arrival. Between odd sites the
halvings strictly decrease the tilted value $2^{t/128}T^t v$.
The last inversion supplies $x>1$ even at $z=1,i=0$. This
term has weight at least $(3/128)^{i+1}$. Together we have
$$
 K_z(i)\asymp1,\qquad
 \sum_{i\ge0}d_z(i)=\kappa_z,\qquad
 \sum_{i\ge0}(1+i)^5|d_z(i)|\ll1 .                            \tag{6}
$$

## 2. Positivity after averaging

Write $w=w_H$. Its sum over nonnegative integers telescopes to
$R_H(0)=1$. For real $a\ge0$,
$$
 w(a)=2H^2\int_0^1(H+a+t)^{-3}\,dt
       \asymp H^2/(H+a)^3,\qquad
 |w'(a)|\ll H^2/(H+a)^4 .
$$
Take the right derivative at zero. For $0\le i\le a$ the mean
value theorem gives
$$
 \left|\frac{w(a-i)}{w(a)}-1\right|
 \ll\frac{i}{H+a}\left(\frac{H+a}{H+a-i}\right)^4
 \le\frac{i(1+i)^4}{H+a}.                                   \tag{7}
$$
For integer $a\ge0$ use discrete convolution with zero extension
to negative indices. By (6) and $\sum_{i=0}^a d_z(i)=K_z(a)$,
$$
 (d_z*w)(a)=\sum_{i=0}^a d_z(i)w(a-i)
           =w(a)\big(K_z(a)+O((H+a)^{-1})\big).
$$
Thus $(d_z*w)(a)\ge b_0 w(a)$ for some absolute $b_0>0$
when $H$ exceeds an absolute threshold. The argument only
needs the size and derivative estimates on $[0,a]$.

## 3. Nonperiodic targets and the law at one

First take $y\in U$ off cycles. For $x$ with a positive-depth
visit to $y$, take $v=Sx$ before making the cut. Use the
partition of
[[theory/g2_divergence/L14003_odd_and_shortcut_counts/_proof|L14003, proof Section 2]]
from $v$ through its visit to $y$. Cut at the earliest minimum
of $2^{t/128}T^t v$ on this interval. The cut site $z$ is odd
since a halving decreases the tilted value and the endpoint is
odd. It is prime to three since $Sx$ and all its successors are.
The possible sites form the set $E_y$ of $z\in U$ reaching $y$
with $2^{t/128}T^t z\ge z$ through that visit, including $y$.
Write $k_z=\tau_y(z)$.

The prefix to $z$ is strict. Conversely every such strict
arrival at $z$ followed by this suffix has its first minimum
there, even if a later value ties. Every added parent in
$K_z(i)$ gives a first visit since two visits would make $y$
periodic. For $n\ge0$ we get
$$
 \begin{aligned}
 B_{n+1}^y&=\sum_{\substack{z\in E_y\\k_z\le n}}
               \frac{K_z(n-k_z)}z,\\
 C_{n+1}^y(H)-C_n^y(H)
          &=\sum_{\substack{z\in E_y\\k_z\le n}}
               \frac{(d_z*w)(n-k_z)}z .
 \end{aligned}                                                \tag{8}
$$
Indeed the added step accounts for the shift by one in the first
line. Subtracting the two weighted sums replaces $K_z$ by
$d_z$ because $K_z(-1)=0$. The finite-depth parent bound permits
regrouping and subtraction. The term $z=y$ proves (1) with $b_0$.

For target one, let $P(v)$ be the site of the first global minimum
of $2^{t/128}T^t v$ over $t\ge0$. It exists even on a miss since
the tilted value is at least $2^{t/128}$. Put
$$
 E_1=\{z\in U\mid P(z)=z\},\qquad k_z=\tau_1(z)
$$
and allow $k_z=\infty$. For every odd $x>1$ take $z=P(Sx)$
and let $i$ count the odd departures from $Sx$ before this cut.
It may be zero. On a hit the cut occurs by the first visit to
one since all later tilted values exceed the value there. Thus
$\tau_1(x)=1+i+k_z$ also with the infinity convention.
Conversely every strict prefix to $z\in E_1$ gives this global
cut. Removing $x=1$ excludes the initial hit. Hence (8) holds
for $y=1$ and the head $z=1$ gives (1).

For each sufficiently large fixed $H$ assign the positive mass
$$
 \beta_H(x)=\frac{(d_z*w)(i)}{cx K_z(i)}
       =\frac{w(i)}{cx}\big(1+O((H+i)^{-1})\big)              \tag{9}
$$
to each such $x$. At fixed $z,i$ the sum of $1/x$ is $K_z(i)/z$.
Summing (9) over these starts and then over $i$ gives
$$
 \frac1{cz}\sum_{i\ge0}(d_z*w)(i)
       =\frac{\kappa_z}{cz}=\frac{2b_z}{z}=\pi(z)
$$
by absolute convergence in (6) and L13814, proof Section 6.
By [[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778 (a)]],
$\pi$ is a probability supported on $E_1$ with $\pi(z)\asymp1/z$
there. This proves normalization. Grouping instead by finite
hit depth $n+1$ gives the second line of (8) divided by $c$.
Summing from depth one gives the cumulative identity in (2).

## 4. Cycle sites and limits

Let $y$ be on an odd cycle. Group starts by the first odd cycle
site $u$ they visit under $S$. Put $r=\tau_y(u)$, counting
**forward from $u$ to $y$**, and $a=n-r$. Let $V$ consist of the
odd parents $v$ of $u$ outside the cycle. The group's contribution
to $C_n^y(H)$ is
$$
 [r>0]\frac{w(a)}u+w(a-1)\sum_{v\in V}\frac1v
                      +\sum_{v\in V} C_{a-1}^v(H).              \tag{10}
$$
The first term counts $u$ itself unless $u=y$. Each path entering
from outside has a unique last off-cycle parent $v$. The middle
term counts the starts $v$ and the last counts their earlier
visitors. The parent bound in Section 1 gives convergence at
each finite depth and $\sum_{v\in V}1/v\le4/u$.

Take the legal gap in $\{4,5\}$ and the next two legal gaps,
spaced by two. The three residues $2^g u\bmod9$ run through
$1,4,7$ since increasing $g$ by two multiplies the residue by
four. Two parents are units and at most one can be on the cycle.
Thus some $v\in V\cap U$ satisfies $v\le512u/3$.

For integer $j\ge0$ the integral in Section 2 gives
$0\le w(j)-w(j+1)\le3w(j)/H$. If $a\ge1$, the increase in the
last sum of (10) from $n$ to $n+1$ is at least
$3b_0w(a-1)/(512u)$ by the nonperiodic case at that unit parent.
The other parents give nonnegative changes, including zero for
multiples of three. The first two terms together lose at most
$15w(a-1)/(Hu)$. For $a=0$ the middle term enters with a gain
of at least $3w(0)/(512u)$ against a loss of at most $3w(0)/(Hu)$.
For $a=-1$ only the first term can enter, and for $a<-1$ the
change is zero.

Choose $H_*$ large enough to leave at least half of both stated
positive lower bounds after the losses. All groups then have
nonnegative change. Taking $u=y$ gives $a=n$, and $w(n-1)\ge w(n)$
for $n\ge1$. This proves (1) with an absolute $b>0$, independently
of the period.

At every fixed $y\in U$ take the whole line in
[[theory/models_computation/tao_power_rate/L14169_first_visit_mass_at_fixed_odd_depth/_index|L14169]].
The mass of its row $\eta_{j,y}$ is $B_j^y$ for $j\ge1$ and the
limiting mass is $c\lambda_y$, including on cycles. The bounded
sequence thus has the same limit after convolution with the
fixed probability $w$. This proves the limit in (1), and (2)
follows by taking the limit of the cumulative probability.
For $3\mid y$ no positive-depth odd visit is possible since
$Sx$ is prime to three. Only starts $2^e y$, $e\ge0$, can
reach such $y$ under $T$, giving density zero.

## 5. Changing the width at one

Return to $E_1$ of Section 3. With $H_n=\sum_{j=1}^n1/j$,
the missing weight in $A_n=C_n^1(H_n)$ is $R_{H_n}(n)$, which
tends to zero since $H_n\sim\ln n$.
Each fixed initial row has weight tending to zero. Applying
the scalar limit to the remaining rows gives $A_n\to c\lambda_1$.

To compare adjacent widths, first sum (8) for a single $H$.
Telescoping $w_H$ gives
$$
 C_n^1(H)=\sum_{\substack{z\in E_1\\k_z<n}}\frac1z
       \sum_{i\ge0}d_z(i)\big(1-R_H(n-k_z-i)\big).
$$
All series converge absolutely by (6) and $\sum_{z\in E_1}1/z<\infty$.
Subtract at the two widths to obtain
$$
 A_{n+1}-A_n=\sum_{\substack{z\in E_1\\k_z\le n}}
        \frac{(d_z*v_n)(n-k_z)}z,\qquad
 v_n(a)=R_{H_n}(a)-R_{H_{n+1}}(a+1).
$$
This kernel vanishes at negative integers. Only $0\le a\le n$
matters for the sign. There, with $H=H_n\ge2$, put
$$
 D=\frac{a+1}{H_{n+1}}-\frac aH
   =\frac{1-a/((n+1)H)}{H_{n+1}}\asymp H^{-1}.
$$
Then $|D'|/D=1/((n+1)H-a)\le1/(H+a)$, so
$$
 v_n(a)=2D\int_0^1(1+a/H+tD)^{-3}\,dt\asymp\frac{H^2}{(H+a)^3},
 \qquad |v_n'(a)|\ll\frac{H^2}{(H+a)^4}.
$$
Indeed the derivative of $1+a/H+tD$ is $O(1/H)$. Hence (7)
holds with $v_n$ on this interval. Applying (6) as in Section 2
and using $H_n\to\infty$ gives
$$
 A_{n+1}-A_n\asymp\sum_{\substack{z\in E_1\\k_z\le n}}
      \pi(z)\frac{H_n^2}{(H_n+n-k_z)^3}
      \gg\frac{(\ln n)^2}{n^3}
$$
for all large $n$. The final bound uses $z=1$, $k_1=0$.

## 6. Finite rational sums and the early decrease

At each $1\le j\le n$ start from four and iterate
$v\mapsto(2^g v-1)/3$ for $j$ positive integer gaps, requiring
integrality throughout. The first inverse gap is even and at
least two. Restoring two final halvings in forward time gives
a last gap to one of length at least four. This excludes the
return from one itself. Since $S(1)=1$, there can be no earlier
hit. Conversely every positive-depth first visit ends with an
even gap of length at least four, and deleting its final two
halvings gives this construction. Each source has unique gaps.
Thus imposing total inverse duration $G\le10n$ gives exactly
the cutoff $10n+2$ of the statement.

Every odd departure before the first visit is at least three.
Multiplying the step ratios gives
$$
 \frac1x=\frac{3^j}{4\cdot2^G}
    \prod_{r=0}^{j-1}\left(1+\frac1{3S^rx}\right)
 \le\frac{(10/3)^j}{4\cdot2^G}.
$$
Drop the integrality requirement in the sum of these upper
bounds. Under independent gaps of masses $2^{-g}$ a list has
probability $2^{-G}$ and $\mathbb E(3/2)^g=3$. Using
$[G>10n]\le(3/2)^{G-10n}$ bounds the omitted reciprocal sum
in row $j$ by $10^j(2/3)^{10n}/4$. The row weights sum to at
most one. This proves (3). Since $10(2/3)^{10}<1$, the errors
at both adjacent indices are negligible compared with
$(\ln n)^2/n^3$. This proves (4) and the common limit. Strict
increase to that limit gives strict lower bounds on the tail.

Already $x=5$ gives weight $w_1(0)/5=3/20$ in $\widehat A_1$.
It exceeds $c$ since $\exp(3/10)>1+3/10+(3/10)^2/2>4/3$.
For a tighter bound at small $n$, the event $G>10n$ is the
event of fewer than $j$ successes in $10n$ independent fair
trials. Its probability is $2^{-10n}\sum_{i=0}^{j-1}\binom{10n}{i}$.
Multiply by $(10/3)^j/4$ before weighting each omitted row.
The [[theory/models_computation/tao_power_rate/L14191_increasing_averages_of_odd_first_visits/evidence/_index|exact enumeration and tail bounds]]
give $\widehat A_2>1/3$ and $A_3<1/5$. Thus both sequences
decrease at this step.

Finally (2) and positivity at every odd $x>1$ imply that
$\lambda_1=1$ is equivalent to convergence from every start,
after stripping initial halvings. On the increasing tail put
$D_n=c-\widehat A_n>0$. Since
$$
 \frac{D_{n+1}}{D_n}
      =1-\frac{\widehat A_{n+1}-\widehat A_n}{c-\widehat A_n},
$$
the product of these ratios tends to zero exactly when the
sum of the fractions on the right diverges. Indeed each
fraction is in $(0,1)$ and $t\le-\ln(1-t)\le2t$ for
$0<t\le1/2$, while infinitely many larger terms force both
sums to diverge. The lower bound in (4) leaves this question
open.
