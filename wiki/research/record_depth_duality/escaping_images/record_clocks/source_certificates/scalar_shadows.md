---
name: research/record_depth_duality/escaping_images/record_clocks/source_certificates/scalar_shadows
desc: "Full binary scalar enclosures have sharp width 2/243; restricted positive-entropy tapes are narrower, and a natural-shadow barrier has a different exact scope."
tags: []
sources: []
created: 2026-10-28T17:30:00Z
updated: 2026-10-28T17:30:00Z
---

# research/record_depth_duality/escaping_images/record_clocks/source_certificates/scalar_shadows

***

Use the parameters in [[research/record_depth_duality/escaping_images/record_clocks/source_certificates/native_arithmetic|the integer native dictionary]].
For a hypothetical infinite $g$ chain, define

$$C=\lim_{j\to\infty}r^{-j}g_j>0,\qquad
f_j=Cr^j-g_j=\sum_{t\ge0}(a+\epsilon_{j+t})q^t/p^{t+1}.$$

The full formal binary tail range is $[a/R,(a+1)/R]$: the two affine
images of this interval overlap because $p<2q$, and their union is the
interval. Iterating the inverse choices constructs a tail for every point.
For $\lambda=u/q^k$, a $k$-bit cylinder has affine equation
$p^k g+B_w=q^k h$. Thus

$$\lambda Cr^j=\frac{u h}{p^k}+
\frac{u f_{j+k}}{p^k}.$$

Integer changes of $g$ within the cylinder change $h$ by $p^k$, which
does not change the fractional part. Varying digit $i$ changes $h$ modulo
$p^k$ by $p^{k-1-i}q^{i-k}$, with $q$ inverted modulo $p^k$.
The resulting full enclosure is, up to translation, the subset-sum arcs
of [[theory/models_computation/L9569_full_binary_scalar_cover/_index|L9569]],
of common length $u/(Rp^k)$. Their optimal covering width is at least
$2/p$, attained at every $k\ge1$ by $u=Rq^{k-1}$. Exact native
cylinders independently check this interface, not just the abstract cube.

This is a full-language certificate obstruction. It cannot be applied as
a lower bound for an individual restricted tape without proving that the
tape visits all the required prefixes and tails.

## A coprime denominator does not restrict the full language

Let $d$ be coprime to $pq$. On residues modulo $d$ the maps

$$f_e(z)=(pz+a+e)q^{-1}\pmod d\quad(e=0,1)$$

are permutations, and $f_1f_0^{-1}$ is translation by the unit $q^{-1}$.
In a finite permutation semigroup inverses are positive powers. The directed
graph is therefore strongly connected. From any fixed initial residue, the
full formal continuation language reaches every residue. Each such state
still permits every finite future by CRT with its $q$-power cylinder,
using possibly different positive original integers.

For a scalar $u/(dq^k)$ with $\gcd(u,d)=1$, a uniform enclosure valid
for all these possibilities consequently includes $d$ equally spaced copies
of each fixed-prefix tail. Its width is at least $(d-1)/d$. Factors two
and three in a rational denominator can be absorbed into a power of $q$
after a finite shift of the real power sequence: multiplying the scalar by
$r^m$ clears its three-part for large $m$, and the residual two-part fits
in $q^k$. This observation still concerns a universal formal enclosure.
A state-dependent scalar is not one fixed constant times $r^j$ and cannot
be substituted into a fixed-seed distribution theorem without a new input.

## A smaller individual-tape width is possible

Put $y=Rg+a$, $C_y=RC$, and
$\phi_j=C_y r^j-y_j=(R/p)\sum_{t\ge0}\epsilon_{j+t}(q/p)^t$.
Then

$$z_j=(\phi_j-\epsilon_j)/q$$

is the nearest-integer error of $C_y r^j/q$, since
$y_j\equiv-\epsilon_j\pmod q$ and $|z_j|<1/2$. Formal codes
avoiding $000$ and $111$ satisfy

$$|z_j|\le\frac{p+q}{p^2+pq+q^2}.$$

After an initial zero, the tail $110110\ldots$ maximizes the prefix
count of ones under the no-$111$ rule; summation by parts against decreasing
geometric weights gives the upper bound, attained by $011011\ldots$.
Complementation gives the lower bound at $100100\ldots$. This language
contains every concatenation of $01$ and $10$, so has positive entropy,
yet its width is

$$\frac{742}{106537}<\frac2{243},\qquad
\frac{742}{106537}>\frac1{243}.$$

Thus $2/p$ is not the sharp width for every nonperiodic or positive-entropy
language. These are formal codes; their finite positive native realizers
do not assert an infinite integer source.

For this particular natural shadow, any recurrent nonconstant code obeys
a smaller universal lower bound. Write its closed range as $[-b,c]$.
Both transitions $01$ and $10$ occur, and

$$pz_j-qz_{j+1}=\epsilon_{j+1}-\epsilon_j.$$

Thus $pc+qb\ge1$ and $pb+qc\ge1$, giving
$b+c\ge2/(p+q)=2/371>1/p$. The alternating code attains equality.
This rules out this natural shadow at width $1/p$; it is not a theorem
about every rescaling of every restricted tape. The
[[../library/dubickas_2009_powers_small_interval/_index|published small-interval source]]
is only a comparison at its recorded reading standing, not a premise for
these elementary inequalities or for stopping.
