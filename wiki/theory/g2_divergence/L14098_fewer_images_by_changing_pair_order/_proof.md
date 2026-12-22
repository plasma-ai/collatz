---
name: theory/g2_divergence/L14098_fewer_images_by_changing_pair_order/_proof
desc: |
  Use different moments before and after a contact.
  Two matchings charge the gain in different parts of the path.
tags: []
sources: []
created: 2026-12-18T04:50:07Z
updated: 2026-12-18T04:50:07Z
---

# theory/g2_divergence/L14098_fewer_images_by_changing_pair_order/_proof

[[theory/g2_divergence/L14098_fewer_images_by_changing_pair_order/_index|..]]

***

We use the notation of the [[theory/g2_divergence/L14098_fewer_images_by_changing_pair_order/_index|statement]].
All logarithms are binary unless written $\ln$.
In [[theory/g2_divergence/L13886_descent_with_adaptive_corrections/_proof|L13886]]
the pair count bounds the gain of the path up to a chosen contact.
The order with the better gain penalty need only be used up to
that point. A smaller constant for the remaining windows then
improves the result. The four-point count will use a separate
choice of windows on the same profile.

## 1. Three local estimates

Let $\mathcal A\subset\mathbb Z/2^l\mathbb Z$ have a translate
whose members all have $j$ odd departures in $l$ steps under $T$.
Let $q_2(d)$ count $x$ with $x,x+d\in\mathcal A$, and $q_4(d,e)$
count $x$ with $x,x+d,x+e,x+d+e\in\mathcal A$. For the parameters
in the table the counting-measure bounds are
$$
       \|q_r\|_q\ll V^l z^{-rj}.                              \tag{1}
$$

| Points $r$ | Order $q$ | Tilt $z$ | Cap $V$ | Initial bits $b$ |
| ---: | ---: | ---: | ---: | ---: |
| 2 | 10 | $861/500$ | $3.97089988$ | 13 |
| 2 | 11 | $839/500$ | $3.81937414$ | 12 |
| 4 | 6 | $38/25$ | $6.37675795$ | 5 |

Here is the substitution in the local induction of L13886 (1)
to (6). At precision $b$ put $M=2^b$, with exponent period $M/2$
modulo $2M$. For pairs keep every label $(h,w)$ of the exponent
and the offset, reduced modulo $M/2,M$ respectively. For each
lift $w'=w$ or $w+M$ and parity $e$ the child is
$$
 f=(w'+e)\bmod2,\qquad h'=h+f-e,\qquad
 \left(h',\frac{3^f w'+f-3^{h'}e}{2}\right).
$$
Reduce the power modulo $2M$ before halving. The two lifts thus
toggle the high bit of each child offset. The weights for $e=0,1$
are $(1,z^2)$ at even $w$ and $(z,z)$ at odd $w$.

For four points retain exactly the labels, changes of root
and two lift classes of L13886 (4). These are independent of
the norm order. As there, first choose the representative of
the low class. Write $s_i$ for the number of odd arguments in
row $i$ on branch zero, so the other branch has $r-s_i$.
Write $I(i,\beta,e)$ for the child row on lift $\beta$ and
branch $e$. For $z=A'/D'$, $V=N'/10^8$, put
$Q_s=(A')^s(D')^{r-s}$. The
[[theory/g2_divergence/L14098_fewer_images_by_changing_pair_order/evidence/_index|integer checks]]
give positive vectors $X$ with
$$
 \sum_\beta
 \left[10^8\left(Q_{s_i} X_{I(i,\beta,0)}
           +Q_{r-s_i} X_{I(i,\beta,1)}\right)\right]^q
 <\left[N'(D')^r X_i\right]^q .                              \tag{2}
$$
For pairs the sum includes both lifts. For four points check
each class of four lifts separately. Dividing by
$(10^8(D')^r)^q$ gives the required weighted inequality.

In particular the induction starts from finitely many low
classes at $b$ with a finite constant since every entry is
positive. The injective branch maps in L13886 (2) and the
triangle inequality bound each lifted norm by the weighted
sum of its two child bounds. Summing $q$th powers over the
lifts and using (2) costs at most a factor $V$ in norm.
Sum over the original low classes as in L13886, retaining
their multiplicities. On the translated set each counted base
contributes weight $z^{rj}$. This proves (1), increasing the
constant for $l<b$. The common translation in L13886 applies
also to the corrected windows after the counts there are fixed.

## 2. Parameters and profile

Write $\lambda=\log 3$, $p=1/\lambda$ and $\beta=\lambda-1$.
Use subscripts $q$ on the pair tilts and caps in (1). Put
$$
 \begin{aligned}
 \rho_q&=(q+1)/(2q),\qquad \omega_q=1-\rho_q,\\
 e_q&=p\log z_q,\qquad f_q=\tfrac12\log V_q,\qquad
 \gamma_q=(f_q-e_q)/\rho_q,\\
 A&=\rho_{10}(\gamma_{10}-\gamma_{11}),\qquad
 B=e_{10}-\omega_{10}\gamma_{11}.
 \end{aligned}
$$
Then $A,B>0$ and $e_{11}>\omega_{11}\gamma_{11}$.
The evidence checks these inequalities and the scalar comparisons
below.

For the limiting height profile $F$ of L13886, put
$$
 g(t)=\inf_{w\ge t}F(w),\qquad H(t)=|\{w\in[0,t]:F(w)=g(w)\}|.
$$
The latter is length. The profile is nonnegative with $F(0)=0$,
and $-s\le F(t+s)-F(t)\le\beta s$ for $s\ge0$. Hence $g$ is
nondecreasing and $\beta$-Lipschitz and is locally constant off
the contact set. All uses of the separation estimate (M6) below
retain its finite-place rational Subspace Theorem input.

## 3. Changing the pair order at a contact

Suppose $\alpha\ge a_0=0.906311$. Use the single limiting family
of L13886 before (M1). Its extraction needs only $\alpha>0$.
Indeed for each $0<\nu<1$ we can choose $K',\delta'$ with
$$
 (1-\nu)\limsup_{l\to\infty}l^{-1}\log I(K',\delta',l)<\alpha
$$
by the infimum defining $\alpha$. Thus the deletion of low paths
and the compactness argument there give $2^{(\alpha+o(1))m}$ paths
with distinct endpoints, a common schedule of cost $o(m)$ and one
limiting profile $F$. We prove on this profile that
$$
 \alpha\le\gamma_{11}+A H(v)-B g(v)
                  \qquad\text{whenever }H(v)<20/11.              \tag{3}
$$

### Observations on the common family

Use the windows of L13886 (M2) to (M7). Start at $t_1=0$. For
width $b_i>0$ put $u_i=t_i+b_i$, $d_i=g(u_i)-g(t_i)$ and take
the first $t_{i+1}\ge u_i$ with $F(t_{i+1})-g(t_{i+1})\le\epsilon$.
No gap contributes gain or contact length, and $0\le d_i\le\beta b_i$.
At a final residue of width $b_j$ use $u_j=t_j$ and $d_j=0$
when accounting for gains.

Fix finitely many observations before sending $m$ to infinity.
Freeze the odd counts at the window boundaries and just after
each nonzero correction, at a cost of $o(m)$ bits as in (M2).
Use the symbol consisting of the starting residue and the rounded
increment of (M5), keeping only the residue at a final residue
observation. The starting residue determines the increment.
The common translation in L13886 puts the residues into one
parity class. Thus for the pair count $P_i(z)$ on the symbol
alphabet, the argument of (M3) gives, separately at $q=10,11$,
$$
 \frac1{2m}\log\|P_i\|_q
       \le (f_q-e_q)b_i-e_q d_i+O(\epsilon)+o_m(1).
$$
Indeed the count of odd departures divided by $m$ is at least
$p(b_i+d_i-\epsilon)+o_m(1)$ and the local bound uses $V_q$
per step and $z_q^{-2}$ per odd departure.

For a difference of two paths or a difference of two such
differences, let $U_i$ be the signed integer at the start of
window $i$. If the signed symbols vanish on a nonempty set $O$
with last index $j$, (M6) supplies $U_i=0$ at some $i\in O$ when
$$
            1+g(u_j)-\sum_{i\in O}(b_i+d_i)+|O|\epsilon<0 .
$$
Here $g(u_j)-d_j=g(t_j)$, also with the final residue convention.
The margin and all observation times are fixed in this application
of the separation argument.

### Choosing the orders

Fix $v$ as in (3). Take a large integer $k$, $b=k^{-2}$,
$\epsilon=b^3$ and all ordinary widths equal to $b$. At the
first start of each block take $q=10$ if that start is strictly
before $v$, and $q=11$ otherwise. Give all $2qk$ windows of the
block this order. Stop at the first block end for which
$$
           S=\sum_i(\rho_{q_i}b-\omega_{q_i}d_i)\ge1+k^{-1/2}.
$$
Each summand is at least $(6-5\beta)b/11>0$. Thus there are
$n=O(k^2)$ windows in $O(k)$ blocks, with
$S=1+k^{-1/2}+O(kb)$. At $t_{n+1}$ append a residue of width $b$.
Fix this residue and the first ordinary symbol of every block,
losing at most $O(m/k)+o(m)$ bits since a residue determines
the whole symbol.

Write $n_q,D_q$ for the number and total gain of windows of
order $q$. Color the windows alternately within each block.
For each order separately, orient each new block to put its
larger gain on the side of smaller accumulated gain. The
imbalance stays at most the largest block gain, at most
$22\beta kb$. Each side has $n_q/2$ windows of order $q$,
a multiple of $q$. On each side sort these windows by decreasing
gain, batch them in groups of $q$ and form $q$ lists by rank
within the batches. The first and last list totals differ by
at most $\beta b$, by telescoping the spreads across consecutive
batches. Hence each list has gain $D_q/(2q)+O(kb)$.

Keep a whole side and one opposite list of each order.
This keeps $\sum_q\rho_q n_q$ windows and omits gain at most
$\sum_q\omega_q D_q+O(kb)$. Include all fixed observations,
counting each site once. Since $g(t_{n+1})=\sum_q D_q$, the
expression in (M6) is at most
$$
             1-S+O(kb+n\epsilon)<0
$$
for large $k$. Between consecutive observed sites at most one
window is skipped, even across changes of orientation or order,
by the fixed first positions. From the supplied zero, (M7)
therefore costs at most $\beta b+\epsilon<b$ in the exponent
at each next observed site. Divisibility forces zero there,
through the final residue.

Compare two realized differences agreeing on the projection.
Backward from the final zero, (M5) gives
$|U_i|\le2^{\epsilon m+o(m)}$ at every earlier site. Given
adjacent integers, the rounded increment discrepancy has only
$2^{o(m)}$ choices, including at the last ordinary window since
the final integer is controlled. Relative to one reference
difference the number of completions is thus at most
$$
                 \mathcal B=2^{(O(n\epsilon)+o_m(1))m}.
$$

### Counting distinct shifts

Join the two side vectors of each retained member by an edge.
The graph is simple, since equal vectors force $U_1=0$ by
backward propagation and $t_1=0$. Use the graph inequality
in the proof of L13886 (M8). The square of the edge count is
at most $P_LP_R$, where each side counts ordered vertex pairs
with a common neighbor, including diagonal pairs. A pair is
counted once regardless of how many neighbors witness it.

On the left let $\mathcal Z$ be the set of distinct shifts
of these pairs. The opposite shift is zero. Thus one left
list $I$ of order ten and one left list $J'$ of order eleven
determine a shift in $\mathcal Z$ to factor $\mathcal B$.
Keep all ten and eleven lists, including empty ones with their
multiplicities. Apply Hölder over the $110$ choices to the factors
$$
             \prod_{i\in I\cup J'} P_i(z_i)^{q_i/110}.
$$
Each order-ten position occurs eleven times and each order-eleven
position ten times. In each power sum first project the realized
shifts to $I\cup J'$, then sum freely over that projection.
Since the pair counts already count the possible bases, we get
$$
 \begin{aligned}
 P_L&\le\sum_{z\in\mathcal Z}\prod_{i\ {\rm left}} P_i(z_i)\\
    &\le\prod_{I,J'}\left(\mathcal B
           \prod_{i\in I\cup J'}\sum_u P_i(u)^{q_i}\right)^{1/110}
      =\mathcal B\prod_{i\ {\rm left}}\|P_i\|_{q_i}.
 \end{aligned}
$$
The same bound holds on the right. Apply the graph inequality,
restore the fixed bits and let $m\to\infty$. The local bounds give
$$
 \begin{aligned}
 \alpha
 &\le\sum_{q=10,11}\big((f_q-e_q)n_q b-e_qD_q\big)
                                      +O(k^{-1}+n\epsilon)\\
 &=\gamma_{11}S+A n_{10}b-BD_{10}
     -(e_{11}-\omega_{11}\gamma_{11})D_{11}+O(k^{-1})\\
 &\le\gamma_{11}+A n_{10}b-BD_{10}+O(k^{-1/2}),
 \end{aligned}
$$
using $e_{11}>\omega_{11}\gamma_{11}$.

Throughout the windows $F-g\le\epsilon+\beta b$. Inside $[0,v]$
this set has length $H(v)+o_k(1)$ by continuity of measure from
above. At most one order-ten block extends beyond $v$, so
$n_{10}b\le H(v)+o_k(1)$. Also $S\le(11/20)nb$, hence
$nb\ge20/11$. If $t_{n+1}\le v$ for arbitrarily large $k$,
the same measure bound would give $H(v)\ge20/11$. Thus the
first start after the order-ten blocks is at least $v$ eventually,
using $t_{n+1}$ if all blocks have order ten. No skipped gap
contributes gain, so $D_{10}\ge g(v)$, including $v=0$.
Since $A,B>0$, letting $k$ grow proves (3) at each fixed $v$
on the same profile.

## 4. Two matchings

Assume $\alpha\ge a_0=0.906311$. We use (3) on the same limiting
profile for both counts. Take a new large **even** integer $k$, then
$\epsilon>0$ sufficiently small at fixed $k$. Write
$$
 \mathcal E=O(1/k)+O_k(\epsilon)+o_m(1)
$$
with constants allowed to change at each occurrence. Take $m\to\infty$
first, then $\epsilon\downarrow0$ at fixed $k$, then $k\to\infty$.
All windows and separation margins are fixed before the first limit.
Call $b_i+d_i$ the size of an ordinary window. Its width is $b_i$.

### Choosing the windows

For each $1/7\le c\le1.04/7$ take $12k$ early windows of size $c/k$.
Let $v$ be the next acceptable start and $D=g(v)$ the total early
gain. The gaps contribute neither contact length nor gain. Thus
$$
 H(v)\le12c-D\le12(1.04)/7<20/11 .
$$
This verifies eligibility for (3) at every candidate. Since $A,B>0$,
$$
 D\le\frac{\gamma_{11}+12(1.04)A/7-a_0}{B+A}<0.034 .
$$

The end $u_i$ of a window of size $s$ solves
$u_i+g(u_i)=t_i+g(t_i)+s$. The function being inverted is continuous,
strictly increasing and unbounded. Hence $u_i$ is nondecreasing in
both $t_i$ and $s$. Taking the first acceptable start at or after
$u_i$ preserves this monotonicity. In particular $D(c)$ is
nondecreasing.

Use a mesh of maximum spacing $\epsilon$ including both endpoints.
Take the first point with $7c>1+D(c)+100k\epsilon$. The lower
endpoint fails and the upper one works for $100k\epsilon<0.006$.
Failure at the preceding point and monotonicity of $D$ give
$$
 100k\epsilon<7c-1-D\le(100k+7)\epsilon .
$$
This allows jumps of $D$. Substituting
$12c-D=12/7+5D/7+O_k(\epsilon)$ in (3) gives
$$
 \alpha\le G-K_0D+O_k(\epsilon),\qquad
 G=\gamma_{11}+12A/7,\qquad K_0=B-5A/7>0 .                    \tag{4}
$$
Put $u=(G-a_0)/K_0$, so $D\le u+O_k(\epsilon)$.

Starting at $v$, take twelve late windows of common size $s$.
Their total gain $L(s)$ is nondecreasing by the same argument.
On a mesh from $c/2$ to $c$ of maximum spacing $\epsilon$, including
both endpoints, take the first $s$ with $12s-L(s)\ge6c$. Since
$d_i\le\beta b_i$, each width is at least $ps$. Thus $s=c$ works,
and $s=c/2$ works only at equality. If there is a preceding point,
its failure bounds the overshoot by twelve times the spacing, since
$L(s)$ cannot decrease. We have
$$
 L=L(s),\qquad e=12s-L-6c,\qquad 0\le e\le12\epsilon .
$$
In particular every late width is at least $p/14$. The argument
requires no monotonicity of the total width.

At the next acceptable start after the late windows append a
residue-only observation $\mathsf G$ of width $L+2/k$. Its start
has gain level $D+L$. Freeze the counts as in L13886 (M2), including
the counts after nonzero corrections, at a cost of $o(m)$ bits.
Also fix the low $\lfloor 2m/k\rfloor$ bits of the state at
$\lfloor mv\rfloor$ across the family, losing at most $2m/k$ bits.
Both matchings use this family.

### Projection and counting rules

We spell out the order-six version of L13886 (M10) and (M11), since
the two applications will use different partitions. In a projection,
compare two realized differences agreeing on the observed symbols,
fixing one as reference. Write $U_i$ for the resulting signed integer
at the start of observation $i$. We also use the same test on a
single difference for members with equal projected symbols.

For a nonempty set $O$ of agreeing observations ending at $j$, count
the sum $S(O)$ of their sizes, counting only the width at a residue.
By L13886 (M6) some $U_i=0$ on $O$ if
$$
 1+g(u_j)-S(O)+|O|\epsilon<0
$$
for an ordinary last window. Indeed this includes $d_j$ in both
$g(u_j)$ and $S(O)$. Use $g(t_j)$ for a last residue. In every
application $|O|\le12k+13$, so the allowance $100k\epsilon$ suffices.

By (M5) an actual zero bounds every earlier $|U_i|$ by
$2^{\epsilon m+o(m)}$, forcing zero at every earlier agreeing
residue of width greater than $\epsilon$. If $U_i=0$ at an agreeing
ordinary window, the signed sum of its rounded increments also
vanishes, so (M7) gives
$$
 |U_j|\le 2^{m(g(t_j)-g(u_i)+\epsilon)+o(m)}\qquad(j>i).
$$
When the exponent rate is strictly below the width of an agreeing
residue, divisibility forces $U_j=0$. We take $\epsilon$ small enough
that all widths exceed $\epsilon$. To complete a projected difference
it suffices to bound the relevant $|U_i|$ by $2^{\epsilon m+o(m)}$,
including the start immediately after the last required increment.
Indeed the residue discrepancies then have that many choices up to
a bounded factor at each site. Given adjacent integers, (M5) leaves
at most $2^{o(m)}$ choices for the signed rounded increment between
them. The resulting completion factor is at most
$$
 \mathcal B=2^{(O_k(\epsilon)+o_m(1))m}.
$$
For members with equal projected symbols one actual zero already
bounds their multiplicity by $2^{o(m)}$, since the normalized state
at that site differs from the initial integer by $O(2^{o(m)})$.

Let $\mathsf X,\mathsf Y$ be the two main groups of ordinary
windows. Match on another ordinary group $\mathsf M$ and an optional
residue $\mathsf R$, either empty or $\mathsf G$. Write
$\mathcal M,\mathcal R$ for the corresponding product alphabets,
with $|\mathcal R|=1$ in the empty case. Retain one member per
$(\mathsf X,\mathsf R,\mathsf Y)$. We verify below that this leaves
$N\ge2^{(\alpha-2/k-o_m(1))m}$ members in each application.
The number $P_{\rm match}$ of ordered pairs agreeing on
$(\mathsf M,\mathsf R)$ satisfies
$$
 P_{\rm match}\ge\frac{N^2}{|\mathcal M||\mathcal R|}
$$
by Cauchy-Schwarz.

Partition each main group into six inner bundles. Partition the
union into twelve outer bundles, which may mix the two groups.
We will verify the following projection bounds, each to factor
$\mathcal B$.

1. With zero $\mathsf Y$ shift, one inner $\mathsf X$ bundle
   determines the shift on $(\mathsf X,\mathsf R)$.
2. With zero $(\mathsf X,\mathsf R)$ shift, one inner $\mathsf Y$
   bundle determines the shift on $\mathsf Y$.
3. With zero $(\mathsf M,\mathsf R)$ shift, one outer bundle
   determines the shift on both main groups.

Fix the partner shift $z$ on $\mathsf X,\mathsf Y$ in a matched
pair. The first member and $z$ determine its partner, since the
residue is matched. Make each such first member an edge between
$(\mathsf X,\mathsf R)$ and $\mathsf Y$. The graph is simple by
the choice of representatives. On each side count ordered vertex
pairs sharing a neighbor, including diagonal pairs, each counted
once. For a shift $z'$ between the vertices, witnessing edges give
a realized difference with zero opposite side. The two vertices
and their partners give four corners with shifts $z_i,z'_i$ at
each main window on the chosen side. Let $Q_i(a,b)$ count bases
$s$ with $s,s+a,s+b,s+a+b$ in its symbol alphabet. At fixed $z,z'$
the product of $Q_i(z_i,z'_i)$ over this side bounds the vertex
pair count, with one additional factor $T_{\rm side}=|\mathcal R|$
for the initial residue on the left and $T_{\rm side}=1$ on the
right. No choice of witnessing neighbor is counted.

Sum over distinct realized $z'$. Apply Hölder to the six inner
bundles on this side. In each sixth power sum, project to that
bundle, use rule 1 or 2 for the multiplicity, then sum freely over
the individual shifts in the bundle. The side count is at most
$$
 T_{\rm side}\mathcal B
 \prod_{i\ {\rm on\ side}}\left(\sum_w Q_i(z_i,w)^6\right)^{1/6}.
$$
The graph inequality of L13886 bounds the edge count by the
geometric mean of the two side counts. Indeed for each left vertex
of positive degree the number of vertices sharing a neighbor with
it is at least the average degree of its neighbors. Summing gives
a lower bound $\sum_{xy}\deg(y)/\deg(x)$ for the left count, over
edges $xy$ with $x$ on the left. Use the reverse ratio for the right
count and apply Cauchy-Schwarz. This leaves the edge bound
$$
 |\mathcal R|^{1/2}\mathcal B
 \prod_{i\ {\rm main}}\left(\sum_w Q_i(z_i,w)^6\right)^{1/12}.
$$
The product now factors over individual windows. Regroup them into
the twelve outer bundles and apply Hölder in the sum over distinct
realized $z$. In each twelfth power sum use rule 3 before enlarging
the sum to a product over all shifts of the bundle. This gives
$$
 P_{\rm match}\le|\mathcal R|^{1/2}\mathcal B^2
       \prod_{i\ {\rm main}}\left(\sum_{a,w}Q_i(a,w)^6\right)^{1/12}
   =|\mathcal R|^{1/2}\mathcal B^2
       \prod_{i\ {\rm main}}\|Q_i\|_6^{1/2}.
$$
Combining the bounds gives
$$
 \alpha\le \frac{\log|\mathcal M|}{2m}
      +\frac{3\log|\mathcal R|}{4m}
      +\frac1{4m}\sum_{i\ {\rm main}}\log\|Q_i\|_6+\mathcal E .
$$

### Alphabet and norm costs

Put
$$
 \begin{aligned}
 &h=H_2(p),\quad J=-\log(1-p),\quad P=\frac{p}{4(1-p)\ln 2},\\
 &R=\log 6.37675795,\quad C=R-4p\log 1.52,\\
 &\sigma=3(h+C)/7,\quad \tau=\sigma-R/4,\quad
 \chi=(J-h)/2,\quad \Delta=J/2-R/4.
 \end{aligned}
$$
The order-six four-point bound with the frozen counts gives
$$
 m^{-1}\log\|Q_i\|_6\le C(b_i+d_i)-R d_i+O(\epsilon)+o_m(1).
$$
Indeed the local weight is $1.52^{-4k_i}$ for $k_i$ odd departures,
and $k_i/m\ge p(b_i+d_i-\epsilon)+o_m(1)$ by (M2). By (M4) the
terminal residue has normalized log alphabet at most $hL+\mathcal E$.

For a matched ordinary group of total width $b$ and gain $d$, its
product alphabet has normalized logarithm at most
$$
 h(b+d)-Jd-\frac{2P d^2}{b}+\mathcal E .
$$
To see this, each residue encodes one parity word and determines the
increment. The product of the binomial bounds for the frozen counts
is at most the single binomial coefficient with the summed lengths
and counts. The aggregate odd fraction is at least
$x_*=p(1+d/b)$ up to $O_k(\epsilon)+o_m(1)$ by (M2). Both matched
widths below exceed $0.8$, and $p\le x_*\le1$ since $d\le\beta b$.
On $[p,1]$ the entropy is bounded above by
$$
 h+H_2'(p)(x-p)-\frac{(x-p)^2}{2p(1-p)\ln 2}
$$
since $H_2''(x)=-1/(x(1-x)\ln 2)\le-1/(p(1-p)\ln 2)$ for
$p\le x<1$, and entropy is continuous at one.
This polynomial is decreasing with bounded derivative there. If the
actual fraction is below $p$, it and $x_*$ are within the stated
error of $p$, so the entropy tangent at $p$ suffices. Thus one may
use the polynomial at $x_*$ with the same error, even before bounding
$L$. Multiply by $b$ and use $pH_2'(p)=h-J$.

### First matching

Use the alternating early sides as $\mathsf X,\mathsf Y$, all twelve
late windows as $\mathsf M$ and no $\mathsf R$. Split each early side
into six bundles of $k$ windows each. Use those twelve bundles also
as the outer partition. Write $M=1+D-7c<-100k\epsilon$.

For rules 1 and 2 observe one whole early side and one opposite
bundle. Their size is $7c$ and the last observed end has gain level
at most $D$. Hence (M6) is at most $M+|O|\epsilon<0$. After the
resulting zero at most one early window is skipped between observed
sites or before $v$. Each early width is at least $pc/k$, so
each gain is at most $(1-p)c/k=\beta pc/k$. Take $\epsilon$ small enough
that $\beta pc/k+\epsilon<pc/k<2/k$. Propagate zeros to the last
observed early site and then to $v$ using the fixed low bits there.
Backward completion includes the last early increment. Equality on
both early sides also gives an actual zero, proving the claimed
representative count.

For rule 3 observe every late window and one early bundle. Their
size is $7c+L+e$, and the last end has gain level $D+L$. Thus (M6)
is at most $M-e+|O|\epsilon<0$. An early zero reaches the first
late window since $D+\epsilon<p/14$. A late zero reaches it
backwards. Consecutive late observations then propagate zero to
the last one, since the intervening gaps have zero gain. This
suffices for backward completion on the early sides.

The matched width is $6c+e$ and its gain is $L$. The main groups
have total size $12c$ and gain $D$. Therefore
$$
 \alpha\le\frac{6hc-(J-h)L}{2}-\frac{P L^2}{6c+e}
                   +\frac{12cC-RD}{4}+\mathcal E .
$$
Use $7c=1+D+O_k(\epsilon)$ and $6c+e\le6(1+u)/7+O_k(\epsilon)$.
The denominator stays bounded away from zero, giving
$$
 \alpha\le\sigma+\tau D-\chi L-c_1 L^2+\mathcal E,\qquad
 c_1=\frac{P}{6(1+u)/7}.                                       \tag{5}
$$
Since $\chi,\tau>0$ and $(\sigma+0.034\tau-a_0)/\chi<0.004$,
we have $L<0.004$ for sufficiently small errors. In particular
$D+L+\epsilon<p/14$ for the second matching.

### Second matching

Keep these windows. Put $n=\lfloor Lk/(840c)\rfloor$ and
$r=840cn/k$, so $0\le r\le L$ and $r=L+O(1/k)$. Repartition the
early windows as follows.

| Group | Early count | Early size | Late windows |
| --- | ---: | ---: | ---: |
| $\mathsf A$ | $6k-60n$ | $6c-r/14$ | none |
| $\mathsf B$ | $6k-144n$ | $6c-6r/35$ | none |
| $\mathsf Z$ | $24n$ | $r/35$ | all twelve |
| Omitted | $180n$ | $3r/14$ | none |

The counts are nonnegative since $n/k\le0.004/(840c)$ and sum to
$12k$. Give $\mathsf A$ the largest early gains and omit the
smallest. Their respective totals satisfy
$$
 D_A\ge D/2-\frac r{14}\frac D{12c}\ge fD,\qquad
 D_0\le\frac{3r}{14}\frac D{12c},\qquad
 f=\frac12-0.004\frac7{168},
$$
by comparison with the mean and $c\ge1/7$.

Take $\mathsf X=\mathsf B$, $\mathsf Y=\mathsf Z$,
$\mathsf M=\mathsf A$ and $\mathsf R=\mathsf G$. Split the early
portions of $\mathsf B,\mathsf Z$ each into twelve equal parts,
possible since $k$ is even. Add one late window to each part of
$\mathsf Z$, also when $n=0$. Pair the twelve parts within each
side to form its six inner bundles. For the twelve outer bundles
pair the parts of $\mathsf B$ bijectively with those of $\mathsf Z$.
Thus every outer bundle contains a late observation.

Write $a_1=6c-r/14$, $b_1=6c-6r/35$, $z_1=6c+L+e+r/35$ for the
full sizes of $\mathsf A,\mathsf B,\mathsf Z$. The observed
ordinary sizes for the three rules are respectively
$$
 \begin{aligned}
 z_1+b_1/6&=7c+L+e,\\
 b_1+z_1/6&=7c+(L-r+e)/6,\\
 a_1+(b_1+z_1)/12&=7c+(L-r+e)/12 .
 \end{aligned}
$$

1. Observe all $\mathsf Z$ and one inner $\mathsf B$ bundle.
   The last late end has gain level $D+L$, so (M6) is at most
   $M-e+|O|\epsilon$. As in the first matching, all late sites
   vanish. From the last one (M7) gives
   $|U_{\mathsf G}|\le2^{\epsilon m+o(m)}$ even without observing
   $\mathsf G$. This bounds the residue discrepancy there. The
   last late zero gives backward completion on all earlier windows.
   Equal $(\mathsf B,\mathsf G,\mathsf Z)$ also forces an actual
   zero by this test, proving the representative count.
2. Observe all $\mathsf B,\mathsf G$ and one inner $\mathsf Z$
   bundle. Including the residue width $L+2/k$ at gain level $D+L$,
   (M6) is at most $M-2/k-(L-r+e)/6+|O|\epsilon$.
3. Observe all $\mathsf A,\mathsf G$ and one mixed outer bundle.
   The same residue gives at most
   $M-2/k-(L-r+e)/12+|O|\epsilon$ in (M6).

All three bounds are strictly negative since $L-r+e\ge0$. In
the last two tests a zero at $\mathsf G$ suffices. Otherwise some
observed late site vanishes, either directly or by propagation from
an early zero since $D+L+\epsilon<p/14$. The remaining gain from
that late window is at most $L$. Thus (M7) and $L+\epsilon<L+2/k$
force zero at $\mathsf G$. Backward completion now covers all
ordinary windows, including the omitted ones and the last late
increment. No alternation is needed for this partition.

The matched width $a_1-D_A$ exceeds $0.8$ and satisfies
$$
 a_1-D_A\le 6/7+(6/7-f)u+O_k(\epsilon)
$$
by (4) and $D_A\ge fD$. The main size is
$b_1+z_1=12c+L+e-r/7$ and the main gain is $D+L-D_A-D_0$.
The counting and alphabet bounds therefore give
$$
 \begin{aligned}
 \alpha
 &\le \frac{ha_1-JD_A}{2}-\frac{P D_A^2}{a_1-D_A}
       +\frac{3hL}{4}
       +\frac{C(b_1+z_1)-R(D+L-D_A-D_0)}4+\mathcal E\\
 &\le \sigma+\tau D-\Delta D_A+\frac R4D_0
       +\left(-\frac h{28}+\frac{3C}{14}+\frac{3h}{4}
                    -\frac R4\right)L-c_2D^2+\mathcal E ,
 \end{aligned}
$$
where $r=L+O(1/k)$ was used in the linear terms. In particular
the omitted gain has positive sign. Since $\Delta>0$, the mean
bounds give
$$
 -\Delta D_A+\frac R4D_0
 \le -\frac{\Delta D}{2}
       +\left(\frac{\Delta}{14}+\frac{3R}{56}\right)r\frac D{12c}.
$$
Use $r\le L$ and $D/(12c)\le0.034(7/12)$ to obtain
$$
 \begin{aligned}
 \alpha&\le\sigma+(\tau-\Delta/2)D+WL-c_2D^2+\mathcal E,\\
 c_2&=\frac{P f^2}{6/7+(6/7-f)u},\\
 W&=-h/28+3C/14+3h/4-R/4+
       (3R/56+\Delta/14)(0.034)(7/12).
 \end{aligned}                                                   \tag{6}
$$

## 5. Elimination of the late gain

Use $L^2\ge 2\ell L-\ell^2$ at $\ell=1/500$ and write
$v_*= \chi+2c_1\ell$. Both $W$ and $v_*$ are positive.
Multiply (5) by $W$ and (6) by $v_*$, then divide their sum
by $W+v_*$. The terms linear in $L$ cancel. We obtain
$$
 \alpha\le \sigma+\tau D+
 \frac{Wc_1\ell^2-v_*(\Delta D/2+c_2D^2)}{W+v_*}+\mathcal E .
$$
The quadratic is increasing on $[0,u]$ since the derivative
at $u$ is positive. The evidence checks
$0.03265509<u<0.03265510$ and that the value at $u$ lies
between $0.90630932$ and $0.9063094$. By (4) and continuity
we can use that upper bound with error $\mathcal E$.
Let $m$ grow, then let $\epsilon$ go to zero at fixed $k$,
then let $k$ grow. This contradicts $\alpha\ge a_0$.
The comparison at $u$ uses the contradiction hypothesis.
The unconditional conclusion is $\alpha<a_0$.

## 6. From images to individual starts

Choose $\max(1/2,\alpha)<\xi<a_0$. For some $K,\delta>0$
we have $I(K,\delta,m)\le2^{\xi m}$ for every sufficiently
large $m$. The proof of (D) at the end of L13886 uses only
such an image bound at this stage. With $\xi$ in place of
its image exponent, the height minimum bounds the number of
starts per endpoint and odd count, and the union over schedules
gives exponent $1-(1-\xi)u'+\epsilon'$ for each fixed
$0<u'<1$ and $\epsilon'>0$. Choose
$\epsilon'<(a_0-\xi)u'$ to obtain the adaptive assertion.

On a simple segment discard the last $Km$ sites or the whole
segment if shorter. The images after $Km$ steps of the remaining
sites up to $2^m$ are distinct. Thus there are at most
$2^{\xi m}+Km$ visits up to this height for large $m$,
uniformly over the segment. Dyadic summation gives the stated
convergent series.

Finally use
[[theory/models_computation/tao_power_rate/L14035_meetings_at_positive_odd_count_differences/_proof|L14035 (6) and (7)]].
We give the counting input directly. Take
$\xi<q'<2p_*=a_0$ and choose the tilt $0<\eta\le1/128$
so small that $\eta K<q'-\xi$. At a first tilted minimum
$2^{m-1}<z\le2^m$ with at least $Km$ steps remaining,
$T^i z\ge 2^{-\eta i}z$ through $Km$. Let $J_i(z)$
be the number of prior odd departures. Multiplying
$1+1/(3T^i z)$ over odd departures gives
$$
 0\le 2^{Km}T^{Km}z/3^{J_{Km}(z)}-z
 \le z\left(\exp\left(\frac{Km\,2^{\eta Km}}{3z}\right)-1\right)
 \ll_K m2^{\eta Km}.
$$
The first term of the difference is fixed given the endpoint
and the odd count. There are at most $2^{\xi m}$ endpoints
for large $m$ and at most $Km+1$ counts. The resulting
$O_K(m^2 2^{(\xi+\eta K)m})=O_K(2^{q'm})$ bound counts
the possible $z$ across all components. Small shells change
only the constant. In the infinite trajectories used for
the class sum all such minima have unlimited remaining time.
By (6) there, the sum in (7) is bounded by a constant times
$$
 \sum_{m\ge0}2^{(q'-2p_*)m}
      \sum_{j\ge0}2^{-p_*\eta\lambda j/(1-\eta)}<\infty .
$$
This proves the stated class bound.
