---
name: theory/models_computation/tao_power_rate/L14388_a_shrinking_window_for_first_arrival_delays/_proof
desc: |
  Retain the first entrance time in a comparison on common bits
  for slopes one and five. Control moving site labels by dyadic
  averages, then match the log corrections in a cover of the
  unrestricted strict inverse section.
tags: []
sources: []
created: 2026-12-23T00:42:31Z
updated: 2026-12-23T00:42:31Z
---

# theory/models_computation/tao_power_rate/L14388_a_shrinking_window_for_first_arrival_delays/_proof

***

Use the notation of
[[theory/models_computation/tao_power_rate/L14388_a_shrinking_window_for_first_arrival_delays/_index|L14388]].
Sections 1 and 2 deduce both bounds and the fixed-site alternatives
from a comparison of entrance times and sites. Sections 3 to 9 prove
the comparison. We use the two-track digit argument in
`paper/parts/p07_machinery/two_paths_common_bits.tex` and the
row comparisons in `paper/parts/p02_two_starts/several_tracks.tex`.
We give the changes for the factor five, the absolute dates and
the growing set of possible entrances explicitly.

Write $\log=\log_2$, $\theta=\log 3$ and $\gamma=1-\theta/2$.
Then $1/\gamma<5$ since $3^5<2^8$. Denote the number of odd
departures through $n$ steps by $J_n$. All times are shortcut
times and include a possible visit at zero.

## 1. Two comparisons needed at different accuracies

Set $B=\lfloor 2^{L^{1/10}}\rfloor$, $F=\{1,\ldots,B\}$.
Let $h(y)$ be the first visit time to $F$ from $y$ and
$\lambda(y)$ any function of the site of that visit, taking
$O(L^{1/1000})$ values. The function may depend on $X$.
Use a default on a miss, a separate symbol for $y\le0$ and
$h=\infty$ in both cases. Write $\mu_N$ for the law of
$\lambda(\lfloor2^N u\rfloor)$ with $u$ uniform on $[0,1)$.

Let $a_1=1,a_2=5$. Take the nearest even $t$ to
$(N-N^{0.98})/\gamma$ and put $w=N-\gamma t$.
For independent centered fair binomial counts $Z_1,Z_2$ of length
$t$ and an independent uniform $u\in[0,1)$ put
$$
 y_i=\lfloor a_i2^w3^{Z_i}u\rfloor,\qquad
 W_i=\frac{\theta Z_i}{\gamma\sqrt N}.
 \tag{3}
$$
The same $u$ appears twice. We will prove the following facts.

First, the law of the two records $(\lambda(a_i x),h(a_i x))$
differs in total variation by $o(r)$ from that of
$(\lambda(y_i),t+h(y_i))$. Outside probability $o(r)$ in
the latter experiment both times are finite and
$(t+h(y_i)-N/\gamma)/\sqrt N=W_i+O(N^{-0.005})$.

Second, fix bounded open intervals $U_i$ of positive length. For
each $u$ let $A_i(u)$ be the vector of probabilities of the
labels in (3) together with $W_i\in U_i$, averaging over $Z_i$.
Let $g_i$ be the mass of $U_i$ under the centered normal law
of variance $\theta^2/(4\gamma^3)$. Then
$$
           \int_0^1\|A_i(u)-g_i\mu_N\|_1\,du=o(1).
           \tag{4}
$$

The second error will be used inside a lower bound for a square.
Only the first error is subtracted from the collision probability.

## 2. Matching at a tilted minimum

Let $P(y)$ be the site at the earliest minimum of
$2^{j/128}T^j y$ over $j\ge0$. By L13778 the limiting law $\pi$
at a uniform start is supported on odd $v$ prime to three with
$P(v)=v$. Call these sites heads. There are absolute lower and
upper bounds on $v\pi_v$ away from zero and infinity. The masses
of the heads missing one sum to $p$, since this is an invariant
event. By L14133 one miss suffices for $p>0$.

### Covering the correction at one head

For any first visit to $v$ write
$$
 C_v(y)=\sum_{\substack{0\le i<\tau_v(y)\\T^i y\ {\rm odd}}}
                  \log_3(1+1/(3T^i y)).
$$
Suppose $P(y)=v$ and $\tau_v(y)=s$. The earliest minimizing
date must be the first visit. For $1\le j\le s$,
$T^{s-j}y>2^{j/128}v$. Write $b_j$ for its parity and put
$$
 k_j=\sum_{i=1}^j b_i,\qquad w_j=3^{k_j}2^{-j},\qquad
 Y_j=\tfrac13\sum_{i=1}^j b_i w_i.
$$
Then $v=w_j T^{s-j}y+Y_j$. In particular $w_j<2^{-j/128}$
and $Y_j\equiv v\bmod 3^{k_j}$, using dyadic rationals modulo
powers of three. Pad by zeros. The offset $Y_s$ lies in the
unrestricted strict section of
[[theory/models_computation/tao_power_rate/L14031_the_critical_logarithmic_gauge/_proof|L14031, Section 2, (3)]].
The length of its $\delta$-neighborhood is
$O(1/\sqrt{\log(1/\delta)})$ uniformly in $v$ for small $\delta$,
by rounding up to a dyadic radius. This estimate does not require
the additional half-count restriction in that card's statement.

The product formula gives
$C_v(y)=-\log_3(1-Y_s/v)\le C_0/v$, where
$C_0=\sum_{j\ge1}2^{-j/128}/(3\ln3)$.
On the interval between any two actual offsets the function of
$Y_s$ has derivative at most $C_1/v$ for an absolute $C_1\ge1$,
since $1-Y_s/v\ge3^{-C_0}$. Take offset cells of width
$\delta=vr/(8C_1)$. Every occupied cell lies in the indicated
neighborhood and its actual corrections meet at most two cells
of width $r/4$. Once $r\le v^{-2}$ and $r$ is sufficiently small,
$\log(1/\delta)\ge\ell/2$. The number $m_v$ of occupied correction
cells therefore satisfies
$$
                   m_v\ll\frac{1}{vr\sqrt\ell}.
                   \tag{5}
$$
The implied constant is absolute. We use this for fixed $v$.

### From a common label to an actual delay

Select a fixed finite list of heads missing one. At entrance
site $u_0\in F$ use the label $(v,j)$ if $P(u_0)=v$ is selected
and $C_v(u_0)$ lies in cell $j$ of width $r/4$. Otherwise use
the default. By (5) this choice fits Section 1. For each selected
$v$ and large $X$ the total corresponding mass of $\mu_N$ is at
least $\pi_v-o(1)$. Indeed $P(y)=v$ forces entrance when $B\ge v$,
and restricting the minimization to the suffix from the entry
preserves the earliest minimum. The floor sample and the positive
sample through $X$ differ by $O(1/X)$ in total variation.

On an actual selected path the time from entry to $v$ is at most
$128\log B$. All states before entrance are distinct and above
$B$. Their total log correction is $O(B^{-0.02})=o(r)$.
To see this, in $[2^m,2^{m+1})$ at most $2^{mH_2(3/5)}$ starts
have at least $3m/5$ odd departures in their next $m$ steps,
by binary parity coding and the binomial bound. Here $H_2$ is
binary entropy. For the others, except the last $m$ positions
before entrance, the images after $m$ steps are distinct and
$O(3^{3m/5})$ by the affine formula. In fact the offset with $k$
odd steps is at most $(3^k-1)/2$ by summing the odd contributions
without their denominators. Both $H_2(3/5)$ and $3\theta/5$
are below $0.98$, by $5^{50}<2^{69}3^{30}$ and $3^{30}<2^{49}$.
Divide the counts by $2^m$ and sum over the intersected intervals.

Choose $U_i$ with $\overline U_2-\overline U_1\subset I$.
The labels in (3) are independent conditional on $u$. At each
selected $v$, Cauchy-Schwarz applied to $du$ times counting
measure gives
$$
\begin{aligned}
 \int_0^1\sum_j A_{1,vj} A_{2,vj}\,du
 &\ge\frac{g_1g_2}{m_v}
  \left(\int_0^1\sum_j
      \min(A_{1,vj}/g_1,A_{2,vj}/g_2)\,du\right)^2\\
 &\ge\frac{g_1g_2}{m_v}(\pi_v-o(1))^2.
\end{aligned}
$$
The second line uses (4). Enlarge the intervals slightly while
keeping the closed difference inside $I$. Section 1 transfers
the event of equal selected labels and entrance clocks in the
enlarged intervals to the original lists with loss $o(r)$, using
the displayed lower bound with the original intervals. The
additional $128\log B=o(\sqrt N)$ steps fit the interval margin
and the deadline.

All sites before $v$ on both paths exceed $v$. If a still smaller
value is shared it follows $v$ on both lists, adding the same
duration to the two first visits. It exceeds one because $v$
misses one. Thus the delay $d$ at the least shared value is the
one at $v$, and by the exact product formula
$$
 d/\theta-\log_3 5\equiv C_v(5x)-C_v(x)\pmod1 .
$$
The cell width and the two omitted corrections give the required
distance less than $r$. The labels for different heads are disjoint.
Divide by $r\sqrt\ell$, take the lower limit and use (5) and
$v\pi_v\gg1$. This gives a positive constant depending only on
$I$ times the sum of the selected $\pi_v$. Exhaust the missed heads
after taking this limit.

### Number of dates and the two fixed-site alternatives

By L328, $\|k\theta\|\gg k^{-13.3}$ and
$\|k/\theta\|\gg k^{-13.3}$ for integers $k\ge1$, the second
by multiplying by $\theta$ and using the nearest integer to
$k/\theta$. For either rotation the last convergent denominator
$q\le N^{1/4}$ satisfies $q\gg N^{1/(4\cdot13.3)}$, by comparison
with the next denominator. In any $q$ consecutive steps the
rotation lies within $1/q$ of a translated rational grid, point
by point. Hence the window in (1) allows at most $O(rq+1)$
integers per such block and $O_I(r\sqrt N)$ in total.
Dividing gives the maximum bound, decreasing $c_I$ if needed.

If $v>1$ is prime to three and never descends, it is odd and
is itself a head missing one. The one-head argument always has
$z=v$. Both bounds follow with a constant depending on $v,I$,
and $\ell\to\infty$ gives the first line of (2).

Suppose instead $T^j v<v$ for some fixed $j\ge1$. If $z=v$,
one first visit lies in $(H-j,H]$, since otherwise both lists
contain $T^j v$. For uniform starts through $X$ or through $5X$,
L14158 at $v$ gives probability $o(N^{-1/2})$ at each such date.
Indeed its remainder is uniform in the date, the periodic factor
is bounded and the normal argument tends to positive infinity
since the center is $N/\gamma+O_v(1)$ with scale of order
$\sqrt N$. Counting the multiples of five costs a bounded
factor. Summing over these fixed dates proves the second line
of (2), also for even $v$.

A multiple of three has only successive doubles as predecessors,
so cannot be reached from two sources in ratio five. Every
component contains a site prime to three, since every positive
path has an odd departure and its image is prime to three.
Thereafter all sites remain prime to three. In a component
missing one the least such site exceeds one and cannot descend.
This proves the stated equivalence.

## 3. Reading common low bits

We now prove the comparisons of Section 1. We need the pairs
$(a_1,a_2)=(1,5)$ and $(1,1)$, the latter for two observations
of the same mark. Use integer arguments with the same parity
rules even at nonpositive sites, which stay nonpositive.

Order the adjusted odd counts $p_i$ with upper index $A$, using
$A=1$ at a tie, and lower index $D=3-A$. The initial smaller
count is zero. A step adds each departure parity to its count.
With current sites $x_i$ set
$$
 g=p_A-p_D,\qquad C=a_Dx_A-a_A3^g x_D,\qquad s=(A,g,C).
$$
Since $\gcd(a_D,a_A3^g)=1$, the integer solutions are
$$
 x_D=a_D y+c_D,\qquad x_A=a_A3^g y+c_A,\qquad 0\le c_D<a_D,
$$
where the constants are fixed by $s$ and
$|c_i|\ll 1+3^g+|C|$. These are the initial sites of an experiment
on uniform low bits of the parameter $y$.

After $l$ steps the slopes in the unread quotient of $y$ are
$a_i3^{p_i(l)}$, both odd. Each parity word on one track is
therefore fair, bit by bit. The next pair $e_i$ satisfies
$e_A-e_D\equiv C\bmod 2$. A fresh bit and $s$ determine its law.
With $g'=g+e_A-e_D\ge0$ the new intercept in the old order is
$$
          (3^{e_A}C+a_D e_A-a_A3^{g'}e_D)/2 .
$$
Negate it if the order changes at a tie. When $g'=-1$ the old
counts agree, $(e_A,e_D)=(0,1)$, and the reversed intercept is
$(a_A-3C)/2$. Thus the subsequent word law given the past
depends only on $s$. Uniform low bits can always be extended by
fresh ones for a longer experiment.

For $\rho=(a_1/a_2)3^{p_1-p_2}$ let
$$
 W=(x_1-\rho x_2)/(1+\rho),\qquad
 \Gamma^2=|W|=|C|/(a_D+a_A3^g),\qquad\Gamma\ge0 .
$$
The next $W$ has multiplier
$3^{e_1}(1+\rho)/(2(1+\rho3^{e_1-e_2}))$ and additive term of
absolute value at most $1/2$. On agreement the multipliers are
$1/2,3/2$. On disagreement they are
$(3/2)/(1+2z)$ and $(3/2)/(3-2z)$ for $z=\rho/(1+\rho)$.
The average of the square roots is convex in $z$ and has
the same value at zero and one. Thus for either pair
$$
 \mathbb E(\Gamma'\mid s)\le\kappa\Gamma+1,\qquad
 \kappa=(1+\sqrt3)/(2\sqrt2)<1.
 \tag{6}
$$

## 4. An extra ternary digit with the two slope factors

For $l\le n$ on $n$ fair bits, write the sites as
$$
 x_i(l)=a_i3^{p_i(l)}2^{-l}y+V_i(l)
$$
including the initial constants in the dyadic offsets $V_i(l)$.
Let $v_i$ be the least nonnegative residue of $V_i$ modulo
$3^{p_i}$ and $d_i$ the next ternary digit, the residue of
$(V_i-v_i)/3^{p_i}$ modulo three. Retain the counts, the state
and one $v_i$ as $\Xi_l$. The equality
$a_D V_A-a_A3^g V_D=C$ recovers the other residue by reduction,
or by subtraction and division by $3^g$. Moreover
$$
 a_D d_A-a_A d_D\equiv
       (C-a_Dv_A+a_A3^g v_D)/3^{p_A}\pmod3 .
$$
The coefficients are units even when $p_D=0$. Hence the
squared conditional character
$R_l=|\mathbb E(\omega^{d_i}\mid\Xi_l)|^2$,
$\omega=\exp(2\pi i/3)$, is the same for either index.

We claim that for every $P>0$ and
$g_0+\log(2+|C_0|)\le n^{0.7}$, the joint law of $\Xi_n,d_i$
is within $O_P(n^{-P})$ in total variation of the law of $\Xi_n$
times a uniform trit. We give the contraction argument of
`lem_two_track_digit_round` for these two pairs.

First $\mathbb E R_l$ is nonincreasing. Revealing the next parity
pair given $\Xi_l$ gives no information about the old digit.
The update $V\mapsto(3^eV+e)/2$ determines the new low residue
and takes the unknown digit to half of it plus a known carry
modulo three. The refined data determine $\Xi_{l+1}$. Changing
index preserves the squared character, and forgetting information
can only decrease its mean by Jensen's inequality.

### Entropy of the last block

Run $m_0=\lfloor n/2\rfloor$ fresh steps from a state $s$.
Write $q_i,U_i$ for the counts and offsets of this word alone,
so the output from input $X_i$ is $3^{q_i}2^{-m_0} X_i+U_i$.
Let the final state be $s'=(A',g',C')$. Denote by $F_i(s,k)$
the expected squared conditional character of the digit of $U_i$
at $3^{q_i+k}$ given $q_1,q_2,s'$ and the lower digits of $U_i$,
multiplied inside the expectation by $1_{\{A'=i\}}$. We have
$$
 \sum_{0\le k\le m_0/10} F_i(s,k)\ll\log n
 \quad\text{if}\quad g\le4n^{3/4},\quad\Gamma\le n^{1/16}.
 \tag{7}
$$

Put $M=\lceil m_0/\theta\rceil$ and keep
$\mathcal B=(q_1,q_2,A',\lfloor C'/3^{g'}\rfloor)$.
This has entropy $O(\log n)$ in bits, even together with
$K_i=\lfloor2^{m_0}U_i/3^M\rfloor$. Indeed the intercept
quotient is bounded in magnitude by $1+6(\Gamma')^2$
and (6) gives $\mathbb E\Gamma'=O(1)$.
Also $0\le K_i\le U_i$ and $\mathbb E U_i=m_0/4$ by the
one-step update. For either integer quotient, comparison with
probabilities proportional to $(1+|j|)^{-2}$ bounds entropy
by a constant plus twice the mean of $\log(1+|j|)$.

The $M$ low trits of $U_i$ and $K_i$ determine the integer
$2^{m_0}U_i$. With $q_i$ it determines the input modulo $2^{m_0}$
by the affine formula, hence the whole word on that track.
That word has entropy $m_0$, so the sum of the conditional entropy
deficits from $\theta$ bits per digit given $\mathcal B$ and
preceding digits is at most
$M\theta-m_0+H(\mathcal B,K_i)=O(\log n)$.
The squared modulus of a ternary character mean is at most
a constant times this deficit, by the entropy inequality for
distance from the uniform distribution. Indeed the modulus is
at most the sum of absolute differences from $1/3$, whose square
is bounded by twice the relative entropy in nats.

On $A'=i$ and $q_{3-i}\ge g$, we have $g'\le q_i$, giving
$C'\equiv a_{3-i}U_i\bmod 3^{g'}$ by using integral block inputs.
Thus the preceding trits and $\mathcal B$ recover the full
intercept at every tested position. If $q_i\le0.53m_0$ these
positions fit in the first $M$ trits since $3^{63}<2^{100}$.
Their selection is determined by $\mathcal B$, and the deficits
are nonnegative for each value of those data. The two excluded
count tails cost exponentially little even after summation, by
fair binomial tails and $g=o(m_0)$. This proves (7).

### Multiplying the characters

Take consecutive lengths $t_0=\lfloor n/100\rfloor$,
$t_0\le m\le2t_0$ and $m_0=\lfloor n/2\rfloor$. Use middle counts
$j_i$, middle offsets $U_i^*$ and the notation above for the last
block. Put $k_i=p_i(t_0)+j_i$. Reveal $\Xi_{t_0}$, both middle
words, the final counts and state, and the residue of $U_i$
modulo $3^{q_i+k_i}$ for $i=A'$. The final full offset is
$$
       3^{q_i+j_i}2^{-m-m_0}V_i(t_0)
            +3^{q_i}2^{-m_0}U_i^*+U_i .
$$
At $3^{q_i+k_i}$ the unknown digit is the first unknown digit
times $2^{-m-m_0}$ plus the last unknown digit and a known carry
modulo three. The revealed data determine the final retained
residue. Given the first data, later words depend on them only
through the state. After fixing the middle words, the remaining
revelations including $A'$ concern the last block alone. Thus
the conditional characters multiply and the first squared
modulus remains $R_{t_0}$ for either choice of index. Forgetting
extra data and using monotonicity on unused steps gives
$$
       \mathbb E R_n\le
       \sum_i\mathbb E[R_{t_0} F_i(s_{t_0+m},k_i)].
       \tag{8}
$$

### Averaging the middle length

For this round allow
$g_0+\log(2+|C_0|)\le n^{3/4}$ and $g_0\le n/100$.
By (6), Markov's inequality and binomial tails, outside
probability $O_P(n^{-P})$ the first data have
$g_{t_0}\le2n^{3/4}$ and $\Gamma_{t_0}\le2^{n^{3/4}}$.
Conditionally retain at the middle endpoint
$$
 g\le4n^{3/4},\qquad \Gamma\le n^{1/16},\qquad j_i\ge m/4
 \quad(i=1,2).
$$
The conditional loss is $O(n^{-1/16})$ by the same estimates,
since $\kappa^{t_0}2^{n^{3/4}}=o(1)$. It multiplies $R_{t_0}$
in (8).

Fix the first data, $i$, the middle endpoint state $(A,g,C)$
and $k_i=k$. The upper middle count
$j_A=k+g\,\mathbf1_{\{i\ne A\}}-p_A(t_0)$ is fixed across lengths and
at least $g$ on retained data for large $n$. Thus
$U_A^*\equiv a_D^{-1}C\bmod 3^g$. For independent gaps
$G_j$ of mass $2^{-h}$ at each $h\ge1$, let $\xi_g$ be the law
modulo $3^g$ of
$\sum_{j=1}^g 3^{j-1}2^{-(G_1+\cdots+G_j)}$.
Summing the probabilities of the specified retained data over
$m$ costs at most $2\xi_g(a_D^{-1}C)$. Indeed keep only the
specified count and residue in the fair upper word and sum
over all lengths at this count. Reading the word backwards
gives one gap ending at each one, with just these independent
weights. Only the first $g$ affect the residue. The unused
initial zeros in forward order sum to weight two. This includes
$g=0$ with the trivial residue.

Now $k_i\le0.04n\le m_0/10$ for large $n$. Sum (7) over $k$
first. Each residue permits $O(n^{1/8})$ lifts $C$ by the
bound on $\Gamma$, and multiplication by $a_D^{-1}$ permutes
the residues. Summing over orientations and $O(n^{3/4})$ gaps
and averaging over the $t_0+1$ lengths therefore costs
$O(n^{-1+1/8+3/4}\log n)$. Together with the exclusions,
$$
     \mathbb E R_n\ll_P n^{-1/16}\mathbb E R_{t_0}+n^{-P}.
$$
Starting with the $n^{0.7}$ hypothesis permits any fixed number
of contractions, since the shortened lengths are still comparable
to $n$. Iterate more than $32P$ times with additive exponent
$2P$. Fourier inversion modulo three and Cauchy-Schwarz give
the claimed error $O_P(n^{-P})$ from $\mathbb E R_n=O_P(n^{-2P})$.

## 5. Restarting the entrance observation

Take the primitive parameter $y$ of Section 3 uniform on the
integers of an interval of length $2^b$, with $2n\le b$ and
the $n^{0.7}$ hypothesis of Section 4. Prescribing $y\bmod3$
changes the joint law of the two sites and counts at step $n$
by $O_P(n^{-P})$ for every $P>0$.

Indeed the low $n$ bits are uniform up to $O(2^{n-b})$ in
either sample. At each fixed low word the final lower site
runs through a progression of step $a_D3^{p_D}$, tripled
under the prescription. Its residue modulo $a_D$ is fixed by
the final state since $a_A3^g$ is invertible there. Modulo
$3^{p_D}$ it is $V_D(n)$. The prescription adds
$a_D2^{-n}(y\bmod3)$ modulo three to the digit of $V_D(n)$
at $3^{p_D}$. Thus the extra trit is the only unresolved
choice of class. In locating the interval of sites we may use
the pure slope $a_D3^{p_D}2^{-n}$ times the parameter interval.
Dropping the offset and rounding costs
$O((1+|c_1|+|c_2|)2^{n-b})$, since the word offset for $J$
odd steps is bounded by $3^J$ and there are order $2^{b-n}$
terms. This error is exponentially small. Section 4 now averages
the three lifts with equal weights, up to the stated error
and endpoint rounding. The other site is fixed by the state.

Split $y=2q+\chi$ for $\chi=0,1$. Start the smaller count at
zero. After this step the slopes in $q$ have greatest common
divisor $3^h$ with $h=\min_i(p_i+e_i)\in\{0,1\}$. Normalizing
as in Section 3 therefore gives a new parameter $3^h q+c$
for some integer $c$ of size $O(1+3^g+|C|)$, by solving in
the new lower coordinate. Up to this translation the new
interval is the old one multiplied by $3^h/2$, with at most
one trit prescribed. Reset the new smaller count to zero
by subtracting $h$ from both counts. This leaves $s$ at its
new value.

Suppose $g+\log(2+|C|)\le b^{0.65}$ and $\log B\le b/4$.
Use $n=\lfloor b/4\rfloor$. The child sizes are $O(b^{0.65})$,
so the preceding erasure applies on each child interval.
Discarding translations and using equal weights for the two
parities costs exponentially little. Read the entrance records
after $n$ further steps on both sides, adding elapsed steps
to finite times, including the initial step when comparing to
the original interval. Each affine starting site is injective
in the sampled integer. On a fixed parity word of length $l$
the iterate is also injective, so a visit before $n+1$ has
at most $B\sum_{l=0}^n2^l$ candidate integers per site.
Thus reading the records late costs $O(B2^{n+2-b})$, also in
one class modulo three. Nonpositive sites stay nonpositive.

For every test bounded by one, the mean is now the average
of the two child means, adding one to each finite child time,
with error $O_P(b^{-P})$. The child uses a fresh uniform integer.
The same conclusion holds for floors of uniform real points,
as only the two end cells need correction. For a single track
duplicate the sites with $a_1=a_2=1$, zero gap and intercept.
Its two interval multipliers are $1/2,3/2$.

In iterating this comparison we condition only on the history
generated by the fair choices. At each history the new mean
is over a fresh interval. Errors sum with the probabilities
of the histories. We may stop at a first failure and charge
twice its probability. This never conditions the original start
on an observed long parity history.

### Comparing one site to its replacement

We use L14135 only for two sites on the same parameter interval
with the upper site $3^d$ times the lower plus an integer $I'$,
$d\ge0$. If the lower site is affine with odd integral slope
and $m\le b/2$ bits are used, the failure probability for
agreement at step $m$ with the adjusted counts is
$$
 \ll \frac{1+d+\sqrt{\ln(2+|I'|/(1+3^d))}}{\sqrt m}
                 +2^{m-b}.
 \tag{9}
$$
The low $m$ bits of the lower site are uniform up to the last
error. The test depends only on those bits, since changing that
site by $2^m k$ changes the two outputs by the same amount
when adjusted counts agree. Thus L14135 applies by choosing
positive representatives. Identical inputs with $d=0$ have
zero failure. For first-entrance observations add $O(B2^{m-b})$
for early hits. These comparisons preserve the absolute time
because the two observations start at the same date.

## 6. Disagreements and replacing the counts

We give the estimates behind `tracks_large_slope_ratio` and the
part of `tracks_coalescing_rows` for different proportional rows
that we need. On $O(Q)$ fresh common fair bits with $Q\to\infty$
use either $y,5y$ or $y,3^d y+I'$ with
$0\le d\le3Q^{0.54}$ and $0\le I'<3^d$. Include $d$ in
the initial count of the second site in the latter case.
After each step reduce the two slopes in the unread quotient
by their greatest common divisor, writing the result $M',L'$
in increasing order.

After $\lceil Q^{0.7}\rceil$ initial steps take successive
complete blocks of length $k=\lceil Q^{0.15}\rceil$.
Except on probability $O(Q^{-8})$, every block beginning at
$\log L'>Q^{0.2}$ has disagreement fraction within $Q^{-0.05}$
of $1/2$.

To verify this, at a block start $v$ write $X_a,X_b$ for
the sites in decreasing slope order and
$I_*=M'X_a-L'X_b$. With the stated exceptional probability,
$\log L'<v$, both word offsets are at most $Q^{10}$ and
$|I_*|/L'\ll Q^{20}$ at every block start. Indeed count
deviations are at most $Q^{0.54}$ by binomial tails, and each
offset has mean $v/4$. For $y,5y$ the input terms cancel in
$I_*$. For the other pair use (6) and $\Gamma_0\le1$.
In this case the ordinary counts also exceed the absolute
adjusted gap at every such start.

Fix the two counts, order and $\lfloor I_*/L'\rfloor$.
For a specified residue of $I_*$ modulo $L'$, the numerator
$2^v U_a$ of the upper word offset is fixed modulo $L'$ since
$2^v I_*\equiv M'2^v U_a\bmod L'$. In the second case the
possible initial translation on that track is killed by the
ordinary count bound. The numerator is an integer between
zero and $2^vQ^{10}$, and at fixed count each value determines
one word at most. Thus the joint mass of the stated restrictions
and residue is at most $Q^{10}/L'+2^{-v}$. This bound is before
conditioning on the tuple.

Given the past, the lower site's low $k$ bits are uniform,
and the upper bits are determined by the intercept and these
bits. The possible intercepts lie in $L'$ consecutive integers.
Averaging uniformly over them makes the two words independent
up to $O(2^k/L')$ in total variation, since $M'$ is odd.
By the joint mass bound, the contribution of the fixed tuple
to the bad-block probability is at most
$$
 (Q^{10}+1)\big(2\exp(-2kQ^{-0.1})+O(2^k/L')\big).
$$
This uses the binomial tail for independent words. For large
slopes the bound absorbs the polynomial number of tuples
and dates.

For $y,5y$ the reduced slopes are always distinct. Write
$D_v$ for the signed count gap. At each level $j$, the expected
number of moves out up to $l$ steps is
$\mathbb E|D_l-j|-|D_0-j|\le\sqrt l$, by conditional increments
of the distance and the martingale second moment. There is
at most one more entry. On entry, holding for $u$ more steps
requires the sites to agree modulo $2^u$ by parity coding.
Their difference has slope an odd multiple of $L'-M'$ up to
sign in the unread quotient. Thus the conditional probability
is at most $\min(1,2^{v_2(L'-M')-u})$. Summation bounds the mean
wait by $O(1+\log L')$. Since $\log L'=\theta|D_v|+O(1)$,
the expected occupation of $\log L'\le2Q^{0.2}$ is
$O(Q^{0.2}Q^{0.2}\sqrt Q)=O(Q^{0.9})$. This includes the
whole of every block beginning below or at the large-slope
cutoff, since the gap changes by at most one per step.

Consequently the count of disagreements through any of the
first $O(Q)$ dates differs from half the elapsed time by
$O(Q^{0.95})$, simultaneously except on probability
$O(Q^{-0.05})$. This follows by Markov's inequality at
$Q^{0.95}$, summation over large blocks, and charging the
initial and partial blocks in full. For the second pair the
same conclusion holds up to the first gap of magnitude at
most $Q^{0.3}$ with failure $O(Q^{-8})$, since every complete
block before this stop has large initial slope.

At each agreement use a sign of a simple symmetric walk to
choose $11$ or $00$. On disagreement use the next sign of
a second independent walk to choose $10$ or $01$. Which walk
advances is decided before its next sign is read. The sum of
the two counts minus elapsed time and the difference of the
counts, without initial offsets, are the positions of the two
walks at their respective numbers of uses. Choosing the walk
instead by fresh independent fair coins at every step gives
independent fair counts. Use the same walks in both experiments.
The new reading times are within $O(Q^{0.95})$ of half time
by binomial tails. On every interval of this order of length
within $O(Q)$ indices the sign sums are $O(Q^{0.48})$, except
on probability smaller than any inverse power, by summing
$O(\exp(-cQ^{0.01}))$ over $O(Q^2)$ intervals. This includes
the random reading times. Hence each count changes by at most
$O(Q^{0.48})$ on the good event, through the stop when applicable.

## 7. Transfer with the entrance times

Start at $x,5x$ using the integer interval $[0,2^N)$, at
cost $O(2^{-N})$. Iterate Section 5 for the even $t$ in (3).
The generated words have exactly the common fair bit law
of Section 3 since the next pair depends only on the state.
At date $l$ the current interval starts at zero and its log
length is
$$
       b_l=N-l+\theta\min_i J_l^{(i)}
$$
for the two generated counts. Except with probability
$O(N^{-8})$ both counts stay within $N^{0.54}$ of $l/2$ and
$\Gamma_l\le N^{10}$ throughout by binomial tails and (6).
Then $b_l\gg N^{0.98}$ and
$g_l+\log(2+|C_l|)=O(N^{0.54})\le b_l^{0.65}$.
The restart costs sum to $O(N^{-2})$ by taking a large fixed
error exponent. Stop at the first failure of these bounds.

Take the final parameter $\lfloor2^{b_t}u\rfloor$. Replace
each canonical site by
$\lfloor a_i2^w3^{J_t^{(i)}-t/2}u\rfloor$.
Up to one incomplete end cell, the parameter is uniform
independently of the fractional part. Fix that part. Each
change is a translation on an odd slope, with log size
$O(N^{0.54})$. By (9) using $\lfloor b_t/3\rfloor$ bits,
the probability of a change of the entrance record is
$O(N^{0.27-0.49})$ including the exponentially small early
visit error. This compares each site to its own replacement.

Apply Section 6 with $Q=N$ and the common $u$ independent of
the two versions of the counts. Outside probability $O(N^{-0.05})$
the count changes are $O(N^{0.48})$. For either arm the smaller
floor and its fractional part now give the pair
$y,3^d y+I'$ with $d=O(N^{0.48})$ and $0\le I'<3^d$.
The log length is still $\gg N^{0.98}$. Fix the fractional
part as before and apply (9). Each entrance record is preserved
up to probability $O(N^{0.48-0.49})$. This proves the direct
law comparison in Section 1 with error $O(N^{-0.01})=o(r)$.
We have used no coalescence bound at a slope ratio of five.

To estimate the remaining time, fix one centered count in (3)
with $|Z_i|\le N^{0.54}$. Its marginal floor has height
$b=w+\theta Z_i+\log a_i$. Restart a single site for the
integer nearest $(b-N^{0.495})/\gamma$. Outside probability
smaller than any inverse power of $N$, the generated heights
stay above $N^{0.495}/2$ and end at $b'\le2N^{0.495}$.
Indeed the count deviations stay within $N^{0.492}$ over
$O(N^{0.98})$ steps by binomial tails. All comparison errors
together cost $O(N^{-2})$.

At the last fresh floor the probability that the tilted
minimum exceeds $B$ is $O(B^{-\delta})$ for some $\delta>0$.
For odd starts through $Y$ the count at any fixed point $z$
of $P$ is $O(Y/z)$ by L13814 (1) and (2), the latter for
bounded $Y/z\ge1$. A positive minimum is odd since a halving
strictly decreases the tilt. Sum over initial halvings using
$P(2x)=P(x)$ and then over $z>B$ by
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_proof|L13814, proof (11)]],
which includes fixed points divisible by three. The zero
floor costs $O(2^{-b'})$. On the remaining event entrance
takes at most $128b'$ steps by the tilt. Therefore
$$
         t+h(y_i)=N/\gamma+\theta Z_i/\gamma+O(N^{0.495})
$$
outside probability $O(N^{-2}+B^{-\delta})=o(r)$.
Only the marginal estimates are needed, so the shared $u$
causes no additional error.

## 8. Variance of cell means with a growing entrance set

For any real function $f$ of the labels with $|f|\le1$, put
$F_b(u)=f(\lambda(\lfloor2^bu\rfloor))$ and
$m(b)=\int_0^1 F_b(u)\,du$. We may take $f=0$ at the
nonpositive symbol, at exponentially small cost in the
positive heights used below. Let $P_j$ average over cells
$[i2^{-j},(i+1)2^{-j})$ and set $V_b(j)=\operatorname{Var}(P_j F_b)$.
We prove uniformly for $b\asymp N$, $j\asymp N^{0.98}$ that
$$
                         V_b(j)\ll L^{-0.005}.
                         \tag{10}
$$
We detail the dependence on $B$ in the argument of
`tracks_short_prefixes`. All constants for $f$ use only its
bound and the stated restriction on its defects.

### Shifts of a row

For an integer $d\ge0$ the rows at heights $a,a+\theta d$
use floors of the form $y,3^d y+I'$ with $0\le I'<3^d$.
Fix the fractional part at the lower height. By (9) with
$\lfloor a/2\rfloor$ bits,
$$
 \|F_{a+\theta d}-F_a\|_1\ll (1+d)/\sqrt a+B2^{-a/2}.
 \tag{11}
$$
For a rank $j\ge4$ and $l\ge1$, sample two independent
uniform points given a common uniform $j$-cell. Each ordered
pair of their floors at height $j+l$ has probability at most
$2\cdot 2^{-j-2l}$ since each unit interval meets at most two
scaled cells in positive length. Their difference has magnitude
at most $2^l+1$. For each difference drop the cell condition
and sum the absolute mark difference over the whole range of
the first site. Apply (9) with gap zero and $\lfloor j/4\rfloor$
bits, also charging early visits. Summing over the differences
bounds the mean absolute change, and hence the squared norm,
by
$$
 \|F_{j+l}-P_jF_{j+l}\|_2^2
    \ll \sqrt{(1+l)/j}+B2^{-j/2}.
 \tag{12}
$$
Here the squared norm is half the mean squared change.
Both bounds are uniform in the choice of label.

### Doubling the rank

For $l_0=\lfloor L/500\rfloor\le l\le b/4$ we need
$$
        V_b(2l)-V_b(l)\ll\sqrt{l/b}+l^{-0.005}.
        \tag{13}
$$
First take $l\ge b^{0.99}$. Use both $j=l$ and $j=2l$ with
the same even $n$ nearest $(b-b^{0.98})/\gamma$. Write
$w_0=b-\gamma n$. We show that $\operatorname{Var}(F_b)-V_b(j)$
differs by $O(\sqrt{j/b}+b^{-0.005})$ from
$$
  \tfrac12\mathbb E\|F_{w_0+\theta Z_1'}-F_{w_0+\theta Z_2'}\|_2^2
  \tag{14}
$$
for independent centered binomial counts of length $n$.
This expression is independent of $j$.

Start from half the expected squared mark difference of two
independent samples in a common uniform $j$-cell. Restart them
separately through the even time $t'$ nearest
$(b-j-b^{0.65})/\gamma$. The generated counts are independent
of the cell and each other. Here $t'\asymp b$ and
$n-t'\asymp j$. On deviations at most $b^{0.54}$ throughout,
the scaled cells have log lengths at least $b^{0.65}/2$,
ending with log lengths at most $2b^{0.65}$. Thus the errors
in Section 5 are summable over these $O(b)$ steps with total
$O(b^{-2})$. At the join replace the second point by the first.
Averaging over the cell at fixed counts costs
$O(\sqrt{b^{0.65}/j}+B2^{-j/2})$ by the absolute change
estimate in (12).

This leaves a uniform point on $[0,1)$ at two heights differing
by $\theta$ times the count gap. Splitting off the fractional
part at the lower height gives $y,3^d y+I'$ with
$d\le2b^{0.54}$, $0\le I'<3^d$, apart from an exponentially
small end cell. Use the pair restart with $a_1=a_2=1$ to time
$n$. The lower height is at least $w_0/2$ under the same
marginal deviation bounds, and the initial $\Gamma$ at the
join is at most one. As in Section 7, (6) and the binomial
bounds let us retain $\Gamma\le b^{10}$ and the deviation
bounds up to failure probability $O(b^{-8})$. The total restart
error is $O(b^{-2})$. At time $n$ replace the intercept by one
from a fresh uniform fractional part of the lower site.
This costs $O(b^{0.27-0.49})$ by (9) for the translation of
the upper site. The resulting two arguments use one uniform
point at the two final heights.

For clarity, the cost of approaching equal counts in this
comparison can be charged in full. At the join the signed gap
has largest atom $O(b^{-1/2})$, since it is the difference
of two independent fair binomial counts of length $t'$.
Conditionally on the join data, the future gap changes by
a sign walk read at at most $n-t'=O(j)$ moves. Its maximal
absolute displacement is bounded by the maximum of that many
fresh walk steps, independent of the join, of mean $O(\sqrt j)$
by the maximal inequality. Thus the probability of reaching
a gap of magnitude at most $b^{0.3}$, including at the join,
is $O((b^{0.3}+\sqrt j)/\sqrt b)=O(\sqrt{j/b})$.
The fair process may be continued freely to bound this event.

Off that event Section 6 applied after the join with $Q=b$
compares the final counts to independent continuations with
changes $O(b^{0.48})$ except on probability $O(b^{-8})$.
The changes in the two rows cost $O(b^{0.48-0.49})$ by (11)
at heights at least $w_0/2$, using the same fresh point
independent of both versions of the counts. Boundedness
allows these first norm errors in the mean squared difference.
This proves (14) with the claimed error. All early entrance
errors here involve at most $O(b)$ terms of size
$O(B2^{-c b^{0.65}})$ or smaller for an absolute $c>0$.
Subtracting the estimates for the two ranks proves (13) in
this range.

Otherwise put $q=l^{1/0.99}<b$. On each $2l$-cell restart
one track until the height first falls to $a\le q$. The height
walk has fair increments $-1,\theta-1$, with negative mean
$-\gamma$. It stops almost surely in $(q-1,q]$ and its law
is common to the cells. The expected visits to each unit
interval are bounded absolutely. Indeed after the first entry
any visit $k$ steps later requires the sum of the $k$ fresh
increments to be at least $-1$, of exponentially small probability
for large $k$. The log lengths before the stop are at least
$q-2l\sim q$. Summing inverse cubes of the log lengths costs
$O(l^{-2})$ and summing the early visit errors costs
$O(B2^{-c q})$. One may first cap the number of restarts,
then pass to the limit by bounded convergence. Hence
$$
            P_{2l}F_b=\mathbb E P_{2l}F_a+O(l^{-2})
$$
uniformly on the cells. Apply $1-P_l$ and Jensen's inequality
to bound the variance increment by the mean increment at $a$
plus $O(l^{-2})$. There $a^{0.99}\le l\le a/4$ for large $N$.
The preceding case applies since even $a^{0.65}\gg L^{0.1}$
with diverging ratio for $l\ge l_0$. Finally
$\sqrt{l/a}\ll l^{-1/198}$ proves (13).

### Starting the doublings

For heights comparable to $N$, (11) gives
$m(b+\theta)-m(b)=O(N^{-1/2})$. A single restart gives
$m(b+1)=(m(b)+m(b+\theta))/2+O(N^{-2})$. The function $m$ is
also Lipschitz with an absolute constant by changing the cutoff
in the average of a bounded function. By the convergent grid
for $\theta$ in Section 2, any shift of magnitude $O(L)$ is
within $O(N^{-1/60})$ of $k\theta+h$ with integers
$|k|+|h|=O(N^{1/4})$. Thus $m(b+s)=m(b)+O(N^{-1/60})$
for all such shifts $s$, by summing the one-step errors.
At every nonzero rank-$l_0$ endpoint $u$ use
$\int_0^u F_b=u\,m(b+\log u)$. Subtract adjacent endpoint
integrals to bound each cell mean minus $m(b)$ by
$O(2^{l_0}N^{-1/60})$. Now sum (13) over doublings, using
monotonicity for the final partial doubling. The sum costs
$O(\sqrt{j/b}+l_0^{-0.005})$, proving (10).

## 9. Smoothing the last part of each count

Take an integer $h=O(\sqrt N)$ and an even $l$ with $l/N$
bounded above and away from zero. For a centered fair binomial
$Z$ of length $l$ put
$$
 v=w+\theta h+\log a_i,\qquad b=v+\gamma l,\qquad
 M(u)=\mathbb E F_{v+\theta Z}(u),\qquad j=\lfloor v-N^{0.65}\rfloor .
$$
We have
$$
                        \|M-m(b)\|_2^2\ll L^{-0.005}.
                        \tag{15}
$$
In fact on each rank-$j$ cell the single restart from $b$ for
$l$ steps gives $P_j F_b=P_j M+O(N^{-2})$ uniformly. The count
deviations are at most $N^{0.54}$ except with negligible tails,
leaving log lengths at least $N^{0.65}/2$. Hence the growing
target is allowed throughout. On those counts (12) gives
$\|F_{v+\theta Z}-P_j F_{v+\theta Z}\|_2^2\ll\sqrt{N^{0.65}/j}$.
Jensen's inequality controls the same norm for $M$. Combine
this with (10) to obtain (15).

Split $Z_i$ in (3) into independent centered parts $Z'+Z''$
with the last even length $l$ nearest $\epsilon N$ for fixed
$0<\epsilon<1$. In the interval test alone replace $Z_i$ by $Z'$.
This costs $O(\sqrt\epsilon+N^{-1/2})$ in integrated first norm
by the largest atom $O(N^{-1/2})$ of $Z'$ and
$\mathbb E|Z''|\ll\sqrt{\epsilon N}$, counting the two endpoints.

Fix $Z'=h$ with $h/\sqrt N$ in a fixed compact interval.
Change the length of $Z''$ to the even integer $l'$ nearest
$l-(\theta h+\log a_i)/\gamma$. The two centered laws differ
by $O_\epsilon(N^{-1/4})$ in total variation, with the constant
also depending on the compact interval. Indeed convolving the
shorter centered binomial with the additional centered count
shifts it by an integer of mean absolute size $O(N^{1/4})$.
Unimodality bounds the cost per unit shift by the largest
atom $O_\epsilon(N^{-1/2})$.

With length $l'$ the height $b$ of (15) differs by $O(1)$
from $b_*=w+\gamma l$. By Section 8 replace $m(b)$ with
$m(b_*)$ in (15). Apply this estimate for arbitrary signs
on the labels. Averaging over independent fair signs gives
a bound $O_\epsilon(L^{-0.005})$ for the integrated sum of
squared differences between the conditional label probabilities
and the label law at height $b_*$. Thus the integrated first
norm difference is
$$
       O_\epsilon\big((L^{1/1000}L^{-0.005})^{1/2}\big)=o(1)
$$
by Cauchy-Schwarz. The exponentially small probability of
a zero floor can be included in this error. Undo the length
change. Removing the compact restriction costs arbitrarily
little by the binomial tails.

First use this argument on the first track without an interval
test and average over $h,u$. The law at $b_*$ agrees with the
result to $o(1)$ in first norm. But a single restart from height
$N$ through $t$ steps identifies the same result with $\mu_N$
up to $O(N^{-2})$, since the log lengths are $\gg N^{0.98}$
outside negligible tails. Thus for each fixed $\epsilon$ we
may use $\mu_N$ for the common law. With the test on $Z'$
the argument gives that same law times the test probability.
Restoring the probability for $Z_i$ costs another
$O(\sqrt\epsilon+N^{-1/2})$. The latter probability tends to
$g_i$ by the binomial central limit theorem and $t/N\to1/\gamma$.
First let $N$ tend to infinity and then $\epsilon$ tend to zero.
This proves (4) and completes the proof.
