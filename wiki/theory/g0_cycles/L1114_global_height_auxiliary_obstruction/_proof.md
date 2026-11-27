---
name: theory/g0_cycles/L1114_global_height_auxiliary_obstruction/_proof
desc: "Primitive decorated rational words admit no nonzero auxiliary within the global integer-window height budget, for any dyadic modulus."
tags: []
sources: []
created: 2026-10-24T00:00:00Z
updated: 2026-10-24T00:00:00Z
---

# theory/g0_cycles/L1114_global_height_auxiliary_obstruction/_proof

***

Use \(X_0=32,Y_0=27,c_0=23\) for the base word of gaps (1,2,2).
The decoration in
[[theory/g0_cycles/L1143_decorated_denominator_family/_index|L1143]]
has \(d=2r(r+1)\) blocks, length \(N=5d\) and weight \(K=3d\).
That result proves its primitivity, nonintegrality and reduced denominator
bound

\[
1<q<32^{2r+2(r+1)}=2^{20r+10}.
\]

The elementary height estimate can be explicit here. At block entrances
the transformed coordinate \(y_j=2^{\beta_j}x_j\) satisfies
\(32y_{j+1}=27y_j+23\,2^{\beta_j}\). Its positive periodic solution
is a weighted average of the forcings divided by 5, so
\(y_j\le46/5\) and \(x_j\le46/5\). The first two odd steps give
upper bounds \(143/10\) and \(439/20\); the later halving and third
odd step stay below \(439/20\). Thus every rational coordinate is
strictly below 22.

Write \(g=\gcd(D,\rho_0)\) and \(n_i=\rho_i/g=qx_i\). Then

\[
\max_i n_i<22q<2^{20r+15}.
\]

Since \(D<2^N\),

\[
B>U>(3/2)^K-1>2^{K/2}-1.
\]

For \(r\ge7\), \(K/2=3r(r+1)\ge20r+15\). Both \(n_i\)
and \(B-1\) are integers, hence \(\max_i n_i\le B-1\).
The factor \(g\) is odd. If \(M\mid c\mathbin{\cdot}\rho\), then
\(M\mid c\mathbin{\cdot}n\), whereas the global height inequality
gives \(|c\mathbin{\cdot}n|<M\). This forces the dot product to be
zero for every dyadic \(M\), proving the assertion.

At r=8, \((N,K)=(720,432)\), the integer B has 253 binary digits,
q has 162 and \(\max n_i\) has 166. These are computed from the
literal word, not treated as a substitute for the universal proof.

Word-specific height really repairs this example. Let \(M=2^{N+J}\)
with the usual compact-band depth \(J\). The word begins odd, so
\(2n_1-3n_0=q\). Choose a centered \(\alpha\) with
\(\alpha n_0\equiv M\pmod q\), put
\(\beta=(M-\alpha n_0)/q\), and use
\(c=(\alpha-3\beta,2\beta,0,\ldots,0)\).
Then \(c\mathbin{\cdot}n=M\). The exact r=8 check gives
\(\|c\|_1\max x_i<M\) but \(\|c\|_1(B-1)\ge M\).
This is a repair on that word, not a uniform construction proving q>1.
