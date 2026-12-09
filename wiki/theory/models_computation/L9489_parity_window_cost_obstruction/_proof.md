---
name: theory/models_computation/L9489_parity_window_cost_obstruction/_proof
title: "Proof: Predecessor rates and parity-run transfer"
desc: "Every reachable state has at least the initial one-tail rate, while same-length literal expanding edges force the opposite inequality after a finite telescope."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-12-09T08:21:53Z
---

# Proof: Predecessor rates and parity-run transfer

Standing: complete author argument, unexamined. This is an obstruction to a
specified certificate class, not a proof or refutation of convergence. The
literal integer families have been tested; the proof below supplies the
arbitrary-state conclusion.

Let T be the shortcut 3n+1 map and A its odd-part map. For a positive ordinary
integer n, let L(n) be its binary length, and let P(n) be the first L(n)
parities of its unhalted T trajectory. For odd n>1 these parities precede the
halt: T^i(n)>=n/2^i>1 for i<L(n)-1, and equality with 1 at the final source
time would require n=2^(L(n)-1), impossible for odd n>1. Using the unhalted
formula to define the encoding therefore introduces no spurious source edge.

Fix a deterministic finite readout, with initial state q0, two transitions
per state, real transition weights and a real terminal weight at each state.
Write f(w) for its total weight on a finite word w. The cost in question is

    h(n)=f(P(n) with its initial 1 deleted), for odd n.

Let W be the L9487 invariant: its odd core is the union of four families
(c*4^t-1)/3, c in {4,10,34,52}, of odd height at most four, and forty fixed
odd integers no larger than 3077. W contains their doubling saturations and
is forward invariant. There is no such finite readout satisfying

    h(n)>=h(A(n))

on every odd unit n>1 with both endpoints outside W, with strict inequality
whenever n=3 mod 4. The weights may be signed and need not be rational. Thus
the result includes the nonnegative rational costs used in the binary-cost construction.

## 1. Every reachable state has at least the initial one-tail rate

For any state q, following digit 1 eventually enters a cycle. Let alpha(q)
be the mean transition weight on that cycle. Uniformly over finite states,
the weight of 1^R from q, including any terminal cost, is

    alpha(q)*R+O(1).

We first prove

    alpha(q)>=alpha(q0) for every reachable q.                 (1)

Let w be any word taking q0 to q, and let Bword=1w. Put S=|Bword| and let o
count its ones. There is an integer B such that the affine branch formula is

    T^S(x)=(3^o*x+B)/2^S.                                    (2)

The usual parity-cylinder assertion here is elementary: the specified word
is the parity prefix of exactly one residue modulo 2^S. Its residue is
-B*3^(-o) modulo 2^S. It follows inductively from the two inverse branches,
or from their affine compositions and invertibility of 3 modulo 2^S. (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.) Hence
any positive integer satisfying (2) with an integral endpoint has precisely
the specified parities, as long as the resulting finite trajectory is
positive. We ensure that by making every entry large.

For arbitrarily large R choose a bounded positive t_R satisfying

    2^(S+R)*t_R-(2^S+B) == 2*3^o modulo 3^(o+1).

The inverse of 2 exists modulo this fixed modulus. Representatives can be
chosen in [3^(o+1),2*3^(o+1)). Define

    y_R=2^R*t_R-1,
    x_R=(2^S*y_R-B)/3^o.                                    (3)

These are positive ordinary integers for large R, x_R is a unit congruent
to 2 modulo 3, and the specified parity prefix takes x_R to the odd y_R.
Both lengths equal R+O_w(1). The first R parities of y_R are ones, because
T^i(y_R)=2^(R-i)*3^i*t_R-1 for i<R. Therefore

    h(x_R)=alpha(q)*R+O_w(1),
    h(y_R)=alpha(q0)*R+O_w(1).                               (4)

Indeed after the fixed word w, the source's normalized window contains
R+O_w(1) entries of that one run, with only O_w(1) possible boundary bits;
the same holds for the normalized target window starting at q0. A bounded
number of bits and any terminal weight contribute a bounded amount.

For large R the target is outside W: its long initial odd run rules out the
four bounded-height families, and its size rules out the finite odd core.
Forward invariance of W excludes every earlier vertex too. All odd vertices
are units, since units are forward invariant under T. The finite prefix from
x_R to y_R decomposes into whole A steps, because both endpoints are odd.
Summing their weak payments gives h(x_R)>=h(y_R). Divide (4) by R and pass
to the limit to obtain (1). No limiting density of integers is used.

## 2. Literal same-length edges transfer an initial one to the final run

Fix any positive period p. Put h=v3(p)+1. For any r>=h+6 and any s>=1 choose
an integer y divisible by 3^h in the interval

    (3/10)*3^r <= y <= (31/100)*3^r.

Such a y exists: the interval width is 3^r/100, greater than 3^h. Let

    z=2^(s+1)*y-1.

In particular z=-1 modulo 3^h. The powers of 4^p modulo 3^(r+1) fill
exactly the subgroup of units congruent to 1 modulo 3^h. One direct proof
is v3(4^(p*3^j)-1)=v3(p)+j+1: the base case and induction follow from the
binomial expansion. This gives order 3^(r-v3(p)), exactly the size of that
subgroup. Hence there are arbitrarily large E divisible by 2p such that

    2^E*z == -1 modulo 3^(r+1).                             (5)

For any sufficiently large such E set

    k=(2^E*z+1)/3^r,
    x=2^r*k-1,
    L=r+E+s.                                               (6)

Here k is an integer divisible by 3, so x is a unit congruent to 2 modulo
3 and x=3 modulo 4. The first r odd shortcuts are literal:

    T^i(x)=2^(r-i)*3^i*k-1 for 0<=i<=r,
    T^r(x)=2^E*z.

The following E steps are even, and reach z. The next s+1 parities are ones.
Moreover

    x/2^L = 2*y/3^r - 2^(-s)/3^r + 2^(-E-s)/3^r - 2^(-r-E-s).

For the stated r,s and large E this lies strictly between 1/2 and 2/3,
with a fixed margin at both endpoints. Thus x and T(x) have the SAME binary
length L. Their canonical parity windows are exactly

    P(x)    = 1^r     0^E 1^s,
    P(T(x)) = 1^(r-1) 0^E 1^(s+1).                         (7)

Both are outside W. Their initial odd runs have more than four odd steps
before reaching any possible halt, and their values exceed 3077. Since
x=3 modulo 4, T(x)=A(x), so this actual edge requires

    D_(r,s)(E):= f(1^(r-1) 0^E 1^s)
                -f(1^(r-2) 0^E 1^(s+1)) > 0.              (8)

This holds for an unbounded set of E divisible by p. Its proof has used
one integer x at a time, with its units, length, parity and W guards imposed
together; the two windows have not been lifted independently.

## 3. Eventual affine dependence forces a contradictory telescope

Let K be the number of states. Choose p to be a common multiple of the
lengths of every digit-0 cycle, and d a common multiple of every digit-1
cycle. For a fixed incoming state, along E=0 modulo p and E>=K, the state
after 0^E is constant, and its transition cost is an affine function of E.
This statement allows transient zero paths: adding p after the transient
adds whole copies of the eventual zero cycle. Consequently for fixed r,s,
D_(r,s)(E) is affine in E on all sufficiently large multiples of p.

By (8) it is positive on an unbounded set of those E. An affine real function
with that property is positive on EVERY sufficiently large such E: its slope
is positive, or its slope is zero and its constant is positive. This is the
only extrapolation used below. It is justified by finite-state periodicity,
not by assuming that every artificial word is the window of an integer.

Choose s>=K and r so large that r-d-1>=K and r-d+1>=v3(p)+7. Apply the last
conclusion to each pair (r-j,s+j), for j=0,...,d-1. Choose one common large
E=0 modulo p beyond their finitely many thresholds. Adding their strict
inequalities gives the telescoping inequality

    f(1^(r-1) 0^E 1^s) - f(1^(r-d-1) 0^E 1^(s+d)) > 0.      (9)

The two initial one blocks end in the same state: both have passed the
transient, and their length difference d is a multiple of that one's cycle
length. Their cost difference is exactly d*alpha(q0). They then read the
identical zero block from that common state. Call its final state q_E.
The final one blocks have lengths s and s+d, both beyond any one transient;
they end in the same state and differ in cost by d*alpha(q_E). Thus terminal
costs cancel, and the left side of (9) is exactly

    d*(alpha(q0)-alpha(q_E)) <= 0,                           (10)

by (1), since q_E is reachable. This contradicts (9).

The words being telescoped in (9) need not form a single integer's orbit.
Each inequality (8) was forced by literal edges for an unbounded subsequence
of E; the separately proved affine dependence extends it to a common E.
The telescope is an algebraic identity between readout values. This
distinction is essential to the integrality warrant.

## 4. Scope, controls and finite tests

This rules out every finite additive readout on the specified length-L(n)
parity window, even when its input is computed using the exact unbounded
registers of the
[[research/models_computation/odd_normalized_binary_costs/parity_windows|register interface]].
Retaining those full registers cannot rescue this particular additive output. It does not exclude
other window lengths, positional output, nonadditive comparisons, arbitrary
paired relations, or readouts in other numeration systems.

The proof is specific to the native 3n+1 affine formulas and their ordinary
integer solutions. It makes no convergence assertion about either control.
On 3n-1 or 5n+1, weak costs with strict growing-edge payment contradict the
sum around each retained nontrivial odd cycle, whatever the encoding.

The executable probe evidence/util/families.py reconstructs 93 predecessor
families (all w of length at most four; R=12,23,40) and fifteen same-length
shift families with p in {1,2,3,5,6}. It verifies the literal affine prefixes,
unit and invariant guards, binary lengths and long zero valuation, with
largest length 158282 bits. It jumps the certified long zero segment by
division instead of spending time on repeated shifts. These finite checks
test the formulas, not the arbitrary-state argument of section 3.

Construction consequence: parity encoding did expose the long expanding blocks hidden
from binary additive costs. Its own additive reader, however, cannot reward
all one runs after a contracting prefix while also paying transfer of a one
from the initial run to an arbitrary terminal run. The missing input is
false within this complete cost class; increasing its state count is not a
repair. A repair must change the comparison or its representation.

## Verification record

The complete argument is author-recorded, without independent examination; the claim page names its Lean declaration. The exact family checks are finite calibrations and do not replace the arbitrary-state periodicity argument. No external mathematical premise is used.
