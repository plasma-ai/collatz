---
name: theory/g2_divergence/L13899_fixed_visitor_records
desc: |
  Fix finitely many starts prime to six visiting the same
  odd value that misses one. At all sufficiently late shared
  odd steps with gap other than two, their consecutive
  product classes are independent even after deleting any
  fixed finite set of primes. The onset can depend on the
  visitors. Growing batches can have high rank even on the
  last odd step into one.
tags: []
sources:
- Evertse and Ferretti, A further improvement of the Quantitative Subspace Theorem, Annals of Mathematics 177 (2013), 513-590, equation (1.1)
id: L13899
statement: |
  Use positive odd x_0=u, odd outputs 2^g_t x_(t+1)=3x_t+1,
  G_t=sum_(j<t) g_j, D_t=2^G_t (x_t-1)-3^t u. Record the
  valuation parities of |d| outside a fixed finite set S of
  primes containing 2 and 3. Assume the finite-place Subspace
  Theorem over number fields. Fix distinct starts prime to six
  in a finite list and one visit from each to the same odd z
  missing one, at odd dates n_u. At every sufficiently late
  odd date i from z with gap other than two, the records of
  D_t D_(t+1) for t=i+n_u are independent over F_2 across u.
  On escape the records of all individual D_t and D_(t+1)
  together are independent there.
  Independently, take S={2,3}, odd y>1 with gap other than two.
  For u prime to six visiting y at odd date t>=N>=3, with G_t
  in one interval of width d>=0, the product record determines
  (u,t) if 3^(N+1)>2^(d+4)(3y)^2, with N,d integers. At y=5
  this holds at a common clock already for t>=2. For every
  integer k>=0 there are k+1 such starts at t=2, G_2=5+18k
  with distinct product records, all reaching one next.
  [map: odd returns of shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-15T16:17:51Z
updated: 2026-12-15T16:43:50Z
---

# theory/g2_divergence/L13899_fixed_visitor_records

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13899_fixed_visitor_records/_proof|_proof]]: Compare two shifted corrections for each start.
Use the Subspace Theorem first on a square root and then
on the resulting polynomial relation. Separate the two
powers of two when the next gap grows.

***

**After finitely many paths meet on a path missing one,
their consecutive product classes eventually remain independent
at every odd step with other than two halvings.**

## Statement

Use odd positive $x_0=u$, odd outputs and accumulated halvings
$$
  2^{g_t}x_{t+1}=3x_t+1,\qquad G_t=\sum_{j<t}g_j,\qquad
  D_t(u)=2^{G_t}(x_t-1)-3^t u .
$$
The odd date $t$ counts returns to odd values, starting at zero.
The clock $G_t$ counts halvings. Two visits with a common clock
can have different odd dates.

For a finite prime set $S$ containing two and three put
$$
   [d]_S=(v_p(|d|)\bmod2)_{p\notin S},\qquad
   E_t(u)=[D_t(u)D_{t+1}(u)]_S .
$$
The corrections are odd. Independence is over $\mathbb F_2$.

1. **Fixed visitors.** Assume the finite-place Subspace Theorem
   over number fields. Fix finitely many distinct positive starts
   $u$ prime to six. Choose a visit from each to the same odd $z$
   at odd date $n_u$. Suppose $z$ never reaches one. Then for all
   sufficiently large odd dates $i$ from $z$ with next gap $g\ne2$,
   the records $E_{i+n_u}(u)$ are independent across the visitors.
   If the path from $z$ escapes, even the full list
   $[D_{i+n_u}(u)]_S,[D_{i+n_u+1}(u)]_S$ over all $u$ is independent.
   The onset may depend on $S$, the visitors and their visits.
2. **One site.** Take $S=\{2,3\}$ and any odd $y>1$ with next gap
   other than two. Consider visits from starts prime to six, at
   dates $t\ge N\ge3$ with $G_t$ in a common interval of width $d$,
   for integers $N,d$ with $d\ge0$. If
   $$
                 3^{N+1}>2^{d+4}(3y)^2,
   $$
   then $E_t(u)$ determines $(u,t)$ among those visits.
   For $y=5$ a common clock suffices already for $t\ge2$.
   For each integer $k\ge0$ there are $k+1$ starts with distinct
   records at $t=2$, $x_2=5$, $G_2=5+18k$, all with $x_3=1$.
   This part is elementary.

## What it says

In part 1 every nonempty selection of the products has an odd
exponent at some prime outside $S$. Infinitely many gaps are one,
since gaps at least two strictly decrease an odd input above one.
At gap two, $D_{t+1}=3D_t$ and the product record vanishes.
If the path reaches one, all product records vanish from then on.

## What it does not give

No dependence is forced on a missed path. The example in part 2
has rank at least $\log_2(k+1)$ even on the last odd step into one.
There the starts vary with $k$. Part 1 fixes the starts before
letting the common path run.

## What was on file and what is new

The related square classes in
[[theory/g2_divergence/L13895_odd_return_square_classes/_index|L13895]]
give a rank estimate across dates on one path.
[[theory/g2_divergence/L13898_adjacent_prime_products/_index|L13898]]
bounds repetitions of one class. Here all products of a fixed
group of visitors are compared at one shared step. The fixed-site
test also permits arbitrarily large inputs and clocks.

## Standing

Author-recorded at tier 0. Neither part uses a distribution law
for the orbits.

**Dependency roles.** In part 1,
[[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|Evertse and Ferretti (2013), equation (1.1)]]
puts the vectors in finitely many proper subspaces. The library
checked the statement against the journal pages. The proof was
not verified. The square root argument on a cycle and on escape
uses $K=\mathbb Q(\sqrt q)$, where $q=F(0,0,1)$, at all places over
infinity, two and three. The local signs are fixed on a subsequence.
On escape the second polynomial relation and the shortening of
the relation among three powers use $K=\mathbb Q$ at infinity,
two and three. In each use the forms and a positive saving are
fixed before applying the theorem. The last use takes
$\epsilon=1/2$. Part 2 is elementary.

## How to verify

Check the two distinct slopes on a cycle, the weighted orders
of the series on escape and the signs of the three local bounds.
Check the lift of the polynomial when the gap grows, then eliminate
one variable. For part 2 check the denominator at two and the
two possible residues at three, including the final step into one.

## Roadmap

- [x] Separate the records of fixed visitors after any fixed finite deletion.
- [x] Test large moving batches on paths reaching one.
- [ ] Independent adversarial verification for tier 1.
- [ ] Force a recurring dependence for fixed visitors on a supposed miss.
