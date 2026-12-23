---
name: theory/models_computation/tao_power_rate/L14210_two_obstructions_for_a_signed_shortcut_source/_proof
desc: |
  Compute the source by counting crossings. Average parity
  over the individual departures in each bounded move, then
  trim the scalar weight for equality. For the visitor sets,
  stop the tilted minimum at the target and sum the exceptional
  costs over all candidates before choosing a target.
tags: []
sources: []
created: 2026-12-22T23:05:42Z
updated: 2026-12-22T23:09:13Z
---

# theory/models_computation/tao_power_rate/L14210_two_obstructions_for_a_signed_shortcut_source/_proof

***

Use the notation of
[[theory/models_computation/tao_power_rate/L14210_two_obstructions_for_a_signed_shortcut_source/_index|L14210]].
The mean absolute difference of ternary densities gives a summable
source. Counts in residue classes identify its sum by the two
ways of crossing a cutoff. For visitors we will establish the
required counts separately. Use brackets for indicators.

## 1. The source on a doubling interval

Every $R_j$ is nonnegative of period $3^j$, mean one and maximum
at most $3^j$. For $j\ge1$ condition on the first gap. When it is
larger than one, subtracting one leaves the original gap law.
When it is one the offset has the form $(1+3Y)/2$ with $Y$
an independent offset of depth $j-1$. Thus
$$
 2R_j(v)=R_j(2v)+3[v\equiv2\bmod3]R_{j-1}((2v-1)/3).           \tag{5}
$$
Omit the last term unless the argument is integral. Put
$\Delta_i=R_i-R_{i-1}$. By
[[theory/models_computation/tao_power_rate/L13756_uniform_absolute_continuity_physical_entrance_laws/_index|L13756 (a1), (E3)]]
with precisions $i$ and $i-1$, for every $a>0$,
$$
         3^{-i}\sum_{v\bmod3^i}|\Delta_i(v)|\ll_a i^{-a}
                              \qquad(i\ge2).                    \tag{6}
$$

On $U\le v<2U$ put $U=2^n$ and $j=\lfloor\sqrt n\rfloor$.
For large $n$, $k(v)=j$, $k(2v)\in\{j,j+1\}$ and the odd
parent $w=(2v-1)/3$, when present, has $k(w)\in\{j-1,j\}$.
Subtracting the incoming terms from (5) gives
$$
 \begin{aligned}
 2v d(v)&=R_j(2v)-R_{k(2v)}(2v)\\
 &\quad+3[v\equiv2\bmod3]
    \left(R_{j-1}(w)-R_{k(w)}(w)-\frac{R_{k(w)}(w)}{2v-1}\right).
 \end{aligned}                                                   \tag{7}
$$
Thus with $Q=3^{j+3}$,
$$
 \begin{aligned}
 U|d(v)|&\ll f_n(v)+3^j/U,\qquad
             U|d(v)|\ll 2^{2\sqrt n},\\
 f_n(v)&=|\Delta_{j+1}(2v)|
               +3[v\equiv2\bmod3]|\Delta_j(w)|,\\
 Q^{-1}\sum_{v\bmod Q} f_n(v)&\ll_a n^{-a}\quad(a>0).
 \end{aligned}                                                   \tag{8}
$$
Indeed $f_n$ has period dividing $Q$. Doubling permutes the
residues. In the indicated third write $v=3t+2$, so $w=2t+1$
runs uniformly through its period. Apply (6) with exponent
$2a$. Since $Q=o(U)$, summing (8) over the interval costs
$O_a(n^{-a})$. This proves $d\in\ell^1$.

For a nonnegative periodic function of mean $\mu$ and period
$Q'$, its sum weighted by $1/x$ on $(b,b']$, $b\ge1$, equals
$\mu\ln(b'/b)+O(\mu Q'/b)$. Partial summation gives this
from the error of at most two incomplete periods. Apply it
on each doubling interval to $R_j$ times the indicator of
a fixed residue class modulo $2^h$. The mean is $2^{-h}$
by coprimality and the errors sum since $Q'=2^h3^j$.
Consequently
$$
 \sum_{\substack{x\le X\\x\equiv u\bmod2^h}}A(x)
                    =2^{-h}L+O_h(1),\qquad
 \sum_{x\ge1} A(x)/x<\infty .                                    \tag{9}
$$
In particular $A$ has bounded mass on intervals of bounded
logarithmic length.

## 2. Mass and crossings

Suppose $G$ is closed under doubling and removing initial
halvings, and for some $\rho\ge0$ satisfies
$$
 \#\{x\in G\mid x\le t,\ x\text{ odd},\ x\equiv u\bmod3^j\}
          =\frac{t}{2\cdot3^j}\big(\rho+o(1)\big)               \tag{10}
$$
uniformly in the residue and $0\le j\le C_0\sqrt{\log_2 t}$
as $t\to\infty$ for every fixed $C_0$. Each fixed invariant
set has this property. Its density exists by
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778 (b)]]
and (10) follows by taking binary parameter zero in
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814 (3)]].

On $(aX,bX]$ for fixed $0<a<b$, first prescribe
$v_2(x)=l$ with $l\ge0$ fixed, writing $x=2^l z$.
On each piece with $k(x)=j$, multiply (10) for odd $z$
by $R_j(2^l u)$ and sum over $u$. These weights sum to
$3^j$. Partial summation with $1/(2^l z)$ gives
$$
 \sum_{\substack{aX<x\le bX\\x\in G,\ v_2(x)=l}}A(x)
              =2^{-l-1}\rho\ln(b/a)+o(1).
$$
There are boundedly many pieces and the errors in (10) are
uniform for the cutoffs on each piece. The remaining inputs
with $v_2(x)\ge l_0$ cost at most $2^{-l_0}\ln(b/a)+o(1)$
for fixed $l_0$ by the periodic estimate, ignoring $G$.
Let $l_0\to\infty$ after $X\to\infty$. Odd and even inputs
each give $\rho\ln(b/a)/2+o(1)$. Summing over doubling
intervals and taking Cesàro means yields
$$
                  \sum_{x\in G,\ x\le X}A(x)=\rho L+o(L).
                                                                    \tag{11}
$$

Write $A_G=A\,1_G$. The sum of $A_G-PA_G$ through $X$ equals
the odd mass on $((2X-1)/3,X]$ minus the even mass on
$(X,2X]$. Replacing the lower endpoint by $2X/3$ costs $o(1)$
since $A(x)\le3^{k(x)}/x\to0$. The sum tends to
$$
             \frac{\rho}{2}\big(\ln(3/2)-\ln 2\big)=-c\rho .
                                                                    \tag{12}
$$
For invariant $G$ the divergence is $1_Gd$, giving the asserted
sum on $E$ and its counterpart on $F$.

## 3. Parity averaging

The first $h$ shortcut parities are in bijection with the
residues modulo $2^h$. Inductively, two lifts of a class modulo
$2^i$ differ at date $i$ by an odd multiple of their initial
difference divided by $2^i$. Taking that difference to be
$2^i$ gives the two choices of the next bit.

We use the following observation twice. Consider bounded
nonnegative measures on parity strings, depending on $X$,
and let $S$ delete the first bit. Suppose that for each
fixed test $b$ depending on finitely many initial bits,
$$
 \int(b-b\circ S)\,d\nu_X=o(1),\qquad
 \limsup_X\int b\,d\nu_X\le K'\mathbb E_{\rm fair} b
                       \quad(b\ge0) .                           \tag{13}
$$
Here $K'$ is fixed over all tests and the expectation uses
independent fair bits. The first bit then integrates to
$\nu_X(1)/2+o(1)$, with $\nu_X(1)$ the total mass.
Indeed replace that bit by the average of the first $h$ bits
at cost $o(1)$ for fixed $h$. The squared deviation of this
average from $1/2$ has fair expectation $1/(4h)$, so (13)
and Cauchy-Schwarz give the result on letting $h\to\infty$.

First let $0\le B\le A$ with $B-PB\in\ell^1$. Give the
parity string at $x\le X$ mass $B(x)/L$. Equation (9) and the
bijection give domination in (13) with $K'=1$. Summing the
test against $B-PB$ through $X$ and moving the cutoff to the
origins costs $O_b(1)$ before division by $L$, by the crossing
intervals of Section 2. This proves the first part of (13).
Test the divergence against $\psi_X(v)=(1-\ln v/L)_+$.
By absolute summability and (9),
$$
 \begin{aligned}
 \sum_v(B-PB)(v)
   &=\sum_x B(x)\big(\psi_X(x)-\psi_X(Tx)\big)+o(1)\\
   &=\frac1L\sum_{x\le X} B(x)\ln(Tx/x)+o(1)\\
   &=-\frac cL\sum_{x\le X} B(x)+o(1).
 \end{aligned}                                                   \tag{14}
$$
The cutoff error is $O(1/L)$ times bounded crossing mass.
In the logarithm the odd step adds $\ln(1+1/(3x))$ to
$\ln(3/2)$ at total cost $O(1)$ before division. The two
main logarithms have mean $-c$ by (13). In particular (14)
proves existence of the normalized mass limit.

## 4. A lower bound at each side of the square

Set $u=\ln x/L$, $v=\ln y/L$. The measure on these coordinates
from $A(x)A(y)/L^2$ on $Q_X$ tends on rectangles in $[0,1]^2$
to $rs\,du\,dv$ by (11) at powers of $X$. Endpoints have
vanishing mass by (9). The shortage assumption gives the same
lower bound in the limit for integrals of nonnegative bounded
Riemann integrable tests against $M/L^2$. The upper bound is
$K$ times the product limit.

Take a smooth nonzero $0\le\phi\le1$ supported compactly in
$(0,1)$ and $0<e<\eta\inf\operatorname{supp}\phi$. Use
$$
       W=[u<e]\phi(v),\qquad g=(1-u/e)_+\phi(v).
$$
Both are supported on the first region of (1). It suffices to
work on a sequence along which the sum of $D_-$ on this region
is $O(L)$, since a finite lower limit can be taken along such
a sequence. Use primes for the endpoint coordinates after
a move of durations $p,q$. In the following sums over moves
include all $x\in E$, $y\in F$ and both durations, with no
cutoff on the origins. Invariance keeps all endpoints in the
orientation. The coordinate changes are at most $H\ln 2/L$.
Whenever $W$ or $W'$ is nonzero the origins are in $Q_X$
for all sufficiently large $X$.

The smooth factor changes by $O_{\phi,H}(1/L)$ on the relevant
mass $O_K(L^2)$. A change in the indicator requires
$|\ln x-eL|\le H\ln 2$, where the mass inside $Q_X$ is
$O_{K,H}(L)$ by (9). Hence
$$
 \sum M_{pq}|W-W'|=O(L),\qquad
 \sum W D=\sum M_{pq}(W-W')=O(L),\qquad
 \sum W |D|=O(L).                                                \tag{15}
$$
The last bound uses the assumed bound for the negative part.

Give weight $WM_{pq}/L^2$ to the string starting at **each**
of $x,Tx,\ldots,T^{p-1}x$. These measures have bounded mass.
For a test $b$ as in (13) write $b(x)$ for evaluation at the
string of $x$. Telescoping the individual steps gives
$$
 \begin{aligned}
 \sum WM_{pq}\sum_{i<p}\big(b(T^i x)-b(T^{i+1}x)\big)
 &=\sum W b(x)D+\sum M_{pq}(W'-W)b(T^p x)\\
 &=O_b(L).
 \end{aligned}
$$
For each $i<H$ and $b\ge0$, drop the restrictions $i<p$
and $W$ and bound the mass by $K A(x)A(y)$ on the unrestricted
square. By (9) and the parity bijection, $b(T^i x)$ has the
fair limiting average there after division by $L^2$ with the
product weights. This proves (13) with $K'=KH$. Since
$T^i x\ge2^{-i}x$, the logarithmic corrections cost
$O_H(1/x)$ per move, hence $O_{K,H}(L)$ in total on this
support by (9). We obtain
$$
        \sum WM_{pq}\ln(T^p x/x)
                 =-c\sum WpM_{pq}+o(L^2).                      \tag{16}
$$

Test $D$ against $g$. Since $0\le g\le1$ on its support,
$$
 \frac1L\sum_{\substack{(x,y)\in Q_X\\x\le y^\eta}} D_-
 \ \ge\ \frac1L\sum g D_-\ \ge\ \frac1L\sum M_{pq}(g'-g).      \tag{17}
$$
Change $u$ first and keep $v$ fixed.
Away from $|\ln x-eL|\le H\ln 2$ this changes $g$ by
$-W\ln(T^p x/x)/(eL)$. Inside that strip the error is
$O_H(1/(eL))$ per move on mass $O_{K,H}(L)$, giving $o(1)$
in (17) for fixed $e$. By (16) the resulting term in (17) is
$$
 \frac{c}{eL^2}\sum WpM_{pq}+o(1),
$$
with lower limit at least $cp_0rs\int_0^1\phi(v)\,dv$ by
coverage. Changing $v$ at $u'$ costs $O_{\phi,H}(1/L)$ per
move with $x\le 2^H X^e$, $y\le X$ for large $X$. By (9)
the mass there is $O_{K,H}(eL^2+L)$, so the normalized cost
is $O_{\phi,H,K}(e)+o(1)$. Let $e$ decrease to zero, then
take tests with integrals tending to one. Interchanging the
two coordinates proves the second bound in (1).

## 5. Attaining the bound

On all positive integers set $B_0=0$ and
$$
 B_{i+1}=(d+PB_i)_+
       =d_++PB_i-\min(d_-,PB_i).
$$
These are summable at every finite stage and increase to some
$B\le A$ by monotonicity and $d+PA=A$. Since $P$ preserves
summable mass, $\sum B_{i+1}\ge\sum B_i$ gives
$\sum\min(d_-,PB_i)\le\sum d_+$. Take the increasing limit
in the minimum. The identity
$$
              B-PB=d_+-\min(d_-,PB)
$$
has summable right side with nonnegative total. Equation (14)
forces that total and the logarithmic mass of $B$ to vanish.
The same holds on restriction to either invariant set, by
nonnegativity of $B$ and another application of (14).

Thus $U=A-B=\min(A,PU)$ retains the logarithmic masses in
(11). The increment $PU-U=(B-PB)-d$ is nonnegative, summable
and has mass $cr$ on $E$ and $cs$ on $F$. By invariance,
$$
 J_p=P^pU-U=\sum_{i=0}^{p-1}P^i(PU-U),\qquad
           \sum_E J_p=pcr,\qquad \sum_F J_p=pcs .
$$
Take the product $U\otimes U$ on the one orientation and
$p=p_0$, $q=q_0$. The loss from $A\otimes A$ on $Q_X$ is
$o(L^2)$ by (11). The negative part of the divergence is
$$
             J_p\otimes U+U\otimes J_q+J_p\otimes J_q .
$$
The last term is summable. The first two terms, summed on
$Q_X$ and divided by $L$, tend to $pcrs$ and $qcrs$. This
proves (2). The only possible intersection of the two regions
in (1) is $(1,1)$, outside $E\times F$, so the same weights
attain both bounds.

For the raw product at unit durations,
$D=d\otimes A+A\otimes d-d\otimes d$. The last term has
bounded absolute mass. Truncate $d$ in the other terms to
sites through a fixed $Z$. The two truncated terms can
cancel only on $[1,Z]^2$, at bounded cost for fixed $Z$.
Since taking the negative part is Lipschitz with constant
one, the normalized error from truncation is at most
$O(\sum_{v>Z}|d(v)|)$ by (9). Apply (11), then send $Z$ to
infinity to get (3). In particular when $1\notin E$, we
have $5\in F$ and $d(5)=2/5-1/10-0=3/10$ from the first gap
modulo three. By (12), (3) is then at least $2crs+3r/10$.

## 6. Stopping at a visitor target

Fix an odd $y>1$ prime to three reaching one. It cannot recur
since the only odd site after reaching one is one. Thus $V_y$
is closed under predecessors and under removing initial
halvings. Only $y$ leaves the set. In particular, with
$\delta_v$ unit mass at $v$,
$$
          A_{V_y}-PA_{V_y}=1_{V_y}d-A(y)\delta_{Ty}.            \tag{18}
$$
To apply (12) we need (10) for this set. We prove it by
stopping the minimum argument of
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_proof|L13814, Section 6]]
at $y$.

For odd $z$ let $\mathcal A_z$ consist of the odd $x$ with
$T^t x=z$ and $T^i x>2^{(t-i)/128}z$ for $0\le i<t$,
including $x=z$ at $t=0$. Use
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814 (1) and (2)]].
For odd $a$, $0\le d',h\le\lambda\log_2(V/z)$ integers and
some absolute $\lambda>0$, uniformly as $V/z\to\infty$,
$$
 \#\{x\in\mathcal A_z\mid x\le V,\ x\equiv a\bmod 2^{d'+1}3^h\}
               =\frac{V}{2^{d'}3^h z}(b_z+o(1)).               \tag{19}
$$
Here $b_z\asymp1$ if $3\nmid z$ and $b_z=0$ otherwise. We
also have $\#(\mathcal A_z\cap[1,V])\ll V/z$ for all $V>0$.
For large ratios use (19) without further digits. For bounded
$V/z\ge1$ use
$z\sum_{x\in\mathcal A_z,\ x\le V}1/x=b_z\ln(V/z)+O(1)$.
There are no arrivals below $z$.

For each odd visitor take the site $z$ at the first minimum
of $2^{i/128}T^i x$ through the visit to $y$, inclusive.
This site is odd since a halving decreases the quantity and
the final site is odd. Call the possible $z$ heads and their
set $\mathcal H_y$. From each head the first such minimum is
at time zero. The odd visitors are the disjoint union of
$\mathcal A_z$ over these heads. Indeed the prefix to the
chosen head is strict. Conversely, appending the path from
the head to $y$ to any such prefix places the first minimum
at the head, and an earlier visit to $y$ would force recurrence.

For some absolute $\beta>0$,
$$
             \sum_{z\in\mathcal H_y,\ z>Z}1/z\ll Z^{-\beta}
                           \qquad(Z\ge1).                       \tag{20}
$$
To see this take $2^n\le z<2^{n+1}$ with $n$ large. If at
least $l$ steps remain to $y$, $1\le l\le n$, then
$T^i z\ge 2^{-i/128}z>16$ through $l$. With $J_l$ odd
departures the product of step ratios gives
$$
              (49/16)^{J_l}\ge2^{127l/128},
              \qquad J_l\ge 3l/5 .                             \tag{21}
$$
Here $3+1/T^i z\le49/16$ and $(49/16)^{3/5}<2^{127/128}$.
By the parity bijection the proportion of the octave obeying
this count is at most $2^{-\gamma l}$ with
$\gamma=1-H_2(3/5)>0$, where
$H_2(u)=-u\log_2 u-(1-u)\log_2(1-u)$. Indeed every such word
has probability at least $2^{-lH_2(3/5)}$ under independent
bits of bias $3/5$. Use $l=n$ for heads at least $n$ steps
from $y$. The remaining heads number $O(3^{n/2})$ by reversing
fewer than $n$ steps from $y$. Every site has at most three
two-step predecessors, since when both parents exist its even
parent is $1\bmod3$ and has only one parent. Summing the two
reciprocal bounds over octaves proves (20).

Put $\rho=2\sum_{z\in\mathcal H_y} b_z/z$, finite by (20) and
positive since $y$ itself is a head. To obtain (10), for
$z\le\sqrt t$ prime to three use (19) with $V=t$, $d'=0$,
$h=j$, taking the odd lift of the given ternary class. The
uniform error summed with weights $1/z$ is $o(1)$ after
normalization by $2\cdot3^j/t$. For $3\mid z$ an odd arrival
can only be $z$ itself, since one step from an odd site
and all further steps stay prime to three. Such small heads
give at most $\sqrt t$ inputs. Above $\sqrt t$ the total number
of inputs is $O(t^{1-\beta/2})$ by (20) and the unrestricted
count after (19). Both errors vanish after normalization since
$3^j=t^{o(1)}$. The omitted part of $\rho$ tends to zero by
(20), proving (10). The case $j=0$ gives odd visitor density
$\rho/2$ among all integers. Summing over the initial halvings
gives $r_y=\rho$, with the tail from $l_0$ halvings bounded
in density by $2^{-l_0}$. Now (12) and (18) prove
$\sum_{V_y}d=A(y)-cr_y$.

To bound the number of visitors in $[U,2U)$, first take odd
visitors $z$ prime to three. In any interval of ratio less than
$2^{1/128}$ their strict arrival sets are disjoint. Indeed two
different arrival times would put the earlier target strictly
above $2^{1/128}$ times the later one. Each set lies in $V_y$
and has density $b_z/z\gg1/z$ by (19). Covering $[U,2U)$ by
a bounded number of these intervals bounds the count by
$O(r_y U)$. For odd visitors $x$ divisible by three, the next
odd site $(3x+1)/2^g$ with $g=v_2(3x+1)$ is still a visitor,
since $x\ne y$ and $y$ is odd. It is prime to three. For
each fixed $g$ this map is injective with image at scale
$U/2^g$. Summing the preceding bound at these scales gives
$O(r_y U)$ again. Intervals below one can be omitted or
intersected with the positive integers if they straddle one.
Finally sum over initial halvings to get
$$
        \#(V_y\cap[U,2U))\ll r_y U,\qquad r_y\gg 1/m_y .        \tag{22}
$$
For the second inequality take $U=m_y$.

## 7. Many targets with a positive charge above the exit weight

For large integers $j$ put $X=2^{j^2+j}$. At a residue $u$
modulo $3^{j-1}$ consider the nonnegative loss
$$
          R_{j-1}(u)-\min_{x\equiv u\bmod 3^{j-1}}R_j(x).
$$
The average of the three child densities is the parent
density by reduction of the offset. By
[[theory/models_computation/tao_power_rate/L13808_losses_on_ternary_lifts/_index|L13808 (1) and (2)]]
the mean square loss tends to a positive constant, since the
normalizing factor at exponent two is one. Take a residue
whose squared loss is at least the mean, then its minimizing
lift. This gives a class modulo $3^j$ on which
$R_{j-1}(x)-R_j(x)\gg1$.

Choose strict arrivals $x\in\mathcal A_1$ in this class with
$X/2<x\le X$ and $x\equiv-1\bmod 2^{10j+1}$. These conditions
give one odd residue in (19) with $d'=10j$, $h=j$, in range
at both endpoints for large $j$. Subtraction gives
$\gg X/(2^{10j}3^j)\gg X2^{-12j}$ choices. The first $10j$
departures are odd and the extra bit ensures that
$$
                  y=T^{10j}x=(3/2)^{10j}(x+1)-1
$$
is odd. Indeed $T^i x+1=3^i(x+1)/2^i$ through this range.
The targets are distinct, prime to three and reach one.
Strictness at time zero bounds the duration from $x$ to one
by $128\log_2 X$. Thus each start visits at most
$1+128\log_2 X$ candidate targets. After its first such
visit it has at most that many sites left through one.

Discard every target with $m_y<X2^{-16j}$. By the multiplicity
bound this removes $O((1+\log_2 X)X2^{-16j})=o(X2^{-12j})$
targets. For all retained targets,
$$
 X2^{-16j}\le m_y\le x\le X,\qquad r_y\gg 1/X
$$
by (22). Also $y\le X2^{6j}$ for large $j$, so $k(y)\le j+3$.
Using $3(2/3)^{10}<2^{-4}$ gives
$$
               A(y)\le 3^{j+3}/y\ll X^{-1}2^{-4j}=o(r_y).
$$
For $v=Tx$ all of $x,v,2v$ have level $j$ since they lie
between $X/2$ and $4X$. Equation (7) gives
$$
 d(v)=\frac3{2v}\left(R_{j-1}(x)-R_j(x)
                            -\frac{R_j(x)}{2v-1}\right)
                        \gg X^{-1}>A(y)
$$
for large $j$, using $3^j/X\to0$. Since $v\in V_y$, its
positive contribution exceeds the exit weight. By (18) and
(12), $\sum_{V_y} d_-=\sum_{V_y} d_++cr_y-A(y)>cr_y$.

## 8. Selecting the same targets for the tail bound

Choose a fixed integer $B$ with $\gamma B>40$ and
$\lambda B>2$, using (21) and (19). Take
$$
         n\ge n_0=\log_2 X+8Bj,\qquad U=2^n,\qquad
         Q=3^{\lfloor\sqrt n\rfloor+3}.
$$
For a visitor $v$ in this octave write $v=2^l w$ with $w$
odd, and let $z$ be the head of $w$ for this target.

First fix a retained $y$. Count the visitors with
$l\le B\sqrt n$ and $z\le U2^{-2B\sqrt n}$. For prescribed
$v\bmod Q$ and fixed $l$ the odd input $w$ lies in a single
class modulo $2Q$. In (19) the cutoff $2U/2^l$ divided by
$z$ is at least $2^{B\sqrt n}$, so the ternary precision
fits uniformly for large $j$. Heads divisible by three
contribute nothing, since then $w=z$ would give $v<U$.
Each other head contributes $O(U/(2^l Qz))$ inputs. Summing
over $l$ and the heads prime to three gives $O(r_y U/Q)$
in each residue since $r_y=2\sum_{\mathcal H_y}b_z/z$.
By (8) the total absolute charge of these visitors is
$O_a(r_y n^{-a})$ on the octave for every fixed $a>0$.
Summing from $n_0$ gives $o(r_y)$ uniformly.

For the remaining visitors sum the costs over **all candidate
targets** before choosing one. There are $O(U2^{-B\sqrt n})$
inputs with $l>B\sqrt n$ before counting their multiplicity.
For the large heads
$$
       U2^{-2B\sqrt n}<z<2U
$$
we claim that at least $l'=\lfloor B\sqrt n\rfloor$ steps
remain from the head to its target. Each step retains at
least half the site, and
$$
             n-3B\sqrt n>\log_2 X+6j
$$
for large $j$. Indeed the left side is increasing for
$n\ge n_0$ and $\sqrt{n_0}=j+O_B(1)$. The right side bounds
$\log_2 y$ for every candidate. This proves the claim.

In each octave of these possible heads the binary exponent
is at least $l'$ for large $j$. Thus (21) and the parity
count apply to their union over targets, with the same
$l'$ throughout. The reciprocal sum over distinct large
heads is
$$
                  O\big((1+B\sqrt n)2^{-\gamma l'}\big).
$$
Each head has $O(U/z)$ arrivals including initial halvings
by summing the unrestricted bound after (19) at $2U/2^l$.
An input of high valuation or a large head belongs to at
most $1+128\log_2 X$ candidate visitor sets. By (8) the
exceptional absolute charge summed over these sets on the
octave is at most
$$
 O_B\left((1+\log_2 X)(1+\sqrt n)
                    2^{-(\gamma B-2)\sqrt n}\right).
$$
Summing over $n\ge n_0$, grouping equal values of
$\lfloor\sqrt n\rfloor$, gives $o(2^{-12j})$.

There are still $\gg X2^{-12j}$ retained targets. One has
exceptional cost $o(1/X)=o(r_y)$ over all these octaves.
Choose such a target for each sufficiently large $j$.
Every estimate of Section 7 holds for these choices. For
any fixed $C>8B+16$,
$$
       \log_2 m_y+C\sqrt{\log_2 m_y}\ge n_0
$$
eventually, since $\log_2 m_y\ge j^2-15j$. The two parts
of the tail bound therefore give (4).
