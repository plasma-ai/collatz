---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/arithmetic_surplus
desc: |
  Arithmetic specialization of the three-phase determinant: cofinal local
  lower bounds, nonresonant defects, and the unresolved all-prime cubic link.
tags: []
sources: []
created: 2026-10-26T06:44:00Z
updated: 2026-10-26T16:47:02Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/arithmetic_surplus

***

The single tape g=1, d_j=1+ceil(j/3) has an irrational compatible bank by
[[theory/g1_tower/L3335_three_phase_mixed_grid_supplier/_index|L3335's different mixed-grid construction]], at author standing. Thus its positive
integer exclusion is supplied. The original-family L1467 primitive margin
and the all-prime surplus studied here remain open. The implication directions are

    L527 => special-tape exclusion <= compatible-seed irrationality <= L1467.

Neither implication between the formal L1467 supplier and L527 is established.
The all-H1 selection gap in the
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/three_phase_hankel|whole-target three-phase sketch]]
is separate. No strictly weaker keystone standing is asserted.

## End-to-end argument

Use the [common moment and bank conventions](../../../../theory/g1_tower/three_phase_arithmetic/moments.md)
with d=1, eta=1, q=3/2. Write

    D_n=q^{-dn(n-1)}W_n(q,-3^d M),
    E_n=sum_{i<n}phi(2i),
    A_n=2^{E_n+d n(n-1)}W_n(3/2,-3^d M),
    C_n=content(A_n), P_n=A_n/C_n.

All C_n are positive on the orders n=7b used below.

1. One integer realizer has M=rho in Q_2, where rho is the compatible
   initial-bank seed. [[theory/g1_tower/L1464_three_phase_hankel_valuation/_index|L1464 supplies this interface and exact nonvanishing at rho]]
   for n=7b, including the stated shifted range. This is a held author result.
2. Set V_n=v_2(P_n(rho)) and H_n=bit_length(||P_n||_1). If M is
   the same positive integer at every order, the nonzero integer P_n(M)
   satisfies 2^{V_n}<=M^{deg P_n}||P_n||_1. Thus unbounded
   (V_n-H_n)/deg(P_n) excludes that M. This implication is proved.
3. [[theory/g1_tower/L1466_three_phase_norm_estimate_gap/_index|L1466 cancels the dyadic coefficient content and bounds the archimedean norm]].
   A cofinal odd-content rate greater than (2/9)log2(3)-247/882 gives
   positive cubic primitive margin. This is a sufficient comparison, not a
   necessary condition on every possible supplier.
4. [[theory/g1_tower/L1465_three_phase_hankel_content/_index|L1465 supplies q-power and cyclotomic lower divisors]],
   whose specialized logarithmic rate is below the sufficient rate. The
   arithmetic lower divisors below strengthen it locally.
5. **[GAP 1]** Prove the all-prime cofinal surplus inequality (U) below,
   or another sufficient primitive-margin estimate. It is unknown.
   [[theory/g1_tower/L1467_three_phase_primitive_margin/_index|L1467 retains the open actual-margin supplier]].

The norm estimate before taking a limit has a remainder o(n^3), so the
comparison applies on any chosen cofinal subsequence. Under (U), orders of
degree zero cannot persist: a nonzero primitive constant has zero margin.
For the positive-degree orders, deg(P_n)<=n, so a positive cubic margin
makes the quotient in step 2 unbounded.

## First surplus and separation of its sources

Let C_X denote the odd content before the bank substitution X=-3M,
with powers of 2 cleared. The exact full finite generic gcds are those
in L1465; the specialized results are

| n | C_X | C_M/C_X | C_M / specialized full finite generic gcd |
|---|---|---|---|
| 7 | 3^19 | 3 | 3 |
| 14 | 3^132 5^4 | 3^4 | 3^4 5 |
| 21 | 3^417 5^18 19^4 | 3^4 | 3^4 5^6 |

The [exact content and control evidence](../../../../theory/g1_tower/three_phase_arithmetic/L3052_nonresonant_content_exceptions/evidence/_index.md)
recomputes the entire coefficient gcd, not a list of selected primes.
For f(X)=sum c_k X^k, the p-content change under X=-a^d M is exactly

    min_k(v_p(c_k)+dk v_p(a))-min_k v_p(c_k).

It is zero for p not dividing a, and between zero and
d deg(f)v_p(a) otherwise. Thus the bank substitution itself supplies only
O(n) at a=3. The q=3/2 specialization is a distinct effect and is not
bounded above by this observation.

## Resonant local divisor and factorial gain

For p>=5, let m=ord_p(a/2), H=3m, epsilon=(-1)^(m+1), and suppose
2^H=epsilon mod p. Put

    s=min(v_p(a^m-2^m),v_p(2^H-epsilon)),
    O=#{i<n: floor(i/H) is odd},
    R(n,H)=2 sum_{i<n}floor(i/(2H))+max(0,2O-n).

[[theory/g1_tower/three_phase_arithmetic/L3050_resonant_content_bound/_index|L3050 proves a compatible coefficientwise difference filtration]].
Its elementary consequence is v_p(content W_n)>=s R(n,H). Its factorial
refinement gives

    v_p(content W_n)>=(s+1/(p-1))n^2/(2H)-O_{p,H,s}(n log(n+1)).

The proof works for both offset signs and multiplier 5 as well. At a=3,
p=5, H=6, s=1, R(14,6)=4 and R(21,6)=18 explain exactly the
first two 5-surpluses. The cofinal consequence is

    liminf_n v_5(content W_n)/n^2>=5/48.

This proves a quadratic lower rate. It proves no upper rate for the true
content. A sharper finite formula suggested by local data is

    v_5(content W_n)>=sum_{j>=0} R(n,6*5^j).                 (MS5)

At n=126 its right side is 1344, while evaluations at X=7,8 give orders
1344,1346. These are upper bounds on coefficient content, not a proof of
(MS5). The exact formula remains open; its leading lower rate is the one
proved in L3050. The evidence for that claim retains this finite test.

## Nonresonance does not eliminate arithmetic surplus

[[theory/g1_tower/three_phase_arithmetic/L3052_nonresonant_content_exceptions/_index|L3052 gives exact counterexamples to nonresonant equality with the generic cyclotomic order]]:

| n | p | m | generic Phi_m order | specialized p-content |
|---|---|---|---|---|
| 35 | 211 | 5 | 5 | 7 |
| 49 | 29 | 7 | 7 | 8 |

The matching generic upper certificates use auxiliary local evaluations;
the specialized content is computed coefficientwise. At 211 the particular
Fourier packet loses two modes, yielding a monic degree-28 annihilator
and the divisor 211^{max(0,n-28)}. At 29 every zero-order mode remains.

[[theory/g1_tower/three_phase_arithmetic/L3051_nonresonant_fourier_defects/_index|L3051 classifies the zero-order particular defects when m>=4 and gcd(m,3)=1]].
It solves three cyclic Fourier recurrences with two interior sources each.
A zero persists on a whole interval, and a defect at a=3 requires

    p | gcd(3^m-2^m,F((-1)^(m+1)2^m)),

for the explicit degree-36 polynomial F on that claim. This is a necessary
support condition for missing modes only. It is not a support theorem for
all surplus; p=29 is the counterexample to that extension.

The first-confluent finite matrices at p=29 have ranks 48,48,50 for
n=48,49,50. At n=49 only the residue q_0=16 among the six primitive
seventh roots has the defect. This locates the extra power in a finite
leading minor, beyond a census of infinite zero-order supports. A uniform
arithmetic theory must retain n, the selected residue root, and higher jets.

## Combine divisors prime by prime

Write the proved L1465 divisor as

    G_n=3^{Q_n} product_{m>=1} Phi_m(3,2)^{e_m(n)}.

If b_p(n) is any warranted local lower bound, combine it as

    T_n=G_n product_p p^{max(0,b_p(n)-v_p(G_n))}.

This gives T_n|odd(C_n). It takes a maximum at each prime, rather than
multiplying overlapping divisors. For p>=5 and m=ord_p(3/2), LTE gives

    v_p(G_n)=v_p(3^m-2^m)e_m(n)+sum_{j>=1}e_{mp^j}(n).

For example Phi_2(3,2)=5 and Phi_10(3,2)=55 overlap at 5. The local
bounds from L3050 and L3051 may be used here, with their exact domains.
They have no established sufficient cubic rate after summation over primes.

## Exact cofinal gap and failed upper argument

Set L=log2(3), beta=23/600 and

    C=(zeta(2,2/3)+pi^2/6)/(81pi^2),
    delta=(2/9)L-247/882-(beta+C)L
         =0.00207597484697131... >0.

The generic lower rate is 0.07009256272825..., and the sufficient rate
is 0.07216853757522... . The open sufficient statement is

    there exists epsilon>0 such that, for arbitrarily large n in 7Z_{>0},
    log2(odd(C_n)/G_n)>=(delta+epsilon)n^3.                  (U)

Neither (U) nor its negation is proved. Finite surplus, sparse observed
resonances, and a negative lower estimate do not show that the actual
primitive margin is bounded above. Such a refutation would require all
of the following missing inputs: uniform upper bounds on every specialized
content factor, cofinal upper control of the generic factors, and a cubic
lower bound on the actual archimedean coefficient norm. None follows from
the exact finite tests. No un-rederived exponential-gcd theorem is used
as a premise.

The strongest tested repair is to analyze the arithmetic of confluent
finite minors, beginning with the formal-X defect at (n,p)=(49,29), and
then obtain a primewise valuation estimate whose logarithmic sum reaches
(U). A separate support estimate for the degree-36 exponential gcd may
organize the zero-order contribution, but cannot replace the higher-jet
step. These are precise open links, not a claim that larger determinants
alone would decide the target.

## Controls and one integer

The formal sign identity preserves contents for 3x+1 and 3x-1. At a=5,
n=21 the odd X-content is 3^65 5^417 7^12 13^4, and the bank
substitution adds 5^4. The actual 5x+1 chart still requires y=1 mod3.
Content alone therefore supplies no orbit exclusion: a nonzero evaluation
at the compatible seed and a sufficient height comparison remain necessary.

The root control 9(M_original-7)/4096 vanishes at original seed 7.
That is L1451's original-seed coordinate, not L1464's initial-bank M.
No argument here uses that vanishing polynomial as a nonzero certificate.
The determinant argument retains L1464's exact nonvanishing at rho.
There is one formal bank variable throughout, and a putative integer
realizer uses one positive integer M at every order. Real convergence
bounds coefficients only; it is never identified with the dyadic sum.
