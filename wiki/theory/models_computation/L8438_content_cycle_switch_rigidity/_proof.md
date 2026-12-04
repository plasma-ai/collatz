---
name: theory/models_computation/L8438_content_cycle_switch_rigidity/_proof
desc: "A changed-type closed native chart schedule needs enough distinct slope contents; repeating a small content set cannot evade the quantitative rigidity bound."
tags: []
sources: []
created: 2026-10-28T12:19:00Z
updated: 2026-10-28T12:19:00Z
---

# theory/models_computation/L8438_content_cycle_switch_rigidity/_proof

[[theory/models_computation/L8438_content_cycle_switch_rigidity/_index|claim]]

## Native chart calculus

Let P={1,5,7,10,17,25,37,55,82,41,61,91,136,68,34}.
A chart is F(x)=-a_o+rho(x+a_i), with a_i,a_o in P and rho>0.
A transport satisfies the full affine identity T_V F_old=F_new T_U on
actual native unit words, of types (n,k) and (m,h). A point switch compares
two charts at the same actual integer pair (x,z). Both total clocks and
the physical source/output periods return. No independently lifted residue
is a source row, and no chart is required at an interior transport row.

The slope relation is rho_new/rho_old=2^(n-m)3^(h-k).
With switch orientation J=rho_new/rho_old, the
[[theory/models_computation/L8437_guarded_coincidence_clock_balance/_index|closed clock ledger]]
gives dN=sum u and dK=-sum v. Its slope proof applies unchanged to separate
input/output anchors. Prime-to-six content cancels separately.

For unit integer rows 1<=x,z<=M and permitted positive anchor magnitudes,
let old anchors be (a_i,a_o) and new anchors (b_i,b_o). Then

    J = (z+b_o)(x+a_i) / ((z+a_o)(x+b_i)),
    |log J| <= |a_o-b_o|/(z+1) + |a_i-b_i|/(x+1)
             <= 270/(min(x,z)+1).

This follows by integrating the derivative of log(t+a)-log(t+b).
For equal anchors the difference is an integral between x and z, giving the
sharper 135/(min(x,z)+1) bound. The four integer factors also give

    |v_2(J)| <= 2 log_2(M+136),
    |v_3(J)| <= 2 log_3(M+136).

If J=1, equal slopes and equality at the actual x imply equal affine maps.
If J is smooth and nonidentity, put

    lambda(L) = min{|u log 2 + v log 3|:
                    (u,v) != (0,0), |u|,|v|<=L}.

Then lambda(2 log_2(M+136)) <= 270/(min(x,z)+1).
The conclusion needs only J smooth; the two chart contents may be equal and
nontrivial. It is therefore stronger than a claim restricted to two smooth
charts.

No external transcendence estimate is consumed.

The total-switch bound holds conditional on the closed native
schedule and a switch-row floor Z:

    (dN,dK) != (0,0) implies
    lambda(2 S log_2(M+136)) <= 270 S/(Z+1).

All S counted here are nonidentity switches, not merely those whose two
charts happen to be individually smooth.

The evidence helper `util/rigidity_bounds.py` replaces decimal logarithms by exact rational
intervals. It uses

    log n = 2 sum_(j>=0) t^(2j+1)/(2j+1),  t=(n-1)/(n+1),

and bounds the tail after 220 terms by
2*t^441/[441*(1-t^2)]. Continued-fraction coefficients are accepted only when
the entire rational interval has one integer part. Dropping the u constraint
in lambda gives a conservative lower bound from the last convergent with
q<=L. To justify that bound, expand (p,q) in the unimodular basis of consecutive
convergents. If 0<q<q_(n+1), any nonzero coefficient of the latter forces
opposite coefficient signs; the corresponding two approximation errors then
have the same sign. The error is at least that of the preceding convergent.
Multiples of the preceding convergent also have at least its error.

For the following switch bounds assume Z=V=2^71. If both cycles
are nonterminal, the hypothesis follows conditionally from every positive
integer below V reaching 1. That external computation is not established or rerun here.
For M<=2^k, integer k>=71, the conservative exponent cap is 2S(k+1).

| Bound | Exact certified first value not excluded by that necessary inequality |
| --- | ---: |
| k for a single smooth nonidentity switch | 2320141129648463227 |
| S at k=100 | 88527978 |
| S at k=1000 | 40334565 |
| S at k=1000000 | 1040328 |

Failure of this necessary test excludes a switch/schedule. Passing it supplies
none. For a nonterminal cycle with all rows at least V, the native product gives
0<N log 2-K log 3=sum_odd log(1+1/(3x))<K/(3V). In each consecutive
convergent denominator interval q_j<=K<q_(j+1), the certified best
approximation error is a lower bound for |N log 2-K log 3|. An interval
is excluded when that lower bound exceeds (q_(j+1)-1)/(3V). Testing every
interval up to the first surviving necessary bound gives

    K >= 65470613321,    N >= 103768467014.

The convergent 103768467013/65470613321 lies below log_2(3); exact rounding
adds one to the N bound obtained by rounding the convergent downward. These are lower bounds, not attainable cycle types.

## Distinct contents control the total type change

Let C be the number of distinct prime-to-six slope contents used by a closed
schedule. Transports preserve content. Hence its sequence of switches is a
closed walk on those C content values, even though its physical source/output
states need not coincide when a content repeats.

Decompose this content walk into simple directed cycles by removing a segment
whenever its endpoint content first repeats. Each removed cycle has length
l<=C. Its switch-content product is one, so its jump product is smooth:

    product_cycle J = 2^U 3^V,
    |U|, |V| <= 2l log_2(M+136),
    |log(product_cycle J)| <= 270l/(Z+1).

If the total schedule changes type, at least one removed content cycle has
(U,V)!=(0,0). Therefore

    lambda(2 C log_2(M+136)) <= 270 C/(Z+1).                 (C)

This is an algebraic decomposition of contributions,
not a construction of physical sub-schedules. It never joins independently
chosen source rows. Conversely, if (C) fails, every simple content cycle has
zero 2- and 3-adic contribution and the total schedule preserves type,
regardless of its number of switches or source windings.

For numerator contents dividing the source determinant D_X,

    C <= #{d : d divides D_X, d<=M+136} <= tau(D_X).

The first bound uses c=core_6(z+a_o)/core_6(x+a_i)<=M+136.
Thus at the three k values in the table, a high-output type change requires
at least 88527978, 40334565, or 1040328 **distinct contents**, respectively.
A prime determinant has at most two contents and cannot be repaired by
arbitrarily repeating switches at those scales. More generally the same holds
whenever the displayed divisor count falls below the relevant threshold.
This is a restriction on a type-changing surgery, not an exclusion of that
source cycle: the equal-type branch remains.

The decomposition controls are in `util/content_cycles.py` of the evidence. A nine-edge content walk
on four values decomposes into loops of lengths 3,4,2 and jump products
1,1,3/2; their product and all content cancellations are exact. Repeating the
actual q=5 calibration 37 times still has one content and decomposes into
37 one-edge contributions 8/3, each of credit -1. Those offset-five rows do not satisfy the high ordinary-unit switch hypothesis. The checker reconstructs its eight determinant divisors. The abstract four-content example
tests the decomposition only; it is not asserted to be a native schedule.


## Scope and verification

[[research/models_computation/finite_binary_carry_surgery/negative_template_returns/guarded_coincidences/evidence/_index|exact re-runnable evidence]] reconstructs the rational intervals and all finite
thresholds. At rational rows of common denominator d, valuation bounds must
charge log(d(M+136)); the ordinary-integer bound is not imported unchanged.
At positive offset q the anchor and log constants scale by q. At multiplier
five the clock prime and logarithm change. None of these estimates supplies
a smaller closed output or excludes a source cycle by itself.
