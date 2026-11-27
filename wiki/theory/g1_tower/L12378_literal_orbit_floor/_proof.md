---
name: theory/g1_tower/L12378_literal_orbit_floor/_proof
desc: Integral orbit floors and diagonal zero-row bounds for literal contacts.
tags: []
sources: []
created: 2026-10-29T15:06:18Z
updated: 2026-10-29T15:06:18Z
---

# theory/g1_tower/L12378_literal_orbit_floor/_proof

***

All source prefixes below are finite and complete; F is used only to the
order required by the displayed expressions. Dividing the complete even
block and then applying the next odd step gives

    u0=C,  2u_(k+1)=3(u_k+c_k),
    C+F_k(w)=w^k u_k,  F_k=sum_(j<k)c_j z^j.

The second identity follows by induction from the first. For m>=n the
same recurrence gives

    2psi_(m+1)-3psi_m=3 sum_i q_i c_(m-i)=3[QF]_m.

The lower coefficients are already removed by R=[QF]_<n. This proves
exactly the stated equivalence of contact and the geometric moment window.
Also

    CQ(w)+R(w)=sum_(i=0..n)q_i w^i(C+F_(n-i)(w))
               =w^n psi_n.

The i=n term uses F_0=0 and includes the full boundary term. Multiplying
by 3^n proves the integral value identity. Contact gives
2^(N-n)psi_N=3^(N-n)psi_n. Every u_(N-i) is divisible by
2^E'_(N-n), since the even counts are nondecreasing. Taking binary
valuations proves the floor. The remaining inequalities use the triangle
inequality and the fact that a nonzero integer of valuation v has absolute
value at least 2^v. This is an integer consumer, not an impossibility
result for a hypothetical H1-specific contradiction.

For a zero window, x'_a is odd and the next ell steps are all odd. Their
exact shortcut formula implies 2^ell divides x'_a+1, so
ell<=log2(x'_a+1). The distinct positive odd-state bound in
[[theory/g1_tower/L12372_literal_root_triple_content/_index|L12372's finite
real-prefix estimate]] gives

    C+F_a(w)<=(8x0/3)(a+1)^(1/6),
    x'_a+1=(3/2)^a 2^(-E'_a)(C+F_a(w)).

This proves the zero-window estimate, including a=0. An identically zero
row m in the Q coefficient matrix consists of c_(m-n),...,c_m, so take
ell=n+1 and a=m-n. In the indicated band a<=n-1. Dropping -E'_a and
using monotonicity gives

    n+1<=theta(n-1)+c0+log2(n)/6.

Rearrange to obtain the stated necessary condition. Its left side grows
linearly with positive coefficient, while its logarithmic right side
grows sublinearly. The fixed-source eventual conclusion follows.

This excludes only zero rows in the specified diagonal band. It neither
proves independence of the nonzero rows nor excludes later zero rows at
fixed grade n. Counting rows alone consequently cannot guarantee rank at
least two once N>=2n, but dependencies among nonzero rows may do so.
The real bound uses positivity and theta<1 for multiplier three. It is
not asserted for the signed or multiplier-five controls.

The finite checker verifies 303 zero windows before repeated odd states
on nine specified sources, using the exact sixth-power version of the
inequality. It also checks the moment identity and floor on complete
contact bases and all retained boundary selections. These tests confirm
the identities; the argument above carries the quantifiers.
