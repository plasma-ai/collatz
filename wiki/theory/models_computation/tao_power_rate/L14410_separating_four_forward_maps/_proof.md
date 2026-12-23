---
name: theory/models_computation/tao_power_rate/L14410_separating_four_forward_maps/_proof
desc: |
  Count first returns to branching sites to read the clock and
  successive ternary digits. Pull the resulting diagonal back at
  first exit from multiples of three. The doubling chain from
  three gives sharpness of the degree and the norm bound.
tags: []
sources: []
created: 2026-12-23T03:01:24Z
updated: 2026-12-23T03:01:24Z
---

# theory/models_computation/tao_power_rate/L14410_separating_four_forward_maps/_proof

***

We prove [[theory/models_computation/tao_power_rate/L14410_separating_four_forward_maps/_index|L14410]]
directly from the two possible predecessors of a site. We use
the same symbol $P$ for the forward operator on any of the
indicated sums of copies. A projection selecting a set of sites
is diagonal, equal to the identity there and zero elsewhere.

## 1. Reading the first return to branching

Reflect the copy with $c=-1$ by sending $x$ to $-x$. Thus
each clock acts on the nonzero signed integers, with odd rule
$(3x+1)/\rho$ on both signs. The rule preserves sign. The
predecessors of $y$ are $2y$ and, only when it is an odd
integer,
$$
                         o_y=(\rho y-1)/3 .
$$
Call a site with two predecessors active. For $\rho=1$ this
requires $y$ even and $y\equiv1\bmod3$. For $\rho=2$ it requires
$y\equiv2\bmod3$. In each case these conditions suffice.

Allow a unitary $U_x$ from the space at $x$ onto the space
at $Fx$. The forward operator sums the transported vectors
over each predecessor set. Those sets are disjoint and have
size at most two, so Cauchy-Schwarz gives $\|P\|\le\sqrt2$.
The adjoint sends a vector at $y$ to its inverse transports
at all predecessors. Hence $PP^*$ acts at $y$ by the number
of predecessors, and
$$
 A=PP^*-I,\qquad V_i=AP((I-A)P)^{i-1},\qquad
 K_i(R)=V_i R V_i^*\quad(i\ge1)
$$
are polynomials whenever $R$ is. Here $A$ selects active
sites.

For a projection $R$ selecting a subset of active sites,
$K_i(R)$ counts at each
active $y$ the paths of $i$ inverse steps from $y$ to a site
selected by $R$ with no active interior site. It vanishes
elsewhere. Indeed $V_i^*$ lists exactly the inverse paths
with that interior restriction, then $R$ tests the endpoint.
Each endpoint has just one forward path of length $i$, so
there is no off-diagonal block and the unitary factors cancel.
This argument counts paths at a fixed depth even on cycles.

At an active $y$ the even predecessor is inactive and its
double $4y$ is active. The first return along that branch
therefore has depth two. The other branch starts at $o_y$
and doubles until active. Its depth is given by

| Clock | Classes of active $y$ in order | Classes of $o_y$ modulo three | Depths in order |
|---|---|---|---|
| Ordinary | $4,10,16\bmod18$ | $1,0,2$ | $3,\infty,2$ |
| Shortcut | $2,5,8\bmod9$ | $1,0,2$ | $2,\infty,1$ |

The third column follows by substitution. Each doubling
interchanges residues one and two. On the ordinary clock
the odd $o_y$ must first become even. A multiple of three
never becomes active by doubling. This proves both rows.

## 2. One more ternary digit

Fix a clock for this section. For $j\ge1$ and $r\bmod 3^j$
construct an integer polynomial $R_{j,r}$ selecting the
active sites in class $r$ on this clock. We impose no
condition on its value on the other clock. At $j=1$ take
$A$ on the unique active residue and zero for the others.

Suppose first that the class $r\bmod 3^{j+1}$ admits active
sites and its odd branch has finite return depth $i$. The
table fixes $i$ throughout that active class, since parity
is already fixed on ordinary active sites. Put
$$
 b=2^{i-1}(\rho r-1)/3\bmod 3^j .
$$
The return endpoint is $2^{i-1}o_y$. The condition that this
endpoint be $b\bmod 3^j$ is equivalent to
$$
          \rho y\equiv 1+3\cdot 2^{1-i} b\pmod{3^{j+1}} .
$$
This determines exactly $r$, since $\rho$ and two are
invertible modulo every power of three. Thus we can take
$$
 R_{j+1,r}=K_i(R_{j,b})-\mathbf 1_{\{i=2\}}R_{j,4^{-1}b}.       \tag{3}
$$
The subtracted term counts the even return to $4y$. When
both branches have depth two and the same endpoint residue,
the first term counts two and the subtraction leaves one.

On both clocks
$$
                      S=2A-\sum_{i=1}^3 K_i(A)
$$
selects precisely the active sites with no odd-side return.
There $\rho y\equiv1\bmod9$, so $4y$ is active and
$\rho(4y)\equiv4\bmod9$. Its odd branch has a finite
return. For a missing active class $r$ we may therefore use
the polynomial just constructed in (3) to set
$$
                  R_{j+1,r}=S K_2(R_{j+1,4r}).
$$
Indeed only the even branch contributes on the support of
$S$. Classes admitting no active site get the zero polynomial.
This finishes the induction. Each digit adds bounded word
length, since the second step uses only the first step of
that precision and fixed polynomials. Thus all these degrees
are $O(j)$.

## 3. A common prescription

By the table
$$
                       D_1=K_3(A),\qquad D_2=K_1(A)
$$
select respectively the ordinary class $4\bmod18$ and the
shortcut class $8\bmod9$, each vanishing on the other clock.
For any $x$ prime to three there is an $\ell$ from one to
six with $2^\ell x$ selected by the appropriate $D_\rho$.
Indeed the six powers of two modulo nine are $2,4,8,7,5,1$,
and the positive number of doublings ensures evenness.

First prescribe the sites prime to three through absolute
value $Y\ge1$ in the two signed copies. For each requested
one, choose one such $\ell$. Take the least integer $j$
with $3^j>128Y$. For fixed $\rho,\ell$, sum the polynomials
of Section 2 for that clock over the residues $2^\ell x$
of the sites assigned to this pair. Write the sum as
$R_{\rho,\ell}$. The residues within a pair are distinct
since the doubled labels have absolute value at most $64Y$.
Form
$$
 Q=\sum_{\rho=1}^2\sum_{\ell=1}^6
      P^\ell D_\rho R_{\rho,\ell}D_\rho(P^*)^\ell .             \tag{4}
$$
On the other clock each summand for $\rho$ vanishes. On its
own clock it counts the selected inverse descendants at the
indicated depth, by the unique forward path argument.

Every inverse step increases absolute value by at most a
factor of two, since $|o_y|\le(2|y|+1)/3\le |y|$. Thus all
descendants tested from the box have absolute value at most
$64Y$. Equality of residues within this range forces equality
of signed labels. A counted descendant must be exactly the
chosen $2^\ell x$ and its $\ell$-step image is $x$.
Conversely the doubling path to that descendant always exists.
Each prescribed one is therefore counted exactly once and
no prescribed zero is counted. From a multiple of three
the only inverse path consists of doublings and cannot reach
either $D_\rho$. Globally $Q$ vanishes on those multiples and
on either clock its values lie between zero and
$\sum_{\ell=1}^6 2^\ell=126$. Its degree is $O(\log(2Y))$.

To include the remaining sites, put
$$
 W_i=((I-A)P)^i,\qquad M=I-\sum_{i=0}^2 W_i A W_i^*,\qquad L=PM.
$$
The $i$th summand selects sites whose first active site on
the doubling path occurs after $i$ steps. Before then the
path is forced. For every $x$ prime to three, $2x,4x$ are
even and one has the required residue modulo three. Hence
$M$ selects exactly the multiples of three. On those multiples
the forward map is injective. The even and odd inputs have
images divisible and indivisible by three respectively, and
each branch is injective. In particular $\|L\|\le1$.

Split all the prescribed ones through $X$ by the first date
$d\ge0$ at which their forward path is prime to three.
For a multiple of three this date is $v_2(|x|)+1$. The image
then has absolute value at most $3X+1$. At each fixed $d$
all sites with that first date have distinct images, by the
injectivity just proved. Use (4) with $Y=3X+1$ to select
just the indicated images in that box, giving $Q_d$. Then
$$
                \sum_{d=0}^{1+\lfloor\log_2 X\rfloor}
                          (L^*)^d Q_d L^d                       \tag{5}
$$
has the required diagonal. Each term is diagonal by the
partial injection. It vanishes at sites whose first date
is earlier, since $L^d$ kills them, and at sites whose
first date is later, since $Q_d$ kills multiples of three.
This disjointness holds on the whole space. It preserves
the bound $126$ and the maximum degree is $O(\log(2X))$.
All coefficients through (5) are integers.

## 4. Exact intertwiners

Return to positive labels in the four copies. For unweighted
matrices (1) means $BP=PB$ and $P^{\mathsf T}B=BP^{\mathsf T}$.
Every word is row and column finite. Hence integer polynomial
commutation follows entrywise over any additive abelian group
by rearranging finite sums. For distinct sites $x,y$, including
sites on different copies with the same numerical label, use
(5) with diagonal values one at $x$ and zero at $y$.
Commutation forces $B(x,y)=0$ without division in the group.
At $(Fx,x)$ commutation with $P$ equates the diagonal values
at $Fx$ and $x$. Conversely this edge condition on a diagonal
gives both equations by substitution. Filling all other blocks
with zero gives the intertwiner assertion between copies.

There is also a direct argument for (1) on one copy. We give
it to explain how the equations distinguish the odd and even
predecessors without supplied parity labels. Suppose
$B(x,y)=b\ne0$. In the rectangle of entries indexed by the
predecessors of $x$ and $y$, every row and column sums to
$b$ by (1). A size mismatch would give $b=2b$. With two
predecessors on each side, opposite entries agree, so some
pairing has two nonzero entries. With one on each side
$B(2x,2y)=b$. Thus the two sites agree on activity, and
following forced doublings until the first branch shows
that they also agree on divisibility by three.

For all such nonzero pairs prime to three prove
$x\equiv y\bmod 3^j$ simultaneously by induction from $j=0$.
At active sites use the positive-label formula
$o_x=(\rho x-c)/3$. If $3\nmid o_x$, the corresponding
nonzero pairing makes $o_y$ prime to three too. When the odd
predecessors pair, the induction hypothesis equates them
modulo $3^j$. In a crossed pairing it gives
$$
                   o_x\equiv 2y\equiv 2x\equiv o_y
                                      \pmod{3^j},
$$
using the original pair for the middle congruence. In either
case $\rho(x-y)=3(o_x-o_y)$ lifts the congruence. If $3\mid o_x$,
the doubled pair must match since $3\nmid 2y$. Its sites
are inactive, so the pair $4x,4y$ also has a nonzero entry.
Here $o_{4x}=4o_x+c$ is prime to three. Apply the lift just
proved and cancel four. At inactive sites prime to three
use at most two forced doublings and cancel them. This
proves equality on sites prime to three.

For two multiples of three with a nonzero entry,
$B(Fx,Fy)=B(x,y)$ by summing over the predecessors of $Fx$
in (1). Any predecessor other than $x$ is prime to three
and has zero entry against $y$. Continue until both images
are prime to three. They are equal there, so injectivity
on the multiples gives $x=y$.

For bounded complex operators equality on the basis suffices.
An orthogonal projection commutes with $P,P^*$ exactly when
its range reduces $P$. The diagonal projections in this
commutant select precisely the unions of components. Two
vertices share a component exactly when their paths meet,
allowing unequal dates. Meeting is transitive by ordering
the two dates on the middle path, and each edge is a meeting.
If $F^a x=F^b y$, then $(P^*)^bP^a e_x$ contains $e_y$ with
coefficient one. Use (5) on its finite support to keep only
$e_y$. This proves even that the integer polynomial orbit of
$e_x$ is all finitely supported integer vectors on its component.
Conversely neither generator can leave the component.

The site $1$ has least period $3,2,2,1$ respectively for
$(\rho,c)=(1,1),(2,1),(1,-1),(2,-1)$ by direct iteration.
Thus its component consists exactly of the sites reaching
one. If some site misses, two distinct group values on this
component and its complement give a nonconstant solution.
The corresponding complex indicator is a nontrivial reducing
projection. If all sites reach one, edge constancy makes
every solution a constant diagonal.

With unitary transports, (5) likewise forces an operator
intertwining both generators for two choices of transport
to have only blocks at matching sites. For transports
$V_x$ in the domain and $U_x$ in the range, the remaining
condition on a uniformly bounded family of blocks is
$B_{Fx}V_x=U_xB_x$. This implies the adjoint equation by
multiplying by the inverse unitaries. In particular no
blocks survive between different rules.

## 5. The loss between clocks

Now let $P=P_1\oplus P_2$ for the two selected signs and
place $B$ in the upper right block of a matrix $H$ with
other blocks zero. Both $\|[P,H]\|$ and $\|[P^*,H]\|$ are
at most $\eta$. By the product rule and $\|P\|\le\sqrt2$,
commuting any fixed polynomial in $P,P^*$ through $H$ costs
at most a fixed constant times $\eta$ in norm.

We need a fixed projection for each clock. Put
$$
 f(t)=1-\prod_{a=1}^{126}(1-t/a),\qquad
 J_\rho=f\left(\sum_{\ell=1}^6 P^\ell D_\rho(P^*)^\ell\right).
$$
The inner sum vanishes on the opposite clock and on multiples
of three. Elsewhere it takes a positive integer value at
most $126$, by the six doublings in Section 3. Thus $J_\rho$
selects exactly the sites prime to three on that clock.
Here rational coefficients suffice. With $L=PM$ from
Section 3 define, for each clock,
$$
 E_{\rho,0}=J_\rho,\qquad
 E_{\rho,d+1}=J_\rho+L^*E_{\rho,d}L .
$$
By induction $E_{\rho,d}$ selects the sites on clock $\rho$
whose paths reach a site prime to three by date $d$. Indeed
$L$ carries multiples of three injectively forward and kills
the other sites. The two summands have disjoint supports.
Since $J_\rho,L,L^*$ are fixed polynomials and $L,E_{\rho,d}$
are contractions, the product rule gives
$$
 \|[E_{\rho,d+1},H]\|
 \le \|[E_{\rho,d},H]\|+O(\eta),\qquad
 \|[E_{\rho,0},H]\|=O(\eta).
$$
The upper right blocks of $[E_{1,d},H]$ and $[E_{2,d},H]$
are $E_{1,d}B$ and $-BE_{2,d}$ respectively, identifying each
projection with its restriction to its own clock. For
$d=1+\lfloor\log_2 X\rfloor$ those
projections contain the corresponding boxes. Restricting once
more gives (2).

For sharpness take both plus copies and $a_j=3\cdot2^j$
for $j\ge0$. Send $e_{a_j}$ in the shortcut copy to
$w_j e_{a_j}$ in the ordinary copy, where
$w_j=\min(j/h,1)$, and kill the other inputs. Each $a_j$
has the sole predecessor $a_{j+1}$ on either clock. For
$j\ge1$ the forward error on $e_{a_j}$ is
$(w_j-w_{j-1})e_{a_{j-1}}$. At $j=0$ it vanishes since
$w_0=0$ and the image is prime to three. The adjoint error
on $e_{a_j}$ is $(w_j-w_{j+1})e_{a_{j+1}}$. Outside this
chain the only possible contribution to either error would
come from the bottom site as a predecessor, of weight zero.
Both errors have norm $1/h$ and both restrictions have norm
one at $X=a_h$.

Finally a word of length at most $2h$ can be written as
$U^*V$ with $U,V$ words of length at most $h$. Applied to
$e_{a_h}$, each of these shorter words moves only along
the identical chains, reaching the bottom at the earliest
on its last step. The inner products giving the two diagonal
entries agree. This proves the degree obstruction. In
particular the projection onto the entire ordinary copy has
distance exactly $1/2$ from the unital norm-closed algebra
generated by $P,P^*$. Every polynomial has error at least
$1/2$ on some pair of chain sites, and $I/2$ attains this
distance.
