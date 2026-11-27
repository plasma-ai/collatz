---
name: research/g0_cycles/ordinary_cycle_surgery/source_profiles/integer_returns/escape_flux
desc: "Bounded escape potentials, exact flux cancellation and source-derived returns distinguish smaller transients from strict periodic minima."
tags: []
sources: []
created: 2026-10-29T06:50:00Z
updated: 2026-10-29T06:50:00Z
---

# research/g0_cycles/ordinary_cycle_surgery/source_profiles/integer_returns/escape_flux

***

For a positive odd forcing c and a complete actual source wholly above c,
let m be its minimum. In the exact graph of
[[theory/g0_cycles/L10820_unit_reset_cycle_graph/_index|L10820]], write
bad(i,y)=1 for c<y<m and set potential zero at both exits. With no bad
cycle, the least nonnegative integer potential satisfies

    Phi(v)-Phi(F(v))=bad(v),  Phi(exit)=0.

The global result
[[theory/g0_cycles/L10822_bounded_cycle_escape_potential/_index|L10822]]
proves 0<=Phi_J(i,y)<=Psi(y)<=|B| under the absence of a smaller actual
cycle, with pointwise eventual stabilization and a phase-independent limit.
It also proves the exact reduction to the next-return map on the finite set
B of smaller odd values. This does not assume all trajectories terminate.

At ordinary forcing c=1, a globally least nontrivial minimum supplies that
hypothesis. The unresolved step is a source-conditioned contradiction or a
strict recurrent component; increasing scale alone does not supply it.
The tests below preserve actual edges, both exits and every reset term.

## Exact flux and its missing sign

The first bet was to charge all strict vertices against the two exit classes,
using complete source cutoffs and a source-scaled or reciprocal weight.
A successful sign estimate would have ruled out the escape-potential equation and closed GAP17.

For any weights w(v), summing the escape-potential equation gives the exact Green identity

    sum_v w(v)*bad(v)
      =sum_v (w(v)-sum_(u:F(u)=v)w(u))*Phi(v).                 (5)

Both exit types are accounted for by Phi(exit)=0. With w=1 the right-hand
coefficient is 1-indegree(v). With w(v)=1/(3y+c), the incoming weights can
also be enumerated exactly. Positivity of the left side is not a contradiction:
the adjoint defects on the right have both signs and correlate with Phi.
A positive subsolution for all retained vertices would still have to control
these correlations and the actual escaping paths.

The complete native control c=5, e=(1,1,3), x=(19,31,49) has six bad
values 7,9,11,13,15,17. Independent indegree pruning reconstructs the least
potential in each of seven graphs:

| J | vertices | base exits | upper exits | positive flux | negative flux | total | max Phi |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 90 | 8 | 24 | 33 | -15 | 18 | 4 |
| 1 | 189 | 12 | 49 | 52 | -34 | 18 | 4 |
| 2 | 387 | 14 | 97 | 88 | -70 | 18 | 4 |
| 3 | 783 | 18 | 194 | 210 | -192 | 18 | 4 |
| 4 | 1575 | 20 | 386 | 489 | -471 | 18 | 4 |
| 5 | 3159 | 24 | 772 | 909 | -891 | 18 | 4 |
| 6 | 6327 | 26 | 1542 | 1653 | -1635 | 18 | 4 |

Every potential equation and both weighted flux identities (5) are checked exactly.
The many new vertices and growing positive flux are canceled by the negative
flux; the strict charge stays 3*6=18. The native graph is not an ordinary
counterexample. It refutes the parameter-uniform sign/growth step that uses
these graph facts without an additional c=1 argument.

**Exact failure point.** Neither uniform counting nor reciprocal weighting
makes the right side of (5) nonpositive. No inequality consuming the whole
ordinary source and controlling its correlation with Phi has been proved.
A formal sum of the rows, or a positive number of strict vertices, is not
that missing inequality.

## Reflected seeds and nonrecurrent drops

Try the source-derived integer seed r_i=2*x_i-c. It is positive odd whenever
x_i>c. Its exact first image is easy to derive from the original source row.
For a source exponent e_i>=2,

    3*r_i+c=4*(2^(e_i-1)*x_next-c),
    S_c(r_i)=2^(e_i-1)*x_next-c.                              (8)

The bracket is odd. In particular old twos transport the reflection exactly.
For e_i=1,

    3*r_i+c=4*(x_next-c),
    S_c(r_i)=oddpart(x_next-c)=oddpart(3*x_i-c).               (9)

At c=1 the minimum of a nontrivial cycle must have source exponent one:
a larger exponent would immediately go below the minimum. On such a row,
v2(3m-1)>=2 and the reflected image is at most (3m-1)/4<m.
This is a proved strict first drop, not a closed target.

There is an exact lower-seed alias explaining the gap. A source-one row
has (x_i-c)/2 odd, and

    2*x_i-c=4*((x_i-c)/2)+c,
    S_c(4z+c)=S_c(z) for positive odd z.                      (10)

The reflection's future is the future of this smaller seed. Nothing in
(10) says that it stays in the source basin or becomes periodic below m.
At c=5 the explicit path

    33 -> 13 -> 11 -> 19 -> 31 -> 49 -> 19

starts at the reflection of source minimum19, visits two smaller values,
and merges into the original cycle. All three reflected phases of this
source merge into that cycle. A transient smaller value cannot replace
the periodic minimum in the leastness consumer.

Ordinary local rows at x=3,7,15,27,31,43,63,95,127,255,511 also give
reflections whose tested trajectories reach 1. These are local ordinary
controls, not complete hypothetical ordinary sources. The algebra (8)-(10)
is checked on every odd 3<=x<1000.

## A complete source and the finite dilation tests

The decisive native source has

    c=14303,
    e=(2,1,2,1,2,2,2,2,2,2,1,2,2,1,1,1,1),
    K=17, A=27, D=5077565, G=355,
    x=(4773607,3583781,5382823,4040693,6068191,4554719,
       3419615,2568287,1929791,1450919,1091765,1644799,
       1237175,931457,1404337,2113657,3177637).

Every row is an exact positive odd 3x+c row. Its minimum is931457>33c,
and A/K=27/17<8/5. Thus the real minimum/density guards from the previous
native obstruction do not remove it. All seventeen reflected seeds 2*x_i-c
enter a native cycle with minimum101<=c. None supplies a target wholly
above c. Every terminal orbit is independently reconstructed from its word.

The next repair varied height about the positive fixed point c:

    r_(i,h)=c+2^h*(x_i-c).                                   (11)

For h>=0 these are positive odd integers. For h>=2r, the first r source-free
rows of this actual trajectory have exponent two and give

    S_c^r(r_(i,h))=c+3^r*2^(h-2r)*(x_i-c).                  (12)

Each intermediate state has positive centered part divisible by at least
eight, so the assertion follows directly from 3(c+z)+c=4c+3z.
The test takes every phase and h=1,...,12: all204 seeds terminate in
cycles of minimum101 or956537. The latter is above the source minimum,
so recurrence alone still does not supply the consumer.

Negative heights are legal only when h=-a with
1<=a<v2(x_i-c); equality would make the seed even. All52 such seeds
are tested, and all terminate in the minimum101 cycle. This is complete
coverage of the negative-height family for this source, and only the
stated finite coverage of positive heights. Nothing here rules out an
unbounded positive-height repair.

The exact failure is therefore not merely a missing large cutoff: a natural
source-derived family can feed the base guard or a larger cycle while
obeying the intended real guards. Increasing a tested height list alone
would not prove ordinary selection. Formula (12) reduces a proposed
unbounded repair to actual ternary-progression return arithmetic; it does
not bound the post-corridor orbit.

## Mixed source phases repair this control

The next bet retained two separate source phases instead of one dilation:

    z_(i,j)=x_i+x_j-c.                                      (13)

These are actual positive odd integers chosen before knowing a target word.
For the complete source above, choose i=9 and j=14 (zero-based). Then

    z=1450919+1404337-14303=2840953.

Its actual trajectory is already a primitive 17-row cycle:

    y=(2840953,4268581,6410023,4811093,7223791,5421419,
       508705,770209,1162465,1750849,2633425,3957289,
       5943085,8921779,3347455,2514167,1889201),
    f=(1,1,2,1,2,5,1,1,1,1,1,1,1,3,2,2,1).

All rows 3*y_i+c=2^f_i*y_next and the closing seam hold, with
sum f=27 and c<508705<931457. Thus the target has the same counts and
strictly smaller minimum. It is not selected by an admission predicate
on a prechosen target word; the seed is selected from the original source
and its actual trajectory is then checked.

There is an exact source-only integer identity behind this witness. Let
rho_i be the numerator of source rotation i. A literal target f with the
same K,A begins at x_i+x_j-c exactly when

    rho(f)=rho_i+rho_j-D.                                   (14)

Indeed x_i=c*rho_i/D, and c is nonzero. The equality is over integers,
not just modulo the source conductor. Therefore, if such a word is supplied
on an ordinary source, its whole D admission follows automatically.
Constructing a literal word satisfying (14), together with a strict target
minimum, remains the supplier; the identity alone does not construct it.

The displayed cycle fits the original unit-reset graph at J=2 when its
first row is aligned with source phase9. Direct reconstruction gives nu=0
at every row in this particular witness. This is a literal circulation and
has negative minimum moment at its two phases below m. Other targets may
have nonzero reset moments; the native187-to19 target from L10820 still
has total reset4 and remains a required distinct guard.

The complete finite marked-seed tests, including diagonal pairs, are:

| actual source | unordered pairs | seeds ending in a cycle wholly above c with smaller minimum | same-count literal returns from the seed | strict same-count literal returns |
| --- | ---: | ---: | ---: | ---: |
| native19, c=5 | 6 | 0 | 0 | 0 |
| native187, c=5 | 153 | 80 | 1 | 0 |
| 1^7 2^10, c=71515, minimum3496357 | 153 | 32 | 0 | 0 |
| displayed c14303 source | 153 | 88 | 2 | 2 |

Every trajectory in this finite table reaches an actual checked cycle.
Only the declared dictionaries are exhaustive. The pole source also has
minimum>33c. Its zero same-count return count refutes a forcing-uniform
claim that (14) always has a useful pair at these guards. Allowing transients
repairs its tested seeds, but then actual eventual recurrence and a strict
periodic minimum must be proved, not inferred from an early smaller value.

**Integrality and the new failure point.** Each seed in (13) is integral
because the entire original source is integral. Every following step uses
its exact valuation. In the displayed success, the full target seam is
checked independently by its affine numerator. The source has not been
replaced by a rational cycle or a separate modular witness. Nevertheless,
all positive successes here have c>1. No theorem says that an ordinary
source forces one of these marked trajectories to enter a smaller
nontrivial cycle. Nor is it proved that this finite pair family is enough.

## What gcd and pair counts do not supply

For a mixed ordinary binary source, d=gcd_i(x_i-1) equals2. All terms are
even, and a source-one row gives

    2*(x_next-1)-3*(x_i-1)=2,

so d divides2. More generally gcd_i(x_i-c) divides2c for a mixed binary
native source. This is a genuine integer consequence of the full rows.
However every native control in the preceding table also has
 gcd_i(x_i-c)=2. Thus this gcd condition alone does not distinguish the
ordinary input from the controls where the one-lap pair constructor fails.

Allowing arbitrarily many positive centered summands produces numbers
c+sum_j a_j*(x_j-c). A small gcd can make that numerical semigroup large;
it does not make the actual dynamics preserve it or force a strict
recurrent component. The source cycle and the base basin remain possible
outcomes. Similarly, a large number of successful native pairs is no
uniform lower bound for the ordinary full source.

A source-marked proof must supply a literal return identity such as (14),
or a genuine circulation after a finite explicitly controlled transient.
A stationary measure without bad mass, eventual boundedness assumed for
the marked orbit, and a count of available pair seeds each leave GAP17 open.
## Remaining implication and controls

The minimum consumer still needs an actual ordinary cycle wholly above one
with smaller periodic minimum. A transient smaller value, a rational word,
a finite marked-seed count and an average moment do not supply this. The
complete ordinary strict-return supplier is equivalent to L526 by leastness
and vacuity, with no strictly weaker keystone established.

The [[research/g0_cycles/ordinary_cycle_surgery/source_profiles/integer_returns/asynchronous_mixing|asynchronous mixing construction]]
repairs one source-derived return obstruction with four all-parameter rank
languages and actual-path denominator payment. Its rank consumer is distinct
from minimum descent; its arbitrary-source selection also remains open.

The [[research/g0_cycles/ordinary_cycle_surgery/source_profiles/integer_returns/evidence/_index|exact evidence]] reconstructs all finite
domains above and the positive 3x-1, 5x+1 and negative 3x+1 controls.
No native c>1 example is an ordinary counterexample. These results retain
author standing, and no independent review or formal verification is asserted.
