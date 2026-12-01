---
name: theory/spine_potential/L13527_exceptional_starts_logarithmic_density/_proof
desc: |
  Proof of the claim: the setting, the critical score of a core and the
  exact threshold of the power saving, the bound on one bit shell, the
  starts that share one suffix, the transport of a sparse set at an
  early odd time, records on one orbit and positive logarithmic
  density, the first passage with a clock, the small head that a
  positive density detects, and what the argument uses.
tags: []
sources: []
created: 2026-12-01T11:19:04Z
updated: 2026-12-01T11:19:04Z
---

# theory/spine_potential/L13527_exceptional_starts_logarithmic_density/_proof

[[theory/spine_potential/L13527_exceptional_starts_logarithmic_density/_index|..]]

This page holds the argument for
[[theory/spine_potential/L13527_exceptional_starts_logarithmic_density/_index|L13527]].
It is author-recorded. It continues the proof page of
[[theory/spine_potential/L13523_power_saving_run_slope_reduction/_proof|L13523]],
and "section 1" to "section 5" of that page are cited as R1 to R5: R1
is the clock and the gap count down to a small odd value, R2 the
counted incoming paths of
[[theory/g2_divergence/L13522_counted_predecessor_paths_arc_bound/_index|L13522]],
R3 the record, its parents and the two-arc padding, R4 the opposite
inequality, and R5 the passage from a slope at most 7/3 to L527.
Sections 1 and 2 below prove clauses (e) and (d). Sections 3 to 7 prove
clauses (a), (b) and (c).

## Setting

$T$, $S$, $b$, $e_i$, $G_i$, the admissible slopes and the count
$E_{A,L}(H)$ are those of the Setting of L13523. Throughout,

$$
A=\tfrac94,\qquad L=32,\qquad \nu=2-\log_2 3,\qquad \kappa=1/\nu,
\qquad d=\tfrac A2-1=\tfrac18,\qquad s_c=\frac{d\kappa}{L-\kappa}=0.0101781585\ldots
$$

**Cores.** A positive gap is an exponent $e(x)>1$. A core of length $j$
at an odd $y$ is the list of the first $j$ odd terms of the orbit of
$y$, consumed before any state of the orbit repeats, with

$$
j-i>A\,(G_{j-1}-G_i)\qquad(0\le i<j).
$$

It has $g=G_{j-1}$ internal positive gaps, and its score fraction is
$u=(j-Ag)/j$. The integer $y$ is the head of the core. An odd $y$ is
counted, and belongs to the set $\mathcal E$, when it has a core of
some length $j$ with $Lb(y)\le j\le L(b(y)+1)$; so
$E_{A,L}(H)=\#\{y\in\mathcal E:y<2^H\}$.

**Logarithmic density.** For a set $U$ of positive integers,
$M_H(U)=\sum_{v\in U,\ v<2^H}1/v$. The upper and lower logarithmic
densities of $U$ are the upper and lower limits of $M_H(U)/H$;
normalising by $\log 2$ changes neither whether they vanish nor
whether they are positive.

## 1. The critical score and the exact threshold

This section proves clause (e).

A core is as in the Setting: $j$ consecutive distinct consumed odd terms starting at $y$, with the shortcut steps between them, passing every strict suffix test. A core that starts with a multiple of 3 may lose that first source to give a ternary-unit start; this changes its length, number of gaps and bit height by $O(1)$ in the upper direction for height, and preserves suffix positivity. Define

$$
 s_c=\frac{d\kappa}{L-\kappa}=0.010178158505\ldots,\qquad
 D_E=\limsup_{H\to\infty}\frac{\log_2(1+E_{A,L}(H))}{H}.
$$

**Exact threshold.** $D_E=1$ if and only if there is a sequence of actual cores with $j\to\infty,\ b(y)=o(j)$, and $u\ge s_c-o(1)$. More quantitatively, if such small-head cores have $\liminf u\ge u_0>0$, then

$$
             D_E\ \ge\ \min\left(1,\frac{L u_0}{\kappa(d+u_0)}\right).        \tag{6}
$$

The lower bound counts integer starts. For each member of the core sequence they all contain that exact suffix after the possible deletion of its first nonunit source. The estimate holds after selecting one output bit length and one set of incoming odd-count, total halving-count and gap-count values along each cohort. At equality $u_0=s_c$, this supplies exponent one. It does not supply the requisite core sequence unconditionally.

**Proof of the lower bound.** Choose any fixed

$$
      0<c<\min\left(\frac1{L-\kappa},\frac{u_0}{d\kappa}\right)
$$

and take the incoming shell parameter $B=\lfloor cj\rfloor$. Attach the nonperiodic unit parent $t$ of R3, of bit length at most $b(y)+12=o(B)$. Use the counted paths of R2 with $X=2^B$. For any sufficiently small fixed $\epsilon>0$, the descent estimate of R1 and the bound of L13522 on the arcs that remain retain $2^{B-o(B)}$ distinct sources $x\in[X/32,X)$. Each path has $p=\kappa B+O(\epsilon B+1)$ incoming arcs to $t$, and on *every* incoming terminal part of length $v$ its positive-gap count is at most $v/2+O(\epsilon B+1)$. Its largest possible suffix deficit is therefore at most $d\kappa B+O(\epsilon B+1)$. The core's score exceeds this by a fixed positive multiple of $j$, by the choice of $c$. This verifies all suffixes at the exact shared integer, including the bounded extra arcs in R3.

Use $v=S(x)$, the two inverse arcs of R3, $q=j+p+2$, and the proposed output height $h=\lfloor q/L\rfloor$. Since $c<1/(L-\kappa)$, $h\ge b(v)+12$ for sufficiently small $\epsilon$. The new starting integer has *exactly* $h$ bits, $Lh\le q\le L(h+1)$, and it reaches the precise same positive core by a nonrepeating path. The map discards at most $O(B)$ multiplicity since at most $O(B)$ odd $x<2^B$ have the same first image $v$. There are only $O(j)$ choices of $h$. The incoming lengths, gap counts and total exponent sums have $O(j^{O(1)})$ possibilities in all: the number of arcs is $O(j)$, and the elementary prefix height bound gives total halvings at most $h+2q+O(1)$. Select one tuple and one shell, losing only a polynomial factor. Since $h\le[j+\kappa B+O(\epsilon B+1)]/L$, we have $D_E\ge Lc/(1+\kappa c+O(\epsilon c))$. Let $\epsilon\downarrow0$, then let $c$ increase to its displayed upper bound, giving (6). The strict slack is in the **size of the incoming population** and can be taken arbitrarily small; there is no strict slack assumption on the limiting outgoing score.

**Proof of necessity.** Select witnesses from individual $B$-bit shells of full upper exponent. Such shells exist if $D_E=1$: otherwise summing the upper bounds on them gives $D_E<1$; alternatively a polynomial pigeonhole among the shells below $H$ recovers the same exponent and $B/H\to1$. For every fixed $\epsilon>0$, at large enough qualifying $B$ the power-saving exceptional set of R1 cannot contain all these heads. At its genuine descent cut $y$ take the remaining $j$ sources through its accepted endpoint $q$. They pass all suffix tests, $b(y)\le2\epsilon B$, and

$$
 j=(L-\kappa)B+O(\epsilon B+1),\qquad
 j-Ag> A G_{p_0}-p_0\ge d\kappa B-C(\epsilon B+1).
$$

Here $G_{p_0}$ counts the actual incoming arcs with positive gap, including the last arc into $y$. This proves the lower threshold on $u$ by taking $\epsilon\downarrow0$ along a diagonal sequence of increasingly large shells. A bounded or repeating core was never substituted for a consumed prefix.

**Effect on the all-walk slope.** Write $a_*=\inf\{a:a\text{ is admissible}\}$, with $a_*=\infty$ for an empty set. For $A=9/4,L=32$ this gives the sharpened conclusion

$$
 E_{A,L}(H)=O(2^{(1-\delta)H})\text{ for some }\delta>0
       \quad\Longleftrightarrow\quad a_*<a_c(A,L).
$$

Indeed if a finite $a>A$ is not admissible, the maximum-record construction in R3 gives $u\ge1-A/a-o(1)$ at small heads with $j\to\infty$. Let $a\uparrow a_*$ when $a_*>A$; if it is infinite take $a\to\infty$. Conversely, an admissible $a<a_c$ suffices by R4. In particular $a_*=a_c$ forces $D_E=1$, whether or not the infimum is attained. At a specified saving $0<\delta<1$, (6) implies that every

$$
        a>\frac{A}{1-d\kappa/(L/(1-\delta)-\kappa)}
$$

is admissible. To check the last display, failure at such an $a$ would give $u_0=1-A/a$ and $L u_0/[\kappa(d+u_0)]>1-\delta$, contradicting the saving. This conclusion uses L13522 on a smaller initial shell than the proof of clause (b) of L13523 does.

Thus the condition on small values has a uniform strict margin. There must exist an $\eta>0$, a finite $M$ and a $j_0$ such that every true passing core with $j\ge j_0,\ j\ge M b(y)$ has $u\le s_c-\eta$. For if this condition fails, take $M=j_0=i,\eta=1/i$ and select a core violating it for each $i$, which forces $D_E=1$ by (6). Conversely a core sequence at the threshold violates every such strict margin. This is a characterization, not a proof of the uniform margin.

## 2. A bound on one bit shell

This section proves clause (d).

Write $e_B$ for the number of accepted starts with exactly $B$ bits. There are absolute constants $C_0,C_1$ (with $A=9/4,L=32$ fixed) as follows. Fix sufficiently small $\epsilon>0$. Among genuine passing cores on positive integers with

$$
 |j-(L-\kappa)B|\le C_0\epsilon B+C_0,\qquad
       (j-Ag)/j\ge s_c-C_1\epsilon-C_1/B
$$

let $m_B$ be the least bit length of their first source, infinity if there is none. Then, for constants $C_\epsilon,c_\epsilon>0$,

$$
         e_B\le \min\{2^B,\ C_\epsilon B^3 2^{B-c_\epsilon\min(\epsilon B,m_B)}\}.       \tag{7}
$$

This is an upper bound on the whole shell. The small positive integer is part of the bound. Its height need not be inferred from an enumeration of $B$-bit starts.

To prove it, apply the blocks of R1 but stop just after the first cut to bit height at most $m$, with $C\log_2(B+2)\le m\le\epsilon B$ a chosen integer. Every previous block starts from a genuine running minimum $v$ of bit height $h>m$. Previous successful blocks have at most $C B$ odd arcs by the fixed geometric loss in bit height per block; their total exponent is at most $B+2CB$ by positivity. At fixed $i,s,v$ the real enclosure of R1 has width $O(B2^{B-h})$, now valid uniformly since $v\gg B$. Multiplying by $O(B^2)$ choices of $i,s$, and by the at most $C_\epsilon 2^{(1-c_\epsilon)h}$ positive starts failing the next local test, then summing the geometric series over $h>m$, gives $C_\epsilon B^3 2^{B-c_\epsilon m}$ exceptions. For each successful source, the point at this cut has at most $m$ bits, its odd clock is $\kappa B+O(\epsilon B+1)$, and its incoming gap count is half its clock up to $O(\epsilon B+1)$. These assertions follow by summing the same partial-block errors as in R1 and using $m\le\epsilon B$. Thus every accepted, successful source supplies a core in the displayed family of at most $m$ bits, by the necessity calculation of section 1. Take $m=\lfloor\min(\epsilon B,m_B-1)\rfloor$. If this is below the required logarithmic floor, choose $c_\epsilon$ smaller so the right side without its minimum is at least $2^B$; bounded $B$ is absorbed into $C_\epsilon$. This proves (7).

In particular if $e_B=2^{B-D_B}$ with $D_B=o(B)$, then for every fixed such $\epsilon$ a core in the displayed family has $b(y)\le C'_\epsilon(D_B+\log_2(B+2))$ for all sufficiently large shells in this sequence. If $e_B\ge2^B/B^d$, the actual head is at most a fixed power of $B$ depending on $d,\epsilon$. In the opposite direction clause (c), proved in section 3, bounds the shell deficit from above at a comparable size by $(25/11)\log_2 t+2\log_2 j+O_\sigma(1)$ for a core with strict excess $u\ge s_c+\sigma$ and $b(t)=o(j)$. Neither inequality asserts that the measured least bit height grows linearly on all shells.

## 3. The starts that share one suffix

This section proves clause (c).

Use the counted paths and the descent estimates of R1 to R3. Their parameters and the proof of the two-arc padding are given there. A core starting at a multiple of three may lose its first odd source, after which it starts at a unit and retains all its suffix tests. Its normalized score changes by $O(1/j)$. A positive nonperiodic unit parent $t$ of that head has $b(t)\le b(y)+11$. For arbitrarily small fixed $\epsilon>0$, the cohort of R2 in $[2^{B-5},2^B)$, after removing $O_\epsilon(2^{(1-\delta_\epsilon)B})$ atypical starts, has incoming length to $t$ and incoming gap counts satisfying

$$
 p=\kappa B+O(\epsilon B+1),\qquad
 G(J)=|J|/2+O(\epsilon B+1)
 \quad\hbox{on every incoming interval of arcs }J.
$$

The precondition is $b(t)=o(B)$; it includes a fixed $t$. The retained cohort has at least $2^B/(2D t^{25/11})$ points for sufficiently large $B$.

Given a source $x=x_0$ from this cohort, put $x_k=S^k(x)$, $x_p=t$. For an outgoing core length $j$ define

$$
                 h_i=\left\lfloor\frac{j+p-i+3}{L}\right\rfloor .
$$

Use the first $i$ with $b(x_i)+12\le h_i$ when $i=0$ fails this test. At that cut $v=x_i$ is a unit. Prepend two genuine arcs to $v$ to obtain an odd $u$ with $b(u)=h_i$. The new list contains $j+(p-i)+3$ odd sources, including the single source $t$ inserted before the core. Every suffix passes if the core's score exceeds $d\kappa B+C\epsilon B+O(1)$: the preceding terminal part of the cohort path has deficit bounded by this quantity, and there are at most three additional arcs, each of bounded deficit. All consumed states are distinct. A repeat crossing the attachment to the core would put $t$ on a cycle, and the core itself is distinct. An even-state repeat before the final odd would give an odd repeat. The padding rule may be chosen deterministically.

Write $h=h_i$ and $s=\sum_{k<i} e(x_k)$. For $k<i$ the failure of the cut gives

$$
 x_k\ge 2^{h-12+\lfloor(i-k)/L\rfloor},\qquad
 0\le C_i:=\sum_{k<i}\ln(1+1/(3x_k))\le C_L2^{-h}.
$$

Thus $2^s v/3^i=x\exp(C_i)$ and, with $h$ large, possible roots $x$ lie in an interval of width $2C_L2^{B-h}$ at fixed $i,s,v$. For any fixed $i,v$ the initial five-bit size interval and $C_i=o(1)$ permit at most seven different $s$. Also $i\le L(B-h+13)$ by the bound at $k=0$. An output $u$ fixes $v=S^2(u)$. If $h\le B$, at most $C_L(1+B-h)2^{B-h}$ original sources give this output. The proof charges cancellations on the actual incoming path, independently of the number of different words.

For clause (c) take $B=\lfloor(1+\xi)j/(L-\kappa)\rfloor$, where $\xi>0$ is small relative to $\sigma$. Then $j(s_c+\sigma)>d\kappa B+C\epsilon B+O(1)$ for small fixed $\epsilon$, large $j$. The test fails at 0 since $h_0<B-5$, and holds at $p$ since $h_p\ge j/L-O(1)$ and $b(t)=o(j)$. Summing the multiplicity bound over at most $B$ possible $h$ gives clause (c). In its lower bound the horizon is exact even if one halving exponent crosses many bit shells.

## 4. Transport of a sparse set at an early odd time

Write $M_H(U)=\sum_{v\in U,\,v<2^H}1/v$. Suppose $M_H(U)=o(H)$. Fix $0<a<b$ and choose $0<\lambda<a/20$. Let $I\le\lambda J$, with $J\to\infty$, and let $x$ range over odd positive integers with $aJ\le b(x)\le bJ$, with weight $1/x$. Uniformly for $1\le i\le I$,

$$
 \frac1J\sum_{x:\ S^i(x)\in U,\ \sum_{k<i}e(S^kx)\le4I}\frac1x=o(1).       \tag{1}
$$

For a fixed exponent word with total $s\le4I$, $v=S^i x$ lies in the one class of its affine offset $F_i$ modulo $3^i$. It determines $x$ uniquely. All preceding sources exceed $2^{aJ-4I-2}$, by the multiplicative lower bound, and $v<2^{bJ+I+1}$ since $S(z)\le2z$. Hence $1/x\le 2\cdot 3^i2^{-s}/v$ for large $J$. Enlarge the allowed output range to all dyadic shells between $(a-4\lambda)J-O(1)$ and $(b+\lambda)J+O(1)$. Then drop the input-shell and total-exponent restrictions **after** taking this upper bound. The right side is bounded by

$$
 \frac2J\sum_{v\in U\text{ in these shells}}
       \frac{3^i\mu_i(v\bmod 3^i)}{v},
$$

where $\mu_i$ is precisely the law of Tao's $F_i$ at independent positive geometric entries of probabilities $2^{-e}$. This uses no mixing conditional on a prescribed total exponent.

For fixed $m\le i$, Tao's Proposition 1.14 bounds the $L^1$ distance of $\mu_i$ to its average on classes modulo $3^m$ by $C m^{-1}$. The density of this average relative to uniform measure modulo $3^i$ is at most $3^m$. In an output shell of height $h$, each class modulo $3^i$ has reciprocal weight at most $C(3^{-i}+2^{-h})\le C'3^{-i}$, since $h\ge(a-4\lambda)J-O(1)>i\log_2 3$. Summing over $O(J)$ shells bounds (1) by $C'(3^m M_{(b+\lambda)J+O(1)}(U)/J+C m^{-1})$. For $i<m$, the unsmoothed density is already at most $3^m$. Take $J\to\infty$, then $m\to\infty$. This proves (1). The source is
[[../library/tao_2019_almost_all_orbits/proposition_1_14|Tao, Proposition 1.14, with displays (1.26) and (1.27)]].
The corresponding absolute continuity on the 3-adic integers is
[[theory/models_computation/tao_power_rate/L1159_stationary_collision_growth/_index|L1159]].

## 5. Records on one orbit force positive logarithmic density

This section proves clause (a).

Drop a possible first nonunit source. On its orbit put $P_0=0$ and $P_j=\sum_{k<j}(1-A\mathbf1_{e_k>1})$. The actual score on the $j$ sources is between $P_j$ and $P_j+A$; the extra arc can be included when discussing an infinite orbit. Every strict record $P_j>\max_{i<j}P_i$ passes every suffix because the score of the suffix starting at $i<j$ is at least $P_j-P_i$. Each increase of the running maximum is at most one.

Choose constants $s_c<\sigma<\gamma<\limsup P_j/j$. For arbitrarily large $J$ one has $P_J\ge\gamma J$. At least $(\gamma-\sigma)J-O(1)$ different strict records $j\le J$ have $P_j\ge\sigma J$; all have $j\ge\sigma J$. Fix a sufficiently small $\eta>0$, put $M=\lfloor\eta J\rfloor$, and partition this range into intervals of length $M$, extending the last one if needed. One interval $[j_0,j_0+M]$, with $j_0\ge\sigma J-O(1)$, contains at least $c_{\gamma,\sigma} M$ such records. Fix the same nonperiodic parent $t$ for all of them.

Use the cohort of section 3 on each of the shells with indices $B$, spaced six apart, in

$$
          (j_0+2M)/(L-\kappa)\le B\le(j_0+3M)/(L-\kappa).
$$

The bands $[2^{B-5},2^B)$ are disjoint. Choose $\eta$ small enough that every core score $P_j\ge\sigma j$ exceeds $d\kappa B$ by a fixed multiple of $J$. Choose the error tolerance $\epsilon$ of section 3 sufficiently small relative also to $\eta$. The surviving sources have total reciprocal weight at least $c_t M$, with $c_t>0$ independent of $J$. For all large $J$, removing an exponentially small proportion from each shell preserves this bound after decreasing $c_t$.

Let $I=\lceil 5M/(L\nu-1)\rceil$. All input bit lengths are in a fixed interval $[aJ,bJ]$, with $a>0$ depending on $\sigma,L$. Decrease $\eta$ so that $I<aJ/20$ and $I<p$. Except on a set exponentially small in $J$, the first $I$ arcs have total exponent at most $4I$ and satisfy $b(x_I)-b(x_0)=-\nu I+O(\epsilon J+1)$. For this assertion apply the centered geometric exponential bound to the first $I$ exponents, using the exact positive parity cylinders for totals below $4I+1<b(x_0)-1$. The complement of those cylinders has the geometric overflow probability. The affine carry is exponentially small when the total is at most $4I$.

For every retained $x$ and every selected record $j$, the cut of section 3 fails at 0 and succeeds by $I$. Indeed $Lb(x_0)-p$ lies between $j_0+2M-O(\epsilon J+1)$ and $j_0+3M+O(\epsilon J+1)$. The change in $Lb(x_i)-p+i$ up to $I$ is $-(L\nu-1)I+O_L(\epsilon J+1)$. The shift of twelve bits, floor and extra three sources only change these comparisons by an absolute constant. Taking $\epsilon$ small enough leaves more than this constant at both ends.

At a crossing $i\ge1$ write $e=e(x_{i-1})$. For fixed $x,i$ the number of possible $j$'s crossing there is at most $C_L(e+1)$. Indeed failure at $i-1$ and success at $i$ give opposite bounds on $j+p-i+3$, separated by at most $L(b(x_{i-1})-b(x_i)+1)+O(1)$, and the bit drop is at most $e+1$. For the same reason the new height satisfies $12\le h_i-b(x_i)\le e+14$. In particular if $e\le K$, then $v=x_i$ lies in

$$
 U_K=\{S^2u:u\in\mathcal E,\quad 0\le b(u)-b(S^2u)\le K+14\}.
$$

The exact path to $t$ and the positive core score ensure membership by section 3.

Every retained $x$ supplies at least $c_{\gamma,\sigma}M$ pairs $(x,j)$. To bound the lost pairs with $e>K$, take the larger set of all starts in these shells whose first $I$ exponents total at most $4I$. On one bit shell every such word occupies the exact fraction $2^{-\sum e}$ of its odd starts. Reciprocal weighting within the shell costs at most a factor of two. Consequently the total pair weight lost, counting each pair with weight $1/x$, is at most

$$
                  C_L M I (K+3)2^{-K}
$$

by summing the independent geometric expectation of $(e+1)\mathbf1_{e>K}$. Choose $K$ fixed, sufficiently large relative to $c_t$ and the fixed record fraction. The retained bounded-jump pairs have weight $\gg_t M^2$, and each $(x,i)$ supports at most $C_L(K+1)$ of them. Hence

$$
  \sum_{i=1}^I\sum_{x:\ S^i x\in U_K,\,\sum_{k<i}e(x_k)\le4I}\frac1x
                             \gg_t JI,                                    \tag{2}
$$

with $x$ restricted to the stated input range. Here $M,I$ are fixed positive multiples of $J$ up to rounding.

If $M_H(\mathcal E)=o(H)$, then $M_H(U_K)=o(H)$. For each distinct $v\in U_K$ one may choose a distinct witnessing $u$, with $1/v\le 2^{K+15}/u$ and $b(u)\le b(v)+K+14$. Apply (1) at each deterministic time $1\le i\le I$, using its uniform error. This contradicts (2). It proves the first sentence of clause (a) for every fixed orbit of the stated kind.

On a divergent orbit with H1 the exit inequality of R5 gives $O_t-aN_t\to+\infty$ along successive exits for every $1<a<7/3$. Take $a=23/10$; then on that fixed orbit $\limsup (j-Ag_j)/j\ge1-A/a=1/46>s_c$. Dropping initial evens, or one nonunit odd, changes the run accounting by a bounded amount. This gives a positive upper density for an orbit with H1.

The lower-density assertion needs control of the spacing of the exits. In (1) the quantitative upper bound before passing to limits is uniform in $i$, in terms of $M_{C_0J}(U_K)/J$, where $C_0$ is fixed. Compare with (2), first choosing $m$ fixed so that its mixing error is smaller than half the positive lower bound there. Thus at each sufficiently large index $J$ with $P_J\ge\gamma J$, the harmonic sum over $\mathcal E$ below $2^{C_1J}$ is at least $c_t'J$, with constants independent of $J$.

Write $F_i$ for the number of odds through the exit of the $i$-th late pd run, $G$ for the interval of shortcut times to the next pd anchor, and $d'$ for its depth. Put $\beta=\log_2(3/2)<w=2/3$. For the fixed original start $n$, the exit's log height $\log_2(x_e+1)$ is at most $b(n)+\beta F_i$: each odd move multiplies $x+1$ by $3/2$ and each even move decreases it. By the inequality $3d'>2G$ of R5 at successive late pd run starts,

$$
 wG<d'\le b(n)+\beta F_i+\beta G.
$$

Consequently $G\le (b(n)+\beta F_i)/(w-\beta)$, and $F_{i+1}\le F_i+G+d'\le C(F_i+b(n))$ with an absolute $C$. In particular the ratios of consecutive late $F_i$ are bounded. Every sufficiently late exit has run surplus at slope $23/10$ and hence $P_J\ge\gamma J$ there for any fixed $s_c<\gamma<1/46$, with $J=F_i+O(1)$ accounting for the possible deleted source. For any sufficiently large $H$, take the last of these $J$ with $C_1J\le H$; it satisfies $J\gg H$. The monotone harmonic sum through $2^H$ is therefore $\gg_t H$. This proves the assertion for the lower logarithmic density.

## 6. A first passage with a clock, for starts sampled logarithmically

The following estimate keeps the time and the gap count on the same genuine orbit. There are absolute $C,c>0$ such that for every sufficiently large fixed $Y$, apart from starts of upper logarithmic density at most $C(\log Y)^{-c}$, an odd start $n>Y$ first reaches an odd $v\le Y$ in $p$ arcs with

$$
 \left|p-\kappa\log_2(n/v)\right|
      +\left|G_{[0,p)}-p/2\right|\le C(\log n)^{0.6}.                 \tag{3}
$$

Here the exceptional set is of positive starting integers. Replacing a failed passage by 1 in a distribution below never licenses such a path in (3).

We give the argument since the minimum-value theorem alone gives no clock. Use $\theta=1.001$, the ratio of log thresholds in Tao's Proposition 1.11. Put $z_j=Y^{\theta^j}$. Let $N_w$ be positive odd on $[w,w^\theta]$ with probability proportional to $1/n$, and $\mu_j$ the law of $\operatorname{Pass}_{z_j}(N_{z_{j+1}})$. Use the source's convention of assigning 1 to an infinite first passage only when defining a probability kernel. For $j\ge1$ let $K_j$ take first passage to $z_{j-1}$. The composition identity holds with that convention. Proposition 1.11(ii), display (1.20), gives

$$
          \|K_{j*}\mu_j-\mu_{j-1}\|_1\le C(\log z_{j-1})^{-c}.          \tag{4}
$$

For (4) the two log-uniform sources start at $z_{j-1}^{\theta^2}$ and $z_{j-1}^\theta$.

Call a transition bad if it is infinite or either of the two errors in (3) exceeds $C(\log z_{j-1})^{0.6}$ on that transition. Under $\mu_j$ the probability of a bad transition from $v\le z_j$ to $w\le z_{j-1}$ is at most $C(\log z_{j-1})^{-c}$. To check this under the specified law, start the actual path at $N_{z_{j+1}}$ and consider both crossings before a common small deterministic time. Writing $z=z_{j-1}$, the original start lies between $z^\theta$ and $z^{\theta^3}$. One may take $n_0=\lfloor(\log_2 z)/16\rfloor$ odd arcs. With probability $1-O((\log z)^{-c})$, simultaneously through $n_0$, the total exponent of each partial word differs from twice its length by at most $(\log_2 z)^{0.6}$, and its positive gap count differs from half its length by the same bound. For complete odd bit shells this follows directly from the geometric exponential bound, the prefix union bound, and the exact parity cylinder for each word of total at most $4n_0$. The same probability bound for the truncated log-uniform annulus follows by enclosing it in whole bit shells, using $1/n$ on each and dividing by its harmonic mass $\asymp\log z$. All states through $n_0$ are then large since $4n_0\le(\log_2 z)/4$. The real carry is exponentially small, giving prefix height $\log_2 N-\nu i+O((\log z)^{0.6})$. Since $\theta^3-1<\nu/16$, both crossings occur by $n_0$. Subtracting these two prefix estimates gives the required clock and gap errors for their actual intervening segment, including the case when both crossings are the same. This also proves the one-level entrance estimate from $N_{z_k}$ to $z_{k-1}$. It is the short-time concentration used in
[[../library/tao_2019_almost_all_orbits/_index|Tao's paper]], section 5, displays (5.13) to (5.15).

For an initial $N_{z_k}$, the law of its formal first landing below $z_{k-1}$ is exactly $\mu_{k-1}$. Iterate (4) and use contraction of total variation to see that at level $z_j$ its law differs from $\mu_j$ by $O((\log z_j)^{-c})$: the higher-level errors sum geometrically. A union bound for the initial failure and each subsequent bad transition is $O((\log Y)^{-c})$, again summing a geometric series. On its complement all crossings are genuine. The clock and gap errors sum to $O((\log n)^{0.6})$ and the real log-size differences telescope, giving (3). The consecutive annuli $[z_k,z_{k+1}]$ cover all starts above $Y$. For the first annulus the one-level estimate to $Y$ applies directly. Enclosing a final partial annulus by its whole annulus increases the cumulative harmonic denominator up to any endpoint by at most a fixed factor. This proves the asserted upper logarithmic density. The input for the iteration is
[[../library/tao_2019_almost_all_orbits/proposition_1_11|Tao, Proposition 1.11, with displays (1.19) and (1.20)]].

## 7. The small head that a positive density detects

This section proves clause (b).

If $\overline d_{\log}(\mathcal E)>0$, choose a fixed $Y$ so large that the error in (3) is smaller than half this upper density. There are then arbitrarily large passing $n$ with a genuine first landing $y\le Y$ satisfying (3). For $B=b(n)$, a witness consumes $q=LB+O(1)$ odd sources. Its cut at $y$ occurs at $p=\kappa B+O_Y(B^{0.6}+1)<q$ and its entering arcs contribute $G=p/2+O(B^{0.6})$ positive gaps. The remaining list of $j=q-p$ sources passes all its suffix tests. Its score must exceed $AG-p=d\kappa B+O_Y(B^{0.6}+1)$, since the whole prefix passes. Thus $(j-Ag_j)/j\ge s_c-O_Y(B^{-0.4})$. One and the same positive integer $y\le Y$ occurs infinitely often. Its deterministic orbit has arbitrarily long distinct consumed prefixes and hence never repeats; for a positive integer orbit this implies divergence to infinity (every finite set is visited only finitely many times). Placing the additional restriction that the input eventually repeats makes this conclusion impossible for the selected $y$, which proves the second sentence of clause (b).

## 8. What the argument uses, and what it does not give

**It uses** the counted paths of
[[theory/g2_divergence/L13522_counted_predecessor_paths_arc_bound/_index|L13522]]
with their bound along the path, in sections 1, 3 and 5; the descent
R1, the parents and the padding R3 and the exit inequality R5 of
L13523; and two results of Tao's paper,
[[../library/tao_2019_almost_all_orbits/proposition_1_14|Proposition 1.14]]
in section 4 and
[[../library/tao_2019_almost_all_orbits/proposition_1_11|Proposition 1.11]]
in section 6. Sections 6 and 7 do not use L13522.

**It does not give** a zero logarithmic density for the set
$\mathcal E$, nor a power saving for its count. Clauses (a) and (b)
leave the case of equality, a fixed head whose score fractions have
upper limit exactly $s_c$, undecided. A zero logarithmic density does
not give a power saving: a set with $\lfloor2^{B-\sqrt B}\rfloor$
members in each bit shell has a convergent sum of reciprocals and
population exponent one.

**What the argument needs of the map.** The parents of section 3 are
the exact inverse values $(2^e v-1)/3$, the counted paths are those of
the ordinary map, and the offsets of section 4 are those of the map
with $3x+1$. None of these inputs is available for a map with other
gaps or another offset. A parity word or a 2-adic start supplies no
positive head for section 5, and a cycle has only finitely many
distinct odd terms.
