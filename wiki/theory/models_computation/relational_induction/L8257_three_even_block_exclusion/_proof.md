---
name: theory/models_computation/relational_induction/L8257_three_even_block_exclusion/_proof
desc: "Signed-anchor pruning exhausts the three-block grammar and exact whole-value margins exclude every candidate."
created: 2026-10-28T04:55:00Z
updated: 2026-10-28T04:55:00Z
---

# theory/models_computation/relational_induction/L8257_three_even_block_exclusion/_proof

***

Words act from left to right under E(x)=x/2 on even integers and
O(x)=(3x+1)/2 on odd integers. A word with length d, k odd letters,
and carry c has affine map (3^k x+c)/2^d.

Use L8252's actual r15 full ternary guard, with

    g=287, E=171, i<=460, W>=W0=2^168,
    n=kappa W+eta, kappa=2^453/3^286, eta<-1,
    n0=W-1, T^i(n0)=3^i W/2^i-1.

The definitions of Ystar, eta and all constants are exactly those in
the retained evidence module `util/common.py`. No new ternary digit is imposed.
After deleting leading E letters and the final common O tail, any normalized
three-even-block candidate is

    P=O^a E^d O^b E^e O^c E^f,
    a,b,c,d,e,f>=1,  d+e+f<=171.

Set y=Ystar-5. Inverse arithmetic with denominator 2^i cleared gives

    q1=2^f*3^i*y+(1-2^f)*2^i,
    z1=2^c*(q1/3^c)-2^i,
    q2=2^e*z1+2^i,
    z2=2^b*(q2/3^b)-2^i,
    q3=2^d*z2+2^i,
    amax=min(v3(q3),g+i-c-b).

The c and b ranges are respectively 1..min(v3(q1),g+i) and
1..min(v3(q2),g+i-c). Each valuation cap is the exact remaining
valuation of the full progression's difference. For a paying candidate,
j=amax+b+c-i>0. Maximal a minimizes the slope and the full-carry lower
bound, so checking it excludes all smaller a when the check succeeds.

For e_total=d+e+f, the tested lower bound is

    alpha=2^(e_total+j)/3^j,
    h>=alpha W-2^e_total,
    alpha>kappa and (alpha-kappa)*W0-2^e_total-eta>0.        (6)

The enumeration is reduced by exact signed-anchor cases, not a beam.
Let kf=v3(2^f-1).

* If i<=kf, enumerate the complete q1 range directly.
* If i>kf, c<=kf and the first integer anchor is
  u1=2^c*(1-2^f)/3^c-1. Put k2=v3(2^e*u1+1).
  For kf<i<=c+k2 enumerate the complete q2 range directly.
* Otherwise b<=k2 and u2=2^b*(2^e*u1+1)/3^b-1 is still an integer
  anchor. Put k3=v3(2^d*u2+1). Since total odd count must exceed i,
  the remaining i must satisfy i<=c+b+k3. Enumerate that entire interval.

These cases are exhaustive: before the variable's initial factor 3^i
is consumed, an admissible odd inverse must divide the integer anchor.
The three alternatives partition the stage at which this restriction can
first cease to apply. All exponents, actual full ternary residues, and
the original whole-value price are retained.

The retained `util/three_blocks.py` traversal examines 649172,416657,85585 tuples in
the three cases (1151414 total). There are 347516 with amax>=1 and
j>0. All satisfy (6); the minimum slope is

    alpha=8192/2187,
    (i,a,d,b,e,c,f)=(1,1,1,4,1,3,4).

The script fails if a possible payer appears or the expected exact totals
change. As a separate pruning calibration, the completely unpruned box
0<=i<=460, e_total<=18 gives exactly the same full set of 300 eligible
tuples. This calibration supports the implementation; the signed-anchor
argument supplies exhaustiveness of the large traversal.

**Standing.** Author-recorded computational exclusion of this complete
three-block class, including finite price intervals. With L8253 it excludes
at most three even blocks. It is not a decision of the entire <=918-letter
box, a deeper-guard exclusion, or a convergence obstruction.

**Remaining link.** The displayed repair fails on its exact domain. A fourth
block is not promised to succeed, and an expanding census is not a proof
of coverage. A complete finite decision needs an exact state quotient or
lower-bound certificate for arbitrary remaining interleaving.
