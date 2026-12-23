---
name: theory/g2_divergence/L14349_rotation_offsets_from_crossings/_proof
desc: |
  Condition the rotation coding on odd departures and recover the
  invariant phase difference by Fourier inversion. A delayed choice
  of gaps and congruences across successive blocks permits a sparse
  exchange of odd outputs with any prescribed offset distribution.
tags: []
sources: []
created: 2026-12-23T00:40:29Z
updated: 2026-12-23T00:40:29Z
---

# theory/g2_divergence/L14349_rotation_offsets_from_crossings/_proof

***

We prove the [[theory/g2_divergence/L14349_rotation_offsets_from_crossings/_index|crossing and realization statements]]
using the fixed-orbit estimates of L6000, L874 and L14074 for the
ordinary map. The sparse construction is elementary.

## The two clocks

Set $\alpha=1/\theta$, $\delta_i=\log_2(1+1/(3x_i))$ and
$\beta_j=H_0+\sum_{i<j}\delta_i$. The exact odd recursion gives
$$
             H_j=\beta_j+j\theta-A_j .                           \tag{4}
$$
An escape has distinct states, so L6000 bounds $\beta_j$ above.
In particular $N\le A_N\le\theta N+O_{x_0}(1)$.

Trim the even departures from both ends of a contributing
shortcut interval. This can only increase its excess. For odd
indices $i$ through $j$ left in the interval, the new excess
before taking its positive part, multiplied by $\theta$, is
$$
 \theta(j-i)-(A_j-A_i)-1
 =H_j-H_i-1-\sum_{i\le s<j}\delta_s
 \le\lfloor H_j-a\rfloor-\lfloor H_i-a\rfloor .
$$
The upward crossings of those returns pay for its positive
part. The charges are disjoint, giving $\theta P_{A_N}\le C_N^+(a)$.
If each of $B$ consecutive blocks of odd returns has its own
cut, first split the disjoint intervals at the block boundaries.
A split costs at most one in the truncated sum, since
$(v+w-1)_+\le(v-1)_++(w-1)_++1$. Thus $P_{A_N}$ is at most
$B-1$ plus the total upward count at the chosen cuts divided
by $\theta$.

Suppose now $P_{A_N}=o(N)$. The full interval alone gives
$N-\alpha A_N\le1+P_{A_N}$, so $A_N/N\to\theta$ and $H_N=o(N)$.
In particular $C_N^+(a)-C_N^-(a)=H_N-H_0+O(1)=o(N)$ uniformly.

## Sampling at an odd site

Use the section “Rotation and joint residues” in the
[[theory/g2_divergence/L14074_upward_variation_from_individual_states/_proof|proof of L14074]]
at deadlines $A_N$. The limiting shortcut word at a uniform date
has successive bits
$$
 \lfloor w+(t+1)\alpha\rfloor-\lfloor w+t\alpha\rfloor
$$
with $w$ uniform on $[0,1)$. This is the prefix count
$\lceil h\alpha-s\rceil$ there with $w=1-s$, away from the null
set of cuts. The same law holds for two-sided windows by shifting
the starting phase. Conditional on an odd departure the phase
is uniform on $[1-\alpha,1)$ and $U=(1-w)\theta$ is uniform
modulo one. The relative date of the $j$th odd site, counting
the present as zero, is almost surely
$$
 \lceil(j+1-w)/\alpha\rceil-1=\lfloor j\theta+U\rfloor .
$$
This proves the gap formula in (1). Every fixed list of gaps in
$\{1,2\}$ can be tested in a bounded shortcut window. Their
limiting probabilities exhaust the mass, so this argument also
gives tightness for any fixed window of actual gaps. The sample
mean gap $A_N/N$ tends to $\theta$, already the mean in (1).
In particular the contribution of gaps above two tends to zero.

For each fixed positive $q$ every length-$q$ word of positive
limiting mass has an interior rotation phase. On this word, if
$G_t$ denotes the first $t$ gaps summed, the $q+1$ numbers
$t\theta-G_t$ for $0\le t\le q$ have range strictly less than one.
They are the translated fractional parts of a single rotation.
There are finitely many such words. On every sufficiently late
occurrence of any of them the heights through its last endpoint
therefore have range less than one by (4), since $\delta_i\to0$.
Taking their minimum as cut makes all crossings vanish.

Tile the returns by blocks of length $q$. At most $o(N)$ dates
are in bad blocks for this fixed $q$, because the number of bad
starting dates among all dates is $o(N)$. On bad blocks and the
remainder choose any cut. A rise crosses at most one boundary
by (4). Thus the upward count is $o(N)$ for each fixed $q$.
Taking $q$ to infinity sufficiently slowly gives $o(N)$ blocks
and $o(N)$ crossings. Explicitly, for each successive $q$ wait
until $N\ge q^2$ and the count is at most $N/q$ for all later
selected horizons. This proves the partition criterion.

## The invariant difference

Take a subsequential joint limit of the gap windows and real
phases. Such limits exist after extraction by tightness and
diagonalization. They are stationary under the shift by one
odd site since the sampled dates are consecutive. The future
gaps recover $U$ by
$$
        U=\sup_{h\ge1}\left(\sum_{j=0}^{h-1}g(j)-h\theta\right),
$$
using density of $\{U+h\theta\}$ on the circle. Under the shift,
$U$ advances by $\theta$, as does $\phi(0)$ by (4). Hence
$D=\phi(0)-U\bmod1$ stays fixed. For each nonzero integer $k$
and continuous $f$, the integral of $\exp(2\pi\mathrm i kU)f(D)$
is unchanged by multiplication by $\exp(2\pi\mathrm i k\theta)$
and so vanishes. Trigonometric approximation gives independence
and (1). The same reasoning permits additional invariant marks
beside $D$.

The next $k$ gaps fix the binary residue modulo $2^k$ by the
backward recursion on the card. Each step increases the known
precision by at least one bit. Likewise each forward recursion
with a known gap increases ternary precision by one trit, since
two is invertible. This proves the joint residue assertion.
The first-moment bound just proved allows multiplication by the
current gap in empirical averages against continuous phase tests.
For $k\ne0$, integration on $0\le U<b$ gives
$$
 \mathbb E[(g(0)-\theta)\exp(2\pi\mathrm i k\phi(0))]
 =\frac{1-\exp(2\pi\mathrm i kb)}{2\pi\mathrm i k}
        \int\exp(2\pi\mathrm i ku)\,d\mu(u).                     \tag{5}
$$
Thus the conditional mean determines $\mu$. When it is constant
all nonzero Fourier coefficients vanish, so $\mu$ is uniform and
the phase is independent of the gap and residue data. Equality
in the absolute bound in (5) at $k=1$ forces a single offset.

## Uniformity over cuts

Even without the variation hypothesis, L874(a) gives uniform
distribution of $\phi_i$ on an escape. The submeasure
$N^{-1}\sum_{i<N,\ g_i=1}\delta_{\phi_i}^{\rm Dirac}$ therefore
has each weak limit $\nu$ dominated by length. The only upward
steps are at $g_i=1$, and their crossing arc is
$[a-(\theta-1)-\delta_i,a)$ modulo one. Dropping $\delta_i$
costs $o(1)$ in the normalized count uniformly over $a$.
Indeed it is at most any fixed tolerance on a sufficiently late
tail, and the full phase measure of any arc of that length is
at most the tolerance plus $o(1)$ by a fixed fine grid.
The same grid argument, approximating the endpoints from within
and without and using domination by length, gives uniform
convergence to $\nu([a-(\theta-1),a))$ whenever the submeasures
converge weakly. This arc integral alone determines $\nu$ since
the length is irrational and the interval indicator has no zero
Fourier coefficient.

Under (1), conditional on $D=u$, the rise phases occupy
$[u,u+b)$ with unit density. Intersecting with the crossing arc
of length $1-b$ subtracts the overlap with $[a,a+b)$.
Since $0<b<1/2$ the remaining length is $K(a-u)$.
The net motion estimate gives the same limit for downward
crossings. The kernel is $b$ minus the circular autocorrelation
of the length-$b$ indicator. At each nonzero integer frequency
$k$ its Fourier coefficient is
$$
                     -\left(\frac{\sin(\pi kb)}{\pi k}\right)^2 .
$$
None vanishes. The constant coefficient of a probability is
known, proving uniqueness. The bound on mass away from a cut
follows by integrating $K\ge r$ there. In particular a zero
value forces all mass at that cut.

For any of the stated partitions, add the chosen cut modulo one
as a mark at each departure. It changes $o(N)$ times, so every
subsequential limit has an invariant mark $V$. By the preceding
independence argument, conditional on $(D,V)$ the variable $U$
is uniform. In particular the arc boundaries have zero probability
even at this random cut. The limiting fraction of upward crossings
at the chosen cuts is therefore $\mathbb E K(V-D)$. It is zero,
so $V=D$ almost surely. This proves convergence of the weighted
cut law along the original joint subsequence.

## Prescribing a slowly increasing height

Fix a probability $\mu$ on the circle. We construct a modified
orbit from $x_0=3$. In the rest of the proof $\ln$ is natural.
First make a nondecreasing sequence $r_j$, $j\ge1$, starting at
zero with increments at most $1/10$ tending to zero, such that
$$
          r_j\sim j/(\ln j)^2,\qquad
          \{r_j\}\ \text{has empirical law }\mu .
$$
For each integer $s\ge0$ in order take
$M=\lceil\ln(s+\exp(10))\rceil$. For $l=0,\ldots,M-1$ in order
repeat $s+l/M$ for
$1+\lfloor M^2\mu([l/M,(l+1)/M))\rfloor$ dates.
The length for $s$ is $M^2+O(M)$ and the normalized cell masses
have total error $O(1/M)$. The mesh tends to zero. The total
length through $s$ is asymptotic to $s(\ln s)^2$ by summation,
so an incomplete last group is negligible and inversion gives
the claimed equivalent for $r_j$.

Use $\delta_j,\beta_j$ as in (4) evaluated at the actual sites
as they are chosen. Prescribe $g_0=1$, $A_0=0$ and for $j\ge1$
put
$$
 v_j=\beta_{\lfloor(j-1)/8\rfloor}+j\theta-r_j,\qquad
 A_j=\lfloor v_j\rfloor-2,\qquad g_j=A_{j+1}-A_j .                \tag{6}
$$
Here $A_1=1$ as required. The delayed correction increments
belong to $[0,\log_2(4/3)]$, so
$1<v_{j+1}-v_j\le2$. Thus every gap is one or two.

## Choosing the landings

Partition the indices from one onwards into successive blocks.
At a start $k$ use length
$$
      h=h(k)=\max(1,\lfloor k/\ln^3(k+\exp(4))\rfloor).
$$
The unrounded function inside the floor has derivative between
zero and $1/64$, so $h$ is nondecreasing and $h(k+h)\le2h(k)$.
Since $k+5h\le6k$, all gaps at indices $k$ through $k+5h-1$
can be computed before choosing $x_k$. In particular the values
in (6) up to $k+5h$ need only sites before $k$.

Write $Y_j=2^{\beta_j+j\theta-A_j}$ for the expected height in
ordinary units. At a block start $Y_k$ is known. Let
$z=(3x_{k-1}+1)/2^{g_{k-1}}$ be the unmodified landing from the
last site. Choose $x_k\ge Y_k$ with the following congruences.

- Its next $5h$ ordinary gaps are the prescribed ones. These
  give one odd class modulo $2^{1+A_{k+5h}-A_k}$ by solving
  backwards from an odd terminal residue.
- Require $x_k\equiv z$ modulo $3^h$ times the odd part of
  $\lfloor\sqrt h\rfloor!$.

The combined progression has step $2^{O(h)}$ by coprimality and
$\ln(\lfloor\sqrt h\rfloor!)=O(h)$. If $k>1$, the previous
block of length $h'$ prescribed $4h'$ additional ordinary gaps
beyond its end. Thus $z$ has at least $h$ initial gaps in common
with $x_k$, giving $2^h\mid x_k-z$. Inside the block take the
$h$ odd sites starting at $x_k$ by ordinary returns.

Exchange the shortcut outputs at $x_{k-1}$ and at
$$
                         y=(2^{g_{k-1}}x_k-1)/3 .
$$
The second congruence makes $y$ a positive odd integer. The
outputs are $2^{g_{k-1}-1}z$ and $2^{g_{k-1}-1}x_k$, so both
inputs keep the same time to the next odd site.

Require the $h$ new odd sites and $y$ to avoid one, all earlier
sites and partners, and all coincidences with one another.
As functions of $x_k$ their slopes are
$3^i/2^{A_{k+i}-A_k}$ for $0\le i<h$ and $2^{g_{k-1}}/3$
respectively. The valuations at three are distinct, hence each
forbidden equality removes at most one choice. There are
$O((k+h)^2)$ such exclusions. We can therefore arrange
$$
                      0\le x_k-Y_k\le 2^{O(h)}(k+h)^2.            \tag{7}
$$
The last odd site of the preceding block has yet to be exchanged.
The exclusions ensure that the exchanges are disjoint and that
later exchanges preserve every assigned step. This defines one
map $F$, ordinary elsewhere. Even intermediate sites, if present,
are twice the next odd site. All one-step parent counts by parity
are unchanged, and the inputs one and two are untouched.

## Size and congruences of the changes

For an ordinary step within a block the ratio $x_j/Y_j$ stays
constant by the definition of $\beta_j$. The same ratio applies
to the ordinary landing at the next boundary. Also
$Y_j\ge2^{r_j+2}$ by (6) and monotonicity of $\beta_j$.
Thus $x_j\ge Y_j$ and $\sum\delta_j$ converges. In particular
$\log_2 Y_j=r_j+O(1)$. Each step has $Y_{j+1}/Y_j\le2$, so (7)
bounds the absolute error throughout the block, including the
ordinary next landing, by $2^{O(h+\ln k)}$. At the next boundary
the new landing differs from the same target by this order since
$h(k+h)\le2h$. As $h+\ln k=o(r_k)$, division by $Y_j$ and taking
logs gives (3)'s log estimate. It also proves escape.

Both exchanged inputs have log size $r_k+O(1)$ and each output
change has magnitude $2^{O(h+\ln k)}$ at most. The inputs through
$X$ can thus come only from indices $O(\ln X(\ln\ln X)^2)$.
There are $O((\ln K)^3)$ block starts in $[K,2K)$ by the length
formula, giving $O((\ln\ln X)^4)$ changed inputs by dyadic
summation. At either input $w$ the change is up to sign
$2^{g_{k-1}-1}(x_k-z)$. For $k>1$ it is divisible by $2^h3^h$
and by the odd factorial part. This gives all fixed moduli, and
$h\gg\ln w/\ln\ln w$.

For $\ell=\lfloor c\ln x/\ln\ln x\rfloor$ with small fixed
$c>0$, the modified trajectory from any large $x$ stays above
$\sqrt x$ for $\ell$ steps. Indeed odd steps increase at large
inputs and even steps halve. Thus every output change encountered
is divisible by $2^\ell$. The two trajectories agree modulo
$2^{\ell-i}$ at step $i\le\ell$ by induction, proving the bit
claim. The forward ternary recursion also holds at every fixed
precision at late dates, since division by the remaining powers
of two costs no trits.

## Variation and the prescribed law

For a shortcut interval containing $p\ge1$ odd departures with
indices $i$ through $i+p-1$, $i\ge1$, the length is at least
$$
 A_{i+p-1}-A_i+1>(p-1)\theta-(r_{i+p-1}-r_i).
$$
Thus its truncated contribution is at most
$\alpha(r_{i+p-1}-r_i)$. Sum on disjoint intervals by
monotonicity of $r_i$, allowing at most one extra unit for the
initial departure by deleting that bit. The full interval up to
$A_j$ supplies the reverse bound by (6) and boundedness of
$\beta_j$. Hence $P_{A_j}=\alpha r_j+O(1)$. The gaps are bounded,
so monotonicity yields (3) at every large shortcut deadline.

Finally $v_{j+1}-v_j\to\theta$. For each fixed length $q$ the
floors of $v_j,\ldots,v_{j+q}$ have differences given by a
rotation word for all large $j$. Indeed the displacements from
$v_j+i\theta$ tend uniformly to zero for $0\le i\le q$. The
cuts $-i\theta\bmod1$ have positive minimum separation. Only
one floor can be near a cut, and either choice there gives a
word realized by an adjacent interior phase.

The empirical laws of $(\{v_j\},\{r_j\})$ have all their limits
invariant under $(u,d)\mapsto(u+\theta,d)$ by the vanishing
increment errors. Their second marginal is $\mu$. The Fourier
argument for (1) gives the same product in every limit. By
(3) and convergence of $\beta_j$, the real phase differs from
$v_j+r_j$ modulo one by $o(1)$. Every fixed set of gap cuts has
zero limiting mass. Fixed residues follow from the bit and trit
agreements just proved. This gives the full law. The increments
of $H_i$ are $\theta-g_i+o(1)$ by (3), with $H_N=o(N)$, so the
same crossing-arc and net-motion estimates give (2).
