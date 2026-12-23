---
name: theory/models_computation/tao_power_rate/L14502_runs_of_one_charge/_proof
desc: |
  Compare two surviving counts with coalescing Brownian motions,
  use first visits on each path and count boundaries of a run.
tags: []
sources:
  - "K. Frinkle and B. Nikzad, On Dyadic Anchor Streaks, Lambda-Class Records, and Signature Breaks, Hexagon 2612.00891v1 (2026), Theorem 7.5 and section 9 (question)"
  - "J. C. Lagarias and A. Weiss, The 3x+1 problem: two stochastic models (1992), Conjecture 1 (comparison)"
created: 2026-12-23T16:49:46Z
updated: 2026-12-23T16:49:46Z
---

# theory/models_computation/tao_power_rate/L14502_runs_of_one_charge/_proof

***

For [[theory/models_computation/tao_power_rate/L14502_runs_of_one_charge/_index|L14502]]
write $\theta=\log_2 3$. We use the results of the paper by their
labels. The proof of the run laws is in four steps. We prove the
assertions on the least charge separately at the end.

## 1. A pair that has yet to coalesce

Fix offsets $i\ne j$. We may fix the first $k$ low bits of the
common input, with $k$ fixed throughout this step. Use probabilities
conditional on that prefix. Put $D_v=p_i(v)-p_j(v)$ and let $\tau$
be the first time both sites and both counts coincide. Equal counts
at $v$ give the same coefficient of the unread bits. Indeed adding
$2^v u$ to the input adds $3^{p_i(v)}u$ to the site of row $i$.
Thus the partition depends only on the bits read, and blocks can
merge but never split.

Beyond the prefix, $p_i(v)-v/2$ and $p_j(v)-v/2$ are martingales.
The count increments on each row are fair because the coefficient
of the unread input is odd. Given the read bits, the site of smaller
count is uniform on the 2-adic integers and the other is $3^{|D_v|}$
times that site plus an integer $I$. By `eng_pair_chain` and
`pair_absolute_gap`, the expected absolute gap stays bounded and
so does the expectation of $\sqrt{|I|/(1+3^{|D_v|})}$.
Convexity gives finite limits
$$
       h^\pm=\lim_v \mathbb E(\pm D_v)_+.
$$
With no prefix, $h^+=h^-$ because the expected gap is zero, and
for neighbors their sum is $L>0$. After a prescribed prefix the
difference is $D_k$.

For $0<s<1$ put $t=\lfloor sB\rfloor$,
$X_a(v)=(2p_a(v)-v)/\sqrt B$ and write $\varphi_s$ for the
centered Gaussian density of variance $s$. The measures
$\sqrt B\,\Pr(\tau>t,(X_i(t),X_j(t))\in\cdot)$ converge weakly to
the density
$$
 f_s(x,y)=\frac2s\varphi_s(x)\varphi_s(y)
                \big(h^+(x-y)_++h^-(y-x)_+\big).
$$
This is the joint measure before normalizing by survival.

To see this, let $r=\lfloor\eta B\rfloor$, $0<\eta<s/2$.
By L14135 the survival probability to $v$ is $O((1+v)^{-1/2})$
with constant depending on the prefix and pair. Stop each centered
martingale at $\min(r,\max(k,\tau))$. Its expected square at this
time is the initial square plus a quarter of the expected duration
after $k$. Thus for $r\ge k$,
$$
 \mathbb E[(p_a(r)-r/2)^2\mathbf1_{\tau>r}]\ll 1+\sqrt r.
$$
The measure at $r$ on $\xi=(X_i(r),X_j(r))$ with the same
$\sqrt B$ multiplier has bounded mass for fixed $\eta$ and second
moment $O(\sqrt\eta)$ in the limit. Discarding states with
$\sqrt{|I|/(1+3^{|D_r|})}>B^{10}$ costs $o(1)$ in mass and,
by Cauchy–Schwarz, in first moment.

On compact sets of $\xi$, the remaining intercept has
$\ln(2+|I|)=O(\sqrt B+\ln B)$. The two inputs with and without
this intercept on the upper row have the same final state with
probability $1-o(1)$ by L14135, applied with equal initial counts.
The lower site is uniform modulo $2^{t-r}$. After removing $I$,
apply `tracks_coalescing_rows` with both rows $(1)$ and initial
counts $p_a(r)-\lfloor r/2\rfloor$. A common power of three merely
permutes the fair word. Along a sequence on which $\xi$ converges,
the two final counts in the chosen scaling tend to the endpoints
of independent Brownian motions coalescing on contact, from those
limiting positions, after $u=s-\eta$ units of time. By L14135
the original survival probability tends to
$\operatorname{erf}(|\xi_i-\xi_j|/(2\sqrt u))$ evaluated at the
limit. This equals the probability of distinct Brownian endpoints.
Distinct endpoints force survival in any joint limit, so this
also determines the survival indicator.

On $x>y$ the density of the endpoints with survival is zero for
$\xi_i\le\xi_j$. Otherwise reflection at first contact gives
$$
 \varphi_u(x-\xi_i)\varphi_u(y-\xi_j)
   -\varphi_u(x-\xi_j)\varphi_u(y-\xi_i).
$$
This is continuous in the initial point in first norm, also at
ties. The sequential limit gives uniform convergence against a
fixed bounded continuous test on compact sets. For fixed $\eta$
the second moment permits truncation to these sets.
The linear part at zero on $x>y$ is
$(\xi_i-\xi_j)_+(x-y)\varphi_u(x)\varphi_u(y)/u$.
The error in first norm is $O_s(|\xi|^2)$ by the integrable
second derivatives. Integrated at time $r$ it costs $O_s(\sqrt\eta)$.
The first factor integrates to $2\mathbb E(D_r)_+\to2h^+$ since
the gap vanishes after coalescence. Exchanging the rows gives
$2h^-$ on $y>x$. Send $\eta$ to zero.

## 2. The charge on one side of a boundary

Let $x$ be uniform in the shell with the same prefix and $A_a$
the event that $x+a$ has charge $\ell$. At time $t$ the remaining
charge required is $\ell_a=\ell-t+2p_a(t)$. The test can wait to
any later time because all visits to one give the same charge.

We first compare the two tests **in the average** with a restart.
Use `tracks_erasing_residue`, `tracks_restart` and the proof of
`pair_law_cutoff`. After the prefix with smaller count $b$, the
lower site runs in one class modulo $3^b$ in a bounded translate
of $[2^w,2^{w+1})$, $w=N-k+\theta b$. Translation costs
$O_k(2^{-N})$ for fixed offsets. Take $R=\lfloor N^{0.84}\rfloor$.
Removing the restriction when $b>0$ costs $O_k(R^{-4})$
since both initial parameters are bounded and the tests can wait
$R$ steps. Remove the common count $b$ temporarily.

Run the fair pair for $t-k$ steps. At scale $N$ this duration is
within the cutoff for large $N$. At every step require both count
increments from the prefix to be within $N^{0.54}$ of half the
elapsed time and the square root for the intercept to be at most
$N^{10}$. Outside this event give the tests value zero. The proof
of `pair_law_cutoff` bounds the discarded probability by $O_k(N^{-9})$.
Restore the common count. On retained histories put
$$
 w_a=N-t+\theta p_a(t),\qquad w_-=\min(w_i,w_j).
$$
Draw the lower site uniformly from the integers of
$[2^{w_-},2^{w_-+1})$ and use the current affine relation for the
other. In the one-step comparison take delay $R$ and exponent four.
At each step the height is at least $(1-s)N-O_k(N^{0.54})$ and
the count difference plus the binary log of two plus the absolute
intercept is $O_k(N^{0.54}+\ln N)$, also on the two next children.
Thus $R^{7/10}$ dominates that sum. The translation errors are
exponentially small. Summing the comparison errors, charging each
discard once, gives $O_k(NR^{-4}+N^{-9})=o(B^{-1})$ for fixed $s$.
This uses the one-step bounds with a larger exponent than in the
stated cutoff lemma.

For a marginal on the upper row remove the translation of its
interval while retaining the class modulo $3^{|D_t|}$. The cost
is exponentially small since $|I|\le(1+3^{|D_t|})N^{20}$.
By `eng_residue_lemma` remove the class at a further cost $O(R^{-4})$,
since $|D_t|=o(R)$ and the test may wait. Each marginal can now be
computed on the shell of height $w_a$. The tests still use one
common lower site.

A first visit from that shell with $j$ odd departures must take
$v=2j+\ell_a$ steps. Its mark is the site divided by $2^{w'}$,
where $w'=v-\theta j$. Set
$$
 q=w'-w_a=z+P(j+p_a(t)).
$$
For mark $u$ the shell condition is $1\le 2^q u<2$. The marks lie
in $[D_*,1]$ for an absolute $D_*>0$ by `first_arrivals_uniform_size`.
Only boundedly many terms in $z+P\mathbb Z$ enter. Each candidate
in this range gives valid integers $j,v$ for large $N$, because
$w_a=(1-s)N+O_k(N^{0.54})$ and $\ell_a=o(N)$.

Use `first_arrivals_uniform_row` at target one with test
$2^q u\mathbf1_{\{1\le2^qu<2\}}$, of uniformly bounded variation.
Multiplying by the reciprocal of the site gives $2^{-w_a}$ in the
shell. This is the uniform weight up to an exponentially small
relative error. The coefficient of the test integral against $\mu$
is
$$
 \frac{P\ln2}{\sqrt{w'/\gamma}}\,
              \varphi\big(\ell_a/\sqrt{w'/\gamma}\big)
$$
with row error $o_s(B^{-1/2})$. Since $w'/\gamma=(1-s)B+o(B)$
and $\ell_a/\sqrt B=c+X_a(t)$, the marginal given the retained
fair history is
$$
 Q_a=\frac{C(z)}{\sqrt B}\varphi_{1-s}(c+X_a(t))+o_s(B^{-1/2}).
$$
The error is uniform by uniform continuity in variance of the
Gaussian densities in the uniform norm away from zero. At time
zero the same argument gives the formula for $A_N(\ell)$.

The measure properties in L14158 imply continuity of $C$ by
absence of atoms. Every mark contributes between one and a bounded
number of terms with weights in $[1,2)$ since $P<1$. Unfolding
over one period gives mean $d$ since $\int_0^1 2^u\,du=1/\ln 2$.
The phases for which either endpoint meets the compact null
support form a compact null set modulo $P$. On each complementary
interval $C(z)$ is a positive constant times $2^z$, so it is
nonconstant. Integer shifts are dense modulo $P$ because $\theta$
is irrational.

After coalescence the event $A_i\cap A_j^c$ is impossible.
Otherwise its restarted probability lies between $(Q_i-Q_j)_+$
and $Q_i$. On averaging, the marginal errors gain the survival
factor $O_s(B^{-1/2})$. By Step 1 the upper bound multiplied by
$B/C(z)$ tends, up to $o_s(1)$, to
$$
       \iint\varphi_{1-s}(c+x) f_s(x,y)\,dx\,dy .
$$
The lower bound subtracts the integral with the smaller of the two
Gaussian densities, evaluated at $c+x$ and $c+y$. The omitted
histories have negligible mass. The tests are a compact family in
the uniform norm for $c$ in a compact interval. Now send $s$ to
one. The smaller density is at most the geometric mean. Rescale
$x+c,y+c$ by $\sqrt{1-s}$ to bound the subtracted integral by
$O(1-s)$ using the factor $|x-y|$. The first integral concentrates
at $x=-c$, giving
$$
 \frac B{C(z)}\Pr(A_i\cap A_j^c)
   =2\varphi(c)\big(h^+\mathbb E(-c-Z)_+
                 +h^-\mathbb E(c+Z)_+\big)+o(1).
$$
The limits are uniform on compact sets by Gaussian domination.
The two coefficients after removing $\varphi(c)$ are $G(c)-c$
and $G(c)+c$ respectively.

## 3. From a pair to the lengths

Take a fixed finite window without any prescribed prefix.
For a split into nonempty $S,R$, on $\mathcal P_v=\{S,R\}$
all choices of $i\in S$, $j\in R$ give the same $D_v$. Once the
split occurs, it survives or merges into one block at gap zero.
Convexity on the split and nonnegativity off it show that the
expectations defining $H^\pm$ are nondecreasing, bounded by the
pair limits. We claim
$$
 \frac B{C(z)}
 \Pr\left(\bigcap_{i\in S} A_i\ \cap\ \bigcap_{j\in R} A_j^c\right)
        =\varphi(c)K_c(S\mid R)+o(1).
$$
Expose $k$ low bits. On the indicated split the required event is
the pair event across it. On any other partition with at most two
blocks it is impossible. For three or more blocks the pair event is
an upper bound. Take $N$ to infinity for each fixed $k$ and use
Step 2. The conditional constants $h_k^\pm$ dominate $(\pm D_k)_+$
and their means equal the unconditional constants, by averaging
over the finitely many prefixes. Hence
$$
   \mathbb E\big|h_k^\pm-(\pm D_k)_+\big|\longrightarrow0.
$$
This permits replacement in averages over any selected prefixes,
keeping their original weights. By L14181 and a union bound over
triples, the probability of at least three blocks is $O(k^{-3/2})$.
Step 1 gives $\mathbb E D_k^2=O(\sqrt k)$, since the gap vanishes
after coalescence. Thus these prefixes contribute $o(1)$ by
Cauchy–Schwarz. Sending $k$ to infinity proves the claim.

Mark a start by one for the chosen charge and by zero otherwise.
A run begins just after zero in $0,1$. Both signed constants
here are $L/2$. This gives $R_N(\ell)$ to relative error $o(1)$
since the shell ends affect the count by $O(1)$. Division gives
the mean. For each fixed $h$ the pattern $0,1^h,0$ gives the
individual length probability $\nu_c(h)+o(1)$ with $O(h+1)$
endpoint errors in the count.

To exclude loss of probability to growing lengths, use offsets
$0,\ldots,h$ and put
$$
 M_h^+=\lim_v\mathbb E(\max_i p_i(v)-v/2),\qquad
 M_h^-=\lim_v\mathbb E(v/2-\min_i p_i(v)).
$$
Both expectations are nondecreasing by convexity. Put
$q=\lfloor\log_2(h+1)\rfloor$. The window contains translates
congruent to $0,-1$ modulo $2^q$, realizing all even and all odd
departures for $q$ steps. Thus both limits are at least $q/2$.

At time $v$ choose a pair realizing the count range $V_v$.
Conditionally, their probability of distinct states $v^2$ steps
later is at least a constant times $V_v/v$ by L14135, with zero
lower bound when $V_v=0$. The bits remaining at the lower site
are fair. Enlarge the window to the next power of two. The
full-period estimate `short_intervals_window` at $X=2^{v+v^2}$
bounds the unconditional probability of several states there by
$O(\ln(1+h)/v)$. Hence $\mathbb E V_v\ll\ln(1+h)$, uniformly.
Taking the limit gives $M_h^++M_h^-\ll\ln(1+h)$.

Each run of length $m$ supplies its last $\min(h,m)$ sites to
the test that the first site is marked and some site among the
next $h$ is unmarked. There are at most $h$ errors per shell.
Sum the pattern formula over splits with $0\in S$. In each
two-block term with $i=0$, the positive gap is $p_0-\min p_i$
and the negative part is $\max p_i-p_0$. One block contributes
zero and the contribution of at least three to the range is
$o(1)$ as above, summing over pairs for fixed $h$. Since
$\mathbb E p_0(v)=v/2$, the uniform run length $H_N$ satisfies
$$
 \mathbb E\min(H_N,h)
 =\frac{(1-c/G(c))M_h^-+(1+c/G(c))M_h^+}{L}+o(1).
$$
The two weights in the numerator are positive and sum to two.
Thus the leading expression is comparable to $\ln(1+h)$ for
all $c$. The error is for fixed $h$ on compact sets of $c$.

Markov's inequality gives a limiting upper probability for
$H_N\ge h$ of order at most $\ln(1+h)/h$ on each compact
interval of normalized charges. Take $\ell=\lfloor c_0\sqrt B\rfloor$
to get a probability law at each $c_0$ by continuity of the
individual masses and tightness. The same tail bound for these
laws and convergence on finite sets give uniform total variation
convergence on compact sets. Taking the bounded test $\min(H_N,h)$
gives the capped means. For real caps use the bounds at the two
neighboring integers. The capped means tend to infinity with $h$, while
the tail bound gives all positive moments of order below one.

## 4. The two sampling measures

A visitor with the same charge as its neighbor coalesces with
that neighbor. The first visits have equal time parity, and
at the later time both have the same count. Conversely after
coalescence a common visit computes both charges. Thus a visitor
$x$ starts a run exactly when it never coalesces with $x-1$,
up to the left boundary. By L14401 with target set $\{1\}$ the
number of $u\le X$ with permanent disagreement of $u,u+1$ and
a visit by $u+1$ is asymptotic to
$$
          2dLX\sqrt{\gamma/(\pi\log_2 X)}.
$$
Subtract at the shell ends for the run total. The visitor total
is asymptotic to $d2^N$ by L14158.

Sum the two formulas over $\ell$ on compact sets of $c$.
The phases $\ell-N$ modulo $P$ are equidistributed there,
uniformly in the initial phase. Indeed, for a continuous test with
compact support in $c$ approximate in that variable by step
functions and in phase by trigonometric polynomials. Each
nonconstant character has bounded partial sums by irrationality.
With measure $dc\,dz/P$, the limiting weights after division by
$2^N$ and $2^N/\sqrt B$ are $C(z)\varphi(c)$ and
$L C(z)\varphi(c)G(c)$. These integrate to the totals since
$\int\varphi G=\mathbb E|Z+Z'|=2/\sqrt\pi$ for independent
standard normals. Hence the tails lose no mass. For length $h$
the run weight acquires the factor $\nu_c(h)$. These weights
sum to the full measure. The identity
$\nu_c(h)+\nu_{-c}(h)=2\nu_0(h)$ and evenness of $\varphi G$
give the marginal length law. Pointwise convergence to this
probability on the positive integers gives total variation
convergence.

## 5. Least charge

Take $t=\lceil(1/p_*+\epsilon)j\rceil$ with
$0<\epsilon<\delta$. By L14179 at $n=j$, for example with
auxiliary size $\lfloor\sqrt t\rfloor$, at least
$$
          2^{t(H_2(j/t)-\theta j/t)-o(t)}
$$
starts first reach each $y$ at this time with $j$ odd departures.
The exponent grows linearly because $j/t$ tends to a point of
$(0,p_*)$. This gives the uniform bound as $\epsilon$ decreases.
For $y=1$ the charge is $\lceil-(\delta-\epsilon)j\rceil$.
Multiplication by $2^b$ adds $b$ to the charge without changing
the odd count or identifying distinct starts.

To have $t-2k\le-\delta j+r$ with $k\le j$ requires
$\delta j/2\le k\le j$ and $k\le t\le k/p_*-\delta(j-k)+r$.
For large $j$ each word with $k$ odd departures specifies one
target class modulo $3^k$, by the affine formula and invertibility
of $2^t$ there. Its relative density among targets prime to three
is at most $3^{1-k}/2$. The entropy equation gives
$$
 3^{-k}\binom tk
   =a^{t-k/p_*}\Pr(\operatorname{Bin}(t,p_*)=k)
   \ll a^{t-k/p_*}/\sqrt j
$$
by the bound on the largest binomial mass at fixed bias. Summing
backwards in $t$ and then in $j-k$ gives the relative density
bound. Taking $r=0$ gives convergence in relative density together
with the uniform upper bound.

For visits to one as $x$ tends to infinity, let $p$ be the limit
superior of $k/t$. The construction gives $p\ge p_*$. The mark
bounds in L14158 give $(\ln x)/t=\ln2-(k/t)\ln3+O(1/t)$.
Thus the stated time equality is equivalent to $p=p_*$.
For $p>p_*$, take a sequence with $k/t\to p$ and use $j=k$.
The bound $m_1(j)/j\le t/k-2$ precludes convergence to $-\delta$.
For $p=p_*$ any minimizer has $k\to\infty$ by the uniform
upper bound. Its start therefore tends to infinity. Hence
$t/k\ge1/p_*-o(1)$ and $m_1(j)\ge-(\delta+o(1))j$.
