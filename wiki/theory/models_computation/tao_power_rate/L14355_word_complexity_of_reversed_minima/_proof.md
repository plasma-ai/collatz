---
name: theory/models_computation/tao_power_rate/L14355_word_complexity_of_reversed_minima/_proof
desc: |
  Measure elapsed transitions by the exponent at three. A maximum
  of the binary exponent controls the hidden offsets in repeated
  words. Bounded complexity would force enough low sites to
  contradict the divisibility of differences there.
tags: []
sources: []
created: 2026-12-23T00:49:01Z
updated: 2026-12-23T00:49:01Z
---

# theory/models_computation/tao_power_rate/L14355_word_complexity_of_reversed_minima/_proof

***

Use the two clocks of [[theory/models_computation/tao_power_rate/L14355_word_complexity_of_reversed_minima/_index|L14355]].
The level construction and attainment come from
[[theory/models_computation/tao_power_rate/L13828_adjacent_inverse_maxima/_proof|L13828]].
We use the projected choices and comparisons in
[[theory/models_computation/tao_power_rate/L14189_direct_steps_between_adjacent_minima/_proof|L14189, sections 1 to 3]].
We adapt the [[theory/g2_divergence/L13796_superlinear_parity_complexity/support|proof of the integral sum lemma in L13796]]
to count transitions at three. All logarithms are binary. Set
$$
 \lambda=\log 3,\qquad \gamma=3-\lambda,\qquad
 \nu=4-\lambda,\qquad \Delta=2\lambda-3>0.
$$
The last sign follows from $9>8$.

## 1. Products on reverse intervals

A forward transition $x\to y$ between projected minima has shortcut
label change $\ell$ and satisfies
$$
                  2^\ell R(y)=3R(x)+\delta,\qquad 0<\delta\le2 .       \tag{1}
$$
By L14189 these minima exist uniquely and the transition is direct
with $\ell=d$ or a switch with $\ell=-a$. A consecutive direct run
of length $r$ has total cost at most $3r+2$.

Write $x_i$ for the state at letter position $i$ in the reversed
record, including intermediate values on the expanded clock. Put
$h_i=\log x_i$. On any interval let $q$ count completions, one for
a direct step and one for a switch at its final letter. Let $B$
count ceiling steps, taking a switch as $a$ ceilings on the full
clock, and $W$ sum direct costs. Put
$$
                   E=B-W,\qquad M=3^q2^E.
$$
Use subscripts for prefixes of an interval, with $M_0=1$ at its
start. These quantities are determined by either recording.
A divider on the expanded clock multiplies $M$ by three, a ceiling
by two. Full reverse steps multiply $M$ by $3\cdot2^{-\ell}$.

For an interval of $n$ letters from $s$ to $t$ with distinct
completed sites,
$$
 -O(\log(n+2))\ \le\ \log(Mx_t/x_s)\ \le\ O(1).                 \tag{2}
$$
Indeed on a full reverse step $y\to x$ the ratio for the product
of the multiplier and $R$ is $(1+\delta/(3R(x)))^{-1}$ by (1).
The distinct outputs have reciprocal sum $O(\log(n+2))$.
Replacing $R$ by the site costs a bounded factor at the two
endpoints. An interval may also contain a partial switch at
either end. A string of $b$ ceilings from $y$ gives
$z=\lceil y/2^b\rceil\ge3$, since even the last ceiling in a
switch gives at least three. Thus $1\le 2^b z/y\le3/2$.
A separate divider preserves the product exactly. This proves
(2), including for an interval entirely inside a switch.

If $q$ includes $k$ completed switches, the $q-k$ direct steps
lie in at most $k+1$ runs. This is true also with a cut inside
a switch, since a divider separates any consecutive runs.
Consequently $W\le3(q-k)+2(k+1)\le3q+2$. With (2) this gives
$$
 \begin{aligned}
 B&\le\gamma q+h_s-h_t+O(1),&
 h_t-h_s&\le\gamma q+O(1),\\
 t-s&\le\nu q+h_s-h_t+O(1),&
 \log M&\ge-\gamma q-2 .                                      \tag{3}
 \end{aligned}
$$
For the duration use $t-s=q+B$ on the expanded clock and $t-s=q$
on the full clock. On $O(m)$ letters from height $O(m)$ every
exponent is $O(m)$, even for unbounded switch sizes.

## 2. What integrality at three gives

Take an interval of $t=O(m)$ letters, indexed locally from zero,
with initial height $O(m)$. Suppose a nonzero integer has the form
$$
            Y=\sum_k a_k D_k c_{i_k},\qquad
            D_k=M_{s_k}/M_t,\qquad 0\le s_k\le t .
$$
The numbers of terms and rational generators, the indices $i_k$
and the rational coefficients $a_k$ are fixed. The generators
$c_i$ and source times $s_k$ may vary with $m$.
Require their common denominator to have part prime to six of
size $2^{o(m)}$. At $v=\infty,2,3$ use $|p|_p=p^{-1}$ and
nonnegative bounds
$$
 \limsup m^{-1}\log |c_i|_v\le\mu_{iv},\qquad
 \Lambda=\sum_{i,v}\mu_{iv},\qquad H=\max_i\mu_{i,\infty}.
$$
Then a term with $a_k c_{i_k}\ne0$ and $s=s_k$ satisfies
$$
        \lambda(q_t-q_s)\le(\Lambda+o(1))m,\qquad
        |Y|\le 2^{(H+o(1))m} M_s/M_t .                         \tag{4}
$$

Here are the details of the change of place in L13796. Its
sections on three bases and a common denominator use only
products of powers of two and three with exponents $O(m)$
for the $D_k$, as supplied by (3). In particular no monotonicity
of $E$ is needed. Pass to the subsequences there. The group of
ratios modulo eventual constants has representatives $\chi_b$
indexed by a free abelian group. Its additive weights
$w_v(b)=\lim -m^{-1}\log|\chi_b|_v$ sum to zero over the places.
For a nonzero Laurent polynomial $P$ in these representatives,
$\omega_v(P)=\min_{b\in\operatorname{supp}P}w_v(b)$ is its
limiting negative log size divided by $m$. The sum of lower
bounds on those normalized negative logs for three rational bases
of the same space, one at each place, is at most zero. These are
the conclusions of the cited sections using the finite-place
rational Subspace Theorem in fixed dimension.

Use the generator basis $e_j$ over the Laurent fraction field
chosen there, with $Q c_i=\sum_j P_{ij} e_j$. Write $S$ for
the union of the supports of $Q,P_{ij}$ and put
$s_v=\min_{b\in S}w_v(b)$. The real determinant choice gives
$s_\infty=\omega_\infty(Q)$. The auxiliary rational combination
$c$ of the nonbasis generators has primitive relation
$Qc=\sum_j F_j e_j$ with the same union of supports. If there
are no nonbasis generators use $Q=1$ and $c=0$. Write
$$
              QY=\sum_j A_j e_j,\qquad A_j=\sum_k a_kD_kP_{i_k j}.
$$

Take translates of $e_j,c$ by the monomials in a fixed exponent
box $\mathcal B=[-J,J]^r\cap\mathbb Z^r$, where $r$ is the rank
of the group. The relations are spanned freely by the translates
of the primitive relation that fit in this box, by the section
on integrality in L13796. Call their shifts $\mathcal I$. At
infinity and two delete for each shift the column of a component
containing a least exponent of $S$ at that place. At three delete
instead the auxiliary column at the least exponent of $Q$.
Use lexicographic ties throughout. These deletions give bases by
triangularity, since the order of exponents respects translations.

At three all translates of the $e_j$ remain. Fix $A_j\ne0$ and
let $b_*$ be its least exponent there. For each shift $g$ putting
the supports of all nonzero $A_i$ inside $\mathcal B$, replace
$\chi_{g+b_*}e_j$ by $\chi_g QY$. This is again triangular with
nonzero diagonal. Call the shifts $\mathcal I'$. The lower bound
on the new column is $w_3(g)+\omega_3(Q)$ by integrality.
The former bound was at most $w_3(g)+\omega_3(A_j)$.

More explicitly, for a basis generator translation subtract
its cost $\mu_{iv}$ from the weight, and for the auxiliary column
subtract the sum of all nonbasis costs there. Before deletion the
formal bounds sum to $-\Lambda|\mathcal B|$. The deleted bounds
sum to at most $s_\infty+s_2+\omega_3(Q)$ per shift. Hence
$$
 0\ge -\Lambda|\mathcal B|
      -(s_\infty+s_2+\omega_3(Q))|\mathcal I|
      +(\omega_3(Q)-\omega_3(A_j))|\mathcal I'|.
$$
Let $J$ increase only after the limit in $m$. Both shift counts
divided by the box size tend to one, as the supports are fixed.
Thus $\omega_3(A_j)+s_2+s_\infty\ge-\Lambda$.

A surviving monomial in $A_j$ comes from some $D_k\chi_b$ up to
a fixed nonzero rational factor, with $b\in S$. Its weight at
three is $-\lambda\lim(q_t-q_{s_k})/m+w_3(b)$ and
$w_3(b)\le-s_2-s_\infty$. This proves the completion bound for
every survivor. Since $|\chi_b/Q|\le 2^{o(m)}$, expanding $Y$
in surviving monomials gives the real bound using the largest
$D_k$ among their sources. There is a survivor since $Y\ne0$.
Both conclusions hold for that same term. A fixed positive
failure margin would persist on subsequences, proving (4).
When $Y=x_t$, the lower bound in (2) gives $h_s\le Hm+o(m)$.

## 3. Hidden offsets of a repeated word

Consider two occurrences of a word of length $d$ on either clock.
Use relative prefix quantities $M_i,E_i$ and let $z_i=x_i-x'_i$
be the difference of their states. Put $v_2(0)=+\infty$. Then
$$
                 v_2(z_i)\ge\max_{0\le j\le i}E_j-E_i.        \tag{5}
$$
A direct letter increases the valuation by its cost and division
by three leaves it unchanged. In a full switch of size $a$, inputs
equal modulo $2^a$ force equal offsets $b$ by $2^a\mid y+b$,
so the valuation drops by $a$. If it is less than $a$, the
right side of (5) at the next step is zero. A ceiling is the
same argument for $a=1$ with offset $y\bmod2$. This proves (5)
inductively.

Let $u$ maximize $E_i$ on $0\le i\le d$. From $u$ on, every
offset agrees, since at each switch or ceiling the increase of
$E$ is at most $E_u-E_i$. Write $J=M_d x_d-x_0$ for the
translation on one occurrence. Then
$$
              J-J'=M_u z_u-z_0\in\mathbb Z,\qquad
              |J-J'|\le d M_u .                              \tag{6}
$$
Indeed $E_u\ge0$. The possible increments of $M_i x_i$ on a
direct step of cost $l$, a ceiling, a divider or a full switch
are respectively
$$
             -M_i L_l/2^l,\qquad M_i(x_i\bmod2),\qquad
             0,\qquad M_i b .                                 \tag{7}
$$
Only the ceilings and switches before $u$ can contribute to the
difference. Each difference has size at most $M_{i+1}\le M_u$
since $q_{i+1}\le q_u$ and $E_{i+1}\le E_u$.

For two occurrences of the same length-$m$ word at different
starts, with all full boundaries inside the observation, we obtain
$$
              \max(h_0,h'_0)\ge\lambda q_m+\max E_i-O(1).      \tag{8}
$$
If a completion remains after $u$, equality of states at $u$
would force equal states at that completion at different dates,
contrary to distinctness. Moreover
$z_m=3^{q_u-q_m}2^{E_u-E_m}z_u$ by the common offsets.
Thus $3^{q_m-q_u}$ divides the nonzero $z_u$. At least one site
at $u$ has height at least $\lambda(q_m-q_u)$. If no completion
remains, positivity alone gives the same bound. Apply the upper
bound in (2) through $u$ to get (8). This step never assumes
distinctness at intermediate ceiling values.

## 4. Bounding the number of terms

Suppose on a subsequence $p_N(m)/m\to C<\infty$. Consider any
subinterval of $t=O(m)$ letters with both ends inside $[0,N)$
and starting height $O(m)$. Index it locally from zero. We claim
that for some $0\le s\le t$,
$$
 \lambda(q_t-q_s)\le 3Cm+2h_0+\gamma q_t-h_t+o(m),\qquad
                  h_s\le h_0+o(m).                           \tag{9}
$$
All bounds are for fixed upper bounds on $t/m$ and $h_0/m$.
We can pass to subsequences fixing limits of these ratios and
the finite patterns below. If (9) failed by a fixed positive
margin, that failure would survive all the selections.

Use the graph of overlapping words as in
[[theory/g2_divergence/L13796_superlinear_parity_complexity/_proof|L13796]].
The counts $p_N(l)$ are nondecreasing since all lengths use the
same starts. Choose $\lfloor m/2\rfloor\le l<m$ with bounded
$p_N(l+1)-p_N(l)$ by averaging. Identify equal length-$l$
words at positions $0,\ldots,N$ as vertices. Each distinct
length-$(l+1)$ word starting before $N$ gives one directed
edge from prefix to suffix, emitting its first letter.

Only the first vertex can lack an incoming edge and only the
last can lack an outgoing edge. In each direction the total
excess of degrees over one, counting positive excesses only,
is at most $p_N(l+1)-p_N(l)+1$. This bounds the degrees even
on the unbounded alphabet. Mark all vertices with either degree
different from one, both observation endpoints and both ends
of the chosen subinterval. Split at every visit to a mark and
suppress the unmarked vertices. No cycle of unmarked vertices
can be entered from the marked start. Thus boundedly many arcs
partition the distinct edges, with total length at most
$p_N(m)=(C+o(1))m$.

Fix the graph of arcs and take limits of their lengths divided
by $m$. There are boundedly many traversals in the subinterval
of arcs with positive limiting ratio. In the graph of remaining
short arcs, each strongly connected component containing a cycle
is a simple cycle. Otherwise some vertex has two incoming arcs
in that component. Close each to a walk returning to the vertex
by using boundedly many short arcs. Their last edges entering
that vertex have different first letters. In either order the
concatenation of the walks has length $o(m)<l$, so overlap
forces it to emit the corresponding prefix of the common vertex
label. This contradicts the different last letters.

Between successive long arcs, a walk of short arcs visits each
component at most once. In each cyclic component use full laps
from its entry vertex, then less than one lap. Thus the interval
is a concatenation of boundedly many single arcs and powers of
short cycles. After selection, expand bounded powers into single
arcs and retain only powers with exponent tending to infinity.
This decomposition uses the recorded letters throughout.

## 5. Counting the cost of generators

For a piece beginning at $v$ use local quantities $M_i,q_i,E_i$
from its beginning, and write $\mathcal M_j$ for the multiplier
from the start of the entire subinterval. Its contribution to
$\mathcal M_t x_t-x_0$ is $\mathcal M_v J$, with translation
$J$ as in (6). Dividing by $\mathcal M_t$, we may use $J/M_i$
as a generator with source time $v+i$. In the following bounds
the cost in bits is the sum of the positive parts of the logs
of the absolute values at two and three. Real costs are treated
separately.

**Single arcs.** For the first single traversal of a given arc
of length $d$, choose $i$ maximizing the real $M_i$, including
the endpoints. Put $V=\log M_i$. By (7), $|J/M_i|=O(d)$.
Each summand of $J$ has nonnegative valuation at three and
binary valuation at least $\min_j E_j$, since the direct step
uses the binary exponent of its output. Hence $J/M_i$ has
denominators supported on two and three at cost at most
$$
      \lambda q_i+E_i-\min_j E_j\le V+3d+2                     \tag{10}
$$
by $-\min_j E_j\le W\le3d+2$. Assign $V$ to the prefix ending
at $i$ of this traversal.

On each later single traversal of the arc use this very generator
again, with its source shifted to the corresponding position.
The multipliers are determined by the letters. Add the difference
of the actual translation from the first one, now divided by $M_u$
at a maximum $u$ of the binary exponent. By (6) this generator has
real size at most $d$ and finite cost at most $V=\log M_u$,
since $M_u$ is an integer supported on two and three. Assign that
$V$ to the prefix ending at $u$ on the later traversal. The two
maximizing positions need not agree.

**Powers.** A lap in an unbounded power has length $o(m)$ and
total ceiling count $o(m)$, since these quantities repeat on each
lap and their totals are $O(m)$ by (3). In particular all prefix
exponents within a lap are $o(m)$. Use $d$ for the lap length.

If $E_d\le0$, a maximum on a double lap is attained within its
first lap, allowing its endpoints. Compare any two double laps
beginning at lap boundaries. By (5) the actual offsets in their
second laps agree. Hence after the first lap all affine maps
of a lap agree, including the hidden offsets. Take the first
lap separately at cost $o(m)$ by (10). The remaining lap map
$x\mapsto(x+J)/M_d$ has fixed point $r=J/(M_d-1)$, since
$M_d\ne1$ by unique factorization if $q_d>0$, and a lap without
completions consists entirely of ceilings. Both numerator and
denominator of $r$ have $o(m)$ bits by (7) and the prefix
exponent bounds. Thus the remaining power from $v$ to $v'$
contributes $(\mathcal M_{v'}-\mathcal M_v)r$, two terms with
negligible cost.

If $E_d>0$, offsets need not stabilize. Take the actual translation
of the entire power divided by its final relative multiplier $M$.
The minimum binary exponent during the power is at least $-o(m)$
and its largest multiplier is at most $M2^{o(m)}$, since both
exponents are nondecreasing at lap boundaries. By (7) the real
logarithmic cost is $o(m)$ and the finite cost is at most
$\log M+o(m)$ as in (10). Assign $V=\log M$ to the whole power.
This includes a power consisting only of ceiling letters.

**Sum of costs.** All intervals assigned a $V$ are disjoint in
letters and bounded in number. Each $V$ is exactly the change
of log multiplier on its interval. The complementary intervals
have total change at least $-\gamma q_t-O(1)$ by (3), and the
change over the whole interval is at most $h_0-h_t+O(1)$ by (2).
Therefore
$$
                    \sum V\le\gamma q_t+h_0-h_t+O(1).
$$
The term $3d$ in (10) is counted only once per distinct arc.
Add the initial generator $x_0$ at time zero and divide the sum
by $\mathcal M_t$. This gives $Y=x_t$ in (4) with boundedly many
terms, and the part of the common denominator prime to six has
$o(m)$ bits from the lap fixed points. Taking limits of the
individual costs divided by $m$ on a subsequence, the largest
real cost is at most $h_0+o(m)$ bits. The total over all places
is at most $3Cm+h_0+\sum V+o(m)$ bits. Applying (4) and (2)
proves (9).

## 6. Restarting at low heights

Return to the original indices. Pass to a subsequence with
$h_0/m\to\kappa$ strictly below the threshold for the chosen
clock. Fix any constant $D>0$. The interval through $\lfloor Dm\rfloor$
lies inside the observation eventually. By (3) the pairs
$(i/m,h_i/m)$ on it lie in a fixed compact rectangle. Pass to a
Hausdorff limit of these finite sets. Let $F\subset[0,D]$ be the
projection onto time of the limit points of height at most
$\kappa$. It is compact and contains zero. This construction
allows downward jumps.

Take a gap in $F$ with left endpoint $u$ and an interior time $v$.
Restart at positions with scaled time tending to $u$ and limiting
scaled height at most $\kappa$. End at positions with scaled time
tending to $v$. In the local indices of (9), the selected $s$
has limiting scaled time in $F$ in the original coordinates, since
$h_s\le h_0+o(m)$ relative to the restart. Its only possible time
limit is $u$, so $s=o(m)$ and $q_s=o(m)$. Using local $q_t,h_t$
gives
$$
 \Delta q_t+h_t\le(3C+2\kappa)m+o(m),\qquad
 t\le\nu q_t+\kappa m-h_t+o(m)
$$
by (9) and (3). Thus every gap, including a final unfinished one,
has length at most
$$
                     L=\nu(3C+2\kappa)/\Delta+\kappa ,
$$
independently of the fixed $D$, by letting $v$ approach its
right endpoint.

## 7. Too many distinct words

Choose $\kappa_1$ strictly between $\kappa$ and the threshold.
After any chosen position representing a point of $F$ at
limiting height at most $\kappa$, the next $\lfloor\rho m\rfloor$
starts have $h_i\le\kappa_1m$ for a fixed sufficiently small
$0<\rho<1$, by (3). We use such positions away from the right
edge. On the full clock $q_m=m$ within each window, so (8)
prevents two equal words among any of these low starts, since
$\max E_i\ge0$ within a window.

On the expanded clock fix $\delta>0$ with
$\kappa_1<\lambda(1-\delta)/\nu$. Advance each of the low
starts by $m$ letters at a time until
$h_{i+m}\ge h_i-\delta m$. This takes at most
$J=1+\lceil\kappa_1/\delta\rceil$ advances. Every failed test
reduces the height by more than $\delta m$, and heights are
nonnegative. At the chosen start the height is still at most
$\kappa_1m$ and (3) gives
$\nu q_m\ge(1-\delta)m-O(1)$ in its window. Two such windows
cannot agree by (8). The advanced positions from this group
stay distinct since they retain different residues modulo $m$.

Take $J=0$ on the full clock. Choose a fixed integer $k$ with
$k\rho>C+1$ and take $D$ large enough for $k$ disjoint intervals
of length $L+J+5$. In the first $L+1$ units of each choose a
point of $F$, possible by the gap bound. The remaining space
allows the short group of starts, all advances and the whole
tested windows, including their last boundary. The choices can
be approximated simultaneously by the Hausdorff convergence.
All these windows therefore lie inside the first $N$ positions.
Across different groups the selected starts stay in disjoint
intervals, and (8) still excludes equal words. We have at least
$k\lfloor\rho m\rfloor$ distinct words, contradicting
$p_N(m)/m\to C$. This proves the two assertions.
