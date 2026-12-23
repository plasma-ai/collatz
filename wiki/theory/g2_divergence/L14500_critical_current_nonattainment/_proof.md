---
name: theory/g2_divergence/L14500_critical_current_nonattainment/_proof
desc: |
  Approximate a clipped ternary density by differences of
  potentials. The local limits forced by equality cost too much
  on a branch without charges.
tags: []
sources: []
created: 2026-12-23T07:35:49Z
updated: 2026-12-23T07:35:49Z
---

# theory/g2_divergence/L14500_critical_current_nonattainment/_proof

[[theory/g2_divergence/L14500_critical_current_nonattainment/_index|..]]

Use the [statement](_index.md) and its notation. Natural
logarithms are written $\ln$. Write $b(S)=\sum_{n\in S}b_n$.
The finite constraints are feasible by sending $b_y$ down the
chain of doublings of $y$, starting just outside the box.
Strict convexity gives uniqueness on the counted edges. For a
potential $\phi$ vanishing above $X$ put
$\Delta\phi(n)=\phi(Tn)-\phi(n)$. Then
$$
 \sum_{n\le2X}g_n\Delta\phi(n)=\sum_{y\le X} b_y\phi(y).
 \tag{1}
$$
Indeed all edges incident to the box start at most at $2X$.

## 1. Densities and averaging

Take independent gaps $G_i$ with probabilities $2^{-g}$ at
integers $g\ge1$. Put
$$
 H_i=\sum_{a=1}^i G_a,\qquad Y_j=\sum_{i=1}^j3^{i-1}2^{-H_i},
 \qquad R_j(v)=3^j\Pr(Y_j\equiv v\bmod 3^j),\qquad R_0=1.
$$
By [[theory/models_computation/tao_power_rate/L13779_sharp_ternary_density_tails_and_collision_growth/_index|L13779(a)]]
these densities converge in $L^1(m)$ to $R$ on the ternary
integers. We have $0<K<\infty$,
$m(\sup_j R_j>t)\ll t^{-2}$ for $t\ge2$ and
$\int R_j^2\,dm\asymp j$ for large $j$.

We need the following rate with an absolute $\beta>0$,
$$
 \|R_j-R_d\|_1\ll\exp(-\beta\ln^2 d)\qquad(j\ge d\ge2).
 \tag{2}
$$
Use [[theory/models_computation/tao_power_rate/L13756_uniform_absolute_continuity_physical_entrance_laws/_proof|L13756, Step 1(3)]]
at zero excess. In that proof $F_h^{(0)}$ is the expected
chi-square information of digit $h$ given the lower digits
and gap total at depth $h$. It is nonincreasing, at most two,
and $F_{12v}^{(0)}\ll(\ln(2v)/v)F_v^{(0)}$. Iterate on powers
of twelve from the first above $\sqrt h$ to the last at most
$h$. There are order $\ln h$ factors, each $O(h^{-1/3})$.
Thus $F_h^{(0)}\ll\exp(-\beta_0\ln^2 h)$ for some $\beta_0>0$.
Forgetting the gap total can only decrease this information
by convexity. The lower $h$ digits are unchanged at later
depths. The $L^1$ distance of the law of digit $h$ from
uniform given its lower digits, averaged over them, is at most
$\sqrt{F_h^{(0)}}$ by Cauchy-Schwarz. This bounds
$\|R_h-R_{h-1}\|_1$. Summing gives (2), also for $j=\infty$.

For $F=\min(R_d,L)$, $L\ge2$, the tail bound gives
$$
 \int(R_d-L)_+\,dm\ll L^{-1},\qquad
 \int R_d F\,dm=\int F^2\,dm+O(1),\qquad
 \int R_d F^2\,dm\ll L. \tag{3}
$$
For the last estimate split at $L$ and integrate the third
moment below $L$. When $L\to\infty$ and
$L\exp(-\beta\ln^2 d)=o(1)$, the clipped square integral
is asymptotic to $K\ln L$. Indeed clipping and squaring has
Lipschitz constant $2L$, and
$\int\min(R,L)^2\,dm=\int_0^L 2t\,m(R>t)\,dt$.

By [[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778(a,b)]]
a component $C$ has density $p_C$ and its proportion on
$I_\ell=[2^\ell,2^{\ell+1})$ with weights $1/n$ is
$p_C+O(\ell^{-1/6})$. Membership is determined by the tilted
minimum since it is on the same orbit. By
[[theory/models_computation/tao_power_rate/L14132_predecessors_in_every_dyadic_interval/_index|L14132]]
every $P_y$ has a density and $\lambda_y\gg1/y$ if $3\nmid y$.
Every component contains an odd unit modulo three, by following
an odd step and the ensuing halvings. Hence $p_C>0$.

Use $S$ for $C$, $P_y$, $C\setminus P_y$ with $y\in C$, or
all integers. Write $p_S=d(S)$. Each membership test is
unchanged by $T$ off a fixed finite set. In particular the
even and odd members each have density $p_S/2$, since the
even test agrees with that on the half argument except
finitely often.

On subintervals of $I_\ell$, optionally of one parity, a
function of residues modulo $3^j$ with $j=O(\sqrt\ell)$
and polynomial bound in $\ell$ can be replaced in a sum over
$S$ by its uniform period mean. The error is
$O_A(2^\ell\ell^{-A})$ for any fixed $A$, or $O_A(\ell^{-A})$
with weights $1/n$ by partial summation. For lengths less than
$2^{\ell/2}$ use the trivial bound. Otherwise apply
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897(1)]]
with step one or two and time $\lfloor\ell/4\rfloor$. This
time exceeds one eighth the binary log of the number of
indices for large $\ell$. The step times the modulus is below
any fixed positive power of that number. No orbit from the
octave can yet see a defect since $Tn\ge n/2$. The endpoint
determines the mark. Use the conditional bound in each residue,
weighted by its frequency, requesting enough extra powers for
the supremum. Rounding the frequencies costs at most the period
times the supremum in the unweighted sum. The step is invertible
modulo the period.

## 2. A comparison current and the upper bound

Write $r(t)=(e+t)\ln^2(e+t)$, so $w_n=n/r(\ln n)$.
For the vector $v$ of the statement,
$$
 \sum_y|Dv(y)|<\infty,\qquad \sum_{y\in C}Dv(y)=cp_C.
 \tag{4}
$$
Removing the cap changes $v$ by an absolutely summable vector.
Its mass per octave is $O(1/(\ell\ln^2\ell))$ by (3) and
direct period averaging. Here and for uncapped differences
the rounding error in a harmonic sum is
$O(3^{2\sqrt\ell+O(1)}2^{-\ell})$, by the period and the bound
$R_j\le3^j$. The operator $D$ has norm at most two on $\ell^1$.

Splitting the first gap at one gives, for $j\ge1$,
$$
 R_j(y)=\tfrac12 R_j(2y)
       +\tfrac32[\,y\equiv2\bmod3\,]R_{j-1}((2y-1)/3).
 \tag{5}
$$
The second term is omitted outside the class. For $y\in I_\ell$
let $j=\lfloor\sqrt\ell\rfloor$. In the uncapped incoming
terms use depth $j$ at $2y$ and $j-1$ at $(2y-1)/3$.
The neighboring depths differ by bounded amounts, so (2) and
direct averaging over the predecessor intervals give a summable
absolute error per octave. Split at octave boundaries and use
that step two is invertible modulo powers of three. Replacing
$3/(2y-1)$ by $3/(2y)$ costs $O(3^j2^{-\ell})$ per octave.
The remaining divergence vanishes by (5).

Summing $Dv$ through $N$ in $C$ gives the even currents on
$(N,2N]$ in $C$ minus the odd currents on $((2N-1)/3,N]$ there.
The capped density has mean $1+O(1/(\ell\ln^2\ell))$.
Section 1 and the parity densities give boundary limit
$p_C(\ln 2-\ln(3/2))/2=cp_C$. This proves (4).

Write $E_{X,S}$ for energy restricted to origins in $S$. We have
$$
 V_X\sim KJ_X,\qquad E_{X,S}(v)=p_S V_X+o(J_X),\qquad
 E_{X,C}(v)=p_C V_X+O(1). \tag{6}
$$
Indeed an octave has total energy asymptotic to
$K/(\ell\ln\ell)$, by Section 1 and
$r(\ell\ln2)\sim\ell\ln2\,\ln^2\ell$. Freezing $1/r$ at
the left endpoint costs a relative $O(1/\ell)$ against the
whole octave. Use the harmonic proportions for $S$ after
replacing the clipped square by its period mean. Natural
density gives proportion $p_S+o(1)$ by partial summation.
The rate for $C$ makes these errors summable. A partial last
octave costs $o(1)$.

In each component with $B_C\ne0$, given small $\epsilon>0$,
retain a current $0\le u\le v$ there whose divergence $Du$
is nonnegative and finitely supported, with total
$a=\sum_y Du(y)\ge cp_C-\epsilon$. Choose $M_0$ with
$\sum_{y>M_0}|Dv(y)|<\epsilon$. In the box through $Q>M_0$
keep the incident edges of $C$ and split their exterior ends
into separate terminals. Decompose the nonnegative flow into
paths from inputs or negative imbalances to outputs or positive
imbalances, and cycles. This follows by adjoining edges for
the imbalances and successively subtracting a path or cycle
of its minimum edge weight. Each subtraction exhausts an edge.
Keep just paths from exterior inputs to positive imbalances
through $M_0$. Their total is at least
$$
 \sum_{y\le M_0,\ y\in C}(Dv(y))_+
   -\sum_{y\le Q,\ y\in C}(-Dv(y))_+\ge cp_C-\epsilon .
$$
Take a coordinatewise subsequence as $Q$ tends to infinity,
using $0\le u_n\le v_n$. Every fixed equation passes to the
limit by finite degree. The retained sinks lie in a fixed
finite set, proving the assertion on the total.

Scale this current by $B_C/a$. Route the remaining finite
imbalance of total zero along finitely many paths in the
component, allowing negative signs. A component with $B_C=0$
needs only this finite routing. Only finitely many components
meet the support of $b$. Finite changes cost a bounded amount
as $X$ varies for each fixed trial. By (6), letting $\epsilon$
decrease after the upper limit gives
$$
 \inf_{Dg=b}\limsup_X E_X(g)/J_X\le
 A:=\frac K{c^2}\sum_C B_C^2/p_C. \tag{7}
$$

## 3. Potential differences on one range

Use the dual norm $\|f\|_*^2=\sum_n f(n)^2/w_n$. We construct
potentials $\Phi_X$ vanishing above $X$ such that
$$
 \|\Delta\Phi_X-{\bf1}_{n\le2X}w_nv_n\|_*=O(1),\qquad
 \Phi_X(y)=V_X/c+O_y(1)\quad\text{for fixed }y. \tag{8}
$$
The second estimate needs an additive bound. We will compare
the constant value at low sites with the actual clipped
second moments.

Take a smooth nonincreasing cutoff $\chi$ equal to one through
one and zero from two onwards. For large integers $k$ put
$$
 H=2^k,\qquad \psi_k(t)=\chi(t/H)-\chi(2t/H),\qquad
 W(t)=\psi_k(t)/r(t).
$$
Thus $W$ is supported in $[H/2,2H]$, with
$\|W\|_\infty\ll1/(Hk^2)$ and
$\|W'\|_\infty\ll1/(H^2 k^2)$. Define
$$
 d=\lceil\exp(B\sqrt k)\rceil,\quad M=\lfloor H/d\rfloor,\quad
 L=H/d^4,\quad F=\min(R_d,L),\quad \mu=\int R_d F\,dm .
$$
Choose fixed $B$ large enough that
$L\exp(-\beta\ln^2 d)=o(1)$ in (2). We have $\mu=O(k)$.
For $\ell$ with $I_\ell$ meeting the support in log coordinates,
$\ell\asymp H$ and $d<\lfloor\sqrt\ell\rfloor$ eventually.
Let $U_\ell$ be the capped density defining $nv_n$ on $I_\ell$.
Then uniformly on these octaves
$$
 \int (U_\ell-F)^2\,dm\ll\sqrt k,\qquad
 \left|\int U_\ell^2\,dm-\mu\right|\ll\sqrt k . \tag{9}
$$
Lowering the cap to $L$ costs $O(1+\ln(\ell\ln^2\ell/L))$
in second moment by integrating the inverse square upper
tail. This is $O(\sqrt k)$, and dominates the mean square
of that change. Changing depth at cap $L$ costs $o(1)$ in
both estimates by (2), since the squared difference is at
most $L$ times the absolute difference of the densities.
Use (3) for the last comparison with $\mu$.

With $t_n=\ln n$ and $V_k^*=\sum_n\psi_k(t_n) w_nv_n^2$,
direct period averaging in (9) gives
$$
 \|\psi_k(t_n)w_nv_n-W(t_n)F(n)\|_*^2\ll k^{-3/2},
 \qquad V_k^*=\mu\int_0^\infty W(t)\,dt+O(k^{-3/2}). \tag{10}
$$
Indeed the first square uses weight $\psi_k^2/(nr)$ and
the second sum weight $\psi_k/(nr)$, writing $r=r(t_n)$.
Their total weights are $O(k^{-2})$. On each octave the
period is $\exp(O(\sqrt H))$ and the capped functions have
polynomial size in $H$. Partial summation gives exponentially
small rounding error in $H$ since $n\ge e^{H/2}$ on the
support. Replacing $\sum_n W(t_n)/n$ by $\int W$ has the
same precision by the derivative bound.

Put
$$
 a(n)=\ln2-[n\text{ odd}]\ln3,\qquad
 h(n)=W(t_n)\big(F(n)-(\mu/c)a(n)\big),\qquad
 G(n)=\frac1M\sum_{i=M}^{2M-1}\sum_{j=0}^{i-1}h(T^j n).
$$
For any function $f$ write $\overline f(n)$ for the average
of $f(T^i n)$ over $M\le i<2M$. Then
$\Delta G=\overline h-h$. We show
$$
                     \|\overline h\|_*^2\ll k^{-2}. \tag{11}
$$

All terms are supported, as needed for $h,G,\overline h$,
on $H/3\le t_n\le3H$ because a step changes the logarithm by
at most $\ln2$ and $M=o(H)$. On this enlarged interval use
the mean square with weights $1/(Hn)$. For an absolute $a_0>0$
the mean squares of $\overline F-\mu$ and $\overline a-c$
are bounded respectively by
$$
 O(dL/M+L^2 e^{-a_0 d})+o(H^{-2}),\qquad
 O(1/M)+o(H^{-2}). \tag{12}
$$
To prove this, start with a fair binary word of length $2M$
giving departure parities. At date $i$ use only its preceding
$8d$ bits. If there are at least $d$ ones, the distances to
the last $d$ odd departures in reverse order give the successive
$H_j$ in the formula for $Y_d$. Indeed unwinding the affine
shortcut steps gives one term $3^{j-1}2^{-H_j}$ for each such
odd departure. All earlier terms vanish modulo $3^d$.
Thus these bits determine $F(T^i n)$. Set the truncated
observable to zero on failure. Failure has probability
$O(e^{-a_0 d})$ by the binomial tail. In an infinite fair
past the reverse gaps are independent with probabilities
$2^{-g}$, so the untruncated reading has mean $\mu$ and
second moment $O(L)$ by (3). The truncated mean differs by
$O(L e^{-a_0d})$ and its second moment is $O(L)$. Truncated
readings at separation at least $8d$ use disjoint bits.
Counting overlapping pairs gives variance $O(dL/M)$ for
their average. For actual integer inputs the square of the
error from truncation is bounded by $L^2$ times the average
failure indicator, by convexity. The observable $a$ uses
independent bits of mean parity one half.

These bounds transfer to the stated mean square on integers.
Every departure word of length $2M$ occurs on exactly one
class modulo $2^{2M}$. Indeed the two lifts of a length $i$
class differ after $i$ steps by $3^a$ where $a$ counts the
ones, so the next bits differ. The bounds by word functions above
have size $O(L^2+k^2)$ and period $2^{2M}=\exp(o(H))$.
Partial summation on the enlarged interval costs $o(H^{-2})$
in the mean square. This proves (12).

Moving $W$ outside the time average costs pointwise at most
$$
 \frac{O(1)}{Hk^2}\frac{M}{H}(\overline F+O(k)).
$$
By (12) this has root mean square $O(k/d)/(Hk^2)$.
For the remaining centered average use (12) with
$dL/M=O(d^{-2})$ and $\mu=O(k)$. Thus $\overline h$ has
root mean square $O(1)/(Hk^2)$. Multiplication of the mean
square by $O(H^2k^2)$ bounds the squared dual norm, giving
(11).

Now take
$$
 \phi_k(n)=\frac{\mu}{c}\int_{t_n}^{\infty}W(t)\,dt-G(n).
$$
Since $t_{Tn}-t_n=-a(n)+O(1/n)$, the difference of the first
term is $(\mu/c)W(t_n)a(n)$ with error
$O((1/H+1/n)/(Hk))$ on the enlarged interval and zero
elsewhere. Its squared dual error is $O(H^{-2})$. Subtracting
$\Delta G$ supplies $h-\overline h$. Thus (10) and (11) give
$$
 \|\Delta\phi_k-\psi_k(t_n)w_nv_n\|_*^2\ll k^{-3/2}.
 \tag{13}
$$
Below $H/3$ in log coordinates $G=0$, so the potential equals
$V_k^*/c+O(k^{-3/2})$ by (10). Above $3H$ it vanishes.
Only its value at low sites and its differences are needed.

## 4. The finite lower bound

Sum $\phi_k$ from a fixed sufficiently large $k_0$ through
the last $k$ with $4\cdot2^k\le\ln X$ to get $\Phi_X$.
The error supports in (13) have bounded overlap. Summing
their squared norms therefore costs $O(1)$. The $\psi_k$
telescope to one except on a fixed bottom range and at the
top where $t_n\gg\ln X$. Through $2X$ those ranges together
cost $O(1)$ in $E_X(v)$ by the octave estimate of Section 2.
All differences in the sum vanish for $n>2X$. For each fixed
$y$ all but finitely many of the terms use the constant low
value there. The errors $O(k^{-3/2})$ sum to a bounded amount
and $\sum_k V_k^*=V_X+O(1)$ over these same indices. This
proves both assertions of (8).

For a charged component put $\alpha_C=B_C/(cp_C)$ and
$\delta_n=g_n-\alpha_C v_n$ in $C$. Pair (1) with $\Phi_X$
on $C$, using that no edge crosses between components.
The fixed support of $b$ gives the first equality below.
The second uses (6) and (13).
$$
 \sum_{n\in C}g_n\Delta\Phi_X(n)=B_C V_X/c+O_b(1),\qquad
 \sum_{n\in C}v_n\Delta\Phi_X(n)=p_C V_X+O(1). \tag{14}
$$
Here and below, terms involving finite currents are restricted
to $n\le2X$. For the second equality it is important to pair
errors **before** summing over $k$. On the support of each
error in (13) the energy of $v$ is $O(1/k)$ by summing
$O(1/(\ell\ln\ell))$ over $\ell\asymp2^k$. Cauchy-Schwarz
gives pairing error $O(k^{-5/4})$, summable. The omitted
top and bottom cost $O(1)$ as above.

Subtract $\alpha_C$ times the second pairing from the first.
Estimate the difference between $\Delta\Phi_X$ and $w_nv_n$
against $\delta$ by (8). We obtain
$$
 \left|\sum_{n\le2X,\ n\in C} w_nv_n\delta_n\right|
 \ll_b 1+\sqrt{E_{X,C}(\delta)} .
$$
Set $\alpha_C=0$ on uncharged components and
$u_n=\alpha_{C(n)}v_n$ everywhere. Expanding the energy and
absorbing the linear errors from the finitely many charged
components gives, for every feasible $g$,
$$
 E_X(g)\ge \frac{V_X}{c^2}\sum_C B_C^2/p_C
           +\tfrac12 E_X(g-u)-O_b(1). \tag{15}
$$
By (6) and (7), and since a global solution restricts to
every box, the three leading coefficients in the statement
are all $A$.

## 5. Cutting a branch

Let $y\in C$ be nonperiodic. Exactly one edge leaves $P_y$,
the edge out of $y$, and none enters. A visit to $y$ from
$Ty$ would make $y$ periodic. Summing over origins in $P_y$
therefore gives
$$
 \sum_{n\in P_y}g_n\Delta\Phi_X(n)
   =\sum_{n\in P_y} b_n\Phi_X(n)+g_y\Phi_X(Ty).
 \tag{16}
$$
The sign is positive because the contribution at the far end
of the exiting edge remains in the sum. The complementary
sum on $C\setminus P_y$ subtracts this same boundary term.

By (6) and (8), for either side $S$ the squared dual norm of
$\Delta\Phi_X$ on that side is $p_S V_X+o(V_X)$. Indeed
the error in the norm itself is bounded. For any sequence of
feasible currents with cutoffs tending to infinity and
$E_X(g)=O(V_X)$, (16) and Cauchy-Schwarz give $g_y=O(1)$
since $\Phi_X(Ty)\sim V_X/c$. Along a subsequence with
$g_y\to z$ put $a=b(P_y)+z$. The two sides of the cut
together give, along this subsequence,
$$
 \liminf_X\frac{E_{X,C}(g)}{J_X}
 \ \ge\ \frac{K}{c^2}
 \left(\frac{a^2}{\lambda_y}
         +\frac{(B_C-a)^2}{p_C-\lambda_y}\right). \tag{17}
$$
For zero denominator the term is zero if its numerator
vanishes and infinite otherwise. The latter conclusion
follows directly by Cauchy-Schwarz with squared dual norm
$o(V_X)$. On every other charged component the argument
without a cut gives at least $KB_C^2/(c^2p_C)$.

For $0<\lambda_y<p_C$ the expression in parentheses exceeds
$B_C^2/p_C$ by
$$
 \frac{p_C}{\lambda_y(p_C-\lambda_y)}
       \left(a-\frac{\lambda_y B_C}{p_C}\right)^2 .
$$
The endpoint cases impose the same equality condition.
Consequently every feasible sequence with $E_X(g)/J_X\to A$ has
$$
                g_y\longrightarrow B_C\lambda_y/p_C-b(P_y).
 \tag{18}
$$
This includes the finite minimizers. For a fixed global
current attaining the lower limit $A$, (18) prescribes its
exact value at every fixed nonperiodic site. No uniformity
in $y$ is required.

## 6. The cost of those branch values

We show that for each fixed nonperiodic odd $y$ prime to three
and all sufficiently large $\ell$,
$$
 \sum_{\substack{n\in I_\ell\cap P_y\\n\ {\rm odd}}}
                      n\lambda_n^2\gg_y\ell . \tag{19}
$$
Every $n\in P_y$ is nonperiodic. First, for any nonperiodic
odd $n$ and every $j\ge1$ we have
$$
                     R_j(n)\ll n\lambda_n . \tag{20}
$$
In fact $R_1(x)\le2[3\nmid x]$ by summing over the two
possible gap parities. Expand the first $j-1$ gaps in
$R_j(n)$ by conditioning successively on the first gap.
Each admissible inverse step sends $v$ to $(2^g v-1)/3$
when integral, necessarily a positive odd integer. It leads
back to $v$ in exactly one odd return with gap $g$.
The term ending at $x$ with total gap $s$ is
$3^{j-1}2^{-s}R_1(x)$. The forward affine formula gives
$3^{j-1}2^{-s}\le n/x$. By L14132 this bounds the term by
a constant times $n\lambda_x$. The distinct inverse words
have distinct $x$ by determinism. Their visitor sets are
pairwise disjoint subsets of $P_n$, since visits to two
different such $x$ in succession would repeat $n$.
For any finite subfamily their densities thus sum to at
most $\lambda_n$. Passing to the supremum of finite partial
sums proves (20) without countable additivity of density.

For (19) take the odd inputs of $I_\ell$ and
$j=\lfloor\eta\ell\rfloor$ with fixed sufficiently small
$\eta>0$. Use L13897(1) with exponent one, time
$\lfloor\ell/4\rfloor$, time parameter $1/8$, step two and
$D=2^{\ell-1}$ indices. Choose $\eta$ so
$2\cdot3^j\le D^\delta$ for its exponent $\delta>0$.
As in Section 1, the endpoint determines the visitor mark.
Its unconditioned proportion tends to $\lambda_y>0$ on the
odd inputs. Thus in **every** ternary class the proportion is
at least $\lambda_y/2$ for large $\ell$. Each class contains
$\gg D/3^j$ odd inputs. Multiply these counts by the
nonnegative $R_j^2$ in each class, then sum. By (20) and
L13779(a),
$$
 \sum_{\substack{n\in I_\ell\cap P_y\\n\ {\rm odd}}}
 n\lambda_n^2\gg 2^{-\ell}
 \sum_{\substack{n\in I_\ell\cap P_y\\n\ {\rm odd}}}
 R_j(n)^2\gg_y\int R_j^2\,dm\gg j .
$$
The uniform lower bound in each class is essential here.
An absolute error in a joint probability alone could lose
the large terms of $R_j^2$.

Now choose $C$ with $B_C\ne0$ and an odd unit $z$ in $C$.
There are infinitely many $g\ge1$ with $2^g z\equiv4\bmod9$,
since two has order six modulo nine. The corresponding
odd units $y=(2^g z-1)/3$ all have next odd site $z$.
At most one is cyclic. Each forward orbit from the finite
support of $b$ uses only finitely many of them, since a
second visit to $z$ makes the rest periodic. Choose a
nonperiodic $y$ outside all those paths. For $n\in P_y$
we have $P_n\subseteq P_y$, hence $b(P_n)=0$.

A fixed current attaining lower limit $A$ would have
$g_n=B_C\lambda_n/p_C$ on all of $P_y$ by (18).
By (19) its energy on every large complete octave is
$\gg_{b,y}1/\ln^2\ell$. Summing over the last half of the
complete octave indices gives
$$
 E_X(g)\gg_{b,y}\frac{\ln X}{(\ln\ln X)^2},
$$
contradicting even a subsequence with $E_X(g)=O(J_X)$.
If all $B_C=0$, finite routing instead attains both infima.

Finally suppose the difference in the additive assertion
were bounded above along an unbounded sequence of cutoffs.
By (15) the finite minimizers would have bounded
$E_X(g^{(X)}-u)$ along it. Extract a coordinatewise limit
$g$ by a diagonal subsequence. Finite degree gives $Dg=b$
at every site and every finite partial sum gives the same
upper bound on $\sum_n w_n(g_n-u_n)^2$. Since
$E_X(u)/J_X\to A$ by (6), the triangle inequality gives
$E_X(g)/J_X\to A$, contradicting nonattainment. This proves
the asserted divergence for the exact baseline.
