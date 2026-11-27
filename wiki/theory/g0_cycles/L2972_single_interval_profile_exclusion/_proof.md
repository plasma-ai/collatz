---
name: theory/g0_cycles/L2972_single_interval_profile_exclusion/_proof
desc: "A gap-free coprime depth-one single-interval profile cannot be an ordinary positive unit cycle below the stated minimum-height bound."
tags: []
sources: []
created: 2026-10-28T04:00:00Z
updated: 2026-10-28T04:00:00Z
---

# theory/g0_cycles/L2972_single_interval_profile_exclusion/_proof

***

**Verification record.** Complete author-recorded argument with exact author evidence; no independent tier is claimed.

The conclusion is explicitly conditional on the displayed bound on m. L2921 motivates that premise at its own qualified author standing; this claim does not independently verify it.

Let theta^K=2. The complete actual-label phase identity of [[theory/g0_cycles/L2968_full_phase_algebra_cofactors/_index|L2968]] gives G=F/(theta^A-3), F=sum theta^(KB_t-At), with coefficient 2^(B_t-ceil(At/K))x_t at residue -At mod K. If labels are ordinary, G is dyadic integral. With C=2(theta-1)/theta, the geometric sum and the interval telescope give CF=1-theta^(-a)+theta^(-b-1). Thus P=theta^(b+1)CF=1-theta^(b+1-a)+theta^(b+1), and P=2 theta^b(theta-1)(theta^A-3)G. Taking norms yields |Norm G|=N/(2^(K+b)D). Since D is odd, ordinary labels imply D divides N. All basis indices and actual labels are retained.

Define gap-free totals by A=ceil(K log_2 3) and the absence of integers
0<l<K,b with 0<b log2-l log3<A log2-K log3. Such totals are exact
one-sided records, and gcd(A,K)=1. Put s=A-K and let I=[a,b] be a nonempty
interval in {1,...,K-1}. Its exponent word is positive if and only if b<s.
Indeed the residue step is r -> r+s mod K. A nonwrapping step has baseline
exponent one and a wrapping step exponent two. If b<s, every entrance into
I wraps and pays the one-unit defect. If b>=s, the residue
r'=max(a,s) belongs to I while its nonwrapping predecessor r'-s is below a;
that step has exponent zero. This also proves the criterion without a search.

For a valid interval set v=b+1-a and u=b+1<=s. Then

    P=1-theta^v+theta^u,    0<v<u<K.

It is nonzero because X^K-2 is Eisenstein and P has degree less than K.
Writing theta_j=2^(1/K) exp(2 pi i j/K), orthogonality and AM-GM give

    N^(2/K) <= (1/K)sum_j |P(theta_j)|^2
             =1+2^(2v/K)+2^(2u/K),  N=|Norm P|.

For gap-free K>5, comparison with the record (A,K)=(8,5) gives A/K<8/5.
Consequently the right side is less than 1+2*2^(6/5)<28/5; the last
inequality follows from (23/10)^5>64. An ordinary unit cycle also has
D=S/m and S>=3^(K-1).

The only global quantitative premise used is the precise minimum bound
H=(2^18433/3)K^(17/3) from
[[theory/g0_cycles/L2921_uniform_sector_cycle_minimum/_index|L2921]],
at its current author-recorded standing and source qualifications. No
unrefereed source is added as a new premise. Here the theorem is stated
explicitly conditional on m<H, so it does not independently certify that
input or bound either the maximum or K. It yields

    D>3^K/(2^18433 K^(17/3)).

For K>=65536, (45/28)^(3K)>2^110598 K^34: use (45/28)^3>4 and
2K>110598+34 log_2 K. For 2^r<=K<2^(r+1), r>=16, the latter follows
from 2^(r+1)>110598+34(r+1), preserved by induction. Hence N<D,
contradicting D|N.

For K<65536, exact comparison of powers exhausts 35 gap-free records,
including (2,1) and ending at (75235,47468). For every record K>5 the
replay verifies 5^K D^2>28^K, so the same contradiction needs no height
premise there. The four nonempty interval exceptions have (K,N,D)
(3,9,5), (5,3,13), (5,35,13), (5,37,13); none has D|N. This completes the assertion at its stated conditional scope. The finite reduction and actual inputs
are part of the retained evidence; it is not a numerical extrapolation.

The [[research/g0_cycles/cyclic_lag_minors/selected_contexts/evidence/_index|portable driver]] reconstructs the stated finite inputs, native controls and clearing costs from the tree.
