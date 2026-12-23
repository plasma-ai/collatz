---
name: theory/g0_cycles/L10345_three_disagreement_pair_selector/_proof
desc: |
  In every gap longer than one compare a new pair at a common cut.
  The successive gap bounds and L328 reduce both sharp maxima
  to an integer enumeration of cyclic words.
tags: []
sources: []
created: 2026-12-22T21:06:26Z
updated: 2026-12-22T21:06:26Z
---

# theory/g0_cycles/L10345_three_disagreement_pair_selector/_proof

***

Use the notation of [[theory/g0_cycles/L10345_three_disagreement_pair_selector/_index|L10345]].
The only input beyond the [finite calculation](evidence/_index.md)
is the effective measure of L328.

## The cyclic rows

Rotating the numerator sum gives
$$
                    3N_i+D=2^{e_i}N_{i+1}.                       \tag{1}
$$
Every $N_i$ is odd by the term at $s=0$. Thus $N_i$ determines
$e_i$ by the 2-adic valuation of the left side of (1), then determines
$N_{i+1}$. Equal numerators at two sites would give equal rotations
of the word. Conversely equal rotations give equal numerators by
the sum. Primitivity is therefore equivalent to distinct numerators.
Multiplying (1) after division by $N_i$ gives
$$
                3^K<2^E=\prod_i(3+D/N_i)<4^K.                   \tag{2}
$$

## A bound at every gap

Suppose $R\ge b$ with $7/13\le b\le1$. Choose a pair of rotations
with $m\le4$ unequal proper prefix sums. We have $1\le m<K$ by
primitivity. Write $P_i,Q_i$ for the two prefix sums at cut $i$.
Extend to all integer indices by $P_{i+K}=P_i+E$ and likewise for
$Q$. Mark the cuts with $P_i\ne Q_i$, and put
$$
        u_i=\min(P_i,Q_i),\qquad v_i=\max(P_i,Q_i),
        \qquad \theta=\log_2 3 .
$$
Choose a mark maximizing $v_i-\theta i$ over one lap. Translate
the **indices** to put that mark at zero, keeping the two prefix
values at that cut unchanged. Thus zero is a disagreement. Since the
score increases by $E-\theta K>0$ per lap,
$$
                 v_i-\theta i\le v_0
                 \quad\text{at every marked }i\le0.             \tag{3}
$$

Take consecutive marks $0\le s<t\le K$. For a mark $l$ in $[0,K]$
let $j_l$ count the gaps of length at least two completed from
zero through $l$. Write $j=j_s$. We claim
$$
                       bD\,2^{t+j}<m\,2^E3^s .                  \tag{4}
$$
For $t=s+1$ we have $m\ge2$, $bD<2^E$ and
$2^{s+j}\le 2^{3s/2}\le3^s$ since $j\le s/2$.

For $t\ge s+2$ the paths agree at $s+1$. Since both increase by
at least one per step, that common value is at least $v_s+1$, so
$$
                     u_t\ge v_s+t-s,\qquad v_t\ge u_t+1 .
$$
Even across a unit gap $v$ increases by at least one. Thus
$v_l-l-j_l$ is nondecreasing over the marks from zero through $K$.
For every marked $0\le i\le s$, $j_i\le i/2$ and $\theta>3/2$ give
$$
                  v_i-\theta i\le v_i-i-j_i\le v_s-s-j .
$$
By (3) the same upper bound holds at all earlier marks.

Now compare the rotations starting at the common cut $s+1$ on
the two paths. They still have distinct starting sites. Their
prefix sums at the cut labeled $l$ are $P_l-P_{s+1}$ and
$Q_l-P_{s+1}$ since $P_{s+1}=Q_{s+1}$. The terms before $t$
cancel. Dividing the numerator difference by $2^{u_t-P_{s+1}}$
leaves the nonzero integer
$$
          Z=\sum_{l=t}^{s+K}3^{s+K-l}
                     (2^{P_l-u_t}-2^{Q_l-u_t}).
$$
Division by this power of two preserves the core. The hypothesis
on **all pairs** gives $bD\le c_6(Z)\le |Z|$. Replace $l$ by $i+K$.
The $m$ marked cuts in $(s-K,s]$ give all the nonzero terms.
Each difference has magnitude strictly less than its larger power,
so
$$
 \begin{aligned}
 bD &< 2^{E-u_t}3^s
       \sum_{\substack{s-K<i\le s\\P_i\ne Q_i}}2^{v_i-\theta i}\\
    &\le m\,2^{E-u_t}3^s 2^{v_s-s-j}
     \le m\,2^E3^s2^{-t-j}.
 \end{aligned}
$$
This proves (4). Using every gap matters already for three marks.
The shortest arc containing them can span $2K/3$, for which
$3^{2K/3}/2^K$ grows.

## The cutoff

Put $\rho=3^K/2^E$ and $A=\log_2(m/(b(1-\rho)))$.
Dropping $j$ from (4) gives $t<A+\theta s$. Iterate across the
$m$ gaps from zero to $K$. Since $3^5<2^8$,
$$
             K<A\sum_{r=0}^{m-1}\theta^r<10A .                  \tag{5}
$$
Apply [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328's
all-denominator bound]] at $E/K$. By (2),
$z=E-K\theta>1/(360K^{133/10})$. Concavity on $[0,1]$ and
monotonicity give $1-\rho=1-2^{-z}\ge\min(z,1)/2>1/(720K^{14})$.
Since $4\cdot720\cdot13/7<2^{13}$, we obtain
$$
                     K<10(13+14\log_2 K).
$$
For $2^r\le K<2^{r+1}$ with $r\ge11$, the right side is below
$10(13+14(r+1))\le2^r$, the last inequality by induction from
$r=11$. Hence $K<2048$.

## Exhaustion below the cutoff

Use $b=7/13$ for $m=1,2,3$ and $b=5043041/5077565$ for $m=4$.
The [checker](evidence/main.py) first lists each possible triple
$(K,E,S)$ of length, total and marked set. It takes $m<K<2048$,
$3^K<2^E<4^K$ and $\#S=m$ with $0\in S\subset\{0,\ldots,K-1\}$.
At fixed $K$, start $E$ at the bit length of $3^K$. By (5) we
can discard every total with $bD\,2^{\lfloor K/10\rfloor}\ge m2^E$.
All larger totals fail the same test since $D/2^E$ increases with
$E$. Test (4) for every successive gap, including the last gap to $K$.

Write $e$ from the translated zero on the first path. Swapping the
two paths preserves all tests and replaces the displacement $h$ by
$K-h$, so it suffices to use $1\le h\le\lfloor K/2\rfloor$. The
periodic differences $\delta_i=P_i-Q_i$ have
$$
              \delta_{i+1}-\delta_i=e_i-e_{i+h},
              \qquad \delta_i=0\ \Longleftrightarrow\ i\notin S .
$$
Two consecutive agreements require $e_i=e_{i+h}$. Group all positions
forced equal by these edges. On any longer arc from one agreement
to the next, sum $e_i-e_{i+h}$ along the arc. Every nonempty proper
prefix must have nonzero sum, and the whole arc must sum to zero.
Take indices cyclically, including the arc through zero. If there
is only one agreement, the arc goes a full lap. This accounts for
every cut. Conversely these conditions recover the specified support
by starting the comparison at any agreement.

For each group $g$ of size $w_g$, assign a common exponent $1+a_g$.
The nonnegative integers $a_g$ satisfy $\sum_g w_ga_g=E-K$.
Each arc test is linear in the excesses since the constants cancel.
When its last variable is reached, an equality forces one integral
value or fails, and a nonzero test forbids at most one value.
An identically zero row at a required disagreement rules out the
whole grouping. The checker takes all remaining choices up to the
available excess and forces the total at the last group.

Compute $N_0$ by its sum and the other $N_i$ by (1). Qualifying
assignments have distinct numerators all above $D$. Retain a word
only if every pair has $c_6(N_i-N_j)\ge bD$. The counts include
multiplicities until the last column, where rotations are identified.

| Marks | Triples | Assignments | Qualifying | Retained | Classes |
| --- | ---: | ---: | ---: | ---: | ---: |
| 1 to 3 | 185 | 4,518 | 4,324 | 14 | 2 |
| 4 | 1,280 | 646,680 | 645,347 | 3 | 1 |

## Equality and failure at five

The retained classes are the first two rows below for $m\le3$ and
the third row for $m=4$. The checker recomputes every cyclic sum
and compares every pair in the four displayed words.

| Word | $D$ | $\min N_i$ | $\mu$ | $R$ |
| --- | ---: | ---: | ---: | ---: |
| $(1,1,1,1,4)$ | 13 | 211 | 1 | $7/13$ |
| $(1,1,2,1,3)$ | 13 | 251 | 2 | $7/13$ |
| $(1,1,1,1,1,1,4,1,1,1,6,2,1,1,1,1,2)$ | 5077565 | 190489571 | 4 | $5043041/5077565$ |
| $(1,1,1,1,1,1,4,1,1,5,2,2,1,1,1,1,2)$ | 5077565 | 214082531 | 5 | $6411481/5077565$ |

Thus each retained class attains its threshold and none exceeds it.
Since $7/13<5043041/5077565<1$, the two bounds follow for
$\mu\le3$ and $\mu\le4$, respectively.

In the third row, the least numerator core among the thirteen pairs
with four disagreements is $5820959>D$. The only pairs with core
below $D$ are $(i,i+5)$ for $2\le i\le5$, numbering from zero.
All have thirteen disagreements. The last row defeats the pair
test, but
$$
       N_{12}+N_{10}-N_{11}-N_{13}=-16688952,\qquad
       c_6(-16688952)=231791<D .
$$

Finally, composing the odd return equations on an integer cycle
gives $D x_i=N_i$ at each site. A least odd-return period has a primitive
word, since equal rotations would give equal sites. For period one,
$(2^{e_0}-3)x_0=1$ forces $x_0=1$. Any other positive integer
cycle has all sites above one, $D>0$ and $R\ge1$ since $D$ is
prime to six. It must therefore have $\mu\ge5$.
