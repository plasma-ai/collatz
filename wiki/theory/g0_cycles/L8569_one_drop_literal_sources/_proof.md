---
name: theory/g0_cycles/L8569_one_drop_literal_sources/_proof
desc: "Literal one-drop product sources and their exact virtual boundary orbit."
tags: []
sources: []
created: "2026-10-28T02:15:00Z"
updated: 2026-10-28T04:37:06Z
---

# theory/g0_cycles/L8569_one_drop_literal_sources/_proof

***

The [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/conventions|source law, original members and recipe conventions]] apply throughout. Evidence filenames below are relative to [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/evidence/_index|the shared evidence owner]]. All arithmetic and probability arguments have author standing only.

Use the [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/conventions|one-drop conventions]]. For a positive exponent word of length K and sum E, put A_i=sum_(j<i)e_j and

    S=sum_(i=0)^(K-1) 3^(K-1-i)2^A_i,
    D=2^E-3^K, x0=S/D, x_(i+1)=(3x_i+1)/2^e_i.

The composition is xK=(3^K x0+S)/2^E=x0. Every state has numerator n_i odd and prime to three over D: the cyclic numerator formula has one odd summand, and the transition modulo three gives n_(i+1)=2^(-e_i)D modulo three. Hence the literal valuation of each row is exactly e_i. Positivity follows from D>0 and positive offsets. If the least period were p<K, then p divides K and repetition of the literal valuation word would make K/p divide both E and K. Coprimality of a convergent pair excludes this. The period is therefore K.

The bounds on the return offset, phase correction and height occupation are derived in the conventions page. In particular k=(alpha-3/2)K+O(1), x0(1-rho) is in [1/6,64], every state is at least 3x0/8, and the deterministic lower height b0=floor(log2(1/(16(1-rho)))) tends to infinity. The largest height is O(K) without assuming a logarithmic bound for the closing defect.

Define a virtual orbit by a_(K-1)=-1/3 and a_i=(2^e_i a_(i+1)-1)/3. Subtracting its backward recurrence from the literal recurrence gives exactly

    x_i-a_i=2^(k+A_(i,K-1))*x0/3^(K-i).

The four complete-block backward updates are v_start=(64v_end-C)/81 with C in {65,89,125,179}. Their boundary invariant is |v|<=179/17, and the finitely many partial blocks give |a_i|<64. The terminal at most three exponent-one rows have magnitude below one.

For an integer-coefficient form T=c0+sum c_i x_i, put beta=c0+sum c_i a_i. Then

    T-beta=(2^k x0/3) sum c_i/P_(i,K-1).

If T!=0 and beta=0, clear the powers of three in the last sum, obtaining T=x0*2^k*M/3^r for a nonzero integer M. Since x0 has numerator and denominator prime to six, N(T)=x0*strip23(M)>=x0. Two aligned forms with distinct norms consequently differ in norm by at least 2x0. This statement does not exclude a gap between an aligned and a nonaligned form.
