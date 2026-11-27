---
name: theory/g0_cycles/L8627_frozen_prefix_cone_families/_proof
desc: "Frozen ordinary left prefixes exclude cone exits in four initial-reset classes and an unbounded internal-reset family."
created: 2026-10-29T07:15:00Z
updated: 2026-10-29T07:15:00Z
---

# theory/g0_cycles/L8627_frozen_prefix_cone_families/_proof

***

Use the definitions and eight-class entry formula of
[[theory/g0_cycles/L8626_initial_paired_high_resets/_index|L8626]]. No later left choice can change the actual right
input fixed at this cut. If a left path stops before a required prefix,
its shorter path is included in the bounds below.

## Internal reset family

Let d=12+8r and set L=(2^d-101)/17 at phases (B,B).
The two native rows (1,1),(1,2) give negative carries
M_1=(7*2^d+143)/17 and M_2=(19*2^(d-1)+103)/17,
with phases (O1,O1) and (O2,T), respectively. Any continuation
past the next two left rows must have left 22 from phase O2. At the
entry after the seed rows, therefore

    X=161+288k, k>=0,
    Y=(2^(d-1)*(17X-19)-103)/17,
    V=17Y+103=2^d W,
    W=1359+2448k=-1 mod16.

The initial source X is 71+128k. These are actual ordinary positive
inputs; later left choices cannot change the already fixed right input.
All earlier-left termination is harmless for the claimed length bound.

Under a pure R2 edge the right shifted value satisfies V'=3V/2^b.
At phase q, that pure edge is native exactly when v2(V)>b. The initial
right phase is T, with repeating division increments 2,1,1,2.

- d=6n: after 4n-1 pure rows, v2(V)=2 at O2. The next native
  exponent is at least three, forbidden by the grammar.
- d=6n+2: after 4n pure rows, v2(V)=2 at T, with the same exclusion.
- d=6n+4: after 4n+2 pure rows, v2(V)=1 at O1. The only possible
  grammar row is the short-block two, giving the shifted value
  V_new=(3^(4n+3)*W+63)/2=2 mod8. The new phase is T and its next native exponent is one, forbidden.
  Here 3^(4n+3)=11 mod16 and W=-1 mod16 supply the exact sign of
  the cancellation; an unspecified odd residual would not suffice.

Thus the maximal accepted tail lengths are bounded by the displayed right-word lengths,
for every possible left continuation. A path that stops on the left
earlier has smaller length. The alternative branches do not extend them.

Cone control is uniform as well. From O2 the least possible left prefix
division sums are attained by 22112211...: at length 4n+r they are
6n+(0,2,4,5)[r]. Compare these four values with the forced right word,
including its possible final short block: debt stays at least d-1.
The total number T of accepted rows from the original seed is at most d.
The positive-seed composition gives

    M_T/2^e < sigma_s(alpha) <= (3/2)^T-1
            <= (3/2)^d-1 < 2^(d-1) <= 2^e.

The strict last inequality holds for d>=12. The same bounds hold on
every prefix. Hence no branch in this whole family exits M<4^e.



## Four initial classes

Write V=17Y+h_q=2^e(17X-C). The admissible parameters are
(q,C,p,e)=(T,1,{O1,O2},4+8r), (T,4,{O1,O2},10+8r),
(O1,2,{B,T},7+8r), and (B,7,{O1,O2},7+8r), r>=0.
Only instances supplied by an actual positive crossing seed are claimed.

For a positive ordinary left input, a surviving phase O2 starts with
22, so X=1 mod32. A phase O1 starts with either 22 or 122; the
corresponding residues are 1 mod32 and 43 mod64. If the left stops
before this prefix is supplied, its path is already shorter. The
following exclusions use these actual cylinders, not independent prime
choices. Prior ordinary seed congruences can only restrict them further.

Let W=17X-C. In the entry identity, a pure right R2 row divides the shifted
value by 2^b and multiplies it by three. Its exact admissibility
condition is v2(V)>b. At phase O1 with v2(V)=1, the only possible
row is the short-block two, sending 2w to (3w+63)/2. At B it
sends 2w to (3w+105)/2. A resulting shifted value of valuation one
or two at T forbids the next required two.

### q'=T,C=4, all parameters

Here W is odd and e is even. A pure right run from T can stop in
three ways according to e modulo six. For e=0 or 2 mod6 it stops
with valuation two at O2 or T, forcing a forbidden exponent >=3.
For e=4 mod6 it stops at O1 with valuation one. The two left
prefixes give W=13 or 7 mod16. After the pure run the odd parts
are 5 or 15 mod16. The first forbids a native short-block two;
the second permits it but gives a new valuation one at T. Thus all
left branches stop. The accepted tail has at most (2e+1)/3 rows.

### q'=T,C=1, all parameters

On the left-22 cylinder, W=16Z with Z odd. After the two left
twos, write X=1+32z; the left value is 1+18z and Z=1+34z.
If the next full left block is R0,R1,R2, respectively, then

    z=0 mod16, 13 mod32, 11 mod64,
    Z=1,11,7 mod16.

The right precision is N=e+4. If N=0 or 2 mod6, its pure run
already stops at a forced two of valuation two. If N=4 mod6,
the odd part at O1 is 9Z=9,3,15 mod16. Respectively the native
short-block two fails, or it leaves valuation two, or valuation one
at T. All three leave the grammar.

On the alternative left-122 cylinder, W=2Z with Z=13 mod16 and
N=e+1 odd. For N=1 or 5 mod6 the pure run ends at a forced
two with valuation one. For N=3 mod6 it ends at B; the odd part
is 3Z=7 mod16, which forbids the native short-block two there.

Consequently every left continuation stops. For e>=12, its accepted
tail has at most 2e/3+3 rows; the e=4 cases are complete finite
components of sizes 11 and 8.

### q'=O1,C=2, all parameters

Here W is odd and e is odd. The right pure increments are 1,2,2,1.
For e=3 or 5 mod6, the run ends with valuation two at a forced
two. For e=1 mod6 it ends at O1 with valuation one. If the left
takes a one, X=3 mod4, so W=1 mod4 and the right short-block two
is not native. If the left takes a two, X=1 mod8, so W=7 mod8;
the right short-block two leaves valuation one at T. This covers
both initial left phases B and T. Only one left row is needed.

### q'=B,C=7, all parameters

The left-22 cylinder gives W=2Z with Z=5 mod16; the left-122
cylinder gives W=4Z with the same Z modulo 16. The right starts
at B. Its precision N=e+1 is even in the first case, and N=e+2
is odd in the second.

- N=0 or 4 mod6 ends at a forced two with valuation two.
- N=2 mod6 ends at O1 with odd part 3Z=15 mod16. Its short
  block leaves valuation one at T.
- N=3 or 5 mod6 ends at a forced two with valuation one.
- N=1 mod6 ends at B with odd part Z=5 mod16. Its short block
  leaves valuation two at T.

This exhausts the residue cases. For e>=15 the total accepted rows
including the seed crossing are at most e. The e=7 cases are complete finite components in the evidence.

### Why these length exclusions imply the cone bound

For each of the four families, compare the least left prefix sums
with the stated right pure word and its at most one extra short-block
row. Debt stays at least e-1. Outside the listed finite small cases,
the total number T of rows from the positive seed is at most e.
Hence M/2^d_current < (3/2)^T-1 < 2^(e-1) <=2^d_current.
The strict middle inequality follows from 2*(3/4)^e<1.
If the left stops before completing a frozen prefix, the right is still
in its forced initial pure segment: at the larger parameter values its
initial precision exceeds the division cost of these at most six rows.
The same minimum-prefix comparison applies; the small parameters have
the complete finite components specified above. All prefixes obey the
bounds. Thus these are uniform cone
exclusions, not just proofs that some later row is forbidden.

These four families are proved at author standing. The other
three table entries (C=1,4 at O1 and C=7 at O2) remain open
uniformly. The T,C=2 family is addressed by [[theory/g0_cycles/L8629_first_left_one_interfaces/_index|the first-left-one interfaces]].

## Evidence and sign input

The checker `internal_family.py` replays 847 ordinary lifts with
d=12 through 972. `crossing_resets.py` and `initial_classes.py`
exhaust the stated small components without filtering cone exits;
`cylinder_checks.py` checks the frozen residue domains by literal
ordinary arithmetic. The inequalities use positive unit forcing and
the positive seed contribution in the suffix formula. A signed or
different-multiplier system must recompute these constants and signs.
