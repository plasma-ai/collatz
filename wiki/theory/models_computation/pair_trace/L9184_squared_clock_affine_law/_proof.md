---
name: theory/models_computation/pair_trace/L9184_squared_clock_affine_law/_proof
desc: "Complete argument and precise scope for L9184."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/models_computation/pair_trace/L9184_squared_clock_affine_law/_proof

***

This is the principal repair of the proposed backward-law test.
Use the odd map S(x)=(3x+1)/2^a, a=v2(3x+1), on positive odd integers.
For k odd steps with exponents a_1,...,a_k, put s=sum a_i and
c=3^k/2^s. Each inverse word retains its full conductor and its actual
source. Its squared clock is 9^k/4^s.

The accelerated inverse operator is exactly

    (P_2 f)(x) = sum_(a>=1, 2^a x=1 mod3)
                   (9/4^a) f((2^a x-1)/3).           (3.1)

For positive odd x, every successful inverse step gives a positive odd
integer; no fractional or signed source is admitted. The complete guard
for k steps is the corresponding congruence modulo 3^k.

Haar integration of one guarded branch contributes a factor 1/3. Hence
the mean of P_2 is one, and the corresponding affine random maps

    z -> (3z+1)/2^a

have probabilities

    p_a = 3/4^a,        a>=1.                         (3.2)

These probabilities sum to one. They are Geom(4/3), not Geom(2).
Tao's source law uses 2^(-a); it corresponds to a different clock weight.
Criticality of the squared operator does not identify those two laws.

Let nu_k be the law modulo q=3^k of the usual chronological affine offset

    F_k = sum_(j=1)^k 3^(k-j) 2^(-(a_j+...+a_k)),

with iid (3.2). Then for every positive odd integer x,

    sum_(S^k(y)=x, y positive odd) c_k(y)^2
       = q nu_k(x mod q).                            (3.3)

Indeed an inverse word has probability 3^k/4^s, its guard is exactly
F_k=x mod 3^k, and multiplying by 3^k gives its original squared clock.
The guard is also obtained recursively from (3.1). Thus (3.3) is an exact
identity on actual positive integers, not an equidistribution estimate.
At k=1 the three densities are 0, 3/5, 12/5. At k=2 the probability
numerators over denominator 1365 are

    (0,64,256,0,205,16,0,4,820).

For comparison the Geom(2) numerators over 63 are

    (0,8,16,0,11,4,0,2,22).

### A proved obstruction to importing fine-scale mixing

The input entropy in (3.2) is

    h = (4/3) log 4 - log 3 < log 3.

The strict inequality has the integer certificate 4^4 < 3^6. Since the
residue is a function of k independent inputs, H(nu_k)<=kh. The laws
are projectively consistent: reducing nu_k modulo 3^(k-1) gives nu_(k-1).
Set

    d_k = sum_(r mod3^k)
             |nu_k(r) - nu_(k-1)(r mod3^(k-1))/3|.

For any probability triple p, writing d=sum_i|p_i-1/3|,

    D(p || uniform) <= 3 sum_i(p_i-1/3)^2
                     <= (3/2)d^2 <= 2d.

The first inequality uses log u<=u-1; the next uses the equal positive
and negative variation totals; d<=4/3 gives the last. Apply this in each
coarse cell. Entropy increments then give

    k(log3-h) <= k log3-H(nu_k) <= 2 sum_(j=1)^k d_j.

Therefore limsup d_k >= (log3-h)/2 > 0. In particular d_k does not tend
to zero. An adjacent-digit vanishing assumption is false for this squared
law. No Fourier-decay impossibility
beyond this stated fine-scale assertion is claimed.

**First test.** At k=10 the numerical d_k values are 0.178251 for the
Geom(2) law and 0.795186 for the critical squared law. Their largest
primitive Fourier magnitudes are respectively 0.0382783 and 0.377888.
The exact mod-9 laws above and the mean-one calculation are checked with
rationals; these larger-depth values are binary64 diagnostics.

The comparison with Tao concerns the explicitly different Geom(2) law. No external mixing theorem is imported.


## Verification and scope

This argument is author-recorded. The [[research/spine_potential/reachable_pair_potential/trace_laws/evidence/_index|shared evidence recomputes the exact finite witnesses and labels floating diagnostics]]. Neither an asymptotic positive-head estimate nor independent verification is claimed.
