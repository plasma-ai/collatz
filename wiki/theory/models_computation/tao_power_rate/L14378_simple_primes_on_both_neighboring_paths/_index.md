---
name: theory/models_computation/tao_power_rate/L14378_simple_primes_on_both_neighboring_paths
desc: |
  Exponentially many disjoint neighboring pairs share the
  same two tilted arrival records in each large octave.
  Each correction has a large prime dividing it exactly
  once and dividing no other correction. Distinct heads can
  be prescribed in order. Their eventual fates may agree.
tags: []
sources: []
id: L14378
statement: |
  On positive integers take T(2u)=u, T(2u+1)=3u+2. Let J_h
  count odd departures before h. Use binary logs, X=2^d for
  positive integers d, gamma=1-(log 3)/2. Let t be the first
  minimizer of 2^(i/128) T^i x over i>=0, P(x)=T^t x,
  j=J_t(x), W(x)=(P(x),t,j), B(x)=2^t P(x)-3^j x.
  A fertile head z is positive odd, prime to three, P(z)=z.
  For any fixed fertile z, for some c>0 and every sufficiently
  large d there are at least X^c disjoint pairs x,x+1 in
  [X,2X) with P(x)=z, a common ordered pair of records W
  across all pairs, and unequal states at every equal date
  through d. Each individual start u has B(u)>0 and a prime
  above X^c dividing B(u) exactly once and none of the other
  corrections. Thus their valuation columns contain an
  identity minor. Either parity of x may be prescribed.
  More generally fix a>0, 0<rho<1 and 0<xi<(5-1/gamma)/4.
  In any family of at least a X/sqrt(d) neighboring pairs
  in this octave unequal at date d, one may keep at least
  a fraction 1-rho so each retained start u has B(u)>0 and
  at least xi d bits of primes above X^kappa occurring once
  in B(u) and absent from every B(v) for a different retained
  start v within distance X^(kappa/2). Here bits means log
  product, kappa>0 depends only on a,rho,xi and d is large.
  For Y=2^(d+u) with u fixed real, test the ordered pair
  y,3^D y+e in either order with D>=0 and e fixed integers.
  At h=floor(alpha d), 0<alpha<1/3 fixed, let F(y) test
  both states and both counts, abs(F)<=1, zero at equality
  of states. For every epsilon>0 some eta>0 gives
  abs(sum_(Y<=y<2Y) (m 1_(y=r mod m)-1) F(y))
  <=epsilon Y/sqrt(d) for all large d, odd 1<=m<=X^eta,
  every r and every such test. This holds also for y,y+1
  testing both records with zero on equal heads.
  Using the paper proposition Two marks on one real argument,
  the disjoint family and minor may instead prescribe any
  two fixed distinct fertile heads z,w in that order with
  x=96v+3. For some c_0,eta>0 every class v=r mod m,
  m odd, 1<=m<=X^eta, gives at least c_0 X/(m sqrt(d))
  pairs in the octave with these heads. For any fixed rho>0
  on reducing eta, one ordered record pair gives at least
  c_1 X/(m d^(9/2)) pairs in each of at least (1-rho)m
  classes for some c_1>0. For log m=o(d) the lost fraction
  tends to zero. The minor is asserted on the whole octave.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13744, L13778, L13814, L13875, L13897, L14055, L14115]
created: 2026-12-23T00:43:04Z
updated: 2026-12-23T01:03:31Z
---

# theory/models_computation/tao_power_rate/L14378_simple_primes_on_both_neighboring_paths

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14378_simple_primes_on_both_neighboring_paths/_proof|_proof]]: Count simple factors in affine progressions and remove
small primes on every prefix before selecting pairs.
Compare ordered records across residues and use two
opposite orders of the same neighboring tracks.

***

**Even after both arrival records are fixed, the prime
valuations of all the individual corrections can contain an
identity matrix of exponential size.**

## Statement

Use $T(2u)=u$, $T(2u+1)=3u+2$ on positive integers. Let $J_h$
count odd departures before date $h$. Use binary logs, $X=2^d$
for a positive integer $d$, $\theta=\log 3$, $\gamma=1-\theta/2$.
For each $x$ take the earliest $t$ minimizing $2^{i/128}T^i x$
over $i\ge0$. Set
$$
 P(x)=T^t x,\quad j=J_t(x),\quad W(x)=(P(x),t,j),\quad
 B(x)=2^t P(x)-3^j x .
$$
Call $z$ fertile if it is positive odd, $3\nmid z$ and $P(z)=z$.

**Common records.** Fix a fertile $z$. There is $c>0$ such that
every sufficiently large octave $[X,2X)$ contains at least
$X^c$ disjoint pairs $x,x+1$ with $P(x)=z$. All pairs have the
same ordered record $(W(x),W(x+1))$ and satisfy
$T^i x\ne T^i(x+1)$ for $0\le i\le d$. Either parity of $x$
may be prescribed. Each of the individual starts $u$ has
$B(u)>0$ and a prime $p_u>X^c$ with
$$
                    v_{p_u}(B(v))={\bf1}_{u=v}                  \tag{1}
$$
over all starts $v$ in the pairs. The two heads may coincide.

**Prime factors before selecting records.** Fix $a>0$,
$0<\rho<1$ and $0<\xi<(5-1/\gamma)/4$. For some
$\kappa=\kappa(a,\rho,\xi)>0$ and all large $d$, take any
set of at least $aX/\sqrt d$ neighboring pairs in the octave
unequal at date $d$. One can retain at least a fraction $1-\rho$
of the pairs so that every start $u$ in them has $B(u)>0$ and
$$
 \sum_{\substack{p>X^\kappa,\ v_p(B(u))=1\\
 p\nmid B(v)\ \text{for every retained start }v\\
 \text{with }0<|u-v|\le X^{\kappa/2}}}\log p\ \ge\ \xi d .       \tag{2}
$$
Repeated appearances of one start count as the same integer.

**Residues of a pair.** Put $Y=2^{d+u}$ for fixed real $u$.
Start at $y,3^D y+e$ in either order with fixed integers
$D\ge0,e$. At $h=\lfloor\alpha d\rfloor$ for fixed
$0<\alpha<1/3$ take any test $F(y)$ of the two states and
their two $J_h$ counts, bounded by one in absolute value and
zero when the states agree. For any $\epsilon>0$ there is
$\eta>0$ such that for all sufficiently large $d$, every
odd $1\le m\le X^\eta$, every $r$ and every such test,
$$
 \left|\sum_{Y\le y<2Y}
       (m{\bf1}_{y\equiv r\bmod m}-1)F(y)\right|
                         \le\epsilon Y/\sqrt d .               \tag{3}
$$
For $y,y+1$ the same holds for tests of the two full records
that vanish at equal heads. When $\log m=o(d)$ the error is
$o(Y/\sqrt d)$ uniformly in the tests and classes.

**Two heads in a prescribed order.** Use the paper proposition
“Two marks on one real argument” as specified in the proof.
For any two fixed distinct fertile heads $z,w$ one can instead
require $x=96v+3$ and $(P(x),P(x+1))=(z,w)$ in the common
records assertion, including (1). There are $c_0,\eta>0$ such
that for every large $d$, every odd $1\le m\le X^\eta$ and
every $r\bmod m$, the octave contains at least
$$
                       c_0 X/(m\sqrt d)                         \tag{4}
$$
pairs with those heads and $v\equiv r\bmod m$. Fix any
$0<\rho<1$. On reducing $\eta$, a single record pair at
these heads gives at least $c_1 X/(m d^{9/2})$ pairs in each
of at least $(1-\rho)m$ classes, with $c_1>0$ depending on the
heads. For $\log m=o(d)$ the lost fraction tends to zero.

## What it says

The columns are indexed by all the starting integers on both
sides. The prime rows in (1) give an identity minor over the
integers. In particular the corrections are multiplicatively
independent, since applying these valuations to a product equal
to one forces every exponent to vanish.

## What it does not give

The record pair can change with the octave and, in the common
class count, with the modulus. The prime minor is an octave-wide
conclusion. The proof gives no such minor separately in each
progression. Equal-date separation through $d$ leaves later
meetings possible. Even different heads may reach the same cycle.

## What was on file and what is new

L14055 gives a lower count on unequal neighbors with one
marked head. L13875 compares ordered pairs at fixed spacing.
L14125 treats joint progression laws at an absolute $o(1)$
scale for moduli supported on fixed primes. Here (3) compares
counts on unequal states at scale $1/\sqrt d$ for growing odd
moduli with arbitrary prime support.

L13891 treats simple primes at a common odd date, L13899
fixed visitors, L14110 several dates on one trajectory and
L14300 collisions of word numerators modulo one integer.
Here the origins vary and the prime rows isolate both members
of every pair after choosing common arrival records. This
comparison covers the ledger and the proofs on pair fusion,
progressions, tilted minima and prime factors.

## Standing

Proved, tier 0. The statement combines working arguments on
prime factors at tilted arrivals and on two prescribed heads.
Two Astra readers independent of the card author separately
derived and challenged the arguments, including the use of the
two-mark proposition. The Astra card author derived the clock
bounds, prime estimates, two orderings and progression counts
below. These readings concern the working arguments only.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778 (a)]]
gives positive limiting head masses and tightness.
[[theory/g2_divergence/L14055_rare_heads_and_neighbor_energies/_index|L14055 (1)]]
gives the initial count with one marked head.
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814 (2)]]
bounds the number of inputs at each strict record.
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897 (1)]]
removes a congruence in one coordinate before pair selection.
[[theory/models_computation/tao_power_rate/L13744_one_edge_component_mass_and_pair_fusion_equivalence/_index|L13744 (b1)]]
controls balanced fusion of translates.
[[theory/models_computation/tao_power_rate/L13875_ordered_pair_comparison/_index|L13875]]
supplies the fair pair estimates and stopping bounds from
its proof through (5).
[[theory/models_computation/tao_power_rate/L14115_discovery_in_two_blocks_and_polynomial_peaks/_index|L14115, proof section 1]]
bounds the tail of the first tilted minimum. These inputs are
used at tier 0. For the prescribed order, the scalar squared
difference is taken from the proposition
`prop_two_marks_one_argument` in
`paper/parts/p02_two_starts/erased_digits.tex`.
The cited estimates are used without rederiving them.

## How to verify

Check the [proof](_proof.md) first on one affine progression.
Then check the order of conditioning in the prime estimate,
nonvanishing at every nonzero shift and the averaging over the
unread quotient. For (4) check both seven-step lists, the
earliest minimum after fusion and the five-step lift. The
short integer paths are displayed in full.

## Roadmap

These lower bounds already apply with left head one. They
leave open whether any fixed other fertile head can avoid one
forever.
