---
name: theory/models_computation/tao_power_rate/L15083_counts_and_scattered_bits/_proof
desc: |
  Replace each completed interval by a word determined
  by its block counts. A root translation keeps the
  endpoint and preserves the preceding words.
tags: []
sources: []
created: 2026-12-25T03:00:54Z
updated: 2026-12-25T03:00:54Z
---

# theory/models_computation/tao_power_rate/L15083_counts_and_scattered_bits/_proof

***

For [[theory/models_computation/tao_power_rate/L15083_counts_and_scattered_bits/_index|L15083]]
## Read whole intervals

Begin with the full level mass $q^m$ per legal word at
depth $m$ and independent trials and residue thereafter.
The target unnormalized mass is $q^H$ on legal words in
the full tree and $3q^H/2$ on legal words in the pruned
tree. The target total at count $j$ is $b_{H,j}D_{H,j}$
where $b_{s,i}$ denotes the binomial mass of bias $p$.
At this total the reference mass divided by the target
total is exactly the second term inside (1).

Mark every block touching a requested interval. Starting
at each uncovered marked run, read its entire word and
extend through whole blocks until the total since its
start is a multiple of $B$. Absorb any intervening marked
run before checking again. Merge an unfinished run with
the terminal tail. Treat the final residue and pruning
as a terminal step even for an empty tail.

Use a budget $T=\lfloor\tau\ln^2m\rfloor$ on the total
length of these ordered runs and tail. Choose $\tau$
small and $\eta$ smaller. The marked length plus tail
is at most $\eta\ln^2m+2B\eta\ln m+B\le T/2$ eventually.
In deciding what to extend, we see only the bits of
the marked runs and extensions. Under $Q$ these are
drawn without replacement, since every next position
is chosen from those not yet exposed using only the
exposed values. Up to $T+B$ draws any target count
from zero through $B-1$ has conditional probability at
least $8^{-B}$ on an extra block. Waiting times censored
by the next run, the end or the budget crossing have
bounded conditional exponential moments. There are at
most $\eta\ln m$ such times, so overflow has mass
$O(E(m))$ by exponential Markov. The same proof works
with independent trials.

## Compare the next step

At a block boundary $s$ keep the count history on the
grid ending at $s$ and the ordered closed runs already
read. In each group with their locations, words and
entering counts fixed, replace every closed word $w$ of
length $t$ and count $a$ by $c=1^a0^{t-a}$. For a run
starting after $l$ letters and $k$ ones, add to the root
$$
 3^k2^{-l}(Y(c)-Y(w)),\qquad
 Y(w)=\sum_{j=1}^a3^{j-1}2^{-t_j}
$$
with $t_j$ the position of one $j$ in $w$. This keeps
the prefix legal and translates the entering site by
$Y(c)-Y(w)$. The affine map $z\mapsto2^t(z-Y(w))/3^a$
shows that each replacement preserves its own exit
at the time it is made. Apply them successively.
The map is reversible and
preserves the mass and endpoint. Pure block counts
force each replacement. Read the stopping rule using
the original words. Every restriction on the replaced
prefix is therefore visible on the grid. It includes
$m$ since $B\mid s-m$. The shifted root may be a nonunit.

For one unmarked block append a fresh count, using the
signed input in L15075 at this shifted root. For an
ordered continuation of length $L$ use L15075 as in
L15077. Sum the absolute errors over all histories and
words at cost $O(4^{L+b}E(s))$ per group by summing
the reference weights. At intermediate boundaries use
the full tree and no residue. At the end use the
prescribed leaf class. For pruning this suffices since
after the first multiple of three all moves double.
When $b=0$ prune by summing the two unit classes at
precision one. Sum over possible stopping lengths in
the budget. There are at most
$(s+1)^{3\eta\ln m+O(1)}2^T$ groups. Choose $\tau$
and then $\eta$ small enough that the total cost at
$s$ is still $O(E(s))$.

## Restore the total

Telescope, using actual prefixes and then fresh trials
after the single step being compared. Each prefix at
$s$ has a unique previous boundary. Retain only paths
within budget. Each error propagates by independent
continuation restricted to these paths. At $s\le H^{1/3}$
the step ends by $t\le s+B+T$, and uniformly for all
partial counts $0\le u\le t$,
$$
 b_{H-t,j-u}/b_{H,j}
       =\exp(O(t^2/H+t\ln(H+2)/\sqrt H))=1+o(1)
$$
by the factorial ratios. At later $s$, even $1/b_{H,j}$
costs at most $O(s^{3/2}\exp(C\eta^2\ln^2(s+2)))$
by Stirling. Decrease $\eta$ to absorb this. The
density in the denominator stays bounded below by
L15077. Summing for $s\ge m$ costs $O(E(m))$.
Without marks the comparison works on every record
and includes the overflow event, which is a function
of the block counts. In particular the ratio in (1)
has mean $1+O(E(m))$ under $Q$.

Take an inner central width at $m$ from L15077, with
fixed constant larger than $2\eta$. The omitted mass
under $Q$ is $O(E(m))$ by the hypergeometric tail since
$\sqrt{m/H}\ln H\le\ln m$ eventually. The same holds
with the ratio. In the expansion by increments of L15076
at depth $m$, terms beyond $m^{1/4}$ have this total
absolute mass. Earlier terms shift a binomial by at most
$m^{1/4}$ so their tails also suffice. Use the same two
bounds on $b_{N,j-i}/b_{H,j}$ as above, shrinking the
outer constant compared with the inner one. On retained
counts the ratio is bounded. This proves the weighted
overflow bound and restores the discarded paths in (1).

## The leading term

Put $V=r-Nx=mx-i$. Use the layer formula in L15077 at
both depths. The two curvature terms differ by
$O(N/(mH)+|V|/m^2)$, giving on retained counts
$$
 D^0_{m,i}/D_{H,j}=1-\frac{P_y'(x)}{P_y(x)}\frac Vm+
       O(N/(mH)+(1+V^2)/m^2).
$$
Take half the mean absolute difference from one using
$\mathbb E_Q V^2=x(1-x)Nm/(H-1)$ and $H\le m(1+N)$.
The ratio only uses $i$, hence (1) gives the same
distance on this projection up to $O(E(m))$.
For $p_u=Q(r=u)$ set $a_u=(N-u)(j-u)p_u$. Then
$a_{u-1}-a_u=H(u-Nx)p_u$ by the mass ratio. Sum over
$u>Nx$ and double to get
$\mathbb E_Q|V|=2a_{\lfloor Nx\rfloor}/H$.
Stirling gives $\sqrt{2vNm/(\pi H)}(1+o(1))$ when
$m,N\to\infty$. This gives (3) since $P_y'/P_y$
tends uniformly to $h/v$.

## Choices and projections

For adaptive intervals, restrict to each list of positions
giving those choices. The ratio depends only on $i$. The
sum error costs at most $(H+1)^{2\eta\ln m+1}O(E(m))$,
still $O(E(m))$ for $m\ge H^\epsilon$ on further decreasing
$\eta$. The count marginal is unchanged. One can first
fix any independent randomness.

For just the $d$ bits and residue set $W=H-d$. In (1)
the hidden count mass uses the full row at $m$ followed
by $W-m$ fresh trials. The missing absolute mass from
the full row at $W$ after conditioning and projection
is bounded by
$$
  \frac1{D_{H,j}}\sum_{s=m+1}^{W}\sum_k b_{s,k}|\Delta_{s,k}|
                \frac{b_{H-s,j-k}}{b_{H,j}} .
$$
Here $\Delta$ denotes the full increments of L15076.
The $H-s$ trials include the $d$ observed bits on summing
over their possible values. The early and late bounds
give $O(E(m))$. Use the same ratio expansion at $W$.
For $d=0$ the pruning error alone suffices.
