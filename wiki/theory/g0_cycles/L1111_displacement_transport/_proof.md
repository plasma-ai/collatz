---
name: theory/g0_cycles/L1111_displacement_transport/_proof
desc: "Shortcut steps transport bounded return displacements exactly, so the zero displacement fibre is the depth-J survivor set of a parity descent."
tags: []
sources: []
created: 2026-10-24T00:00:00Z
updated: 2026-12-09T08:21:53Z
---

# theory/g0_cycles/L1111_displacement_transport/_proof

***

Write \(p_i(a)\) for the parity of \(T^i(a)\), and call the first \(N\)
parities of \(a\) its window. Put
\(U=2^{N-K}(3^K-2^K)/D\), so that \(B=\lfloor U\rfloor+1>U\).

**Window invariance and band.** Every word of weight \(K\) has
\(\rho\le2^{N-K}(3^K-2^K)=DU\). Hence for \(1\le b<B\) whose window has
weight \(K\),

\[
1\le T^N(b)=\frac{3^Kb+\rho}{2^N}\le\frac{3^K(B-1)+DU}{2^N}<B ,
\]

since \(DU<DB+3^K\). L1148 gives \(|\delta(b)|\le R<2^J\).

**Forward transport.** Let \(a\in S\). The window of \(T(a)\) has weight
\(K-p_0(a)+p_N(a)\). If \(T(a)\in S\), then \(p_N(a)=p_0(a)\), that is
\(T^N(a)\equiv a\pmod 2\), so \(\delta(a)\) is even. Conversely, if
\(\delta(a)\) is even, the window of \(T(a)\) has weight \(K\). Its
states \(T(a),\ldots,T^N(a)\) are states of \(a\) and lie in \([1,B)\).
Its last state \(T^N(T(a))\) lies in \([1,B)\) by window invariance
applied to \(T(a)\). So \(T(a)\in S\). Since \(a\) and \(a+\delta\) have
the same parity,
\(T(a+\delta)-T(a)=3^{a\bmod2}\delta/2\).

**Backward transport.** The preimages of \(b\) are \(2b\), and
\((2b-1)/3\) when \(b\equiv2\pmod3\); the latter is odd and lies in
\([1,b)\). A preimage \(p\) has window \(p\bmod2\) followed by the first
\(N-1\) parities of \(b\). Its weight is \(K\) exactly when
\(p_{N-1}(b)=0\) for \(p=2b\), and when \(p_{N-1}(b)=1\) for
\(p=(2b-1)/3\). Its states are \(p\) and states of \(b\). The only new
height condition is \(2b<B\) in the first case; in the second, \(p<b\).

**Injectivity and survival.** Two distinct points with the same image are
the two preimages above. Their windows have weights differing by one, so
at most one lies in \(S\). Induction on the forward rule gives
\(\delta(T^ia)=3^{k_i}\delta(a)/2^i\), where \(k_i\) counts the odd
parities among the first \(i\). It also shows that
\(a,\ldots,T^m(a)\in S\) iff \(2^m\mid\delta(a)\). For \(m=J\), the band
forces \(\delta(a)=0\). Conversely, if \(T^N(a)=a\) with \(K\) odd
parities among \(N\), then \(a=\rho(w)/D\le U<B\). The same bound holds
for every point of the orbit, and every rotation of \(w\) has weight
\(K\), so the whole orbit lies in \(S\).

All intermediate memberships are required. At \((N,K)=(8,5)\),
\(B=130,J=3\), the start 18 has \(T^8(18)=20\) and
\(18\to9\to14\to7\). Both 18 and 7 belong to \(S\), while 14 does
not. Thus \(a,T^J(a)\in S\) alone does not imply zero displacement.

**Word criterion.** Let \(\hat w\) be \(w\) followed by
\(w_0\cdots w_{J-1}\), and let \(r\) be its residue modulo \(2^{N+J}\).
Suppose \(1\le r<B\). Then the window of \(r\) has weight \(K\), and its
parities \(N,\ldots,N+J-1\) repeat its first \(J\). So
\(T^N(r)\equiv r\pmod{2^J}\), and the band gives \(T^N(r)=r\), whence
\(r=\rho(w)/D\). Conversely, if \(x=\rho(w)/D\) is an integer, then
\(1\le x\le U\). Its parity sequence is \(w\) repeated. Since

\[
U\le2^N\big((3/2)^K-1\big)<2^N(R+1)\le2^{N+J},
\]

its residue modulo \(2^{N+J}\) is \(x\) itself.

**Integrality.** Every step concerns actual positive integers. The
injectivity uses their integer preimages. The band uses \(a<B\) and the
literal forcing \(+1\), through L1148. The residue condition modulo three
is the existence of the integer preimage \((2b-1)/3\). No rational word,
density or residue independence is used.


**Common-displacement branching.** Iterating the forward identity for
\(v=v_2(d)\) gives an injective map from a fixed prefix part into
\(A_{3^{|u|_1}d/2^v}\); its displacement is odd. For a pair \(a\ne a'\),
the parity-prefix bijection gives exactly \(j=v_2(a-a')\) common steps.
(This is the classical parity-vector residue bijection of [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]]; attribution only.)
One has \(j<N\): a shared full word and a shared displacement would give
\(D(a-a')=0\). The common affine prefix gives the displayed state
difference. Subtracting the full numerator formulas gives
\(\rho(w)-\rho(w')=D(a-a')\). In the concatenation formula
\(\rho(uv)=3^{|v|_1}\rho(u)+2^{|u|}\rho(v)\), the equal-weight suffixes
have the same prefix term; division by \(2^j\) gives the claimed suffix
identity.

**Components and joint survival.** A finite partial injection is a
disjoint union of paths and cycles. On a nonzero-displacement path each
step decreases the two-adic valuation by one, so it has at most \(J\)
vertices. Every cycle therefore lies in \(A_0\), and \(A_0\) is invariant
and consists of cycles. A path of length \(l\) contributes
\(\max(l-m,0)\) full survivors at depth \(m\), proving the formula for
\(C_m\). In particular
\(n_l=C_{l-1}-2C_l+C_{l+1}\). If \(F_u=S_u\) and
\(G_v=T^v(S_v)\), the map \(T^v\) gives a bijection from \(S_{u+v}\)
to \(F_u\cap G_v\), hence \(|F_u\cap G_v|=C_{u+v}\).
All intermediate memberships in \(S\) are required; endpoint membership
alone is insufficient.
