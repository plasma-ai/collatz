---
name: research/models_computation/recursive_source_guards/_switching_guards
desc: "Finite-companion induction permits switching, but exact fractional re-entry violates its rank guard; forced suffixes and rational periodic shadows delimit the remaining supplier."
tags: []
sources: []
created: 2026-10-27T03:25:00Z
updated: 2026-10-27T04:23:16Z
---

# research/models_computation/recursive_source_guards/_switching_guards

***

The [whole source-guard argument](_index.md) still needs arithmetic
coverage of each fixed positive original. Switching companions enlarges
the [protected-walk consumer](_guard_closure.md), but a natural
fractional-exit switch fails its original-rank test. The deductions
below are author-recorded; none closes the global supplier.

## A finite-companion consumer

Fix a positive original n of rank R>2 and assume termination of all
positive integers of smaller canonical rank. There are only finitely
many odd companions m of rank less than R. Indeed every such rank is
2^J v<R, with gcd(v,6)=1, and its odd fiber is

    {2^i*3^(J-i)*v-1 : 1<=i<=J}.

Both the rank parameters and each fiber are finite. Consequently there
is a finite common time after which all these companions lie in {1,2}.
If n did not terminate, every odd value of its orbit would be at least
three. Thus there cannot exist actual triples (t_j,m_j,r_j) with

    rho(m_j)<R,       T^t_j(n) odd,
    T^r_j(m_j)>=T^t_j(n),       r_j unbounded.

The companions may switch and dominance may fail between these
checkpoints. Unbounded clocks are essential. Arbitrarily long even
prefixes of companions must be removed: the set of even companions
below a rank threshold is infinite. Clocks here start at the odd part.

A sufficient switching discipline is strict rank decrease at each
switch, with unbounded dominated clocks on every infinite stretch
without switches. Only finitely many strict decreases occur, after
which the preceding argument applies to one companion. Switching to a
new companion at clock zero without this discipline need not advance
the consumer's clock.

Equal-rank switching has an exact clock coordinate. For an odd m in
the fiber (J,v), let i=v2(m+1). Then T^i(m)=3^J v-1. Beyond this
shared endpoint, the normalized clock is r-i. Two fiber representatives
describe the same checkpoint only when their normalized clocks agree.
Repeated such switches are usable if these normalized clocks advance
without bound. Equality of ranks alone does not certify clock progress.

Rank domination rho(T^r_j(m_j))>=rho(T^t_j(n)) is another sufficient
comparison under the same induction hypothesis, since a nonterminating
source has rank at least R at every time. It is not automatically
weaker than value domination. On the retained finite comparison at
n=2098057969659, the 13213 tested companions cover all 61 odd source
checkpoints 54 through 153 by value within clock lag two. Rank domination
with those same companions and lags misses clocks 111,112,114. Neither
finite comparison establishes an infinite symbolic cover.

A domination inequality alone is not a literal merger and supplies no
occupation cochain. If a complete guard supplier and this consumer
prove termination, the actual finite path to the absorber supplies the
terminal certificate. Until then no original mass is removed.

## What the fractional guard forces

At the translation exit, write Z=2^b X-9, with X positive odd.
The source follows -9 for its first b letters. No assertion about the
eventual orbit of an arbitrary positive or negative shadow is needed.
The complete small-precision suffixes are:

| b | Forced source word | Value after b letters |
| - | - | - |
| 1 | O | 3X-13 |
| 2 | OO | 9X-19 |
| 3 | OOO | 27X-28 |
| 4 | OOOE | 27X-14 |
| 5 | OOOEE | 27X-7 |
| 6 | OOOEEO | 81X-10 |
| 7 | OOOEEOE | 81X-5 |
| 8 | OOOEEOEO | 243X-7 |
| 9 | OOOEEOEOO | 729X-10 |

For rows with small X, retain Z>0. The end value may be even; it is
not silently treated as an odd checkpoint. After this exact suffix,
future source letters depend on X. This table is a complete forced
prefix calculation, not a closed successor catalogue.

For b>=10,

    y=T^7(Z)=81*2^(b-7)*X-5,
    m2=(3y+11)/4=243*2^(b-9)*X-1.

At an actual exit X follows an odd companion step, so 3 does not
divide X. Therefore

    rho(m2)=(Z+9)/16.

[[theory/models_computation/source_elimination/L5490_fractional_reentry_rank/_index|The exact re-entry rank theorem]]
shows that on the retained 54-step translation-exit family this rank
always exceeds the original R. In particular the b=10 positive witness
n=30264191593987702779 has

    R=30264191593987702780,
    rho(m2)=47279813396216675264.

It has no earlier forward rank decrease through its exit. Thus packet
re-entry does not reduce this case to smaller original companions.
Choosing another representative of m2's fiber cannot change its rank.

Nor does arbitrary packet membership imply entry into the fixed
L5488 component. The literal W0=(OOE)^7 OOEOE needs v2(y+5)=25
and its additional parity phase. Since v2(y+5)=b-7 here, the
exit-to-W0 return uses b=32, with further binary conditions. For
example b=10, X=1 gives y=643, whose packet does not reach W0.
The infinite range of other heights requires its own interface.

For a general relation 2^B X=Z+C, the source residue is -C modulo
2^B. The sign must be read from this equation. Agreement to precision
B is proved by parity transport. Eventual termination of an arbitrary
positive C, eventual entry of an arbitrary negative shadow into one
of three named cycles, and a uniform per-step decrease of precision
are not proved by that agreement. They are not premises here.

## Expanding re-entry words and a failed valuation repair

Let E=W0 D O be the 54-letter exit word of L5490, and R0=OOOEEOE.
The actual source return word G=R0 E has 61 letters, 41 odd, with

    G(z)=(A*z+B)/D0,
    A=36472996377170786403=3^41,
    B=309874007858665585531,
    D0=2305843009213693952=2^61.

Its slope exceeds fifteen and its intercept is positive, so every
positive realization expands. The retained positive lifts of
E G^j, for j=1,2,3,6, have b=32 at all these exits and no forward
rank decrease through the word; the last reaches clock420.
The integer varies with j. These finite witnesses disprove a
decrease at each re-entry; they do not exhibit an infinite bad orbit.
Every restarted natural compiler still owes the original rank guard.

One fixed G nevertheless has a well-founded integer parameter:

    H(z)=(A-D0)*z+B>0,
    H(G(z))=A*H(z)/D0.

Thus every actual G return decreases v2(H(z)) by exactly61.
A fixed positive integer cannot repeat this one word indefinitely,
even though its values and the candidate companion ranks increase.

This parameter does not handle changing return words. Let C be the
49-letter translation return of L5488 and insert it to obtain
G1=R0 W0 C D O. An actual positive witness for E G1 G^8 raises
v2(H) from61 to524 across G1, and stays above the original rank
through clock652. The [retained input and replay](evidence/_index.md)
give the integer and every required word. Distinct affine centers
replenish the single-center valuation. A fixed positive source has
finite binary length, but these updates do not merely discard its
initial digits; that fact alone supplies no global exhaustion bound.

## A different-companion first test

Companions with coefficients involving an odd prime can remain useful
without being literal affine merger partners. If w is odd, prime to
three, divides n+1, and 1<=u<w, set m=u(n+1)/w-1. It is positive
odd when n is positive odd. The exact formulas are

    v2(m+1)=v2(n+1)+v2(u),
    rho(m)/rho(n)=(u/w)*(2/3)^v3(u).

In particular rho(m)<rho(n), but the rank ratio need not be u/w,
and an even u lengthens the first odd run. For n=19,w=5,u=3 the
companion is11 and the rank ratio is2/5, not3/5. For u=2 the
companion is7, with three initial O letters against the source's two.

A concrete long-packet choice is w=11,u=2. Assume 3 divides n,
11 divides n+1, and n+5=2^L K with K odd and L a multiple of12.
Then m=(2n-9)/11 has rank 2R/11 and

    11m+19=2(n+5).

The rational shadow -19/11 has cycle
(-19/11,-23/11,-29/11,-38/11), with word OOOE.
Hence the source follows (OOE)^(L/3) and the companion follows
OOOE to precision L+1. At a common clock12r<=L,

    11*T^(12r)(m)=2*3^r*(T^(12r)(n)+5)-19.

For r>=2 the companion dominates. For 12r<L these are odd source
checkpoints. The guard is inhabited by CRT and uses the same actual
n and its original rank. This gives an exact different-companion
interface throughout an arbitrarily long packet, without borrowing
an unproved external result.

Closure beyond the packet is still missing. The retained L=36,K=119
example loses same-clock domination at an odd source checkpoint41,
before its first forward rank payment42. The L=48,K=71 example
loses it at56 before payment77. A seemingly additional companion
with u=4 merges with the u=2 companion at clocks6/5 throughout this
long-packet guard; it supplies no independent escape after that merger.

There is an exact first-boundary interface. Put L=12r, r>=2, and

    C_r=5*3^(r+1)-23,
    g=v2(3^(8r)*K-5),       a=v2(3^(9r+1)*K-23).

The first odd source value after the packet is Z at clock L+g.
The companion takes one O and a even divisions, reaching odd X
at clock L+1+a. Direct substitution gives

    11*2^a*X=3^(r+1)*2^g*Z+C_r.

Both g and a are at least one. If g differs from v2(C_r), then
a=min(g,v2(C_r)), so a<=g. The coefficient of Z in X is therefore
at least 3^(r+1)/11>1, and C_r>0 proves domination. All possible
first-boundary losses lie on the equality branch g=v2(C_r), where
a=g+b with b>=1 and the exact successor is

    11*2^b*X=3^(r+1)*Z+C_r/2^g.

The actual b must be retained. In the L=36,K=119 example this is
88X=81Z+191 at source/companion clocks37/41, and X<Z. This is
already an eligible original companion; its obstruction is loss of
domination, not the invalid rank reset of L5490. The finite panel
checks both unequal-valuation branches and the equality branch.
Later loss in the L=48,K=71 example also shows that first-boundary
domination alone is not closure of the subsequent walk.

The lower-rank binary family m_k=(n+5)/2^k-1, for
1<=k<v2(n+5), also fails one simple cover test. On the fractional
exit witness n=2098057969659, its 24 companions together miss
56 of the 61 odd checkpoints before payment, even with clock lag two.
This refutes that specific finite palette and lag rule, not all
adaptive companion selection.

The next open input is closure from these mixed-coefficient states,
starting with 88X=81Z+191, by a later dominated checkpoint or an
original-rank-eligible switch at a growing normalized clock. The
exact prime guard, boundary partition and common-clock relation above
survive their first test; the two loss examples are required branches
of that successor.
The broader fixed-original supplier, including small-b exits and
other initial packet heights, remains open. A family of finite
guards or a count of covered cylinders is not original-mass extinction.

The [burst-switch continuation](_burst_switch.md) resolves the
first-boundary comparison with an allowed even checkpoint, derives
an arbitrarily long contracting-shadow delay, and supplies an eligible
half-height companion on that delay. L5491 gives literal mergers on
one of its guards; the complementary scaled-pair walk remains open.

All native control cycles retain their positive mass. The forced
words use the literal plus-three +1 branch; on a source 3 modulo4,
both control maps have an even first image and fail the OO packet
entry. No generic companion consumer overrides that native guard.
