---
name: research/g0_cycles/affine_reconstruction
desc: >-
  Affine reconstruction of positive rational cycles is equivalent to denominator
  divisibility. Explicit primitive rational cycles defeat block descent at a
  fixed slope and maximum descent at every slope and period. The integer-only
  supplier remains equivalent to the open cycle target.
tags: []
sources: []
created: 2026-10-25T00:50:00Z
updated: 2026-10-25T00:51:36Z
---

# research/g0_cycles/affine_reconstruction

[[research/g0_cycles/_index|..]]

[[research/g0_cycles/affine_reconstruction/evidence/_index|evidence/]]: Exact affine loops, complete lower-block targets and a finite ranking of all smaller-maximum rational states.

***

This is an author-recorded research argument with complete algebraic deductions
and exact finite reductions at their stated scopes. It examines arbitrary
translations as a repair of
[[research/g0_cycles/synchronous_mixing/_index|the cyclic-module obstruction to
synchronous mixing]]. It does not prove
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526, the exclusion of
nontrivial positive integer cycles]], or change any claim's standing.

## Exact reachability

Let e be a positive exponent word of length K, total A, with

    D = 2^A - 3^K > 0,
    rho(e) = sum_(0<=i<K) 3^(K-1-i) 2^(e_0+...+e_(i-1)),
    G_e = gcd(D,rho(e)), q_e = D/G_e.

The odd states x_i have common reduced denominator q_e, prime to six, and
satisfy 2^e_i x_(i+1)=3x_i+1. This follows directly by composing the affine
branches and rotating the word. The recurrence also proves that the numerator
of every reduced odd state is odd. Thus an integral target really has the
prescribed exact valuations.

For two rational numbers x=n/q and z=m/r in lowest terms with q,r positive
and prime to six, the following conditions are equivalent:

1. z=a*x+b for a,b in Z[1/6].
2. r divides q.
3. z=a*x+b for some integers a,b.

Necessity follows prime by prime. At any prime p dividing r, a and b are
p-integral, so v_p(z)>=min(v_p(x),0)>=-v_p(q). For sufficiency choose a
solving a*n=m*(q/r) modulo q, possible because gcd(n,q)=1, and set
b=(m*(q/r)-a*n)/q. This also handles q=1. The same necessity holds for
an affine combination of any number of phases sharing denominator q.
More generally, coefficients whose denominators are coprime to the target's
conductor satisfy the same valuation argument. This is a statement about
these coefficient classes; it does not cover nonlinear or integer-conditioned
division rules.

Consequently, for two words e,v in the same cell (K,A), unrestricted
transported affine reconstruction with admissible periodic translations exists
exactly when

    q_v | q_e, equivalently G_e | rho(v).                       (A)

The necessity is already true at a single phase. For a constructive converse,
choose an integer a solving

    a*(rho(e)/G_e) = rho(v)/G_e  (mod D/G_e),

and put d_0=(rho(v)-a*rho(e))/D, an integer. Define

    E_i=sum_(j<i)e_j, V_i=sum_(j<i)v_j,
    w_i=a*2^(E_i-V_i),
    z_i=w_i*x_i+d_i,
    2^v_i d_(i+1)-3d_i=1-w_i.                                  (B)

All w_i,d_i are dyadic. Starting from z_0=rho(v)/D, equation (B) makes z
the literal v-orbit. Since E_K=V_K and both orbits close, w_K=w_0 and
d_K=d_0: the entire coefficient loop is periodic. The target is positive
by its word formula. If the source is integral, z belongs to Z[1/2], while
its reduced denominator divides the odd number D; hence z is integral.
The same argument for arbitrary admissible affine mixtures gives no larger
reachability set than (A). Arbitrary periodic translations have removed the
extra cyclic-module obstruction, leaving precisely the closure gcd.

The explicit use of source integrality is the intersection of the affine
coefficient ring with the target's odd-denominator rational orbit. A rational
or 2-adic source alone does not supply this intersection.

## The mod-7 obstruction is repaired

For

    e=(1,1,1,1,2,3,1,3), v=(1,1,1,1,1,1,1,6),
    D=1631, rho(e)=8833, rho(v)=6305,

G_e=1, so (A) admits the one-block target. One exact reconstruction is

    a=310,
    w=(310,310,310,310,310,620,2480,2480),
    d=(-1675,-2667,-4155,-6387,-9735,-14757,-22445,-34907).

Every equation (B) holds. This repairs the earlier synchronous mod-7 failure;
that earlier failure must not be used against affine translations. Similarly,
(1,2,2) maps to (1,1,3) with w=(3,3,6), d=(-10,-16,-25). These examples
are literal diagnostics, not a fresh universal proof of the one/two-block
base cases. The whole-target sketch below retains the explicitly qualified calibration.

## A primitive three-block obstruction survives all translations

Take

    e_*=(3,2,1,1,1,1,4,1,1), (K,A)=(9,15),
    D=13085, rho(e_*)=125785, G=5, q=2617.

Its odd states, with denominator 2617, have numerators

    (25157,9761,7975,13271,21215,33131,51005,9727,15899).

The unique letter 4 makes the word primitive. It has three odd/even blocks,
minimum 7975/2617>3 and A<2K. Thus the obstruction is not caused by allowing
small positive states absent from a nontrivial integer cycle. It is still a
rational cycle, not an integer counterexample.

No same-cell target with fewer than three primitive blocks has rho divisible
by five. Here is an analytic explanation of the direct one/two-block part.
Modulo five, 2/3=-1. Rotate a word with two blocks so one exceptional
exponent is last and the other is at r-1. Then

    rho/3^(K-1) = sum_(i<r)(-1)^i + 2^b sum_(r<=i<K)(-1)^i  (mod 5),

where b is the first excess exponent. If K is odd, exactly one of the two
alternating sums is one and the other is zero. The result is 1 or 2^b,
never zero. A one-block word gives the same conclusion directly. This holds
for every odd K, not just K=9.

A target of primitive length p in the cell (9,15) has repetition count
dividing gcd(9,15)=3. The only additional shorter possibility has (p,a)=(3,5),
repeated three times. Its primitive conductor is 5 and its one/two-block
numerator is nonzero modulo 5. The repeating factor is D/5=2617, also nonzero
modulo 5, so it does not restore cancellation. Thus every target of lower
primitive block count fails (A).

The checker independently enumerates all 3003 words in this cell. Exactly
195 have lower primitive block count: 9 one-block, 180 two-block, and six
repeated presentations of the two primitive three-letter necklaces. All
195 have nonzero rho modulo five. Counting only the first 189 would miss the
primitive-period issue.

## Arbitrary repetition does not restore a lower-block target at this slope

Repetition leaves q unchanged. Any target of the same slope A/K=5/3 has
(K,A)=(3t,5t) for some positive integer t. Suppose it has at most two
primitive blocks and reduced denominator dividing q=2617. Work with its
primitive word; its t is still a positive integer.

Every positive odd state is n/q for an integer n>=1, hence x>=1/q.
For a run of r odd shortcut steps beginning at x>0, write y_0=x and
y_(j+1)=(3y_j+1)/2. Then y_j+1=(3/2)^j(x+1), and

    product_(j<r)(1+1/(3y_j))
       = (x+1-(2/3)^r)/x < 1+1/x <= q+1.                     (C)

Partition the odd states of the cycle into its m shortcut odd/even blocks.
The final odd step in a block precedes the even steps; (C) concerns its
input and therefore applies to that entire block. Multiplying the block
bounds and using the exact cycle product gives

    (32/27)^t = 2^A/3^K
       = product_i(1+1/(3x_i)) < (q+1)^m <= 2618^2.            (D)

Exact integers satisfy 32^93>2618^2*27^93. Thus t<=92. This is an elementary
bound on this fixed rational fixture and these two block counts, not a new
per-m reduction proposed as a proof of L526.

For each 1<=t<=92, put K=3t and B=2t. Up to rotation, a one-block word
has numerator

    rho_1=3^K-2^K.

Splitting the numerator sum into its two geometric sums shows that every
two-block word has odd-run lengths r,K-r and excess even counts s,B-s,
with 1<=r<K, 1<=s<B, and numerator

    rho_2=3^(K-r)(3^r-2^r) + 2^(r+s)(3^(K-r)-2^(K-r)).       (E)

The target denominator divides q exactly when

    (2^(5t)-3^(3t)) | q*rho_j.

The exact check tests all 92 one-block cases and all 1,561,562 oriented
two-block cases; none satisfies this divisibility. It compares (E) against
the direct word formula throughout t<=4. Equations (C)-(E) and the complete
integer remainder prove that no lower-block target of slope 5/3 exists for
e_* at any repeated presentation. Finite affine chains preserve denominator
divisibility and cannot evade this conclusion when their final target has
that slope, regardless of intermediate block counts, maxima or slopes.

## Changing the rank works once, then changing the slope cannot help it

The word e_* does admit a smaller-maximum target:

    c=(1,2,1,2,2,1,2,2,2),
    numerators=(10339,16817,13267,21209,16561,13075,20921,16345,12913),
    q=2617.

This primitive binary word has minimum 10339/2617>3 and maximum
21209/2617<51005/2617. Condition (A) holds. An exact affine loop uses a=1235
and

    w=(1235,4940,4940,4940,2470,1235,1235,4940,2470),
    d=(-11868,-18419,-15049,-25043,-20017,-15630,-24062,-18355,-15001).

Its block count increases from three to six, so this is specifically a
maximum-rank repair. It cannot be described as block descent.

For c itself there is no smaller nontrivial positive target of denominator
dividing 2617, at any slope, any period or any number of blocks. This follows
from a complete finite functional graph, not a cutoff on period.

Represent every such rational odd state as n/2617. Having maximum less than
21209/2617 is exactly the finite vertex condition

    V={1,3,5,...,21207},  |V|=10604.

The literal successor is f(n)=(3n+2617)/2^v2(3n+2617). The checker constructs
an integer rank on all V, with rank(2617)=0, rank(n)=1 for edges exiting V,
and rank(n)=rank(f(n))+1 for every remaining n other than 2617. It verifies
every edge and all 10,604 vertices; its largest rank is 144. The only cycle
left in this graph is 2617->2617, the trivial rational value 1. Therefore
there is no smaller nontrivial target, including a target with denominator
one, a different period, or a different exponent total. A repeated source or
a finite chain of admissible affine combinations still has final denominator
dividing 2617, so neither evades this result.

This is stronger than binary-word rigidity for positive mixtures: translations,
signed coefficients and changes of clock are all permitted by the stated
denominator-preserving target class. It remains a failure of the all-rational
supplier. It does not refute an operation that uses full source integrality
in a way outside this coefficient class.

## Controls and exact consequence for L526

The checker literally retains the positive 3x-1 cycles through 5 and 17,
the negative 3x+1 cycles through -1,-5,-17, the trivial positive 3x+1 cycle,
and the 5x+1 cycles (13,33,83), (17,43,27). For multiplier p and forcing b,
the affine correction becomes 2^v d_next-p*d=b*(1-w). The two 5x+1 controls
are admitted in both directions using integer coefficients. The ring Z[1/6]
is not automatically admissible for a general multiplier-five target whose
conductor may be divisible by three. No theorem here excludes the controls; the
small-block base and positive multiplier-three domain are indispensable in
the intended contradiction.

On an actual nontrivial positive integer source, q=1. A well-founded descent
to a literal positive nontrivial integer cycle with smaller maximum, or to a
smaller primitive block count using the qualified base, would prove L526.
Its uniform supply is still target-equivalent, not a weaker keystone. The
new exact affine solver is a concrete tool for that equivalent form, but its
reachability criterion at q=1 requires the desired target already to be
integral. It does not produce one. The all-rational supplier proposed to
make that task easier is false at the two stated ranks.

Post-mortem: allowing arbitrary translations was a real repair of the extra
mod-7 cyclic component. It then exposed a genuine closure-gcd restriction.
Repetition cannot reach the calibrated base for e_* at the preserved slope.
Changing rank reaches c, and the complete bounded graph closes the proposed
changing-slope maximum repair at c. Further coefficient searches within this
affine class cannot alter either existence result. An integer-conditioned
operation outside the class, or a different arithmetic certificate, remains
possible; no concrete closing construction of the former is held. Changing-height reconstruction and additive norm selection have separate
interfaces; the present obstruction supplies neither their needed constructions
nor a refutation of them.

## Whole-target argument and exact gaps

The target is that every positive periodic point of the shortcut map
T(n)=n/2 for even n and T(n)=(3n+1)/2 for odd n is 1 or 2.

1. A hypothetical nontrivial positive integer cycle has a primitive accelerated
   word e, length K, total A, positive conductor D=2^A-3^K, and states
   x_i=rho_i/D with full D|rho_i. Each x_i is an odd integer at least 3.
   Multiplication of the recurrence gives 2^A=product_i(3+1/x_i)<4^K,
   hence A<2K. Its primitive odd/even block count is m=#{i:e_i>1}.
   Primitivity need not imply gcd(K,A)=1.

2. For a least-block contradiction, retain
   [[theory/g0_cycles/L1136_unit_offset_pair_supplier/_calibration|the complete
   one/two-block U calibration]], conditional on the explicitly imported
   L328/Rhin inequality Lambda>log(2)/(360 K^(133/10)). This includes an
   unbounded-tail argument and its finite remainder. On an integer source,
   the calibrated nonzero U certificate has absolute odd part both an integer
   and less than one, a contradiction. Thus the least-block countercycle has
   m>=3 on that qualified input. **[GAP 1: the present affine operation alone
   does not reprove that universal calibration.]** The diagnostic examples
   below are not a replacement for the qualified input.

3. The exact reachability argument below solves fixed-source, fixed-target
   affine reconstruction. Its integrality consumer uses one integer source:
   the literal target's denominator is both supported on {2,3} and prime to
   six, so it is one. The target word guarantees positivity and exact
   valuations. Preserving A/K<2 prevents a repetition of the trivial word.

4. **[GAP 2: construct a smaller-block literal target on every hypothetical
   integer countercycle.]** With item 2, this would contradict the least
   primitive block count and prove L526 uniformly in m. The rational-word
   extension is false at the explicit three-block word below, even after
   arbitrary repetition and finite affine chains with the same final slope.
   On the integer domain the supplier remains equivalent to L526: L526 makes
   its premise empty, and the supplier yields the least-block contradiction.
   The exact congruence solver is the proposed tool, but at source denominator
   one its criterion already requires an integral target. No strictly weaker
   keystone or independent referee confirmation is claimed.

5. **[GAP 3: construct a smaller-maximum nontrivial literal integer target.]**
   This alternative would contradict the least largest odd state without a
   small-block premise, and is likewise equivalent to L526. Its rational
   extension fails at the second word below at every possible slope and
   period, by a complete finite graph. The constant target 1 does not suffice
   because nontriviality is necessary for this contradiction.

Each gap has its exact boundary stated. The rational failures decide the two
proposed stronger suppliers, not their integer-only forms. Those forms remain
open, and no closing continuation of this affine descent is constructed.

## Executable evidence and verification scope

Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/affine_reconstruction/evidence/main.py
```

The [entry point](evidence/main.py) uses exact integer and Fraction arithmetic,
the shared Checker and evidence parser. All required words and coefficients
are embedded in the script. Default and `--quick` both run the full check:
the displayed affine loops and controls; all 3003 words of the (9,15) cell,
including all 195 targets with fewer primitive blocks; all 92 one-block and
1,561,562 oriented two-block cases after the exact tail bound; and every
vertex and edge of the 10,604-vertex terminal graph. The run normally takes
a few seconds and well below 2 GiB. It writes no files, reads no success cache,
and fails nonzero under ordinary or optimized Python.

The infinite scope of the same-slope obstruction uses the written bound
(C)-(E). The arbitrary-period and arbitrary-slope maximum obstruction uses
the written reduction to all odd numerators below 21209, not a period cutoff.
The general reachability criterion rests on the exposed valuation argument
and congruence construction. No independent verification, formal proof or
whole-target solution is claimed. The small-block source qualification is
retained only in the corresponding conditional whole-target implication;
none of the rational obstructions uses it.
