---
name: theory/spine_potential/L1542_positive_source_height_envelope/_proof
desc: Positive source integrality identifies the exact envelope; finite source compactness and reciprocal summability determine its strength.
tags: []
sources: []
created: 2026-10-26T10:05:00Z
updated: 2026-10-26T10:05:00Z
---

# theory/spine_potential/L1542_positive_source_height_envelope/_proof

***

Use chronological words with branches F0(x)=x/2 and F1(x)=(3x+1)/2.
The affine numerator C_w is nonnegative, and positive when the word has
an odd symbol. After the last odd symbol its normalized residue is a unit
modulo three, and appending zeros preserves that property.

## Integer guard

For a word of length N and odd count o>=1, put

```text
q=q_w in {1,...,3^o-1},     r=(2^N*q-C_w)/3^o.
```

The integer r follows the prescribed actual itinerary to q. Otherwise
the first incorrect parity branch would produce an odd numerator over
two; every later branch preserves an odd numerator over a strictly
larger power of two. It could not end at an integer. Nonpositive integers
are forward invariant under the actual map, so r>0. Also C_w>0 and
q<3^o give

```text
1<=r<2^N,                 2^N*q/3^o=r+C_w/3^o>r.          (1)
```

Thus r is the least positive source in the word's binary residue class.
In particular, endpoint divisibility here keeps one ordinary positive
integer; it is not only a formal or 2-adic word condition.

## Bellman recurrence and its increment

Appending zero sends q to q/2 modulo 3^o. The unit group is one cycle
under this operation, of length 2*3^(o-1). To check the order, induction
in the binomial expansion gives v3(4^(3^j)-1)=j+1; hence two has order
2*3^(o-1). Appending one sends a residue r at count o-1 to

```text
q=(3r+1)/2 modulo 3^o.                                   (2)
```

Start with ell_0(0)=0. Put cost ell_(o-1)(r)+1 on each seed (2),
then propagate shortest costs around the zero-edge cycle. Every word
has a last odd symbol, so this construction considers every word.
It reaches every unit and computes ell_o exactly. Two complete sweeps
of the directed cycle suffice after any cut: every shortest path from a
seed traverses fewer than one cycle. This costs O(3^o) operations per
layer. Initial zeros cannot improve a word's length or residue.

Write a shortest word as v1 followed by e zeros. Its prefix v is shortest
at its own count and normalized residue, since replacing a nonshortest
prefix preserves every later normalized-residue transition. Write h for
its length and r for its residue. For o>=2, one has 0<3r+1<3^o and

```text
2^(e+1)*q=3r+1+k*3^o,       k>=0,
2^(h+1+e)*q/3^o
  =2^h*r/3^(o-1)+2^h/3^o+k*2^h.                          (3)
```

The nonnegative integer k is a full-conductor wrap, not a bounded error.
Since h>=o-1, minimizing (3) proves
B_o>=B_(o-1)+2^(o-1)/3^o. At count one the residue-2 word 1 and the
residue-1 word 10 both have height 4/3, so B_1=4/3. In particular
B_o>=2-(2/3)^o, but this bound does not tend to infinity.

## Minimum over actual positive sources

Every positive orbit has infinitely many odd steps: an eventual infinite
string of exact halvings of a positive integer is impossible. Define
H_o as in the statement. Its affine formula gives H_o(n)>n. Given the
actual prefix through the oth odd step, its positive endpoint is at
least its least residue q_w and its length is at least ell_o(q_w).
Consequently B_o<=H_o(n).

Conversely a word attaining B_o has the positive source r in (1), and
its height is H_o(r). Terminal zeros may be deleted without changing
that height. Hence

```text
B_o=min_(n>=1) H_o(n).                                   (4)
```

An attaining source satisfies n<H_o(n)=B_o. For any U>=B_o, therefore,
the same minimum is attained within 1<=n<=floor(U). The actual orbit
of 1 gives the universally available finite upper bound U=(4/3)^o.
Any other computed source can improve that bound without assumptions
on its later trajectory.

Along a compatible word ray the least binary sources obey
r_(N+1)=r_N or r_N+2^N. A uniform bound R on the physical heights forces
r_N<R, so once 2^N>R the source stabilizes. Similarly (3) permits no
nonzero wrap once 2^h>R. The endpoints and their conductor precision
can still grow; source stabilization is not a finite endpoint state space.

## Escape and divergent completion

Put A_t=3^O_t/2^t. Along an actual orbit,

```text
T^t(n)/A_t=n product_(odd inputs x before t) (1+1/(3x)).   (5)
```

These values are nondecreasing, and strictly increase at odd steps.
On a divergent orbit all states are distinct. The finite-prefix
reciprocal bound supplied by
[[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000]]
bounds the logarithm of the product uniformly, giving a finite limit
L(n)>n. Thus a divergent source bounds every B_o from above.

Suppose conversely that B_o<=R for every o. Attaining sources in (4)
lie in a finite interval. Some fixed n attains along unbounded o, so
monotonicity bounds H_o(n) at all orders. This orbit cannot be eventually
periodic: on every positive cycle of length a and odd count b,

```text
1=(3^b/2^a) product_(odd cycle inputs x) (1+1/(3x)),
```

which forces 3^b/2^a<1, and repeated cycles make H_o tend to infinity.
Every positive orbit which fails to tend to infinity visits a finite
interval infinitely often, repeats a state, and is eventually periodic.
Our fixed n therefore diverges. Since B_o is increasing, this proves the
stated equivalence between escape and absence of divergent orbits.

If divergent sources exist, let L_* be the infimum of their L(n).
Choose one finite completion L(n_0). All sources with completion at
most that number lie below it, so a minimum exists in this finite set
and equals the global infimum. Equation (4) gives lim B_o<=L_*.
Repeated attaining sources below L(n_0), followed by monotonicity as
above, give a divergent n with L(n)=lim B_o. This proves equality and
attainment. Eventual uniqueness of an attaining source is not asserted.

## Controls and verification scope

For 3x-1 the positive cycle 5,7,10 has forward coefficient 9/8 and
H_(2j)(5)=5(8/9)^j; the positive-increment and cycle arguments fail
with that sign. For 5x+1 the cycle through 13 has forward coefficient
125/128, so its normalized height grows. Even a no-divergence criterion
would not exclude such a cycle. L6000's reciprocal threshold is specific
to multiplier three and supplies no corresponding premise for five.

The linked research evidence computes complete Bellman layers through
o=13, checks all reachable states with o<=6 and length<=13 by a separate
word enumeration, and compares the layers with (4) through o=41. The
source cutoff never exceeds 32 in this finite range. These calculations
check identities and witnesses; the infinite equivalence is the argument
above, at author standing.
