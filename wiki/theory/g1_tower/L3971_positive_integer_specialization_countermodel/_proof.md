---
name: theory/g1_tower/L3971_positive_integer_specialization_countermodel/_proof
desc: "A positive rational-coefficient series with quadratic valuations and a rational two-adic special value."
tags: []
sources: []
created: 2026-10-28T19:06:50Z
updated: 2026-10-28T19:06:50Z
---

# theory/g1_tower/L3971_positive_integer_specialization_countermodel/_proof

***

[[theory/g1_tower/L3971_positive_integer_specialization_countermodel/_index|Claim and exact scope]].

There is a constructive positive-integer countermodel even if a proposed
shortcut retains quadratic 2-valuations, denominators supported at 3,
positive real coefficients, strong real curvature and coefficient-ratio
height O(n). This is an abstract series counterexample, **not a Collatz
word or an integer H1 orbit**.

Let S_0=2^10-1. Inductively, assuming v2(1+S_(n-1))=10n^2, put

    u_n=(1+S_(n-1))/2^(10n^2), delta_n=10(2n+1),
    m_n=2^(delta_n+1).

Choose the unique odd representative 0<r_n<m_n satisfying

    r_n = (2^delta_n-u_n) 3^(8n^2) mod m_n,

and put c_n=r_n+m_n, g_n=c_n 2^(10n^2)/3^(8n^2),
S_n=S_(n-1)+g_n. The rational congruence is well-defined since all
denominators are odd. The c_n are positive odd integers with
m_n<c_n<2m_n. Directly,

    g_n>0, v2(g_n)=10n^2,
    v2(1+S_n)=10(n+1)^2.

Thus the 2-adic sum G(1)=S_0+sum g_n equals -1, and the source
X=-G(1) is the positive integer 1. On the real side the same series is
positive and convergent. Indeed g_n lies between t_n and 2t_n, where

    t_n=2^(10(n+1)^2+1)/3^(8n^2).

Writing q=2^10/3^8 gives, for n>=2,

    g_(n-1)g_(n+1)/g_n^2 < 4q^2
      =4194304/43046721 < 1/4.

The coefficient logarithmic heights are quadratic, and the height of
g_(n+1)/g_n is O(n): the exponent differences and the bit lengths of
c_n,c_(n+1) are O(n). For completeness, put H(Z)=sum_(n>=1)g_n Z^n. Its strictly convex
valuation sequence gives v2([Z^(e k)]H^e)=10e k^2. In a nonzero polynomial
P(Z,H) of positive H-degree take the largest H-degree e and, within it,
the largest Z-degree J. A polynomial of H-degree zero is already nonzero.
At degree e k+J, another term of H-degree e has larger valuation by at
least 10(2k+1), before allowing the fixed coefficient valuation spread W.
For 1<=i<e, its power-series factor has valuation at least
10(e k-m)^2/i, where m is the Z-degree of P; this exceeds 10e k^2+W
for sufficiently large k. Thus even after its polynomial coefficient
is included it cannot cancel the leading term.
The constant-in-H part has no such coefficient once e k>m.
Thus that coefficient has a unique least-valuation term. H and G=S_0+H
are transcendental as formal functions over Q(Z).
Nevertheless that function has the specified rational special value.
The two real and 2-adic sums must not be identified.

The induction proves the infinite countermodel; the evidence also checks
16 stages with exact arithmetic. Its freely chosen c_n do **not** satisfy the
actual two-exponential, finite-binary-defect source identity. That exact
arithmetic restriction is a possible source of a successful theorem; it
cannot be replaced by the listed coarse estimates. This counterexample
does not refute such a source-specific theorem.
