---
name: theory/models_computation/tao_power_rate/L14425_sparse_search_for_permanent_odd_sources/_proof
desc: |
  Compare offsets at a common continuation. Use a low
  binary digit table to enumerate the first groups and
  an image estimate to count the second. Bound each gap
  of a winning path by its forward index plus five.
tags: []
sources: []
created: 2026-12-23T03:05:18Z
updated: 2026-12-23T03:05:18Z
---

# theory/models_computation/tao_power_rate/L14425_sparse_search_for_permanent_odd_sources/_proof

***

Use the notation of [[theory/models_computation/tao_power_rate/L14425_sparse_search_for_permanent_odd_sources/_index|L14425]].
We use L13876 to pass from a missed component to a permanent
source and L14098 only for the final output count. Logs are
binary unless written $\ln$.

## Offsets and the finite search

For a path from a positive odd $x$ put $r_i=S^i x$,
$a_i=g(r_{i-1})$ for $i\ge1$ and $H_i(x)=\sum_{j=1}^i a_j$.
The product identity and the offset recursion are
$$
 P_i(x)=\frac{2^{H_i(x)}r_i}{3^i x},\qquad
 E_i(x)=r_i-\frac{3^i x}{2^{H_i(x)}},\qquad
 E_0=0,\qquad 2^{a_i}E_i=1+3E_{i-1}.                         \tag{1}
$$
Indeed each step multiplies the site by
$3(1+1/(3r_{i-1}))/2^{a_i}$. At fixed depth and terminal,
maximizing the product maximizes the offset and minimizes
$x/2^{H_i(x)}$. Equal normalized costs force equal sources
by oddness. A better prefix could take the same continuation
and retain its strict advantage by cancellation of the common
product factors. Thus every prefix of a winner wins.

For all paths $0\le E_i\le(3/2)^i-1$ by (1) and $a_i\ge1$.
Each unit $v$ has predecessors $(2^a v-1)/3$ with $1\le a\le4$
at the two gaps satisfying $2^a v\equiv1\pmod3$. At least one
predecessor is a unit. Otherwise both powers times $v$ would
be one modulo nine, though one is four times the other.
This step can be iterated backwards to any prescribed depth,
so at each positive depth some path has offset at least $1/16$
by its last gap.

The maximum exists by induction on depth. At depth $i\ge1$ any
path reaching offset $1/16$ or more has
$$
          2^{a_i}\le16(1+3E_{i-1})\le48(3/2)^{i-1}.           \tag{2}
$$
Only finitely many last gaps qualify. For each, take the best
prefix into its predecessor, omitting predecessors divisible
by three if that prefix must have positive depth. At depth
zero the path is trivial. This proves attainment and gives
(2) at every step of a winning path by prefix optimality.
In particular
$$
 a_i\le i+5,\qquad
 r_i\ge\frac{r_{i-1}}{16(3/2)^{i-1}}.                        \tag{3}
$$

To compute $W_d(v)$, enumerate from $i=d$ down to $1$, using
the cap $i+5$ at the step with **forward** index $i$. Keep
positive odd integral predecessors, allowing a multiple of
three at $i=1$. Compare the final costs by shifts of integers.
The total gap is $O(d^2)$ and the inverse formula increases
bit length by at most the gap at each step. Thus all numbers,
including scaled costs for comparison, need $O(\ell+d^2+1)$
bits for a terminal in octave $\ell$. For $d\le B$ the number
of full gap lists before any rejection is at most
$$
             \prod_{i=1}^d(i+5)
                  =2^{O(\sqrt\ell\log(\ell+2))}.             \tag{4}
$$
All partial lists together cost at most a further polynomial
factor in $\ell$. This computes the exact initial winner.

## Deletions by a common continuation

Suppose units $v>z$ satisfy
$$
             J_k(v)=J_k(z)=s,\qquad T^k v=T^k z=w.
$$
Halve $w$ to its odd part. The two paths have each taken
$h=k+v_2(w)$ shortcuts and $s$ odd departures to that same
odd site. Take any depth-$d$ paths into $v,z$ from $x,y$
respectively. By (1), after continuation the normalized costs
at depth $d+s$ are
$$
 \frac{x}{2^{H_d(x)+h}}=\frac{v-E_d(x)}{3^d2^h},\qquad
 \frac{y}{2^{H_d(y)+h}}=\frac{z-E_d(y)}{3^d2^h}.
$$
If $v-z\ge(3/2)^d$, then
$z-E_d(y)\le z\le v-(3/2)^d<v-E_d(x)$.
For each such $d$ a source $y$ into $z$ exists by the
predecessor construction and strictly beats $x$. Indeed
$s\ge1$ since the distinct odd terminals require $k>0$.
No equality of the incoming shortcut totals is required.

Apply this comparison with $k=m$ and then with $k=t$. The
first threshold dominates $(3/2)^d$ for $d\le D$, the second
for $d\le B$. Neither filter can remove the terminal of a
permanent source at a listed depth. Moreover at a common
depth $d$ only one winner within a group can have the least
extended cost. A tie would force equal odd sources and then
equal depth-$d$ terminals. A path outside the group can
still beat its least cost.

## A depth on every permanent path

If an odd $x>1$ reaches one, then at that depth the constant
path at one has all factors $4/3$, whereas $x$ has a smaller
first factor and none larger. A permanent $x>1$ therefore has
$r_i>1$ at every depth, and $r_i$ is a unit for $i\ge1$.

For an integer $c\ge4$ take the first $j\ge1$ with
$r_j<2^{(j+c)^2}$. Such a $j$ exists because $r_i\le2^i x$.
If $j>1$, (3) and the preceding site give
$$
 \log r_j\ge(j+c-1)^2-4-(j-1)\log(3/2)>(j+c-2)^2.            \tag{5}
$$
Consequently for $v=r_j$ and $\ell=\lfloor\log v\rfloor$,
$$
 h_c(v)=\max(1,\lfloor\sqrt\ell\rfloor-c+1),\qquad
                  j\in\{h_c(v),h_c(v)+1\}.
$$
For $j=1$ the upper bound alone gives $h_c(v)=1$. In
particular $c=4$ gives a test with two depths per unit above
one before filtering.

For the filtered list use $c=2048$. If $j>1$ the right side
of (5) is greater than both $j^2$ and $512j$. Thus
$j\le\min(D,B)$, which also holds for $j=1$. The two
comparisons keep $v$, and $W_j(v)=x$. The list includes
every depth from one through the smaller cap, so in
particular it includes this crossing depth.

Suppose a positive integer misses one. After removing initial
factors of two, take its odd orbit. By the uniform permanence
statement of
[[theory/models_computation/tao_power_rate/L13876_uniform_odd_meetings/_index|L13876]],
at a sufficiently late odd site of index $i$ the winner at
depth $i$ is permanent. It belongs to the missed component
and exceeds one. The preceding crossing puts it on the list.
Conversely if all starts reach one, each listed winner
reaches its terminal $v>1$ at depth $d$ and one strictly
later. It then loses to the constant path. This proves the
equivalence, including both escaping and cycling components.

## One table for the first filter

Write $v=2^m a+b$, $0\le b<2^m$, and tabulate
$s_b=J_m(b)$ and $c_b=T^m b$, extending $T$ by $T(0)=0$
only for this table. At each of the first $m$ steps the
inputs from $v$ and $b$ have the same parity, since their
difference after $i$ steps is $2^{m-i}3^{J_i(b)}a$.
In particular
$$
             J_m(v)=s_b,\qquad T^m v=3^{s_b}a+c_b,\qquad
             0\le c_b<3^{s_b}.                               \tag{6}
$$
For the last assertion, write a current site on the path from
$b$ as $3^s q+r$, $s$ the odd count so far and $0\le r<3^s$.
For parity $p$, the next site is
$(3^{s+p}q+3^p r+p)/2$. Since $0\le3^p r+p<3^{s+p}$,
the new quotient by $3^{s+p}$ is $\lfloor q/2\rfloor$.
The initial quotient $b$ therefore becomes zero after $m$
steps. For $m=0$ the table has just $b=0$.

Sort by $(s_b,c_b,b)$. For each residue of $a$ modulo six,
the unit test on $2^m a+b$ is fixed for each low part. In
each key $(s_b,c_b)$ find the least eligible $b_0$ if any,
and copy just the eligible $b$ with $b-b_0<(3/2)^D$ to
the list for that residue. All comparisons use integers
after multiplication by $2^D$. The octave has $2^{\ell-m}$
whole blocks. For each quotient $a$ in it emit the entries
of its prepared list, without scanning the other low parts.

Here is a bound on the work after preparing the six lists.
Put $p=39/64$. Keys with $s_b\le pm$ number at most
$\sum_{s\le pm}3^s$ by (6), and each supplies at most
$1+(3/2)^D$ entries per block. With $s_b>pm$ there are
at most $2^{mH_2(p)}$ low parts, where $H_2$ is binary
entropy in bits. Indeed equal parity words force the initial
difference divisible by $2^m$ by the step formula, so the
words are distinct. Each such word has probability at least
$2^{-mH_2(p)}$ under independent bits of mean $p>1/2$.

To check the numerical margins, use
$$
  3^{41}=36472996377170786403<36893488147419103232=2^{65}.
$$
Thus $\log 3<65/41<1.586$ and $p\log 3<0.967$.
Also $H_2(1/2)=1$, $H_2'(1/2)=0$ and
$H_2''(u)=-1/(u(1-u)\ln2)\le-4/\ln2$ for $0<u<1$.
The cubic Taylor sum for $\exp(7/10)$ exceeds two, so
$$
 H_2(p)\le1-\frac{2(7/64)^2}{\ln2}
            <1-\frac{20}{7}(7/64)^2<0.967.
$$
The first filter thus emits at most $O(2^{\rho\ell})$
terminals, with
$$
 \rho=1-\frac{24}{25}+\frac{24}{25}\frac{967}{1000}
                  +\frac{586}{512000}
       =\frac{6204573}{6400000}<0.97.                        \tag{7}
$$

## Work and output

Use indexed memory, charging for the bits of addresses and
operands. The setup and sort use $2^m$ times a polynomial
in $\ell$ bit operations. Visiting the quotients costs
$2^{\ell-m}$ times a polynomial besides the emitted entries.
In the second filter compute $t$ shortcuts from each emitted
terminal, sort by $(J_t(v),T^t v,v)$ and compare with the
minimum for that key, clearing $2^B$. Intermediate sites
have $O((\ell+1)^2)$ bits because each shortcut at most
doubles the site. All this costs polynomial overhead per
entry, including the logarithmic factor for sorting.

For each retained terminal run (4) for every listed depth.
Including output and all polynomial factors, the work in
octave $\ell$ is at most $2^{\rho\ell+o(\ell)}$ because
$\rho>24/25$. Thus (7) gives a strict saving over exponent
$0.97$ even with exact winners. It already implies convergence
of the sum of $1/v$ over the pairs by multiplication by
$2^{-\ell}$ and summation.

For the sharper count use
[[theory/g2_divergence/L14098_fewer_images_by_changing_pair_order/_index|the common image bound of L14098]].
Its strict inequality for the infimum gives a fixed integer
$K\ge1$, a fixed positive schedule budget and some
$\sigma<0.906311$ above the corresponding limsup exponent.
In particular for all sufficiently large $\ell$, the zero
schedule on $1$ through $2^{\ell+1}$ has at most
$2^{\sigma(\ell+1)}$ images after $K(\ell+1)$ shortcuts.
Eventually $t\ge K(\ell+1)$, and further deterministic steps
cannot increase the cardinality of this image. There are at
most $t+1$ counts per endpoint, at most $1+(3/2)^B$ retained
terminals per group and at most $B$ depths per terminal.
The resulting pair count is $2^{\sigma\ell+o(\ell)}$ or less.
The algorithm needs no value of $K$ or of the budget.

Compute complete octaves through $\lfloor\log X\rfloor$,
discarding outputs above $X$ at the end. To cover permanent
sources $x\le X$, the crossing terminal instead satisfies
$$
            \ell\le u+j\le u+3+\sqrt\ell,\qquad
                        u=\lceil\log X\rceil .
$$
Completing the square gives
$\sqrt\ell\le1/2+\sqrt{u+13/4}\le1+\sqrt{u+4}$.
Thus $\ell\le u+4+\lceil\sqrt{u+4}\rceil$ suffices.
Summing the octave bounds through either cutoff preserves
both claimed exponents because the enlargement is
$O(\sqrt{u+1})$ and both margins are strict.
