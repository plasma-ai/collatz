---
name: theory/g2_divergence/L13886_descent_with_adaptive_corrections/_proof
desc: |
  Two finite local norm estimates bound the number of distinct
  endpoints for a common schedule. A height minimum controls the
  number of starts per endpoint before summing over schedules.
tags: []
sources: []
created: 2026-12-15T07:04:47Z
updated: 2026-12-15T07:04:47Z
---

# theory/g2_divergence/L13886_descent_with_adaptive_corrections/_proof

[[theory/g2_divergence/L13886_descent_with_adaptive_corrections/_index|..]]

***

Use the notation of the [[theory/g2_divergence/L13886_descent_with_adaptive_corrections/_index|statement]].
First count endpoints for paths with one common correction schedule.
The key estimate is (E) below. Its two local inputs are proved first.
The [[theory/g2_divergence/L13886_descent_with_adaptive_corrections/evidence/_index|evidence]]
checks the finite vector inequalities and the exponent comparisons.

## Local bounds for parity classes

All logarithms are binary. Write $R_B=\mathbb Z/2^B\mathbb Z$.
For $B\ge1$ the map $T(x)=(3^e x+e)/2$, $e=x\bmod 2$, sends
$R_B$ into $R_{B-1}$. For either parity it maps that half of $R_B$ bijectively
onto $R_{B-1}$, since $T(2q+e)=3^e q+2e$. Thus the first $B$
parities encode $x$ bijectively. Write $J_B(x)$ for their sum.

Fix $0\le k\le B$. Let $\mathcal A\subset R_B$ be any set for which
one translate lies in $\{x:J_B(x)=k\}$. In particular
$|\mathcal A|\le\binom Bk$. Use counting measure for all norms.

**Four-point lemma.** Put $v=147/100$ and $U=568946523/10^8$.
For $h_1,h_2\in R_B$ let
$$
 q_4(h_1,h_2)=\#\{x:x,x+h_1,x+h_2,x+h_1+h_2\in\mathcal A\}.
$$
Then
$$
 \left(\sum_{h_1,h_2}q_4(h_1,h_2)^7\right)^{1/7}\ll U^Bv^{-4k}.
$$

**Pair lemma.** Put $z=839/500$ and $V_2=381953330/10^8$.
For $h_1\in R_B$ let $q_2(h_1)=\#\{x:x,x+h_1\in\mathcal A\}$. Then
$$
 \left(\sum_{h_1} q_2(h_1)^{11}\right)^{1/11}\ll V_2^B z^{-2k}.
$$

Both constants are absolute. Zero shifts and coincident points are
included. With $R=\log U$, $l=4\log v$, $p=1/\log 3$ and
$d=p\log z$, the two log bounds are $RB-lk+O(1)$ and
$B\log V_2-2dk/p+O(1)$ for nonzero norms.

### Applying the lemmas to a common schedule

For a window $[r,s)$ of length $B$ write $y_{i+1}=T(y_i)+c_i$
and let $J_i$ count the odd departures before $i$ along this path.
Suppose the corrections are common and the family has fixed $J_r$,
$J_s$ and $J_{j+1}$ at every $j$ with $c_j\ne0$ in the window.
In the rationals with odd denominator put
$$
 Y_t=y_t+\sum_{t\le j<s}2^{j+1-t}3^{J_t-J_{j+1}}c_j
 \qquad(r\le t\le s).
$$
The added terms are even. Multiplication of the sum by
$3^{J_{t+1}-J_t}/2$ gives $c_t$ and the sum for $t+1$. Thus
$T(Y_t)=Y_{t+1}$ with the original parities. At $r$ the translation
is common modulo $2^B$, so the residues of $y_r$ satisfy the
hypothesis with $k=J_s-J_r$. No factor for the number of corrections
is needed.

The same bounds apply when each residue in $\mathcal A$ carries a
single additional coordinate in an abelian group and shifts are taken
in the product group. For fixed projected shifts each base residue
determines at most one lift of the shifts from its partners. The sum
of the lifted counts over those shifts is at most the projected count.
The sum of their $q$th powers is therefore at most the $q$th power
of the projected count for $q\ge1$.

### Splitting one step

We prove both lemmas by weighting all points, with $(m,\xi,q)$ equal
to $(4,v,7)$ or $(2,z,11)$. At precision $n$ take
$$
 y_j=3^{r_j}x+d_j\quad(0\le j<m),\qquad r_0=d_0=0,\qquad
 G_n(r,d)=\sum_{x\in R_n}\xi^{\sum_{j=0}^{m-1}J_n(y_j)} .
$$
Negative powers of three denote modular inverses. Keep the full
integers $r_j$ fixed throughout each norm over offsets $d_j$.

For the parity $e$ of $x$ let $e_j=(e+d_j)\bmod2$. Substituting
$x'=T(x)$ gives
$$
 T(y_j)=3^{r'_j}x'+d'_j,\qquad
 r'_j=r_j+e_j-e,\qquad
 d'_j=\frac{3^{e_j}d_j+e_j-3^{r'_j}e}{2}\pmod{2^{n-1}} .
$$
The numerator is even. Each parity branch runs once through $R_{n-1}$
in $x'$, giving
$$
 G_n(r,d)=\sum_{e=0}^1 \xi^{\sum_j e_j}G_{n-1}(r',d').
 \tag{1}
$$
For fixed parities the offset map is injective, with inverse
$$
 d_j=3^{-e_j}(2d'_j-e_j+3^{r'_j}e)\pmod{2^n}.
 \tag{2}
$$

For $b=5$ or $12$ set $M=2^b$ and $P=M/2$. A low label is
$(r_j\bmod P,w_j)$ with $w_j=d_j\bmod M$. We use least nonnegative
representatives. Since $3^2\equiv1\bmod8$, repeated squaring gives
$3^P\equiv1\bmod 2M$. Hence the child low labels in (1) depend only
on the parent labels, $e$ and the lift bits $\beta_j$ specifying
$d_j\equiv w_j+M\beta_j\bmod 2M$. Powers of three must be taken
modulo $2M$ before halving.

### Four points on a plane

Here $b=5$. At $n\ge5$ take the seventh norm of $G_n$ over offsets
with fixed low labels and with
$$
 \sum_{j=1}^3 a_jd_j=H\pmod{2^n},\qquad a_j\ \text{odd}.
 \tag{3}
$$
We allow arbitrary $H$ and odd coefficients. An empty class has norm
zero.

**Change of root.** Choose any one point $i$ as origin, using $y_i$
as the summation variable. For each offset tuple this is a bijection.
The new labels before reduction are
$$
 (r_j-r_i,D_j),\qquad D_j=d_j-3^{r_j-r_i}d_i .
$$
For $i\ne0$ we have $D_i=0$ and $d_j=D_j-3^{r_j}D_0$. Thus the
new plane is
$$
 -\left(\sum_{j=1}^3 a_j3^{r_j}\right)D_0+
 \sum_{\substack{1\le j\le3\\ j\ne i}} a_jD_j=H\pmod{2^n}.
$$
The coefficient of $D_0$ is odd as a sum of three odd terms up to
sign. These substitutions are inverse on the full planes and on
their specified low classes. Permuting the other three points
preserves the norm as well. Even when two labels agree the positions
can be permuted bijectively. No multiplicity is lost.

Encode $(r,w)$ by $32r+w$. Sort the three nonroot labels as
$A\le B'\le C$ and index them by
$$
 A+\binom{B'+1}{2}+\binom{C+2}{3}.
$$
This counts preceding triples in increasing order of $C,B',A$.
Use the least such index over the four roots as representative.
Changing roots twice gives the direct change to the last root, so
these choices exhaust the class. Choose the representative for the
whole low class **before** choosing lift bits.

There are $5{,}658{,}372$ representatives. Indeed the $512$ labels
form a group with law $(r,w)(s,u)=(r+s,w+3^ru)$ modulo $(16,32)$.
The classes are four-element multisets in this group up to common
right multiplication, since one element can be taken to the identity.
An element whose square is the identity has $8\mid r$ and $16\mid w$.
One whose fourth power is the identity has $4\mid r$ and $8\mid w$.
These conditions are sufficient as well, by summing the successive
powers of $3^r$ in the offset. There are three elements of order two
and twelve of order four. Each right translation has cycles of its
order, and a fixed multiset has constant multiplicity on each cycle.
Averaging the fixed counts therefore gives
$$
 \frac{\binom{515}{4}+3\binom{257}{2}+12\cdot128}{512}.
$$

**Lifts and child planes.** At $n>5$ a nonempty class has one bit
$\kappa$ determined by $(H-\sum a_j w_j)/32\bmod2$. The lift bits
satisfy
$$
 \beta_1+\beta_2+\beta_3\equiv\kappa\pmod2 .
$$
For each possible $\kappa$ use all four choices of $\beta_1,\beta_2$
with the forced $\beta_3$. For fixed lift and parity, substitution of
(2) into (3) yields
$$
 2\sum_{j=1}^3 a_j3^{-e_j}d'_j
   =H+\sum_{j=1}^3 a_j3^{-e_j}(e_j-3^{r'_j}e)\pmod{2^n}.
$$
On a nonempty branch the right side is even. Division by two gives
another plane with odd coefficients at precision $n-1$. The lifted
offsets map injectively into its child low class. The full child
exponents are fixed on this branch. Thus each branch may use its own
plane and change of root at the next step.

Write $I(i,\beta,e)$ for the representative of the child from row
$i$ by (1). Put $s=\sum_{j=1}^3(w_j\bmod2)$ in that representative
of the parent. The weights at $e=0,1$ are $v^s,v^{4-s}$. The finite
input is a positive integer vector $X$ satisfying for every row
and **each** $\kappa\in\{0,1\}$
$$
 \sum_{\beta_1+\beta_2+\beta_3\equiv\kappa\ (2)}
 \left(v^s X_{I(i,\beta,0)}+v^{4-s}X_{I(i,\beta,1)}\right)^7
 < (U X_i)^7 .
 \tag{4}
$$
The sum is over binary triples. Only one of the two sums is used on
a given plane.

### Pairs with one free offset

Here $b=12$ and there is no plane. At $n\ge12$ take the eleventh
norm over offsets in one low class. Keep all $2048\cdot4096=
8{,}388{,}608$ rows $i=4096r+w$, with $r$ the reduced exponent.
For $n>12$ each row has both lifts $w+4096\beta$, $\beta=0,1$.
Set $y=\lfloor w/2\rfloor$, $p_r=3^r\bmod8192$ and
$p_{r-1}=3^{r-1}\bmod8192$, using $p_{-1}=2731$ at $r=0$.
For $\beta=0$ formula (1) gives the following two child labels,
reduced modulo $(2048,4096)$.

| Parent | $e=0$ | $e=1$ | Weights |
| --- | --- | --- | --- |
| $w$ even | $(r,y)$ | $(r,3y-(p_r-1)/2)$ | $1,z^2$ |
| $w$ odd | $(r+1,3y+2)$ | $(r-1,y+(1-p_{r-1})/2)$ | $z,z$ |

For $\beta=1$ add $2048$ modulo $4096$ to both child offsets, since
$3^{e_1}$ is odd. This toggles the bit of value $2048$ in each row
index. Write $I(i,\beta,e)$ for these rows and $s=w\bmod2$. Now the
finite input is a positive integer vector $X$ satisfying at every row
$$
 \sum_{\beta=0}^1
 \left(z^s X_{I(i,\beta,0)}+z^{2-s} X_{I(i,\beta,1)}\right)^{11}
 <(V_2 X_i)^{11}.
 \tag{5}
$$

### Exact finite comparisons

For (4) take $(m,q,A,D,N)=(4,7,147,100,568946523)$.
For (5) take $(m,q,A,D,N)=(2,11,839,500,381953330)$.
Let $Q_j=A^jD^{m-j}$. The integer checks in the two enumerations are
$$
 \sum_{\beta}
 \left[10^8\left(Q_s X_{I(i,\beta,0)}
                 +Q_{m-s} X_{I(i,\beta,1)}\right)\right]^q
 <\left[N D^m X_i\right]^q .
 \tag{6}
$$
For (4) check one sum of four lifts for each value of $\kappa$
on all $5{,}658{,}372$ rows. For (5) check the two lifts together on
all $8{,}388{,}608$ rows. Dividing by $(10^8D^m)^q$ gives precisely
(4) and (5).

To reproduce the vector search, start with all entries one. Update
each entry simultaneously to the $q$th root of the corresponding
left side of (4) or (5) with the current entries, taking the larger
root in (4). Normalize the new vector by the maximum ratio of an
updated entry to its old value. Use $160$ steps for (4) and
$300$ steps for (5). Round each final entry times
$10^{12}$ to the nearest integer, with minimum one. The finite
results used are the strict integer comparisons (6). No estimate
on convergence or floating point error enters them.

### Induction and removal of the weights

Put $\Lambda=U$ for (4) and $\Lambda=V_2$ for (5). In either case
the class norm at precision $n\ge b$ is at most
$$
 C_0\Lambda^{n-b}X_i
$$
uniformly in the full exponents and, for four points, the plane.
At $n=b$ the low offsets specify at most one tuple, and
$G_b\le 2^b\xi^{mb}$. Choose $C_0$ accordingly using $\min X>0$.
For the induction step first take the norm on one lift. The triangle
inequality in (1) and injectivity in (2) bound it by
$$
 C_0\Lambda^{n-1-b}
   \left(\xi^s X_{I(i,\beta,0)}+\xi^{m-s} X_{I(i,\beta,1)}\right).
$$
The lifts partition the offsets, so their $q$th powers add. Applying
(4) or (5) proves the induction.

Set all full exponents to zero. For four points use
$(d_1,d_2,d_3)=(h_1,h_2,h_1+h_2)$, which parametrizes one plane (3)
bijectively. For pairs use $d_1=h_1$. Add the $q$th powers over the
finitely many original low classes, retaining each class even when
several have the same representative. The full weighted norm is
$O(\Lambda^B)$, enlarging the constant for $B<b$. Translating
$\mathcal A$ preserves the counts, so take $J_B=k$ on the set.
Every counted base contributes $\xi^{mk}$ to its weighted sum.
Dividing by this factor proves both lemmas.

## From a common schedule to one limiting family

For integer $K,m\ge1$ and $\delta_0>0$, let $I(K,\delta_0,m)$ be
the largest number of **distinct endpoints** at time $Km$ from
$1\le x\le2^m$, maximizing over one common correction schedule of
cost at most $\delta_0m$. Only paths staying positive count. Define
$$
 \alpha=\inf_{K,\delta_0}\limsup_{m\to\infty}
                      m^{-1}\log I(K,\delta_0,m).
$$
We will prove
$$
                         \alpha\le a.                            \tag{E}
$$


**One family for both counts.** A common continuation cannot separate
equal states. Consequently $I$ is nonincreasing in $K$ and nondecreasing
in $\delta_0$. Take $K\to\infty$, $\delta_0\downarrow0$, choosing $m$
after the parameters to approach the limiting exponent. Retain one
start per endpoint. If $\alpha>a$, fix $0<\nu<1$ and $H>0$ and put
$m'=\lceil(1-\nu)m\rceil$. Choose $K',\delta'$ with
$(1-\nu)\limsup_l l^{-1}\log I(K',\delta',l)<\alpha$.
Paths at height at most $2^{m'}$ at any date $r\le Hm$ have distinct
images $K'm'$ steps later and the intervening common schedule costs
at most $\delta'm'$ eventually. Their total number over all those
dates is at most $(Hm+1)I(K',\delta',m')$, exponentially negligible.

At the remaining heights each relative error in replacing a step by
its linear part is at most $O(2^{\delta_0m-m'})$. Thus on each fixed
compact interval the piecewise linear interpolation through
$(i/m,m^{-1}\log y_i-1)$ has slopes between $-1-o(1)$ and
$\log 3-1+o(1)$. Its initial height lies between $-\nu$ and zero.
For each fixed $H,\nu$ the interpolants on $[0,H]$ have a finite
uniform cover of radius $\nu$ independent of large $m$, by boundedness
and the common Lipschitz bound. Retain a largest part. Increase $H$
and decrease $\nu$ sufficiently slowly that the log of the covering
number is $o(m)$ and the deleted proportion tends to zero. Compactness
on successive bounded intervals now gives a subsequence with a
common limiting profile $F$, nonnegative with $F(0)=0$. The retained
family still has exponent $\alpha$.

Let $J_r$ count the odd departures before $r$ and put
$L_r=3^{J_r}2^{-r}$ and $W_r=y_r/L_r$. The relative error estimate
gives $\log L_r=mF(r/m)+o(m)$ uniformly on compact time intervals.
Since $F\ge0$ and $|c_i|\le 2^{o(m)}$, summing the normalized
increments below gives $W_r=x+O(2^{o(m)})$ there.

## Two matchings on the same family

All logarithms are binary. Put
$$
 \begin{aligned}
 &\lambda=\log 3,\quad \beta=\lambda-1,\quad p=1/\lambda,\quad
 h=H_2(p),\quad J=-\log(1-p),\\
 &U=5.68946523,\quad V_2=3.81953330,\quad
 R=\log U,\quad l=4\log(147/100),\quad C=R-pl,\\
 &f=\tfrac12\log V_2,\quad d=p\log(839/500),\quad
 \gamma=(f-d)/(6/11),\quad \kappa=d-5\gamma/11,\\
 &\sigma=7(h+C)/16,\quad \tau=\sigma-R/4,\quad
 \chi=(J-h)/2,\quad \Delta=J/2-R/4,\quad w=(3h-pl)/4.
 \end{aligned}
$$
Here $H_2$ is binary entropy. We prove the three bounds
$$
 \begin{aligned}
 \alpha&\le\gamma-\kappa D,\\
 \alpha&\le\sigma+\tau D-\chi L+\mathcal E,\\
 \alpha&\le\sigma+\tau D-\Delta D/2+wL+\mathcal E
                    \qquad (L<0.04).
 \end{aligned}                                                    \tag{M1}
$$
The last two use the same early and late gains $D,L$. The error
$\mathcal E$ tends to zero in the order specified below. We work
under the contradiction assumption $\alpha>a=0.90679804$.

### The family and its symbols

Assume a family of $2^{(\alpha+o(1))m}$ positive integer paths
$y_{r+1}=T(y_r)+c_r$, with distinct final states at a common date
and one correction schedule of cost $\sum_r\log(1+|c_r|)=o(m)$.
Here $T(y)=(3^e y+e)/2$ for
$e=y\bmod 2$, and $1\le x=y_0\le 2^m$. In particular the starts
are distinct. The paths are available on every fixed bounded interval
of scaled time $r/m$ for large $m$. Write
$$
 J_r=\sum_{s<r}(y_s\bmod 2),\qquad
 L_r=3^{J_r}2^{-r},\qquad W_r=y_r/L_r .
$$
Use the common profile estimates, locally uniform over all members,
$$
 \log L_r=m F(r/m)+o(m),\qquad W_r=x+O(2^{o(m)}),\qquad
 W_{r+1}-W_r=\frac{(y_r\bmod 2)/2+c_r}{L_{r+1}} .
$$
Here $F(0)=0$, $F\ge0$ and
$-s\le F(t+s)-F(t)\le\beta s$ for $s\ge0$. Put
$$
 g(t)=\inf_{v\ge t}F(v),\qquad
 H(t)=|\{v\in[0,t]:F(v)=g(v)\}|,
$$
with length measure. The function $g$ is nondecreasing and
$\beta$-Lipschitz, by shifting the variable in the infimum. It is
locally constant wherever $F>g$, since deleting a short interval
strictly above the infimum does not change it.

Start at $t_1=0$. A window has length $b_i>0$, end $u_i=t_i+b_i$
and gain $d_i=g(u_i)-g(t_i)$. For tolerance $\epsilon>0$ choose
$t_{i+1}$ to be the first $t\ge u_i$ with $F(t)-g(t)\le\epsilon$.
Such times exist by the infimum at $u_i$ and continuity. No open
gap $(u_i,t_{i+1})$ contributes contact length or gain. Thus
$g(t_{i+1})=g(u_i)$ and $0\le d_i\le\beta b_i$.

Use any fixed finite collection of these windows. The last observation
may be just a residue, with a specified positive width. Put
$r_i=\lfloor mt_i\rfloor$, $B_i=\lfloor mb_i\rfloor$. Freeze
$J_{r_i}$ and $J_{r_i+B_i}$ throughout the family, together with the
counts $J_{s+1}$ after nonzero corrections in the observed time range.
For $q=o(m)$ corrections on this compact interval, the nondecreasing
list of those counts has at most $\binom{O(m)+q}{q}=2^{o(m)}$
possibilities. The fixed number of boundary counts costs $O(\log m)$
bits. Keep a largest part.
A fixed finite number of observation schedules may be frozen at once.
Write $k_i=J_{r_i+B_i}-J_{r_i}$. Then
$$
 k_i/m\ge p(b_i+d_i-\epsilon)+o(1)                              \tag{M2}
$$
by the log multiplier estimate. For the last residue we may replace
$d_i$ by zero in this lower bound.

Use the symbol
$$
 S_i=\left(y_{r_i}\bmod 2^{B_i},\quad
 \left\lfloor2^{mg(u_i)}(W_{r_i+B_i}-W_{r_i})\right\rfloor\right)
 \in(\mathbb Z/2^{B_i}\mathbb Z)\times\mathbb Z
$$
at each ordinary window. Keep only its first entry at a residue-only
observation. Each starting residue determines the parity word by
successive lifting with the fixed corrections. Thus it determines
the second entry by the increment formula and the fixed starting count.

Let $\mathcal S_i$ be the alphabet of realized symbols. Let $P_i(z)$
count bases $s$ with $s,s+z\in\mathcal S_i$ and $Q_i(z,z')$ count
bases with $s,s+z,s+z',s+z+z'\in\mathcal S_i$. All norms use counting
measure. The residue projection is injective on the alphabet. Grouping
shifts by their residue projections, the sum of the counts in each
group is at most the corresponding residue count. Indeed a residue
base and the projected shifts specify all corners, hence all full
shifts if the corners occur. Grouping can only increase the power
sums. The common translation proved above puts the residues inside the
ordinary parity class with $k_i$ ones, preserving shifts. Explicitly,
the translation adds
$$
 \sum_{r_i\le s<r_i+B_i}2^{s+1-r_i}3^{J_{r_i}-J_{s+1}}c_s
 \pmod {2^{B_i}},
$$
with odd denominators interpreted by inversion. The two local pressure
estimates bound the residue norms by constant multiples of
$V_2^{B_i}(839/500)^{-2k_i}$ and $U^{B_i}(147/100)^{-4k_i}$.
Hence (M2) gives
$$
 \begin{aligned}
 \tfrac1{2m}\log\|P_i\|_{11}
     &\le (f-d)b_i-d d_i+O(\epsilon)+o(1),\\
 \tfrac1m\log\|Q_i\|_7
     &\le C b_i-pl d_i+O(\epsilon)+o(1).
 \end{aligned}                                                   \tag{M3}
$$
For a group of windows we can enlarge the alphabet to
the product of the individual alphabets. Both counts then factor,
as do their norms.

The parity word is a bijective encoding of the residue since on
either parity the next state ranges bijectively over the remaining
bits. The entropy tangent at $p$ and (M2) give
$$
 \frac1m\log|\mathcal S_i|
 \le \frac1m\log\binom{B_i}{k_i}
 \le h b_i-(J-h)d_i+O(\epsilon)+o(1).                           \tag{M4}
$$
Here $pH_2'(p)=h-J<0$. The zero-gain version applies to the last
residue.

### Separation and completion

We give the variable-length form of the argument in
[[theory/g2_divergence/L13799_occupation_at_future_minima/_proof|L13799, Sections 3 to 6]].
Take a difference of two members or the difference of two such
differences. Apply this signed combination to $y_{r_i}$ to obtain
an integer $U_i$, to $W_{r_i}$ to obtain $X_i=U_i/L_{r_i}$, and
to the second entries to obtain $\widehat V_i$. Repeated members are allowed.
For any later observation $j$,
$$
 \begin{aligned}
 |X_j-X_i|&\le 2^{-mg(t_i)+o(m)},\\
 \widehat V_i&=2^{mg(u_i)}(X_{i+1}-X_i)+O(2^{o(m)}),\\
 |X_j-X_i|&\le 2^{-mg(u_i)+o(m)}\qquad(\widehat V_i=0).
 \end{aligned}                                                   \tag{M5}
$$
Indeed the first estimate sums the increments from $r_i$ onward,
using $|c_r|\le2^{o(m)}$. After $r_i+B_i$ the same argument uses
$g(u_i)$, up to rounding of the time by $O(1/m)$. Subtract this
remaining sum and allow bounded rounding of each second entry.
The same argument applies when the next observation is a residue only.

Suppose the signed symbols vanish on a nonempty set $O$ of observations
with last index $j$. A residue-only observation in $O$ must be last.
If the expression
$$
  1+g(t_j)-\sum_{i\in O} b_i
     -\sum_{\substack{i\in O\\ i<j}}d_i+|O|\epsilon               \tag{M6}
$$
is strictly negative, then for all sufficiently large $m$ each such
combination has $U_i=0$ for some $i\in O$. The gain at $j$ is excluded.

To prove this, suppose all these coordinates are nonzero on a
subsequence. Use coordinate forms at two and three, and consecutive
differences in observed order followed by the last coordinate at
infinity. The forms at each place are independent. The finite
place product for $X_i$ is at most $2^{-r_i-B_i}3^{J_{r_i}}$
because $2^{B_i}\mid U_i$. At infinity use the last bound of (M5)
for every difference and $|X_j|\le2^{m+o(m)}$. The log product
divided by $m$ is at most
$$
 1+\sum_{i\in O}(F(t_i)-b_i)
      -\sum_{\substack{i\in O\\i<j}}g(u_i)+o(1),
$$
which is bounded by (M6) plus $o(1)$.

Clearing a common power of three preserves the product and leaves
an integer vector of height at most $2^{O(m)}$. At fixed windows,
dimension and negative margin, the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|rational Subspace Theorem]]
therefore gives a fixed nontrivial rational relation on a further
subsequence in dimension at least two. We spell out the reduction
in dimension, since some coefficients may vanish.

Each surviving coordinate represents a consecutive group of observed
indices. It is the last coordinate of that group. Its bound at two
is unchanged, and its absolute value at three is at most a bounded
factor times $3^{J_{r_\iota}}$ for the first index $\iota$ of its group.
Initially all groups are singletons. Take the last participant of the
relation and its immediate surviving predecessor $i$. Such a predecessor
exists by nonvanishing. All earlier participants have ternary bounds
at most that of $i$ up to bounded factors. Solve for the last participant
to give it this same bound, delete $i$ and merge the two groups.
This works even when $i$ has zero coefficient.

If $\iota$ began the last participant's group before merging, the increase
in the normalized log product bound is at most
$$
 t_i+b_i+g(u_i)-\lambda J_{r_\iota}/m+o(1)\le o(1).
$$
Indeed the old ternary cost of the predecessor is retained in place
of that of the participant. The binary bound at $i$ and its outgoing
real difference disappear. Any preceding real difference still has
the bound in (M5) for its own starting index. Finally $t_\iota\ge u_i$
and $\lambda J_{r_\iota}/m=t_\iota+F(t_\iota)+o(1)\ge u_i+g(u_i)+o(1)$.
This compares upper bounds
even if a real form vanishes. Repeating in the smaller dimensions
contradicts the product formula in dimension one, since a nonzero
integer has product of absolute values at these three places at least
one. This proves the assertion for all signed combinations by the
subsequence argument.

A zero at a later observation gives $|U_i|\le2^{\epsilon m+o(m)}$
at every earlier observation by (M5). Divisibility then forces zero
at an earlier observed residue of width greater than $\epsilon$.
Forward from a zero $U_i=0$ with $\widehat V_i=0$, the estimate at $j>i$
is
$$
 |U_j|\le 2^{m(g(t_j)-g(u_i)+\epsilon)+o(m)}.                  \tag{M7}
$$
Without $\widehat V_i=0$ use $g(t_i)$ in place of $g(u_i)$.

For each projection below compare two realized differences agreeing
on it, fixing one as reference. Whenever all required $U_i$ are at
most $2^{\epsilon m+o(m)}$ in absolute value, the corresponding
residue discrepancies have at most that many choices up to a bounded
factor per site. Given adjacent integers $U_i,U_{i+1}$ the middle
line of (M5) leaves at most $2^{o(m)}$ choices for $\widehat V_i$. Thus for
$n$ windows the number of possible completions is at most
$2^{(O(n\epsilon)+o(1))m}$, provided the next integer is controlled
also for the last required increment. For members with equal projected
symbols, just one actual zero leaves at most $2^{o(m)}$ possible
starts relative to a fixed member, by $W_{r_i}=x+O(2^{o(m)})$.

### Pair estimate before the late observations

We first show on this profile that
$$
 \alpha\le\gamma-\kappa g(v)\qquad\text{whenever }H(v)<11/6.     \tag{M8}
$$
We use the graph inequality of L13799 (3). In a finite simple
bipartite graph let $P_L,P_R$ count ordered vertex pairs on each
side having a common neighbor, including diagonal pairs. Count a
pair once regardless of the number of witnesses. Then the square
of the edge count is at most $P_LP_R$. For a left vertex of positive
degree the size of the union of its neighbors' neighborhoods is at
least their average degree. Thus $P_L$ bounds the sum over edges
$uv$ of $\deg(v)/\deg(u)$ for $u$ on the left. Reverse the ratio
for $P_R$ and apply Cauchy-Schwarz.

Take a large integer $k$, $b=k^{-2}$, $\epsilon=b^3$ and equal
lengths $b$. Write $\rho=6/11$, $\omega=5/11$. Stop at the first
positive multiple $n$ of $22k$ with
$$
 \rho nb\ge1+\omega D_f+k^{-1/2},\qquad
 D_f=\sum_{i=1}^n d_i=g(t_{n+1}).
$$
Since $D_f\le\beta nb$ and $\rho>\omega\beta$, this occurs with
$nb=O(1)$. The overshoot is $O(kb)$ by monotonicity of $D_f$.
Append a residue of width $b$ at $t_{n+1}$. Fix that residue and
the first symbol of every block of $22k$ windows, losing
$O((1+n/(22k))b)m=O(m/k)$ bits.

Color windows alternately within each block. Orient each block to
put its larger gain on the side with smaller accumulated gain.
The imbalance is at most the largest block gain, $O(kb)$. On each
side sort by decreasing gain, batch by elevens, and form eleven
lists by rank within the batches. The sums of first and last ranks
differ by at most the largest individual gain, by telescoping across
batches. Thus retaining one whole side and one opposite list keeps
$\rho n$ windows and omits gain at most $\omega D_f+O(kb)$.

For this projection include all fixed symbols and the final residue.
Then (M6) is at most
$1-\rho nb+\omega D_f+O(kb+n\epsilon)<0$. Starting from the
resulting zero, all earlier observed sites vanish. Each forward
step between observed sites skips at most one window by alternation
and the fixed first positions. Formula (M7) costs at most
$\beta b+\epsilon<b$ in the exponent, so all observed sites vanish.
Backward completion from the final zero costs
$2^{(O(n\epsilon)+o(1))m}$.

Join the two side vectors of each member by an edge. This graph is
simple since equal vectors force $U_1=0$ and $r_1=0$. For a left
vertex pair with a common neighbor the realized difference $z$ has
zero right side. Any one left list therefore determines $z$ up to
the completion cost. Bound the count at fixed $z$ by the product
of $P_i(z_i)$ over left windows. Apply Hölder over the eleven lists
in the sum over realized $z$. In each eleventh power sum project
to the corresponding list, pay the completion cost and sum freely
over that list. This gives
$$
 P_L\le 2^{(O(n\epsilon)+o(1))m}
                \prod_{i\ {\rm left}}\|P_i\|_{11}.
$$
Use the same argument on the right and apply the graph inequality.
Restoring the fixed bits, (M3) gives after $m\to\infty$
$$
 \alpha\le nb(f-d)-d D_f+O(k^{-1}+n\epsilon)
         \le\gamma-\kappa D_f+O(k^{-1/2}).
$$
Throughout the windows $F-g\le\epsilon+\beta b$. If $t_{n+1}\le v$
along a sequence $k\to\infty$, the sets in $[0,v]$ with
$F-g\le\epsilon+\beta b$ would have length at least $nb\ge11/6$.
Continuity of measure from above gives $H(v)\ge11/6$. Therefore
$D_f\ge g(v)$ eventually for each $v$ in (M8). Since $\kappa>0$,
letting $k$ grow proves (M8).

### A single choice of early and late windows

Take a new large integer $k$, then $\epsilon>0$ sufficiently small
at fixed $k$. Choose $14k$ early windows with $b_i+d_i=c/k$,
then seven late windows of length $b_i=c$, for
$1/8\le c\le1.032/8$. Let $D,L$ be the sums of gains on the early
and late windows respectively. At the first late start $v$ we have
$D=g(v)$ and $H(v)\le14c<11/6$. By (M8),
$$
 \alpha\le\gamma-\kappa D,\qquad
 D\le(\gamma-a)/\kappa<0.030 .
$$
For each early window the end $u_i$ solves
$u_i+g(u_i)=t_i+g(t_i)+c/k$. Thus the end is unique and
nondecreasing with the start and $c$. The first acceptable next start
is also nondecreasing with the end, so $D$ is nondecreasing in $c$.

On a mesh from $1/8$ to $1.032/8$ of maximum spacing $\epsilon$ take
the first $c$ satisfying $8c>1+D+100k\epsilon$. The upper endpoint
works for small enough $\epsilon$, and the lower one fails. If $c_-$
is the preceding mesh point, monotonicity gives
$8c-1-D(c)\le 8c_- -1-D(c_-)+8(c-c_-)$.
Using failure at $c_-$ and success at $c$ gives
$$
 100k\epsilon<8c-1-D\le (100k+8)\epsilon .                     \tag{M9}
$$
Append the residue $G$ of width $L+2/k$ at the next start after
the late windows. Color the early windows alternately, naming the
side with greater or equal gain $A$ and the other $B$. Write
$D_A\ge D/2$ for the gain on $A$. Partition each side into seven
bundles of $k$ windows each. Each of the seven late windows forms a
bundle by itself. Denote their group by $Z$. Fix the low
$\lfloor 2m/k\rfloor$ bits at the first late start across the
family, losing at most $2m/k$ bits. Use this family for both counts.

We need three projections of realized differences. In each case
the completion factor is at most
$\mathcal B=2^{(O_k(\epsilon)+o_m(1))m}$. We apply (M6) to the
difference from a reference completion. The allowance $100k\epsilon$
in (M9) covers all start errors.

1. **One early side and one opposite bundle determine both early
   sides.** Their total length plus gain is $8c$. For the last
   observed early window $j$, $g(t_j)+d_j\le D$. Hence (M6) is at
   most $1+D-8c+|O|\epsilon$. Propagate from the resulting zero
   along observed early sites. At most one early window is skipped,
   of gain at most $\beta c/(k\lambda)$ since $d_i\le\beta b_i$
   and $b_i+d_i=c/k$. This is less than the minimum early length
   $c/(k\lambda)$. Formula (M7) and divisibility force each next
   zero, including at the first late start by its fixed bits.
   Backward completion from there includes the last early increment.

2. **All of $Z$ and one early bundle determine the early sides and
   $G$.** The observed late gains before the last late start cancel
   in (M6), giving at most $1+D-8c+|O|\epsilon$. A zero before
   $Z$ reaches the first late start since $D+\epsilon<c$. A late
   zero reaches it backwards. Propagate through consecutive late
   observations by (M7). The last late increment gives
   $|U_G|\le2^{\epsilon m+o(m)}$ by (M7), since the gap after that
   window has zero gain. Relative to the reference, the difference
   at $G$ has at most $1+2\cdot2^{\epsilon m+o(m)}$ possible
   residues, without observing $G$.

3. **For $L<0.04$, observe $G$, one early side and one bundle of
   the other early side or of $Z$.** This determines every symbol
   difference. At the start of $G$ we have $g=D+L$. Formula (M6) is
   at most $1+D+L-8c-(L+2/k)+|O|\epsilon$. If a late bundle is
   observed, it vanishes backwards from a later zero or forwards
   from an earlier one since $D+L+\epsilon<c$. The remaining gain
   is at most $L$, so $U_G=0$ by (M7) and divisibility. Without
   a late observation, either $U_G$ is already zero or we propagate
   along the alternating early side as in the first projection.
   From the last observed early zero the omitted gain is at most
   $L+c/k$, again forcing $U_G=0$. Backward completion now covers
   every ordinary window, including the last late increment.

### Counting both matchings

For the first count retain one member per $(A,B)$ and match on $Z$.
For the second, when $L<0.04$, retain one per $(B,Z,G)$ and match
on $(A,G)$. Equal retained coordinates force some actual zero by
the first and third projections respectively. Thus each selection
costs at most $o(m)$ bits and both have size
$N\ge2^{(\alpha-2/k-o(1))m}$. The representatives may differ.
Let $\mathcal A,\mathcal Z,\mathcal G$ denote the product alphabets
on $A,Z,G$. By Cauchy-Schwarz the ordered matched pair count $P$
in the respective cases satisfies
$$
 P\ge N^2/|\mathcal Z|,\qquad
 P\ge N^2/(|\mathcal A||\mathcal G|).                            \tag{M10}
$$

Fix the shift $z$ from first member to partner on $(A,B)$ or
$(B,Z)$ respectively. The partner is unique given the first member
and $z$, since in the second count the partner has the same $G$.
Use only first members with such a partner at the fixed shift.
Represent each by an edge from $A$ to $B$ or from $(B,G)$ to $Z$,
respectively. The selections make each graph simple.

For ordered vertex pairs on either side sharing a neighbor, let $z'$
be the shift between the vertices. Witnessing edges give a realized
difference with zero opposite side. In the first graph any one bundle
of $z'$ on the chosen side determines that side's full shift to
factor $\mathcal B$ by projection 1. In the second graph the two
directions have different costs.

* On $(B,G)$ the common neighbor gives zero $Z$ difference. One
  $B$ bundle determines the shifts on $B,G$ by projection 2.
  Allow $|\mathcal G|$ choices for the initial $G$ value once.
* On $Z$ the common neighbor gives zero differences on $B,G$.
  One $Z$ bundle determines the $Z$ shift by projection 3.

Write $Q_I$ for the product of $Q_i$ on a bundle $I$. For fixed
$z,z'$ the two vertices and their partners give four corners in
each main bundle with these shifts, so the count of vertex pairs
is at most the product of $Q_I(z_I,z'_I)$ on that side, times the
initial $G$ factor when applicable. No choice of witnessing neighbor
needs to be counted. If $P_{\rm side}(z)$ counts those ordered pairs,
Hölder over the seven bundles and the stated projection bounds give
$$
 P_{\rm side}(z)\le T_{\rm side}\mathcal B
   \prod_{I\ {\rm on\ side}}
   \left(\sum_v Q_I(z_I,v)^7\right)^{1/7},
$$
where $T_{\rm side}=|\mathcal G|$ only on the second graph's
$(B,G)$ side and is one otherwise. Indeed, in each seventh power
sum at most $\mathcal B$ realized shifts have a given projection.

Apply the graph inequality and sum the resulting edge bound over
realized $z$. Any one of the fourteen main bundles determines $z$
to factor $\mathcal B$, by projection 2 with zero $Z$ shift in
the first graph, or projection 3 with zero $A,G$ shifts in the
second. Hölder with fourteen factors therefore gives
$$
 P\le (T_{\rm left}T_{\rm right})^{1/2}\mathcal B^2
       \prod_I\left(\sum_{u,v} Q_I(u,v)^7\right)^{1/14}
   =(T_{\rm left}T_{\rm right})^{1/2}\mathcal B^2
       \prod_{i\ {\rm main}}\|Q_i\|_7^{1/2}.                    \tag{M11}
$$
Here the main windows are $A,B$ in the first count and $B,Z$ in
the second. In particular the second upper bound pays exactly one
factor $|\mathcal G|^{1/2}$ for the initial residue.

### Exponents

Write $\mathcal E=O(1/k)+O_k(\epsilon)+o_m(1)$, allowing different
constants at each occurrence. Formula (M4) gives normalized log
alphabet bounds of $7hc-(J-h)L$ for $Z$, $7hc-JD_A$ for $A$ and
$hL$ for $G$, up to $\mathcal E$. By (M3) the sums of normalized
log seventh norms on the main windows are bounded respectively by
$$
 14cC-RD+\mathcal E,\qquad
 14cC-R(D-D_A)-plL+\mathcal E .
$$
Indeed each early window contributes at most $Cc/k-Rd_i$ before
errors. Combining (M10) and (M11) gives
$$
 \begin{aligned}
 \alpha&\le\tfrac12(7hc-(J-h)L)+\tfrac14(14cC-RD)+\mathcal E,\\
 \alpha&\le\tfrac12(7hc-JD_A)+\tfrac34 hL
          +\tfrac14(14cC-R(D-D_A)-plL)+\mathcal E
                   \qquad (L<0.04).
 \end{aligned}
$$
The coefficient $3/4$ includes both appearances of $G$, in the
matched alphabet and in the graph. Substituting (M9) gives (M1),
using $-\Delta D_A\le-\Delta D/2$.

For clarity, the numerical comparisons needed to combine the bounds
are
$$
 \begin{gathered}
 \kappa,\chi,\Delta,w>0,\quad (\gamma-a)/\kappa<0.030,\quad
 \sigma+0.030\tau-0.04\chi<0.9067,\\
 t=\tau-\frac{\Delta\chi}{2(\chi+w)}>0,\qquad
 0.9067980383<\frac{\kappa\sigma+t\gamma}{\kappa+t}
              <0.9067980384 .
 \end{gathered}
$$
They follow by rational interval arithmetic. The evidence uses outward rounding after the tail estimate. For each logarithm
write the argument as $2^s q$ with $1\le q\le2$. Use
$s+\ln(q)/\ln(2)$, enclosing each natural logarithm by
$2\sum_{j=0}^{29}z^{2j+1}/(2j+1)$ with $z=(q-1)/(q+1)$ and
adding between zero and $2(1/3)^{61}/(61(1-1/9))$ for the tail.
For logarithms of interval arguments use the two endpoints.

If $L\ge0.04$ the first matching contradicts $\alpha>a$ for small
errors. Otherwise combine the two matching bounds with respective
weights $w/(\chi+w)$ and $\chi/(\chi+w)$ before taking limits.
This gives $\alpha\le\sigma+tD+\mathcal E$. Eliminate $D$ using
the first line of (M1). Let $m\to\infty$, then $\epsilon\downarrow0$
at fixed $k$, then $k\to\infty$. No convergence of $D,L$ is required.
The result $\alpha\le(\kappa\sigma+t\gamma)/(\kappa+t)<a$ is
the required contradiction.

## Counting starts, including those that merge

Fix $u,\epsilon$ as in (D). Choose an integer $B$ large and
$\omega>0$ small with $1/B+3\omega<\epsilon$. By (E) choose
fixed $K,\delta_0$ with
$I(K,\delta_0,l)\le 2^{(a+\omega)l}$ for all sufficiently large $l$.
Now choose
$$
 0<\eta<\min(\omega,u/2,\delta_0u/2),\qquad
 BK H_2(\eta/(BK))+6\eta<\omega.
$$
This order reserves room for the union over correction schedules.

On $2^{m-1}\le x<2^m$ fix a common schedule of $BKm$ steps costing
at most $\eta m$. Count starts staying at or above $x^u$ throughout.
Write $H_j=\min_{0\le i\le jKm}\log y_i$ for $0\le j\le B$.
Some $j<B$ satisfies $H_j-H_{j+1}\le m/B$, since all the decreases
sum to at most $m$. Choose $r\le jKm$ attaining $H_j$,
$l=\lceil H_j\rceil$, and $s=r+Kl\le(j+1)Km$.
Then $u(m-1)\le l\le m$, $y_r\le2^l$ and all heights through $s$
are at least $2^{l-1-m/B}$. The schedule on $r\le i<s$
costs at most $\delta_0l$ for large $m$. Group by $j,r,l,J_s$
at polynomial cost in $m$. There are at most $2^{(a+\omega)l}$
possible $y_s$ in a group.

The sum of absolute relative perturbations to the linear parts is
$O_{B,K}(m2^{\eta m-u(m-1)})=o(1)$, so
$L_i=(1+o(1))y_i/x$ uniformly. The normalized increment formula
and the lower bound on the heights through $s$ give
$$
       |y_s/L_s-x|\ll_{B,K}m2^{m-l+m/B+\eta m}.
$$
For a fixed endpoint the center is fixed since $J_s$ is known.
The interval bounds the number of integer starts even when paths
merge. The exponent of the count per input bit is thus at most
$$
  1-(1-a)u+\omega+1/B+\eta+o(1).
$$

A schedule of this cost has at most $\eta m$ nonzero positions.
Their supports cost at most $BKm H_2(\eta/(BK))$ bits. For each
nonzero value encode its sign, binary length in unary with a
terminator, and magnitude without the leading one. This costs at
most $6\log(1+|c_i|)$ bits. Thus the union costs at most
$(\omega+o(1))m$ bits. Every adaptive realization appears in
this union, so the total exponent is at most
$1-(1-a)u+1/B+3\omega+o(1)$.

Set $A=2BK$ and $\delta=\eta$. For large $m$ the required horizon
contains these $BKm$ steps and the budget on the full path implies
the prefix budget used here. Summing the shell bounds geometrically
proves (D).
