---
name: theory/models_computation/tao_power_rate/L13860_simultaneous_forgetting_on_a_rational_grid/_proof
desc: |
  Use one binary word on each interval for the
  entire fixed list. Align the affine expressions
  at two and three and project one joint test.
  For the growing array, reveal low bits and bound
  the remaining number of distinct expressions in mean.
tags: []
sources: []
created: 2026-12-14T08:49:05Z
updated: 2026-12-14T08:49:05Z
---

# theory/models_computation/tao_power_rate/L13860_simultaneous_forgetting_on_a_rational_grid/_proof

[[theory/models_computation/tao_power_rate/L13860_simultaneous_forgetting_on_a_rational_grid/_index|..]]

***

Use the notation of the statement. For (1) we adapt
[[theory/models_computation/tao_power_rate/L13859_forgetting_on_a_rational_grid/_proof|L13859 §§1–5 and 7]]
to a fixed list on one index. The sparse observation
estimate there applies to a single auxiliary grid.
For (2) we first reduce the array to a list using
[[theory/models_computation/tao_power_rate/L13804_simultaneous_first_visits/_proof|L13804 §2]].

## 1. One set of words for the fixed list

Put $D_i=D-e_i$. By the translation argument in
L13859 §7 we may take $b_i=a_i/3^p$ with
$1\le a_i\le3^p$ and one common $p$. In fact choose
$3^p>2^{t_++1}$ and $a_i/3^p\equiv b_i\bmod 2^{t_++1}$.
The first $t_++1$ parities on each trajectory agree
with those of its substitute. At any recorded date
$t\le t_+$ add to the substitute state
$$
              2^{-t}3^{J_t-D_i}(b_i-a_i/3^p).
$$
This follows by iterating the two affine branches.
For a recorded odd date use $J_{G_j}=j$. The corrected
count and state at $t_+$ determine everything later,
including any absent odd dates. Thus one deterministic
map of the joint data works for both samples.

For (1) take the substitutes. Use the parameters
of L13859 in both samples, with $K$ from the shorter
interval. Put
$$
 \begin{aligned}
 \kappa&=\min(\epsilon,\eta,1)/40,\qquad
 B=\lceil D^{2/3}\rceil,\qquad k=\lfloor K-4\kappa D\rfloor,\\
 P&=k+B,\qquad s_*=2(D-k),\qquad s_0=s_*-h.
 \end{aligned}
$$
Here $h=\alpha D+O(1)$ is even with $0<\alpha<\kappa/500$.
Take $d_0=0$ and $d_s=-B$ at positive even dates.
Let $\langle\cdot\rangle_q$ denote the representative
in $\{1,\ldots,q\}$ and $\langle\cdot\rangle$ reduction
modulo one into $(0,1]$. Use the common fractions
$$
 Y_s=\frac{\langle 2^{-s}(v+1)\rangle_{q_s}}{q_s},
 \qquad q_s=3^{D-s/2-d_s},\qquad Y_0=(v+1)/3^D.
$$
Inside residues, negative powers of two use modular
inverses.

We use the following conclusions of
[[theory/models_computation/tao_power_rate/L13859_forgetting_on_a_rational_grid/_proof|L13859 §2]]
for this choice of numerator. Fix finitely many disjoint
cells $[s,s+l)$ with even endpoints. Lengths, positive
starting dates and positive gaps are proportional to $D$.
The low $l$ bits of $Y_s$ on each cell are jointly
independent fair words up to $o(1)$ in total variation
in either of the following settings.

- Up to $s_0$ with total length at most $\alpha D/100$,
  include also $v\bmod3^P$, independently uniform.
- With starts up to $s_*$, ends up to $s_*+\kappa D/100$
  and total length at most $\kappa D/100$, omit that
  residue.

On a single run of touching cells we can generate
the comparison words from the full run word and an
independent real position for $Y_s$ at its start.
At positive $s$ take that position uniform on $(0,1]$.
At zero, if the sampled interval has first index
$v_{\min}$ and length $M_0$, take it uniform on
$$
        [(v_{\min}+1)/3^D,(v_{\min}+M_0)/3^D].
$$
Deleting the first unit in the numerator from the
continuous interval of L13859 costs $O(1/M_0)$.
Only observations through partitions into $2^{o(D)}$
real intervals per word are transferred. At an
internal boundary $u$ steps into the run, with
$w=Y_s\bmod2^u$ in $\{0,\ldots,2^u-1\}$, use
$$
 Y_{s+u}=\left\langle
       3^{u/2+d_{s+u}-d_s}(Y_s-w)/2^u\right\rangle .          \tag{3}
$$
This is L13859 (2). In the independent experiment
take the integer correction from the real coordinate
and apply it on both the real and binary sides.
Conditional on the real coordinate and bits read,
the next cell word permutes the corresponding fresh
bits by an odd affine map.

For $0<s\le s_*$ and $|j|\le B$ set
$$
 \begin{aligned}
 Q_{i,s,j}&=3^{p+D_i-s/2-j},\qquad
 r_{i,s,j}=\langle 2^{-s}(a_i-3^p)\rangle_{Q_{i,s,j}},\\
 \omega_{i,s,j}&=r_{i,s,j}/Q_{i,s,j},\qquad
 A=e_i+j-d_s,\\
 x_i(s,j)&=\frac{\langle 2^{-s}(3^p v+a_i)
                           \rangle_{Q_{i,s,j}}}{Q_{i,s,j}}
          =\langle 3^A Y_s+\omega_{i,s,j}\rangle .
 \end{aligned}                                                \tag{4}
$$
Indeed $3^A Q_{i,s,j}=3^p q_s$, so the two numerators
agree modulo $Q_{i,s,j}$. At $s=0$ use only $j=0$,
the same $Q$, $r_{i,0,0}=a_i-3^p$ and the unreduced
expression $x_i(0,0)=3^{e_i}Y_0+\omega_{i,0,0}=X_i$.
The initial real value lies in $(0,3^{e_i}]$. All
denominator exponents in (4) exceed $p$ for large $D$
since $k\ge36\kappa D-1$ and $B+E_D=o(D)$.

## 2. Comparing at a deterministic exponent

Fix $i$ and write $Q_{s,j},r_{s,j},\omega_{s,j}$
for its quantities in (4). On a cell of length $l$ write
$w=Y_s\bmod2^l$. Take the map
$$
 F_{i,s,l}(j)=j+J_l(3^A w+\omega_{s,j})-l/2                   \tag{5}
$$
on the domain of (4), using the identity elsewhere.
The argument of $J_l$ is a $2$-adic integer. Its
low bits are an odd affine permutation of $w$.
For the actual $x_i(s,j)$ we must subtract
$I=\lceil 3^A Y_s+\omega_{s,j}\rceil-1$ at positive
$s$, taking $I=0$ at zero. The number of real intervals
fixing $I$ is $O(1+3^{2B+E_D})=2^{o(D)}$.

Recall the two bounds of
[[theory/models_computation/tao_power_rate/L13744_one_edge_component_mass_and_pair_fusion_equivalence/_proof|L13744 (b1)]]
as used in L13859 §1. For $U,3^dU+I$ with $d\ge0$
integral, $I$ integral and the low $L$ bits of $U$
uniform, the probability of failure to match in state
and odd count, adding $d$ to the second count, by
$L$ steps is
$$
 O\left(\frac{1+d+\sqrt{|I|/(1+3^d)}}{\sqrt L}\right).
$$
At $d=0$ it is also $O(\sqrt{(1+\log(1+|I|))/L})$.
The event uses only the low bits, since the adjusted
counts on a match give equal slopes on the remaining
quotient. Thus the estimates apply to $2$-adic inputs
by taking large positive lifts.

For deterministic $|j|\le B/2$ in the domain, (5)
agrees with $y=j+J_l(x_i(s,j))-l/2$ with probability
$1-o(1)$ for proportional $l$ in the second setting
of §1. In the independent experiment condition on the
real position and use the equal-slope bound with
$\log(1+|I|)=O(1+B+E_D)=o(D)$. Then transfer this
event by the partition bound.

As in L13859 §3, round (5) to $j'$ on a finite grid,
discarding outputs outside its range and keeping
$|j'-F_{i,s,l}(j)|\le a_0$ inside. Alternatively
keep $j'=j$. Take $|j|,|j'|=O(\sqrt D)$ and an even delay
$r$ proportional to $D$ such that the run of length
$l+r$ fits the second setting of §1 and $s+l\le s_*$.
The probability of retaining the output and failing
at least one of the equalities
$$
 \begin{aligned}
 T^{l+r}x_i(s,j)&=T^r x_i(s+l,j'),\\
 j+J_{l+r}(x_i(s,j))&=l/2+j'+J_r(x_i(s+l,j'))
 \end{aligned}                                               \tag{6}
$$
is $O((1+a_0)/\sqrt r)+o(1)$, with $\sqrt l$ in
place of $a_0$ when keeping $j$.

To see this, write $Y_s=w+2^l Z_0$ on the binary
side. Let $g$ and $H$ be the count and additive
numerator for the $l$ steps from $3^A w+\omega_{s,j}-I$,
so the affine branch is $(3^g x+H)/2^l$.
With $U=T^l x_i(s,j)$ and $V=x_i(s+l,j')$, (3)–(4)
give
$$
 \begin{aligned}
 U&=3^{A+g}Z_0+
     2^{-l}\big(3^g(3^A w+\omega_{s,j}-I)+H\big),\\
 V&=3^{e_i+l/2+j'-d_s}Z_0+\omega_{s+l,j'}-I'.
 \end{aligned}                                               \tag{7}
$$
For $V$ the multiplier of $Y_{s+l}$ in (4) is an
integer, so the reduction in (3) can be absorbed
in the final one. Take $I'$ to reduce the displayed
affine expression into $(0,1]$ on the real side, where
$Z_0=(Y_s-w)/2^l$. For fixed $w,j'$ it has at most
one jump since $3^{e_i+l/2+j'-d_s}/2^l=o(1)$.
The same expressions describe the two real values
using the branches chosen by the binary bits.

Put $d=y-j'=j+g-l/2-j'$, $d_\pm=\max(\pm d,0)$.
In $I_*=3^{d_-}U-3^{d_+}V$ the slopes cancel. The
constants in (7) are integral at two by the prescribed
parities and odd denominators. At three the only terms
needing comparison are
$$
 3^{g+d_-}2^{-l}r_{s,j}/Q_{s,j},
 \qquad 3^{d_+}r_{s+l,j'}/Q_{s+l,j'} .
$$
The remaining denominator exponents coincide since
$$
 p+D_i-s/2-j-g-d_-
    =p+D_i-(s+l)/2-j'-d_+ .
$$
At that precision $2^{-l}r_{s,j}\equiv r_{s+l,j'}$
since multiplying either by $2^{s+l}$ gives
$a_i-3^p$ modulo the common denominator, also at $s=0$.
There are no other denominator primes. Thus $I_*$ is
an integer even with independent real and binary
coordinates. Evaluating on the real side gives
$|I_*|/(1+3^{|d|})\le U+1$.

Given the real position, each trajectory has fair
parities in the independent experiment. The expected
square root of its real state contracts in one step
by the factor $\beta=(1+\sqrt3)/(2\sqrt2)<1$ up
to an absolute additive constant, by subadditivity.
Hence $\mathbb E\sqrt U=O(1)$ since
$\beta^l3^{E_D/2}=o(1)$. Discard the discrepancy
between (5) and $y$. Given $w$ and the real position,
both corrections are fixed and the next $r$ bits
of $Z_0$ are fresh. The slopes in (7) are odd, so
the pair bound costs
$O((1+|d|+\sqrt{U+1})/\sqrt r)$ using real $U$.
Average using $|d|\le a_0$ on retained rounded inputs
or $\mathbb E|g-l/2|\le\sqrt l$ when keeping $j$.
Only the matching event needs transfer to the actual
law. It uses the run word and the two corrections,
with $2^{o(D)}$ real pieces per word. This proves (6).

## 3. One joint test per interval

As in [[theory/models_computation/tao_power_rate/L13859_forgetting_on_a_rational_grid/_proof|L13859 §4, (P)]],
divide $[0,s_0)$ into $m$ nearly equal intervals
of even lengths proportional to $D$ and below
$\kappa D/400$. The same $m$ works for all our
$\alpha$, since $8\kappa D\le s_*\le 2D$.
On interval $z$ take a test $f_z$, bounded by one
in absolute value, of all outputs (5) for that
interval on fixed finite lists of deterministic
inputs $O(\sqrt D)$, one list per trajectory.
Use only zero at date zero. For any test $R$ of
$v\bmod3^P$ bounded by one, in either sample
$$
 \mathbb E\left[R\prod_{z=1}^m f_z\right]
    =(\mathbb E_{\rm unif}R)\prod_{z=1}^m
                   \mathbb E_{\rm fair} f_z+o(1).             \tag{8}
$$
The right side uses **one** fair word per interval,
shared by all trajectories, and a uniform residue.
The tests and inputs may vary with $D$ within the
stated bounds.

**Composition.** Subdivide each interval into $N$
cells of nearly equal even lengths. Write $o_N(1)$
for errors tending to zero as $D\to\infty$ at fixed
$N$. On any consecutive group of cells of total
length $L$ in the interval, generate all cell words
from the run word and real position by (3). For each
trajectory the composition of its maps (5) agrees
with its single map for the run on any fixed finite
list of inputs $|j|\le B/4$ except with probability
$o_N(1)$.

Indeed follow $x_i(s,j)$ from the start $s$ of
the run, using the binary parities to update both
coordinates as in (7). At a cell boundary after
$u>0$ steps we have
$$
        |j_u|\le B/2,\qquad j_u=j+J_u-u/2,\qquad
        (T^u x_i(s,j))_{\rm real}\le D^4
$$
except on probability $o_N(1)$ by binomial tails
and the square-root bound, since $u$ is proportional
to $D$. Here $J_u$ counts from the chosen start.
Both checks use only the initial real position and
the first $u$ bits. Compare this state to
$$
      3^{e_i+j_u-d_{s+u}}Y_{s+u}+\omega_{s+u,j_u}.
$$
Their slopes on the remaining quotient agree and
their difference is integral. In fact (7) with
$l=u,j'=j_u$ gives $d=0$, and omitting the real
reduction of the new start changes it by an integer
by (3)–(4). This argument only needs $|j_u|\le B/2$
for the exponents and congruences. On the real side
the absolute difference is at most
$D^4+3^{2B+E_D}+1$. Its logarithm after adding one
is $o(D)$. Conditional on the information at this
boundary the fresh bits thus give equal counts on
the next cell except with probability $o_N(1)$
by the equal-slope estimate. At $u=0$ use the
initial correction of §2.

Test each boundary separately, without imposing
any later check. A union bound and induction compare
the composition to the actual count in this experiment.
The count comparison for the entire run in §2 then
gives agreement with its single map. The same holds
jointly for the fixed lists by a finite union. The
comparison of §1 without the residue transfers this
agreement to the sampled words, retaining both run
and cell words via (3).

At a positive run start compare two inputs $j_1\le j_2$
on **one** trajectory, $|j_1|,|j_2|\le B/4$. With
$d=j_2-j_1$ the arguments of $J_L$ in (5) for
the single map have slope ratio $3^d$. The second
minus $3^d$ times the first is
$\omega_{s,j_2}-3^d\omega_{s,j_1}$, an integer of
absolute value at most $1+3^d$ by (4). Thus under
independent fair cell words the compositions give
the same final exponent except with probability
$$
                  O((1+d)/\sqrt L)+o_N(1)                    \tag{9}
$$
by the pair bound and composition. The leading
constant is independent of $N$.

**Projection.** In each interval let $G$ be its one
joint test using the compositions. On independent
fair cell words resample cell $u$ once for all
trajectories, obtaining $G^{(u)}$. For each listed
input the two exponents immediately after that cell
differ by $O(\sqrt{D/N})$ in mean absolute value,
by the centered binomial increments in (5) or the
identity outside the range. Starting at $O(\sqrt D)$,
both exponents are within $B/4$ except with probability
$o_N(1)$ by binomial tails at the finitely many cuts.
For $u<N$ the remaining independent cells have
length $\gg (N-u)D/N$. Apply (9) conditionally to
each pair, then sum over the fixed lists. This bounds
the chance of a change by $O((N-u)^{-1/2})+o_N(1)$.
Charge one on the last cell. Consequently
$$
       \sum_{u=1}^N\mathbb E|G-G^{(u)}|^2
                       \ll\sqrt N+o_N(1).
$$

Now use the projection of L13859 (7). Under the
product law retain in $H$ only the orthogonal
components of $G$ on subsets of at most $N^{3/4}$
cells. The displayed sum weights each squared
component norm by twice the subset size. Hence
$\|H\|_2\le1$ and $\|G-H\|_2\ll N^{-1/8}+o_N(1)$.
The latter bound transfers to the actual sample by
§1 on the interval since components are bounded by
$2^N$ at fixed $N$.

Choose $N$ large enough that any $2mN^{3/4}$ cells
have total length at most $\alpha D/100$. Expand
the square of the absolute value of any preceding
product $\prod_{z<z_0}H_z$ of interval projections.
The comparison with the residue in §1 applies to
every term, so the second moment on the sample is
at most $1+o_N(1)$. In (8) replace all $f_z$ by
$G_z$ using composition. Replace the latter in
order by $H_z$, using Cauchy–Schwarz on the preceding
product and the current error. The other factors
are bounded by one. Expanding the final product
against $R$ factors each term by §1. Each projection
preserves the product-law mean, which by composition
is the single-word mean up to $o_N(1)$. Taking $D$
large and then $N$ large proves (8).

## 4. Recovering every late observation

Take an even $r=\kappa D/500+O(1)$ and fix a tolerance
$\zeta>0$. Start every trajectory at exponent zero.
On each interval apply (5) and round to the nearest
point on a finite grid $\lfloor u\sqrt D\rfloor$
with $u$ in a fixed bounded list. Break ties
deterministically and charge a failure outside the
covered range. As in
[[theory/models_computation/tao_power_rate/L13859_forgetting_on_a_rational_grid/_proof|L13859 §5]],
choose the grids in order. At each stage the preceding
grid is fixed. Take the range large enough that the
binomial tails summed over all preceding inputs and
all trajectories cost at most $\zeta/m+o(1)$.
For mesh $\delta$ in $u$ we may take
$a_0=\delta\sqrt D+1$. Choose $\delta$ so small
that the sum of the bounds in (6) costs at most
$\zeta/m+o(1)$. The tail estimates transfer by §1.
The upper and lower bounds on interval lengths
divided by $D$ are independent of $\alpha$, so
these choices can precede the choice of $\alpha$.

From $s_0$ to $s_*$ keep the exponents unchanged.
The cost per input in (6) is now
$O(\sqrt{\alpha/\kappa})+o(1)$. Fix $\alpha$ so
small that the sum over all final inputs costs at
most $\zeta+o(1)$. All comparisons fit the length
bound without the residue. These unions concern
deterministic inputs. We never condition the estimate
(6) on the preceding choices.

Attach to $(s,j)$ on trajectory $i$ the start
$x_i(s,j)$ at date $s$ with count $s/2+j$. Each
successful (6) gives identical states and counts
on the two attached trajectories by $s+l+r$.
Their initial counts are at most $D-k+B$ and
$l+r<k-B-E_D$ for large $D$. Hence neither has
reached count $D_i$ by the comparison date. Also
$s_*+r\le t_+$. Thus the two give exactly the same
late data for this trajectory, even for odd dates
before $t_+$. The delays can overlap because they
only certify these equalities.

At $s_*$ the required exponent of the modulus on
$v$ in (4) is $k-e_i-j\le P$. Thus, for fixed final
exponents, the residue $v\bmod3^P$ determines all
the attached data in (1). For any fixed path of
grid choices the selection event is a product of
interval tests in (8). Multiply by the test of
the residue giving any desired event on the final
data. Sum (8) over the finitely many paths, using
the same grids and parameters for both samples.
In either sample the chance of a discarded path
or any failed comparison is at most $3\zeta+o(1)$.
The right sides of (8) coincide. Thus the difference
of event probabilities is at most $6\zeta+o(1)$
uniformly in the event. Letting $\zeta$ decrease
to zero proves (1).

## 5. Conditioning on the low bits

Turn to (2). Write $v=v_0+2^\ell w$, $0\le v_0<2^\ell$.
In either sample the cost in total variation of
replacing the marginal of $v_0$ by the uniform law
is $O(2^\ell/M)=o(1)$ by interval counting. Given
$v_0$, the quotient $w$ is uniform on a consecutive
interval. Write $i=(a,c)$ and $y_i=3^a X+c$.
The residue $v_0$ fixes the first $\ell$ parities
of every $y_i$. Put
$$
    g_i=J_\ell(y_i),\qquad d_i=a+g_i,\qquad
    T^\ell y_i=\frac{w+b_i'}{3^{D-d_i}},
            \qquad b_i'\in\mathbb Z_2 .                       \tag{10}
$$
Indeed increasing $w$ by one adds $3^{a-D}2^\ell$
to $y_i$, hence adds $3^{d_i-D}$ after $\ell$
steps. Take $b_i'$ from the value at $w=0$.
Keep one representative for each distinct affine
expression in (10). Equal expressions have the
same $d_i$ but can have different $g_i$.

For uniform $v_0$ the low $\ell$ bits of $X$ are
uniform since the multiplier $3^{-D}$ is a unit at
two. The number $N_\ell$ of representatives satisfies
$$
                 \mathbb E N_\ell\le 1+O(u/\sqrt\ell),
          \qquad u=\lceil C\sqrt D\rceil+1.                   \tag{11}
$$
To see this apply the reduction of
[[theory/models_computation/tao_power_rate/L13804_simultaneous_first_visits/_proof|L13804 §2, (4)]]
to the larger list $0\le a\le u$, $|c|\le2^u$.
Its representatives are the distinct affine maps
in $X$ after fixing the parities. Equality of these
maps is unchanged by substituting
$X=(v_0+b+2^\ell w)/3^D$, whose slope is nonzero.
The maps depend only on the low bits, so one may
use the large positive lifts of that proof even for
our $2$-adic $X$. After a deterministic $t_0=O(u)$
bits that proof bounds three means by $O(u)$, those
of the number of maps, the sum of square roots of
absolute offsets and the range of the exponents.
The second inequality of (4) there with
$\ell-t_0\ge\ell/2$ further bits gives (11). This
bounds the mean by a constant depending only on
$C,\lambda$.

Each individual $y_i$ has uniform low bits and hence
binomial count $g_i$. A deviation above $D^{4/5}$
in absolute value from $\ell/2$ costs
$\exp(-\Omega(D^{3/5}))$ per start. Since
$|\mathcal I_D|=2^{O_C(\sqrt D)}$, outside a set
of residues of probability $o(1)$ we have
$$
             |d_i-\ell/2|\le D^{4/5}+C\sqrt D
                       \quad\text{for every }i.               \tag{12}
$$
Restrict to these residues with $N_\ell\le n_0$
for a fixed bound $n_0$. By (11) the extra cost
is $O_{C,\lambda}(1/n_0)$.

Put $d_*=\min_i d_i$, $D'=D-d_*$ and
$e_i'=d_i-d_*$. Then $D'\asymp D$ and
$0\le e_i'=O_C((D')^{4/5})$ uniformly. Write
$\theta=\log_2 3$. By (12),
$\theta d_*\le(\theta/2)\ell+o(D)<\ell$
with linear slack. Thus
$$
             0\le w<3^D/2^\ell<3^{D'}.
$$
Both conditional intervals are in this same grid.
For either length $M'$ we have $M'\ge M2^{-\ell}-1$,
so
$$
       K'=\log_3 M'\ge K-\ell/\theta-o(1)
                              \ge\epsilon D'/2.
$$
The time available satisfies
$$
 \begin{aligned}
 t_+-\ell-2(D'-K')
    &\ge\eta D-\ell+2d_*-2\ell/\theta-o(1)\\
    &\ge\eta D'/2
 \end{aligned}
$$
with linear slack, since $\lambda<\min(\epsilon,\eta,1)/100$.

Apply (1) to the representatives in (10) at depth
$D'$ with parameters $\epsilon/2,\eta/2$. Compare
each conditional interval to the same full grid of
depth $D'$ and retain dates from $t_+-\ell$ onward.
The two errors are $o(1)$ uniformly for fixed $n_0$,
by the common sublinear bound on $e_i'$ and the
finite number of possible list sizes. The odd counts
requested on the remaining paths begin at
$$
            D'-e_i'=D-d_i=D-a-g_i.
$$
As $\ell<t_+$ and $\ell<D-a$, no requested date or
odd state is lost in the prefix. Add $\ell$ to each
remaining date and $g_i$ to each count, preserving
absence. Use the same representative for all its
original starts with their respective $g_i$. This
single map conditional on $v_0$ restores the full
joint array. Averaging over the common uniform residue
and then letting $n_0$ grow proves (2).
