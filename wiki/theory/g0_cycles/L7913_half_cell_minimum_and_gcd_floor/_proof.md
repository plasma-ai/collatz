---
name: theory/g0_cycles/L7913_half_cell_minimum_and_gcd_floor/_proof
desc: "Fixed half-word cells, a joint minimum bound and an explicitly conditional reduced-period floor."
tags: []
sources: []
created: 2026-10-27T18:45:00Z
updated: 2026-10-27T18:45:00Z
---

# theory/g0_cycles/L7913_half_cell_minimum_and_gcd_floor/_proof

***

For a positive t-word v the cyclic recurrence gives y_0=d*rho(v)/D.
Every rotated numerator is positive. If y_0 is integral, forward recurrence
gives only dyadic denominators, whereas rotated cyclic reconstruction gives
only denominators dividing odd D. Thus every y_i is integral. The equations
2^v_i*y_(i+1)=3y_i+d make each y_i odd, so all v_i are exact valuations.
The divisibility condition is equivalent to D/gcd(d,D) dividing rho(v).

For a fixed source alpha, set q_next-q_i=v_i-alpha_i and subtract min q.
The target numerator is N(q)=2^q_0*rho(v), giving the same set of words.
This set identity has no implication that a source cannot steer a construction.
A fixed target set {0,1} admits the source-dependent rule F(s_i)=i.
Here alpha, q coordinates, bounds and correction objectives all depend on the
source. The source-to-target implication remains unproved.

Multiplying the positive unit equations gives

    2^a/3^t = product_(i<t)(1+1/(3x_i))
             <= (1+1/(3x_min))^t.

For a (2t,2a) cycle take the square root of the corresponding inequality.
Both cases yield x_min<=B(t,a). For an integer b>0 the exact test is

    B(t,a)<=b  iff  (3b+1)^t<=2^a*b^t.

The evidence obtains the least such b by integer bisection. For each odd
3<=t<=401 use the smallest a with 2^a>3^t; larger a decreases B. All 200
admitted cells have ceil(B)<=27114, with maximum at (253,401). Every odd
3<=x<=27113 reaches a smaller odd value (13556 starts, at most 66 odd steps).
A unit cycle in the stated slope range cannot contain 1, whose exponent is 2.
Its minimum would therefore contradict that finite descent. No convergence
claim beyond these checked starts is used for this conclusion.

For the separate conditional floor, let m divide gcd(K,n), k=K/m, b=n/m.
Under H(V), V=2^68, every value of a nontrivial unit cycle is greater than V,
so with epsilon=log2(1+1/(3V)),

    0<n-K*log2(3)<K*epsilon,
    n-K*log2(3)=m*(b-k*log2(3))>=m*delta(k),
    delta(k)=ceil(k*log2(3))-k*log2(3).

L46's T6 propagation and T7 dead inequalities certify delta(k)>k*epsilon
for every k<R*=72057431991. These inequalities contradict the preceding
upper bound, hence K/m>=R*. Take m=gcd(K,n). For an even-even source one
can take m=2, obtaining K>=144114863982. R* is odd and survives the finite
test, so an odd-half-period restriction does not eliminate it. This proves
no infinite exclusion beyond that floor. Any comparison with L4 must retain
its separate convergence and Hercher program-reliance premises.
