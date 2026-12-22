---
name: theory/models_computation/tao_power_rate/L14165_three_macroscopic_translates/_proof
desc: |
  Bound an integral over scales by a real cube average.
  Restart the three counts to treat large differences between
  exponents, then round the remaining differences at first
  entry into a band. Recover the law from centered products.
tags: []
sources: []
created: 2026-12-22T05:57:12Z
updated: 2026-12-22T05:57:12Z
---

# theory/models_computation/tao_power_rate/L14165_three_macroscopic_translates/_proof

***

For [[theory/models_computation/tao_power_rate/L14165_three_macroscopic_translates/_index|the three observations in L14165]]
we derive the estimate for the centered triple product used in
`triple_independence` in
`paper/parts/p02_two_starts/three_translates.tex`. File names
without a directory below refer to `paper/parts/p02_two_starts/`.
We use the cube integral over real arguments, the comparison
of odd counts at different scales and the pair law.

## 1. Completed labels

Fix $F,I,a,B$ as in the statement. If $x\notin F$, starting
at $Tx$ preserves the first visit to $F$ and the component
on a miss. Thus $L_F(Tx)=L_F(x)$ off $F$, as in `tracks_label`
and `tracks_labels_and_marks` in `several_tracks.tex`.
By `landing_law` (d) in
`paper/parts/p01_one_random_start/landing_law_and_densities.tex`,
the law of any function with this invariance converges in total
variation on its range for uniform starts through $X$. Write
$\nu$ for the resulting probability on the countable label
space, assigning zero to unattained labels. This is the law
in `tracks_label_densities`.

Fix three sets $S_i$ of labels and put
$$
 f_i(y)=1_{\{L_F(y)\in S_i\}},\qquad
 g_i(y)=f_i(y)-\nu(S_i).
$$
Each $f_i$ is a mark with $d(f_i)=\nu(S_i)$. For $y\le0$
use a separate label outside all three sets, so $f_i(y)=0$
before centering. For real $w$, integers $d_i$ and real
$0\le b_i\le B$ with $d_1=b_1=0$, set
$$
 \Xi(w,\mathbf d,\mathbf b)=\frac1{|I|}\int_I
   \prod_{i=1}^3g_i\bigl(\lfloor2^w3^{d_i}(z+b_i)\rfloor\bigr)\,dz,
 \qquad D(\mathbf d)=\max_i d_i-\min_i d_i .
$$
This is `shifts_and_residues_real` in `shifts_and_residues.tex`.
Write $\mathcal B$ for the compact set of these shifts with
$b_2\ge a$ and $b_3-b_2\ge a$. We may assume $2a\le B$.

## 2. Integrating over the scale

We prove `cube_scale_average` in `uniformity.tex` for these
three rows. The needed conclusion is
$$
 \sup_{\mathbf b\in\mathcal B,\ \mathbf d\in\mathbb Z^3,\ d_1=0}
    \int_{-1}^0|\Xi(L+t,\mathbf d,\mathbf b)|\,dt=o(1)
           \qquad(L\to\infty).                                      \tag{1}
$$
The exponents are fixed in each integral and unrestricted
in the supremum.

First derive the case of `cube_weighted_forms` that we use.
For real bounded measurable functions of compact support put
$\Delta_h U(v)=U(v)U(v+h)$. For the real cube norm, integrating
out the last increment gives
$$
 \|U\|_{U^3(\mathbb R)}^8
  =\iint\left(\int\Delta_l\Delta_h U(v)\,dv\right)^2dh\,dl .
$$
For $b=b_2$, $c=b_3$ let
$$
 A=\iint U(v)p_1(r)p_2(v+br)p_3(v+cr)\,dv\,dr .
$$
Cauchy–Schwarz in $r$ and expansion with second point $v+h$
give $|A|^2\le\|p_1\|_2^2 A_1$, where
$$
 A_1=\iiint\Delta_h U(v)\Delta_h p_2(v+br)
                \Delta_h p_3(v+cr)\,dv\,dr\,dh .
$$
Change $r$ to $y=v+br$ and apply Cauchy–Schwarz in $(y,h)$.
The squared norm of $\Delta_h p_2(y)$ there is $\|p_2\|_2^4$.
At fixed $y$, changing $v$ by $l$ changes $v+cr$ by
$\alpha l$ with $\alpha=1-c/b$. Returning to $r$ restores
one of the two Jacobians, giving
$$
 |A_1|^2\le b^{-1}\|p_2\|_2^4
    \int \Delta_l\Delta_h U(v)\,
         \Delta_{\alpha l}\Delta_h p_3(v+cr)\,dv\,dr\,dh\,dl .
$$
Integrate first in $r$, with factor $1/c$, then in $v$.
Cauchy–Schwarz in $(h,l)$ and rescaling $l$ in the second
square bound the last integral by
$\|U\|_{U^3}^4\|p_3\|_{U^3}^4/(c\sqrt{|\alpha|})$. Hence
$$
 |A|^8\le \frac{\|p_1\|_2^8\|p_2\|_2^8
                  \|p_3\|_{U^3}^8\|U\|_{U^3}^8}{b c^2(c-b)} .
$$

In (1) put $r=2^t$, $v=rz$ and multiply the inner integral
by its sign. The measure becomes $dv\,dr/(|I|r^2\ln 2)$ on
$1/2\le r\le1$, $v\in rI$. Partition this range of $r$ into
$O(1/\eta)$ intervals of length at most $\eta$, $0<\eta<1$.
On a piece $J$ with left endpoint $r_0$ replace $rI$ by $r_0 I$.
The total error is $O_I(\eta)$ by movement of the endpoints.
Take $p_1$ to be the sign times $1_J(r)/(|I|r^2\ln 2)$, and
$$
 U(v)=1_{r_0 I}(v)g_1(\lfloor2^Lv\rfloor),\qquad
 p_i(y)=1_{[\min I/2,\max I+B]}(y)
        g_i(\lfloor2^L3^{d_i}y\rfloor)\quad(i=2,3).
$$
Then $\|p_1\|_2\ll_I\sqrt\eta$. The other $p_i$ are bounded
by one on a fixed interval, so $\|p_2\|_2$ and $\|p_3\|_{U^3}$
are bounded uniformly. For the latter the base and its three
neighbors already range over a bounded box.

Section 4 of the
[[theory/models_computation/tao_power_rate/L14164_cube_averages_of_marks/_proof|proof of L14164]]
gives $\|1_D(v)g_1(\lfloor Yv\rfloor)\|_{U^3(\mathbb R)}=o(1)$
uniformly over intervals $D\subset[0,K]$ for fixed $K\ge1$
as real $Y\to\infty$. Take $Y=2^L$, $K=\max(1,\max I)$.
Thus $\|U\|_{U^3}=o(1)$ uniformly. Since $b,c-b\ge a$,
the pieces together cost $O_I(\eta)+O_{a,B,I}(\eta^{-1/2})o(1)$.
Take $L\to\infty$ before $\eta\downarrow0$. This proves (1).

## 3. Restart and normal comparison

Until we use (1), allow all $\mathbf b$ of Section 1, even
coincident shifts. Put $\theta=\log_2 3$, $\gamma=1-\theta/2$.
We give the inputs from `shifts_and_residues.tex` at three rows.

**Arithmetic input.** We use the
[[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|Subspace Theorem in (1.1)]]
in the normalization of `eng_subspace_theorem` and
`rem_subspace_theorem_form` in
`paper/parts/p07_machinery/separation_lemmas.tex`. For fixed
$q\ge2$ take $q$ fixed independent rational linear forms
$L_{i,v}$ at each $v\in\{\infty,2,3\}$. For each $\epsilon>0$
the nonzero integer vectors satisfying
$$
 \prod_{v\in\{\infty,2,3\}}\prod_{i=1}^q |L_{i,v}(x)|_v
            \le\|x\|_\infty^{-\epsilon}
$$
lie in finitely many proper rational subspaces. Here
$|p|_p=p^{-1}$ and $\|x\|_\infty=\max_i|x_i|$. Indeed a
primitive vector has all finite maximum norms one, so its
projective height is $\|x\|_\infty$. Removing a common integer
factor $g>0$ divides the left side by $(g|g|_2|g|_3)^q\ge1$.

Here is its use in `lem_occupied_cells`, the ineffective
step in `prop_low_frequency_mass` behind the restart.
For integers $|c_i|\le3$, $c_0\ne0$ and
$$
 \left|\sum_{i=0}^{m-1}4^{m-1-i}3^i c_i\right|\le2\cdot3^m ,
$$
fix an integer $P\ge10^5$. Group the nonzero terms in order
of increasing exponent of four, breaking at gaps greater
than $m/P$. There are at most $P+1$ groups. A group spanning
exponents $s_j$ to $t_j$ has sum
$x_j=4^{s_j}3^{m-1-t_j}u_j$, where
$|u_j|\le12\cdot4^{t_j-s_j}$ by geometric summation and
$\nu_2(u_j)\le1$ by the first term modulo four. The orders
at two of the $x_j$ thus have pairwise gaps greater than
$2m/P-1$. No fixed rational relation can recur as $m\to\infty$
since one nonzero term would have uniquely least order.

If $\sum_j(t_j-s_j)\le m/1000$ infinitely often, pass to
a subsequence with a fixed number $q$ of groups. The product
for coordinate forms is at most $\prod_j|u_j|$. Replace
the last form at infinity by the sum, retaining independence.
Since $t_q=m-1$, this multiplies the bound by at most
$8(3/4)^m4^{t_q-s_q}$. The resulting bound is below
$2^{-m/3}$ for large $m$ since $\theta<8/5$. Yet
$\|x\|_\infty\le12\cdot4^m$. For $q\ge2$ the theorem with
$\epsilon=1/8$ forces a recurring relation. For $q=1$ use
$|x||x|_2|x|_3\ge1$. Thus for large $m$ the short gaps
have total length greater than $m/1000$. Removing the first
$\lceil m/10000\rceil$ positions and a crossing short gap
leaves at least $m/2000$ in short gaps. Divide the remaining
positions into cells of length $\lceil m/P\rceil$, shortening
the last. The cells containing a nonzero digit cover these
gaps when extended one cell length on either side. Each
extended cell has length at most $6m/P$, so at least
$P/12000$ cells are occupied.

**One block.** In `prop_real_interval_restart` take
$D(\mathbf d)\le w^{0.62}$ and even $0.02w\le n\le0.2w$.
Choose the first $p$ minimizing $d_p$. With independent
uniform $\phi\in[0,1)$ and $u\bmod 2^n$ let $J_i$ count
the odd departures in the first $n$ shortcut steps from
$$
 3^{d_i-d_p}u+
 \left\lfloor3^{d_i-d_p}\phi+2^w3^{d_i}(b_i-b_p)\right\rfloor .
$$
One can take positive lifts since the parities depend only
on the residue. Each odd slope permutes residues and the
parity word of a uniform residue is fair. Indeed after $j$
steps adding $2^j$ to the input preserves the first $j$
parities and changes the site by a power of three, hence
flips the next parity. The words need not be independent
across rows. The restart gives, uniformly in these parameters,
$$
 \Xi(w,\mathbf d,\mathbf b)=
 \mathbb E\Xi\bigl(w-n+\theta J_1,(d_i+J_i-J_1)_i,\mathbf b\bigr)
       +O(w^{-0.009}) .
$$
The inner integral uses a fresh common real point. Row one
sets the height even when $p\ne1$.

**Several blocks.** Suppose $w\to\infty$,
$D(\mathbf d)=o(w^{0.62})$ and $\delta>0$ is fixed and
sufficiently small. By `lem_shifts_normal_counts` we can
iterate with fresh draws, choosing the minimizing row and
intercepts anew at each step. The number of blocks is fixed
at this $\delta$, with deterministic even lengths $n_j$ such that
$$
 w_*=w-\gamma\sum_j n_j=\delta w+O_\delta(1).
$$
Let $A_i=\sum_j(J_{i,j}-n_j/2)$ for the counts of these
blocks. Put $v_\delta=(1-\delta)/(4\gamma)$ and
$$
 W=w_*+\theta A_1,\qquad d'_i=d_i+A_i-A_1,\qquad
 Y_\delta=\Xi(W,\mathbf d',\mathbf b).
$$
The conclusions we use, allowing varying shifts, are
$$
 \Xi(w,\mathbf d,\mathbf b)=\mathbb E Y_\delta+o(1),\qquad
 \mathbb E A_i=0,\qquad \mathbb E A_i^2=v_\delta w+O_\delta(1).
                                                                    \tag{2}
$$
Each row continues freely even if a restart bound fails.
The probability of a failure is $o(1)$ at fixed $\delta$
and is included in the error. On any subset of rows with
all pairwise $|d_i-d_j|/\sqrt w\to\infty$, their
$A_i/\sqrt w$ converge jointly to independent $N(0,v_\delta)$
variables. Whenever the whole vector $\mathbf A/\sqrt w$
converges in law to $\mathbf Z$, the same lemma permits
replacing all $A_i$ in $\mathbb E Y_\delta$ by
$\lfloor Z_i\sqrt w\rfloor$ at cost $o(1)$. This applies
also to coincident limiting coordinates.

**One independent row.** The input `tracks_normal_averages`
in `several_tracks.tex` gives, for a fixed mark $f$, a fixed
bounded interval $J$ of positive arguments, $Z$ centered
normal of fixed positive variance and $H/w\to\delta$ at
each fixed $\delta>0$,
$$
 \lim_{\delta\downarrow0}\limsup_{w\to\infty}
 \left\|\mathbb E_Z f\bigl(\lfloor2^H3^{\lfloor Z\sqrt w\rfloor}z
                   \rfloor\bigr)-d(f)\right\|_{L^2(J,dz)}=0 .
$$
Suppose for each sufficiently small fixed $\delta$ we have
$\mathbf A/\sqrt w\Rightarrow\mathbf Z$ with a fixed coordinate
$Z_k$ independent of the other two jointly. The arguments
before flooring in $Y_\delta$ are $2^{w_*}3^{d_i+A_i}(z+b_i)$.
After the replacement, average row $k$ first at fixed $z$ and bound
each remaining factor by one. Replace the variance of $Z_k$
by $1/(4\gamma)$ at cost $O(\delta)$, since the derivative
of a centered normal density in its variance $v$ has first
norm at most $1/v$. Take $H=w_*+\theta d_k$ and
$J=[\min I,\max I+B]$. Since $|d_k|\le D(\mathbf d)=o(w)$,
$H/w\to\delta$. Cauchy–Schwarz on $I+b_k\subseteq J$ and
the displayed estimate give $\Xi(w,\mathbf d,\mathbf b)\to0$
on taking $w\to\infty$ before $\delta\downarrow0$. This is
the implication in `triple_one_row`.

## 4. Two exponents can stay close

We derive `triple_spread`. Along every sequence with
$$
 w\to\infty,\qquad D/\sqrt w\to\infty,\qquad D=o(w^{0.62}),
 \qquad D=D(\mathbf d),
$$
we claim $\Xi(w,\mathbf d,\mathbf b)\to0$. When all three
absolute gaps divided by $\sqrt w$ tend to infinity, the
joint normal limit and Section 3 suffice. With just one
separated row, knowing its independence from each of the
other rows separately would be insufficient.

Let $M$ be the limit as $m\to\infty$ of the supremum of
$|\Xi|$ over $w\ge m$, $m\sqrt w\le D\le w^{0.62}/m$
and all allowed shifts, including coincident ones. The sets
decrease and are nonempty. Every sequence in the claim has
upper limit at most $M$ in modulus, and choosing within
$1/m$ of each supremum gives a sequence attaining the limit.
Suppose $M>0$ and take any such maximizing sequence. Pass
to limits of all signed gaps divided by $\sqrt w$ in the
extended reals. Two finite limits would bound $D/\sqrt w$.
No finite limit would give the case already proved. Thus
for some permutation $i,j,k$ we have
$$
 (d_i-d_j)/\sqrt w\to c\in\mathbb R,\qquad
 \min(|d_k-d_i|,|d_k-d_j|)/\sqrt w\to\infty .
$$

For fixed small $\delta$, (2) gives, with probability tending
to one, $\max_r|A_r|\le w^{0.55}$, all changes in gaps at
most $D/2$ in modulus and both gaps involving $k$ at least
half their original absolute sizes. Indeed the second moments
are $O_\delta(w)$ and each of those two gaps is much larger
than $\sqrt w$. There
$$
 W=\delta w+O_\delta(w^{0.55}),\qquad D/2\le D(\mathbf d')\le3D/2 .
$$
Any selection of these outcomes satisfies both spread
conditions at height $W$. Hence $|Y_\delta|\le M+o(1)$
uniformly there. Since $|Y_\delta|\le1$ everywhere and
$\mathbb E|Y_\delta|\ge|\mathbb E Y_\delta|\to M$, it follows
that $\mathbb E\bigl||Y_\delta|-M\bigr|\to0$. We may thus
also require $|Y_\delta|=M+o(1)$ on events of probability
tending to one. These requirements still allow a selection
from any event of probability bounded below away from zero.

If $c\ne0$, take $Q=(d'_i-d'_j)/\sqrt w$. By (2),
$\mathbb E Q\to c$ and $\limsup\mathbb E Q^2\le c^2+1/\gamma$.
Since
$$
 |\mathbb E Q|\le |c|/2+
      \sqrt{\mathbb E Q^2\,\Pr(|Q|>|c|/2)},
$$
we can select outcomes with $|Q|>|c|/2$ at every small
fixed $\delta$. Take $\delta_l\downarrow0$. For each $l$,
first fix $\delta_l$ and then choose $w$ so large that the
selected outcome has
$$
 l\le W\le2\delta_l w,\qquad D(\mathbf d')\le W^{0.62}/l,\qquad
 \bigl||Y_{\delta_l}|-M\bigr|\le1/l
$$
and both remaining gaps at least $l\sqrt W$ in modulus.
The gap of $i,j$ divided by $\sqrt W$ now exceeds
$|c|/(2\sqrt{2\delta_l})$ in modulus. This gives a maximizing
sequence with all gaps diverging on its own square-root
scale, a contradiction.

Thus $c=0$. At every fixed sufficiently small $\delta$,
$(A_i-A_j)/\sqrt w\to0$ in probability. Otherwise along a
subsequence its modulus lies in a compact subinterval of
$(0,\infty)$ with probability bounded below, using (2) for
the upper cutoff. Select outcomes there as above at fixed
$\delta$. Since $W/w\to\delta$, a further subsequence has
$(d'_i-d'_j)/\sqrt W$ tending to a finite nonzero limit,
just excluded for maximizing sequences. The normal comparison
on rows $i,k$ therefore gives
$$
 (A_i,A_j,A_k)/\sqrt w\ \Rightarrow\ (Z,Z,Z')
$$
with $Z,Z'$ independent of law $N(0,v_\delta)$. Row $k$
is independent of the other two jointly in this limit.
Section 3 forces $M=0$, proving the claim.

## 5. First entry into a band

In particular
$$
 \lim_{R\to\infty}\limsup_{w\to\infty}
 \sup_{\mathbf d,\mathbf b:\ R\sqrt w\le D(\mathbf d)\le2w^{0.6}}
            |\Xi(w,\mathbf d,\mathbf b)|=0 .                         \tag{3}
$$
Indeed a failure would give a sequence as in Section 4,
since $2w^{0.6}=o(w^{0.62})$. This verifies the hypothesis
`shifts_and_residues_spread` of `lem_band_reduction` in
`shifts_and_residues.tex`. At a first stop for excess spread,
the retained block changes any gap by at most $2w^{0.51}$
from the preceding height $w$. The new spread lies between
$(w')^{0.6}$ and $w^{0.6}+2w^{0.51}\le2(w')^{0.6}$ at the
new height $w'$. Such first stops are disjoint, so (3)
controls their total contribution.

Here are the conclusions of `lem_band_reduction` and
`lem_phase_first_entry` that we use. For each fixed large
integer $L$ and all sufficiently large real $N$,
$$
 \Xi(N,\mathbf0,\mathbf b)=
  \mathbb E[1_E\Xi(L+t,\mathbf d,\mathbf b)]+e_{N,L},
 \qquad
 \lim_{L\to\infty}\limsup_{N\to\infty}
        \sup_{\mathbf b}|e_{N,L}|=0 .
$$
On $E$, $-1<t\le0$, $d_1=0$ and $D(\mathbf d)\le2(L+t)^{0.6}$.
The measure $\Pr(E,t\in\cdot)$ is dominated by the law of
the first height at most $L$, minus $L$, of the walk from
$N$ with independent increments $-1+\theta\xi$ for fair
bits $\xi$. For every interval $J\subseteq[-1,0]$ the upper
limit as $N\to\infty$ of the latter probability is at most
$C|J|$ with $C$ absolute.

Now restrict $\mathbf b$ to $\mathcal B$. We derive the
application of `cor_shifts_entry_average` because the
exponents may depend on $t$. Discard $D>R\sqrt L$ using
(3), with cost tending to zero as $L\to\infty$ and then
$R\to\infty$. Otherwise $|d_i|\le R\sqrt L$. Round $d_2,d_3$
to multiples of $\lceil\epsilon\sqrt L\rceil$. The input
`lem_one_path_comparisons` (b) bounds the mean change of
$f_i(\lfloor2^v z\rfloor)$ when $v$ changes by $\theta h$,
$h\in\mathbb Z$, by $O((1+|h|)/\sqrt{\min(v,v+\theta h)})$
for both heights large and $z$ uniform on any $I+b_i$.
Here the heights before and after rounding exceed $L/2$
for large $L$ at fixed $R,\epsilon$. Thus the cost in
$\Xi$ is $O(\epsilon+L^{-1/2})$ uniformly in $t$.

Bound the selected modulus by the sum over the
$O((1+R/\epsilon)^2)$ representatives. For fixed $L$ each
summand is continuous in $(t,\mathbf b)$ by dominated
convergence, since the floor boundaries have measure zero
in $z$. On any sequence of shifts take a subsequence converging
in $\mathcal B$. The sums then converge uniformly in $t$.
Upper sums and the interval bound for the unnormalized
measure on $E$ bound the upper limit of the expectation by
$C$ times the Lebesgue integral of the limiting sum. By (1)
this tends to zero as $L\to\infty$ at fixed $R,\epsilon$.
Thus, taking $N\to\infty$, $L\to\infty$, $\epsilon\downarrow0$
and $R\to\infty$ in order, we get
$$
 \sup_{\mathbf b\in\mathcal B}|\Xi(N,\mathbf0,\mathbf b)|
                  \longrightarrow0 .
$$

## 6. Integer starts and the product law

Set $N=\log_2 X$ and $\mathbf b=(0,h/X,k/X)$. The floors
are exactly $\lfloor Xz\rfloor$ plus $0,h,k$. Rounding at
the two ends of $XI$ changes the law of the first floor
by $O_I(1/X)$ in total variation. Thus
$$
 \mathbb E[g_1(x)g_2(x+h)g_3(x+k)]=o(1)
$$
uniformly in the indicated integers. The one-site laws
converge uniformly to $\nu$ by subtracting prefix counts.
All endpoints lie between $X\min I$ and $X(\max I+B)$,
so each prefix has total error $o(X)$ in counts.

For the two-site terms we give the extension to
`prop_label_shift_law` from the interval in
[[theory/models_computation/tao_power_rate/L14137_marks_at_macroscopic_translates/_index|the pair law L14137]].
Under the stated Subspace Theorem it gives the product law
in total variation for a fixed mark vector at $y,y+q$,
$y$ uniform in $[Y,2Y)$, uniformly for integer $q$ between
any two fixed positive multiples of $Y$. Encode the countably
many labels injectively in $[0,1]$. This single mark is
invariant off $F$, so decoding gives the label pair law.

For fixed $c>0$ partition $[1,cX)$ from the top into
$[Y,2Y)$ with $Y=cX/2^j$, $1\le j\le m$, leaving a prefix
of size at most $cX/2^m+1$ for large $X$. On each fixed
piece $aX\le q\le BX$ lies between fixed positive multiples
of $Y$. The error in counts for every pair event is
$o(X)$ on these finitely many pieces. Letting $m$ tend to
infinity gives $o(X)$ on the whole prefix, uniformly in
$q$ and the event. Subtract two prefixes to get the law
on any fixed positive interval dilated by $X$. Including
either endpoint changes at most one integer.

For the pair starting at $x+h$, take any sequence and pass
to a subsequence with $h/X$ converging. Replacing $I+h/X$
by its limiting interval before dilation changes $o(X)$
integers. The shift $q=k-h$ still lies in $[aX,BX]$.
This proves uniformity also for this pair.

Expand each $f_i=g_i+\nu(S_i)$. Every term containing a
centered factor is $o(1)$, giving limit $\prod_i\nu(S_i)$
for each fixed rectangle of labels. Choose finitely many
labels of mass at least $1-\epsilon$ in total. Sum the
uniform errors over the finitely many singleton triples
in this box. Outside it the sampled mass is at most
$3\epsilon+o(1)$ by the marginal laws and the product
mass at most $3\epsilon$. Sending $\epsilon$ to zero proves
uniform convergence in total variation.

Finally let $F$ contain all the defects of a given mark
vector. Its value is constant up to and including the first
visit to $F$. Two paths missing $F$ in the same component
meet, so their vectors also agree. Hence the vector is a
function of the completed label. This function sends $\nu$
to its natural law $\mu$, and applying it at each of the
three sites can only decrease total variation distance.
