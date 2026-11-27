---
name: research/spine_potential/g1_tower_kill_l527/coupled_source_descent/multiwindow_transport/growing_banks/mixed_completion/persistent_frontier/potential_tests
desc: Positive-anchor and complete boundary identities locate the exact scope of several failed local potential repairs.
tags: []
sources: []
created: 2026-10-28T04:10:31Z
updated: 2026-10-28T04:10:31Z
---

# research/spine_potential/g1_tower_kill_l527/coupled_source_descent/multiwindow_transport/growing_banks/mixed_completion/persistent_frontier/potential_tests

***

## Finite conductor information and a positive anchor

Let positive integers x>=a satisfy x=a modulo 3^Q. Suppose a literal
incoming head to x has source u, L letters and S<=Q odd letters. Put
lambda=2^L/3^S. The same reverse word at a has source

```text
u_a=u-lambda*(x-a).
```

After k reverse letters and q odd steps, the state difference is
2^k*(x-a)/3^q. Before any next odd inverse it is divisible by 3.
Thus every odd guard also holds at the reference endpoint. Positive
integral inverse branches stay positive, proving u_a is a positive
integer with all literal guards.

The ordinary positive forward toll gives a>=u_a/lambda. Consequently

```text
u=lambda*(x-a)+u_a >= u_a*x/a >= x/a.
```

If x>=a*n, no head in this S<=Q class reaches u<n, at any clock.
Nothing is asserted for S>Q. At pure deep-run endpoints the stronger
[[theory/g1_tower/L3900_odd_capped_run_source_minimum/_index|L3900 fixes the exact capped-odd minimum]].
A growing inverse-word repair must still admit its excess conductor on
the actual source. The anchor argument also has a positive quinary
version; the positive-toll inequality is unavailable for the signed map.
The exact calibration checks 6,693 guarded heads with x=2..120,
Q=1..4 and declared graph ceiling 12x.

## Full boundary balance

For a finite inverse graph V and any function f, define

```text
D_f(x)=f(x)-sum_(y>0:T(y)=x) f(y),
B_f(V)=sum_(x in V, y outside V:T(y)=x) f(y).
```

Every internal vertex cancels against its unique forward edge, giving

```text
sum_(x in V) D_f(x)+B_f(V)
  =sum_(x in V:T(x) outside V) f(x).
```

A divergent root contributes exactly its own exit mass; a cycle-root
graph can have none. This identity holds for all three native maps.
It is an accounting identity, not a random-residue law.

A positive superharmonic weight could carry positive mass from the
original source to a later endpoint. If it also vanished along the
relevant H1 endpoints, it would give a contradiction. The following
uniform local versions fail before that inference can be used. The
tests do not exclude H1-conditioned, nonlocal or path-dependent weights.

For f(x)=h(x mod3^K)/(x+1)^alpha with alpha>0 and h strictly positive,
take D>=K+1, x=3^D-1 and its legal odd predecessor
y=2*3^(D-1)-1. Both residues are -1 modulo 3^K, but
f(y)/f(x)=(3/2)^alpha>1. Even the one-child inequality fails.

For the two-valuation family

```text
f(x)=2^(delta*v2(x+1))*3^(eta*v3(x+1))/(x+1)^alpha,
alpha>0,
```

no real delta,eta give a uniform inverse-edge inequality. If eta>0,
use even D, x=(3^D-1)/2 and y=2x. Their binary valuations are zero
and the weight ratio is
3^(eta*D)*((3^D+1)/(2*3^D))^alpha, which is unbounded. If eta<=0
and delta<0, use even D, x=2^D-1 and y=2x; both ternary valuations
are zero and the ratio
2^(-delta*D)*(2^D/(2^(D+1)-1))^alpha is unbounded. In the remaining
case delta>=0,eta<=0, the odd edge above has ratio
2^delta*3^(-eta)*(3/2)^alpha>1. All witnesses can be arbitrarily large.

The depth-penalty family
f(x)=(x+1)^(-alpha)*(v2(x+1)+1)^(-gamma), alpha,gamma>0,
fails the doubling edge at x=2^D-1: its ratio is
(D+1)^gamma*(2^D/(2^(D+1)-1))^alpha and is unbounded.

The [[research/spine_potential/g1_tower_kill_l527/coupled_source_descent/multiwindow_transport/growing_banks/mixed_completion/persistent_frontier/evidence/_index|finite exact calibrations]] check the
periodic family through K=8, 147 two-valuation parameter cases, nine
depth-penalty cases, and twelve whole-graph flux balances. The symbolic
arguments, not those grids, establish the stated family failures.
They give no general barrier to the source-sensitive
[[research/spine_potential/g1_tower_kill_l527/coupled_source_descent/multiwindow_transport/growing_banks/mixed_completion/persistent_frontier/source_budget|full affine expenditure criterion]].

## Other proposed shortcuts

The scalar random-residue expression
2^(-theta)+(1/a)*(a/2)^theta equals one at theta=1 for both a=3
and a=5. The asserted distinction that the quinary model lacks that root
is false. Even a correct root supplies no pointwise law for one endpoint:
its inverse child's residue is fixed by the next native conductor digit.
No independent-residue or renewal hypothesis is a premise of this route.

For the native coordinate Z=(a-2)x+b, a literal odd run carries
Z_0=2^d*m to Z_d=a^d*m. This identical two-place transport holds for
(3,1),(3,-1),(5,1) on their native lattices. The signed fixed point
has Z=0. None of these facts contradicts an argument that additionally
uses divergence, but no such quantitative contradiction is supplied here.

The parity lift also has exact scope. For the earlier least residue
r_t of a length-t prefix, the two lifts r_t and r_t+2^t differ at their
endpoints by 3^s_t. It is odd, so the next parity distinguishes the lifts.
Induction bijects new binary digits with subsequent parity letters.
This is not independence for a fixed ordinary source. An H1-specific
theorem that the prefix residues cannot stabilize remains open; a finite
fair-coin-looking sample neither proves nor refutes it.

Finally, an order depending only on the eventual common tail takes the
same value on merging sources. It cannot supply a strict common-future
descent. An order also reading the prefix is outside this exact
obstruction; the completion order is one such distinct consumer.

The useful failures are scoped to the displayed premises. None establishes
absence of an unrestricted growing-head repair or an H1 source.
