---
name: theory/models_computation/relational_induction/L8271_guarded_center_copy/_proof
desc: "The exact center valuation and affine commutation give each integral native copy; positivity remains a guard."
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/models_computation/relational_induction/L8271_guarded_center_copy/_proof

***

Use T(x)=x/2 for even x and T(x)=(3x+1)/2 for odd x.
The chronological word V=OOOOEOOOEEE has affine data

    A=3^7, D=2^11, C=17*(A-D).

Thus V(x)+17=(A/D)(x+17). The full native word of
[[theory/models_computation/relational_induction/L8261_unpaid_return_direct_merger/_index|L8261]]
starts OOE V^r and its next block B starts E. In particular xr is
even. Since x0=(9n+5)/8,

    x0+17=(9n+141)/8=2^(11r)*(xr+17)/3^(7r).

The integer xr+17 is odd and 3 is odd. Hence v2(x0+17)=11r.
This proves integrality of every m_j in the statement.

For ell=ceil(j/11), affine commutation gives

    V^(r-ell)(m_j)
      = (V^(r-ell)(x0)+17)/2^j-17
      = 2^(11ell-j)*(xr+17)/3^(7ell)-17.

The integer V^(r-ell)(x0)+17 has binary valuation 11ell, so this
endpoint is integral. For a positive integer start, integrality of the
formal endpoint of a Collatz word forces the whole word to be native:
reduce its numerator modulo 2 to determine the first letter, divide
that valid first step, and repeat for the remaining word. Equivalently,
the word has one residue class modulo 2 to its length. Thus, when
m_j>0, all displayed letters are actual trajectory steps. Positivity
of the intermediate values then follows from the positive Collatz map.

Finally,

    m_j=(9/2^(j+3))*n+141/2^(j+3)-17.

For j>=1 its coefficient is at most 9/16 and its constant is
negative. Therefore m_j<n. Positivity is not inferred from this upper
bound: it remains the stated additional guard.

The map g_j(x)=(x+17)/2^j-17 commutes with V but is not itself a
trajectory step. Neither that commutation nor the cheaper integer start
implies a merger. For example, for the 3x-1 map the analogous center
is +17. The positive pair

    x=17+7*2^22=29360145,
    m=17+7*2^21=14680081

has native source word V^2, native helper word V, and 0<m<x.
After the copied V block it retains the half-center relation. The
source enters the cycle through 17, of length 11; the helper reaches
1 at clock 168. Their actual paths are disjoint, as the retained
finite replay checks. This control prevents promoting the copy lemma
to a convergence or co-orbit assertion.
