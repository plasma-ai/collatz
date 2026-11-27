---
name: theory/g1_tower/L3870_complete_path_valuation_ledger/_proof
desc: Full argument and exact limitations of L3870.
tags: []
sources: []
created: 2026-10-28T07:00:00Z
updated: 2026-10-28T07:00:00Z
---

# theory/g1_tower/L3870_complete_path_valuation_ledger/_proof

***

All logarithms are base two. For a nonzero integer, out removes all factors of 2 and q from its absolute value. In every zero relation divide the full gcd, let H be the maximum absolute coordinate, and put R=H/product out(coordinate), Phi=log2 R.

Here is the exact repair. It applies to same-sign toll groups; arbitrary
mixtures of signed tolls are outside its positivity argument.

Let q be an odd prime. Write a complete row as

    t_0 + sigma*sum_i t_i = z,
    t_i=2^b_i*q^p_i*A_i>0,  0=b_1<...<b_m<K,
    t_0 odd, z=2^K*v with v odd, sigma in {+1,-1}.

Assume the original row has no common outside-{2,q} factor; divide that
factor first otherwise, keeping the resulting coefficients. All its
source subtotals are positive for either sign. Put C_i=out(t_i),
C_0=out(t_0), Z=out(z), a_*=min(v_q(t_0),v_q(t_i)), and
E_0=v_q(z)-a_*.

For an edge A -> B=A union G, use

    s_A=t_0+sigma*sum_(i in A)t_i,
    U_A=out(s_A), C_G=out(sum_(i in G)t_i),
    g_e=gcd(U_A,C_G),
    a_A=v_q(s_A), a_G=v_q(sum_G t_i), a_B=v_q(s_B),
    e_e=a_B-min(a_A,a_G)>=0.

The complete edge gcd is

    2^b_A * q^min(a_A,a_G) * g_e,

where b_A is the least omitted binary clock, or K at the full set.
This follows from the unique least binary clock and the ordinary gcd;
no assumption about distinct q phases is needed. Therefore

    sigma=+1:
      H_e=2^(b_B-b_A)*q^e_e*U_B/g_e,
      R_e=2^(b_B-b_A)*q^e_e*g_e^2/(U_A*C_G);

    sigma=-1:
      H_e=q^(a_A-min(a_A,a_G))*U_A/g_e,
      R_e=q^(a_A-min(a_A,a_G))*g_e^2/(U_B*C_G).

Here R is exactly maximum primitive coordinate divided by the product
of all primitive outside parts, the same norm on both sides. Negative
tolls in y=x-1 stay negative; they do not become positive tolls.

Let E_path=sum_e e_e. Define F_+ as the product of (U_A/g_e)(C_G/g_e)
and F_- as the product of (U_B/g_e)(C_G/g_e). Exact telescoping gives

    product R_e = 2^K*q^E_path/F_+                  (positive toll),
    product R_e = q^(a_empty-a_full+E_path)/F_-     (negative toll).

After subtracting from the original row norm, BOTH signs give

    D_path = sum_(interior states A) log2 U_A
             +sum_e [log2 C_G - sum_(i in G)log2 C_i]
             -2 sum_e log2 g_e
             +log2(q)*(E_0-E_path).                       (A)

The two forms of F cancel the initial or final outside bank respectively.
Equation (A) is exact, not an estimate. Positive paths still have S>=K;
the negative height formula does not justify that same assertion.

For a group G with first f and last l, let r_l=v_q(t_l) and
eta_G=max(0,v_q(sum_G t_i)-r_l). Positivity gives

    C_G*q^eta_G >= 2^(b_l-b_f)*C_l.                    (B)

Indeed the left hand side is the stripped group sum multiplied by the
explicit excess q power, and the last positive summand supplies the
right hand side. Combining (A), (B), and the complete row clock spacing
gives the corrected general PPLB

    D_path >= sum_(interior A)log2 U_A - 2 sum_e log2 g_e
              +sum_G sum_(i in G except last(G)) [k_i-log2 out(A_i)]
              +log2(q)*(E_0-E_path-sum_G eta_G).          (C)

For strictly decreasing normalized toll phases with the source phase
above them, all the extra terms vanish and the original strict-class
PPLB follows. The correction can have either sign; it cannot be erased.
This is a lower bound, not a construction with small D_path.

The unrestricted the uncharged sequential identity identity also has a direct counterexample. For
depths (2,2,5,5), gaps (1,6,1), one integer realization has rows

    (u,v,D,k,A) = (1217871,1370105,2,3,1),
                 (1370105,6021,2,11,63),
                 (6021,22861,5,6,1).

All outside gcds are one. Its uncorrected sequential factor is
out(1370105)*out(6021)=305533415, but exactly

    2^D_seq = 305533415/3.

The middle edge has one extra ternary valuation. The later unit toll
removes the terminal excess, so E_0=0 and E_path=1. The factor 1/3
cannot be recovered from the outside gcds. This identifies the missing
arithmetic term without claiming it supplies a favorable H1 estimate.

**Verification.** This is an author proof of [[theory/g1_tower/L3870_complete_path_valuation_ledger/_index|the stated claim]]. The [[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/paid_prefix_forms/carry_consumers/valuation_coupling/evidence/_index|exact finite evidence]] tests its formulas and counterexamples; it does not prove an H1 supplier. No external theorem is a premise of the algebraic calculation.
