---
name: theory/models_computation/pair_trace/L10421_summable_marked_carry/_proof
desc: "The full marked recurrence has a summable carry error and vanishing excess over weighted variation."
tags: []
sources: []
created: 2026-10-28T12:30:00Z
updated: 2026-10-28T12:30:00Z
---

# theory/models_computation/pair_trace/L10421_summable_marked_carry/_proof

***

Use L10419 for the marked probabilities, eta, L, N and the exact fair transport law, and L10420 for the negative coefficient bound (10.3).

Set

    ell_n=2^(-n)sum_(length-n words w) Delta(r_w,q_w),
    H_n^*=sum_(1<=m<=3*2^n) 1/m.

Because L is nonnegative on (0,1] and L(x)<=1/x, the odd lift y=r or
r+q satisfies

    0<Delta(r,q)<=L(y/(2q))<=2q/r.

The actual root-word source bijection and positive affine carry therefore
give, for every n,

    ell_n<=6 sum_(m=2 mod 3, 1<=m<3*2^n)1/theta_n(m)
          <=6 H_n^* <=6(1+log3+n log2).              (10.4)

This is not a moving realization substituted for one divergent source.
It is the exact finite enumeration already used in L7778. Every summand
uses its own actual ordinary positive source; theta_n(m)>=m is the
positive-integer input. There is no first-repeat mask, no omitted cycle
boundary, no appeal to L6000, and no interchange of a conditionally
convergent source series.

## The complete marked recurrence closes except for one forcing

In this subsection use p=1/7 and rho=487/500. Keep all k=0,...,n at
the next step, including k=n. Define sigma_(n,-1)=0. Interpret the
term (n-k)eta_(n,k) as zero at k=n and k eta_(n,k-1) as zero at k=0. Put

    nu_(n,k)=[(n-k)eta_(n,k)+k eta_(n,k-1)]/(n+1),
    xi_(n,k)=(k+1)sigma_(n,k)-k sigma_(n,k-1).

nu has total mass zero and xi has total mass one. Let O_0 be the ideal
odd phase before the shift 1/(6q), and let B be the ideal fair split from
L10419. Set F^ideal=O_0-B=(O_0-E)/2. The full terminal measure satisfies

    eta_(n+1,k)=B nu_(n,k)+F^ideal xi_(n,k)/(n+1)+C_(n,k), (10.5)

where the literal carry measure is

    C_(n,k)=sum_(length-n w) eta_(n+1,k)(wO)
                        [delta_(alpha_O)-delta_(alpha_O^0)].

The coefficient on each shifted odd child is the COMPLETE next-level
marked difference. It includes the first-position contribution and the
last k=n boundary. No separate optional-stopping payment is used.

For a zero-mass measure N is subadditive and positively homogeneous.
The CDF of each displayed carry atom is minus its coefficient on the
actual shift interval. Thus its possible upward norm cost is at most
the negative coefficient times Delta. Formula L10420, applied to the
actual extended word wO, proves

    C_n^* := rho^(n+1) sum_(k=0)^n tau_(n+1,k)
                sum_w [-eta_(n+1,k)(wO)]_+ Delta(r_w,q_w)
       <=[(n+1)/12] gamma^(n+1) ell_n
       <=[(n+1)/2] gamma^(n+1) H_n^*.               (10.6)

In particular sum_n C_n^* is finite. This pays the actual marked carry
coefficients, with complete multiplicity, at the original exponent's
consumer weight. The repeat-cut adapter is bypassed by an uncut estimate,
not silently deleted. The conditional pre-repeat theorem L10426 is unnecessary for this payment.

The tail weights obey a second useful exact identity:

    [(n-k)/(n+1)]tau_(n+1,k)
      +[(k+1)/(n+1)]tau_(n+1,k+1)=tau_(n,k),        (10.7)

for 0<=k<n. To prove it, use tau_(n+1,k)=tau_(n,k)+p Pr(Bin(n,p)=k)
and (k+1)(1-p)Pr(Z=k+1)=(n-k)p Pr(Z=k). The boundary tails are kept.

Define the full marked norm and the remaining ideal parity forcing by

    R_n=rho^n sum_(k<n) tau_(n,k) N(eta_(n,k)),
    F_n=rho^(n+1)/(n+1) sum_(k=0)^n tau_(n+1,k) N(F^ideal xi_(n,k)).

Using the exact isometry N(B nu)=N(nu), (10.5)--(10.7) prove

    R_(n+1) <= rho R_n+F_n+C_n^*,    R_0=0.         (10.8)

Only F_n remains unpaid. A uniform bound on F_n suffices by the geometric
recurrence; a suitable discounted convolution bound suffices as well.
Neither is assumed or proved.

The ordered CDF of F^ideal xi is especially explicit. Put
chi(r,q)=(2(r mod 2)-1)xi(r,q), let C_chi be its cumulative phase mass,
and let M_chi be its total mass. Then

    P_(F^ideal xi)(x)=C_chi(2x)/2                 (0<x<1/2),
                  [M_chi-C_chi(2x-1)]/2      (1/2<=x<1).

The terminal M_chi is retained. This is the unpaid alternating parity
current, with exact conductors, rather than a translation-uniform norm.

## This norm has no unpaid all-depth excess over L7799

For zero-mass eta,

    N(eta)-N(-eta)=sum eta(alpha)L(alpha).

Also N(-eta)<=sum_w [-eta(w)]_+ L(alpha_w). Combining (10.3) with
2^(-n)sum_w L(alpha_w)<=3H_n^* yields

    E_n:=rho^n sum_k tau_(n,k)N(-eta_(n,k))
             <=(n/2)gamma^n H_n^* ->0.              (10.9)

Using d_(n,k)=N(eta)-N(-eta)-log3/2 and sum_k tau_(n,k)=np gives

    0<=R_n-rho^n V_n
         <=rho^n (n log3/14)+(n/2)gamma^n H_n^* ->0. (10.10)

The same argument gives 0<=rho^n(A_n-V_n)<=E_n. Thus boundedness of
R_n, of rho^n A_n and of the ORIGINAL rho^n V_n are equivalent. This is
a proved norm adapter, not a bound on any of the three sequences.
It does not prove a converse from boundedness of the s=1/4 positive source sum to L7799.

## Verification

Author-recorded proof, without independent verification. [[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/evidence/_index|The evidence record]] distinguishes the exact finite checks from the analytic deductions.
