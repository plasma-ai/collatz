---
name: theory/models_computation/tao_power_rate/L14211_singular_values_on_a_single_arrival_set/_proof
desc: |
  Transfer strict arrivals to either sign. Localize the
  polynomial on consecutive time layers and copy one inverse
  tree into disjoint sets of visitors. A polynomial selecting
  doubling chains gives the matching loss.
tags: []
sources: []
created: 2026-12-22T23:07:55Z
updated: 2026-12-22T23:11:35Z
---

# theory/models_computation/tao_power_rate/L14211_singular_values_on_a_single_arrival_set/_proof

***

Use the notation of
[[theory/models_computation/tao_power_rate/L14211_singular_values_on_a_single_arrival_set/_index|L14211]].
We use the strict arrival count of L13814 (1) to place roots
of prescribed inverse trees inside the visitor set. A time
coordinate lets us work with such trees even at periodic
sites. The estimate for the example uses only doubling chains.

## 1. The operators

At $y$ there is always the predecessor $2y$. The only other
possibility is
$$
                    (\rho y-c)/3 ,
$$
allowed exactly when it is an odd integer. Indeed the numerator
is nonnegative and a zero quotient fails the parity test.
For $\rho=1$ this requires $y$ even and $y\equiv c\bmod 3$.
For $\rho=2$ it requires just $2y\equiv c\bmod 3$.
On each input parity $F_c$ is injective, so each piece and
its adjoint have norm one. Each output has at most two
inputs, so Cauchy-Schwarz gives
$$
 \|P_c f\|^2
 =\sum_y\left|\sum_{F_c(x)=y}f(x)\right|^2\le2\|f\|^2 .
$$
This proves boundedness by extension from finite supports.
The adjoint sends $e_y$ to the sum of the predecessor vectors.
Consequently $P_cP_c^*$ is diagonal with entries one or two,
and the residue tests give $\|P_c\|=\sqrt2$ for either sign
and either clock.

## 2. Visitors in each root class

Let $Y/z$ be sufficiently large and put $t=\log_2(Y/z)$.
There is an absolute $\eta_0>0$ such that for each integer
$1\le h\le\eta_0 t$ and every residue $u_0$ modulo $2\cdot3^h$,
$$
 \#\{y\in(Y/2,3Y/4)\mid y\equiv u_0\pmod{2\cdot3^h},
                \ y\ \text{visits }z\}\gg 2^t3^{-h}.           \tag{4}
$$
All constants are uniform in the positive integer $z$ prime
to six. It suffices to use the shortcut $T_c$, the case
$\rho=2$. Each of its odd steps is an ordinary odd step and
one halving, so the resulting starts visit $z$ also for
$\rho=1$.

Put $K_0=2^{16}$. Choose $19\le g\le24$ with
$2^g z\equiv c+3\bmod 9$. The powers of two in this range
run through the six units, and $c+3$ is a unit. Then
$a=(2^g z-c)/3$ is odd and prime to three with
$$
             K_0 z\le a\le 2^{24}z,\qquad T_c^g(a)=z .
$$
Let $v_0=0$ for an odd class $u_0$ and $v_0=1$ for an even
one. We will take $y=2^{v_0}x$ with $x$ odd. Define
$$
          Z=\frac{Y}{2^{v_0}a},\qquad t-25\le\log_2 Z\le t .
$$
Fix an odd integer $w\ge K_0$ with
$$
                 cw\equiv a\pmod{3^{h+\lceil128t\rceil}} .
$$
It is prime to three and can be arbitrarily large.

Use [[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814 (1)]]
with target $w$, binary parameter zero and ternary parameter
$h$. It counts positive odd $s$ satisfying
$$
 T_1^n s=w,\qquad T_1^{n-i}s>2^{i/128}w\quad(1\le i\le n)
$$
for some $n\ge0$, here using the plus shortcut. In the
single odd class specified by
$2^{v_0}c s\equiv u_0\bmod 3^h$ the count through $U$ is
$$
                   (b_w+o(1))\frac{U}{3^h w},\qquad b_w\asymp1 .
$$
The error is uniform as $U/w\to\infty$ for
$h\le\eta\log_2(U/w)$ with $\eta$ from that result.
Taking $\eta_0=\min(1,\eta/2)$ permits both $U=9Zw/16$
and $U=11Zw/16$ for large $t$. Subtracting with the same
$b_w$ gives $\gg Z3^{-h}$ such $s$ in $(9Zw/16,11Zw/16]$.
Their times satisfy $1\le n<128\log_2 Z$ by the strict
inequality at $s$ and the size interval.

Read the path backwards from $s_0=w$ to $s_n=s$ and put
$d_i=s_i\bmod 2$. Start a second inverse path at $x_0=a$
using the same parities with sign $c$. Thus
$$
 s_i=(2s_{i-1}-d_i)/3^{d_i},\qquad
 x_i=(2x_{i-1}-cd_i)/3^{d_i}.
$$
Define $J_i=\sum_{j=1}^i d_j$, $R_i=2^i3^{-J_i}$ and
$E_i=\sum_{j=1}^i d_j/(3R_j)$. Dividing the recursions by
$R_i$ gives
$$
 s_i=R_i(w-E_i),\qquad
 x_i=R_i(a-cE_i),\qquad
 x_i-cs_i=R_i(a-cw)\in 2^i3^h\mathbb Z .                       \tag{5}
$$
Indeed $J_i\le i\le n<128t$. In particular all $x_i$ are
integral and $x_i$ has parity $d_i$ for $i\ge1$.
Strictness gives $R_i\ge s_i/w>2^{i/128}$ for $i\ge1$, so
$$
        0\le E_i\le\frac{1}{3(2^{1/128}-1)}<62 .
$$
For the last inequality use $\ln 2>2(1/3+1/81)$.
With $\beta=62/K_0$ we have $2^{1/128}(1-\beta)>1$.
Hence $x_i>a$ for all $i\ge1$, giving a positive path
whose first visit to $a$ from $x_n$ is at time $n$.

For either sign,
$$
  1-\beta\le
  \frac{x_n/a}{s_n/w}
     =\frac{1-cE_n/a}{1-E_n/w}
  \le\frac{1+\beta}{1-\beta}.
$$
Multiplying the lower bound by $9/16$ gives more than $1/2$,
and the upper bound times $11/16$ is less than $3/4$.
Thus $y=2^{v_0}x_n$ lies in the desired interval. Its parity
is prescribed and (5) gives its ternary class. It visits
$a$ and then $z$. Given $y$, the first visit from $x_n$
to $a$ recovers $n$ and the whole parity word. Inverting that
word from $w$ recovers $s$. This proves (4), since
$Z\ge 2^{t-25}$.

## 3. Localization in time

Choose $b$ with $\|B_b\|=M$. Lift the map of this sign to
$(x,j)\mapsto(F_b(x),j+1)$ for $j\in\mathbb Z$, keeping
the input parity of $x$. Write $A$ for the matrix polynomial
on this lifted space and $N=\|A\|$. Each word acts as the
original word tensored with the bilateral shift raised to
the number of forward letters minus the number of adjoints.
Normalized indicators of long intervals in $\mathbb Z$ change
by $o(1)$ in norm under each of these finitely many shifts.
Tensoring an arbitrary unit input with such indicators shows
$N\ge M$. We can assume $N>0$.

Let $U_\theta$ multiply layer $j$ by $e^{ij\theta}$ on both
input and output. For any $\alpha>0$ take finitely supported
unit vectors $\xi,\psi$ on the respective spaces with
$$
 f(\theta)=\Re\langle U_\theta A U_\theta^*\xi,\psi\rangle,
             \qquad f(0)>(1-\alpha)N .
$$
This real trigonometric polynomial has degree at most $k$
and absolute value at most $N$. Write it as $p(e^{i\theta})$
with $p$ Laurent. Applying the maximum principle to
$\zeta^kp(\zeta)$ and $\zeta^kp(1/\zeta)$ on the unit disk
bounds the analytic extension by $N e^{k|\Im\theta|}$.
Cauchy's estimate on circles of radius $1/k$ gives
$\|f''\|_\infty\le2e k^2N$ on the real line.

For an integer $L\ge1$ let
$$
 g(j)=\sqrt{\frac{2}{L+1}}\sin\frac{\pi(j+1)}{L+1}
               \quad(0\le j<L)
$$
and set $g(j)=0$ otherwise. Let $G_a$ multiply layer $j$
by $g(j-a)$ and put $\widehat g(\theta)=\sum_jg(j)e^{ij\theta}$.
The Fourier coefficients of $|\widehat g|^2$ are the
correlations $\sum_a g(j-a)g(j'-a)$ at differences $j-j'$.
Consequently
$$
 \sum_{a\in\mathbb Z}\Re\langle A G_a\xi,G_a\psi\rangle
    =\int_{-\pi}^{\pi} f(\theta)|\widehat g(\theta)|^2
                                      \frac{d\theta}{2\pi}.
$$
The weight is an even probability measure since $g$ is real
and $\sum_jg(j)^2=1$. Its integral of $\cos\theta$ is
$\sum_jg(j)g(j+1)=\cos(\pi/(L+1))$ by the sine recurrence
with zero boundary values. On this interval
$\theta^2\le(\pi^2/2)(1-\cos\theta)$, so the second moment
is at most $\pi^4/(4L^2)$. Taylor's theorem bounds the
displayed integral below by
$$
       N(1-\alpha-C_1 k^2/L^2),\qquad C_1=e\pi^4/4 .             \tag{6}
$$
Both $\sum_a\|G_a\xi\|^2$ and $\sum_a\|G_a\psi\|^2$ equal
one, so $\sum_a\|G_a\xi\|\|G_a\psi\|\le1$. When (6) is
positive, some translate has a matrix element at least (6)
after normalizing both truncated vectors. Relabel these
$L$ consecutive layers as $0,\ldots,L-1$.

Pad this interval by $K\ge k$ layers at each end. Put
$J=L-1+K$ and $H=L-1+2K$. Every path of length at most $k$
from a middle layer lies between layers $-K$ and $J$.
On this enlarged interval label $(x,j)$ by its top endpoint
$$
                         r=F_b^{J-j}(x).
$$
Each edge in the interval preserves $r$ in both directions.
The operator between the middle input and output layers
therefore splits as an orthogonal sum over $r$. At least
one block on the finite test supports has norm at least (6).
It lies in the tree of inverse paths from $(r,J)$ through
depth $H$, with equal integers at different depths kept
separate. This block is finite since every vertex has at most
two predecessors. A unit middle input in it has middle output
norm at least (6) and its full output stays in this tree.

## 4. Disjoint copies in the visitor set

Choose $\lambda>0$ small and then $0<\epsilon<\lambda$ small
enough that
$$
 \gamma=\lambda+2\epsilon
   <\min\left(\frac19,\frac{\eta_0}2,
              \frac{1}{2(1+4\log_2 3)}\right),\qquad
            4C_1\epsilon^2/\lambda^2<1/2 .
$$
Take $q_0$ large, $0<\alpha<1/4$ and
$$
       L=\lfloor\lambda q\rfloor,\qquad
       K=\lfloor\epsilon q\rfloor,\qquad
       H=L-1+2K .
$$
Then $L\ge\lambda q/2$, $K\ge k$ and (6) is positive.
Since $H+1\le\gamma q$ and $q\le3m/4$, we have $H\le m/12$.
Take
$$
             Y=z2^{3m/4-H},\qquad t=3m/4-H\ge(1-\gamma)q .
$$
Then $H+1\le\eta_0 t$. For sign $c$ let $n(u_0)$ count
roots $y$ in $(Y/2,3Y/4)$ visiting $z$ in each starting
class $u_0$ modulo $2\cdot3^{H+1}$. By (4),
$$
             n(u_0)\gg 2^{3m/4-H}3^{-H} .                      \tag{7}
$$

For model root $r$ take a root satisfying
$$
                y\equiv cb r\pmod{2\cdot3^{H+1}} .
$$
This matches all inverse steps on the chosen clock through
depth $H$, with the input parities. Indeed if a pair $y',r'$
satisfies the same congruence modulo $2\cdot3^\ell$ with
$\ell\ge1$, doubling both retains it. For the odd inverse,
$$
 \frac{\rho y'-c}3-cb\,\frac{\rho r'-b}3
                     =\frac{\rho(y'-cb r')}3
                     \in 2\cdot3^{\ell-1}\mathbb Z .
$$
Thus integrality and then parity agree. Section 1 ensures
positivity whenever the step is legal. Only one ternary
digit is lost and at least one remains even at depth $H$.

In the actual graph, each integer at fixed depth has a
unique forward path to $y$. A coincidence across different
depths would give $F_c^i(y)=y$ for some $1\le i\le H$.
For all positive integers $x$ both clocks satisfy
$$
                    x/2\le F_c(x)\le4x .
$$
Thus $F_c^i(y)\ge 2^{-H}y>z$ for $0\le i\le H$, since
$y>z2^{3m/4-H-1}$. A period this short would preclude the
visit to $z$. Consequently the model tree, including any
repetitions on different layers, maps to distinct vertices
in the actual graph. At inverse depth $i\le H$ all these
vertices $x$ visit $z$ and satisfy
$$
 z2^{m/4}<4^{-H}y\le x\le 2^H y<z2^{3m/4},
$$
where the first inequality uses $H\le m/12$ and large $m$.

Each such copy carries the full action of every word of
length at most $k$ on the middle inputs. Before applying
any letter, at most $k-1$ steps have occurred, so the path
is strictly inside the padded interval. The forward move
is then to the unique next site toward the root, and the
adjoint takes all the prescribed predecessors, subject to
any parity restriction. A step out of the root or beyond
the last inverse level would require more than $k$ letters.
This argument also handles any other edges incident to the
two boundary layers.

Select $R$ copies per residue class with all selected trees
disjoint, even between classes. In the undirected graph two
intersecting trees have their roots at distance at most $2H$.
The degree is at most three, so each selection rules out
$O(3^{2H})$ roots. There are $2\cdot3^{H+1}$ classes.
At any stage at most $O(R3^{3H})$ roots have been excluded
from a given class. Relative to (7) the cost is
$$
                O\left(2^{-q+(1+4\log_2 3)H}\right)
                          =O(2^{-q/2}) .
$$
Increasing $q_0$ makes this less than one. This selection
can precede the choice of coefficient matrices.

Use the $R$ copies for the class of $cb r$ and copy the unit
input from Section 3 into each, keeping its matrix coordinates.
The inputs are orthonormal. Their full outputs have disjoint
supports, each in the range of $D_c\otimes I_v$ and each of
norm at least (6). The compression therefore has this same
lower bound on every unit vector of the $R$-dimensional input
span, by summing squared norms. This bounds $s_R(B'_c)$
below, since otherwise the span would contain a unit vector
orthogonal to the first $R-1$ right singular vectors with a
smaller output. Let $\alpha$ decrease to zero and use
$N\ge M$, $L\ge\lambda q/2$ to get (1) with
$C=4C_1/\lambda^2$.

## 5. A polynomial with matching loss

Write $P=P_c$ and let $A_0=PP^*-I$, the projection on
sites admitting an odd predecessor. Set
$$
 W_i=((I-A_0)P)^i,\qquad
 M_3=I-\sum_{i=0}^2 W_i A_0 W_i^* .
$$
Indeed $P^*(I-A_0)$ kills a basis vector at a branching
site and otherwise doubles its index. Thus $W_i^* e_y$
is $e_{2^i y}$ if the first $i$ sites on the doubling path
do not branch, and zero otherwise. The surviving outputs
are distinct. Each $W_i A_0 W_i^*$ selects exactly those
$y$ with first branch at $2^i y$.

A multiple of three never branches on this path. For a
unit modulo three the successive residues alternate, so
on the shortcut clock either $y$ or $2y$ branches.
On the ordinary clock both $2y$ and $4y$ are even and one
has the required residue. Thus $M_3$ is the projection on
multiples of three. The degree of $W_i$ is at most $3i$,
so $M_3$ has degree at most $14$ in $P,P^*$.

Let $V=M_3 P M_3$. For each odd multiple $d$ of three the
chain $d,2d,4d,\ldots$ carries a backward shift under $V$.
The odd input $d$ maps to a unit under $F_c$ and hence
$V e_d=0$. Off these chains $V$ is zero. For $k\ge29$
put
$$
                   a=\lfloor k/29\rfloor,\qquad B_c=I+V^a .
$$
The degree of $V$ is at most $29$, so the degree of $B_c$
is at most $29a\le k$. Its norm is two by the triangle
inequality and normalized constant vectors on increasingly
long segments of one chain.

Now take $z=1$ and $U=2^{3m/4}$. Within the compressed
space, the chain sites split into finite paths with ratio
$2^a$ between consecutive integers on each path. Indeed
$V^a$ sends a chain vector to the vector $a$ places below
it or to zero. Compression retains an arrow when both its
endpoints are present. The sites off the chains give identity
blocks.

The number $n_j$ of paths with at least $j$ sites satisfies
$n_j\le U2^{-a(j-1)}$, since their distinct bottom integers
are at most that large. Set $s=\lceil2q/a\rceil+1$. The
total number of sites on paths with at least $s$ sites is
$$
      s n_s+\sum_{j>s}n_j\le(s+1)U2^{-2q}<R .                  \tag{8}
$$
Here the geometric tail uses $a\ge1$. The last inequality
holds for large $q_0$ since $s+1\le2q+3$ and
$R=\lfloor U2^{-q}\rfloor\ge U2^{-q}/2$, including $R=1$.

On a path of $l$ sites the block $T$ is the identity plus
the finite backward shift. The self-adjoint matrix
$$
             \begin{pmatrix}0&T\\T^*&0\end{pmatrix}
$$
is the adjacency matrix of a path on $2l$ vertices after
interlacing the two sets of coordinates. For $1\le j\le2l$
the vector with entries $\sin(\pi i j/(2l+1))$ at positions
$1\le i\le2l$ has eigenvalue $2\cos(\pi j/(2l+1))$.
These are $2l$ distinct eigenvalues. Hence the block norm
is $2\cos(\pi/(2l+1))$. For $l<s$ this is at most
$2\cos(\pi/(2s-1))$, which also bounds the identity blocks.
By (8) fewer than $R$ singular values can exceed this bound.
As $a\ge k/58$ and $2s-1\le7q/a$, the inequality
$1-\cos\theta\ge2\theta^2/\pi^2$ on $[0,\pi]$ proves (2)
with $\delta=2/(49\cdot58^2)$.

The generator $P_c$ itself can retain norm $\sqrt2$.
For $z=1$ choose a power $y=2^j$ with $j=m/2+O(1)$
so that $\rho y\equiv c\bmod 3$. At large $m$ this $y$
is even and both parents lie in the band. They and $y$
all visit one, so the two inputs still give the full norm.

## 6. Components

The subspace $\ell^2(E)$ for each weak component $E$ reduces
all the generators, since forward and predecessor steps both
stay in $E$. The component contains an odd $z$ prime to
three. From any site, halve to an odd site, take one odd
step and remove all remaining factors of two. The odd step
produces a unit modulo three.

Use this fixed $z$ in (1) with $q=3m/4$ and any fixed
degree bound $k\ge1$ for the polynomial. Then $R=1$ and
the visitor set lies in $E$. As $m\to\infty$ the projections
converge strongly to zero since their supports start at
$z2^{m/4}$. For any compact operator $Q$ between the two
component spaces its compression tends to zero in norm,
first for finite rank and then by norm approximation. Thus
$$
 \|B_{c,E}-Q\|\ge\limsup_{m\to\infty}\|B'_c\|\ge M .
$$
Taking the infimum in $Q$ gives (3) since
$\|B_{c,E}\|\le\|B_c\|\le M$.
