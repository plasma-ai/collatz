---
name: theory/g0_cycles/L892_prefix_conditioned_coarse_gain
desc: |
  In an entropy-rich central balanced fiber, exposing any actual prefix
  of length at most A/8 leaves a uniform exponential coarse convolution
  gain on every conditional fiber. The prefix addresses and weights are
  exact; the remaining low quotient bits still enter the closing phase.
tags: []
sources: []
id: L892
statement: |
  Let A=2a>=32 and 4/7<K/A<log_3(2). Put j=floor(K/2),
  alpha=3^(K-j), Nu=binom(a,j), Nv=binom(a,K-j), M=ceil(11A/8),
  and let u,v be independent uniform a-bit words of weights j,K-j.
  For any 0<=t<=floor(A/8), the remainder R=alpha*S(u) mod 2^t
  identifies exactly the first t bits p of u; all 2^t prefixes occur.
  If i is the weight of p, put L=a-t, l=j-i, Np=binom(L,l),
  r=alpha*3^l*S(p) mod 2^t, c=(alpha*3^l*S(p)-r)/2^t.
  This prefix has probability Np/Nu. Conditional on it, write u=p s;
  s and v are independent uniform fixed-weight words, and
  S(uv)=r+2^t*(c+alpha*S(s)+2^L*S(v)).
  Set h=floor(A/16), V=2^h, Xp=floor((c+alpha*S(s))/V),
  Yp=2^(L-h)*S(v), Zp=Xp+Yp. The law of Xp is uniform on Np
  atoms and that of Yp on Nv atoms. For every finite q>1, q'=q/(q-1),
  ||law(Zp)||_q <= (V/(Np*Nv))^(1/q')
  <= (a+1)^(1/q')*2^(-A/(8q'))*min(||law(Xp)||_q,||law(Yp)||_q).
  For A>=128 the latter relative factor is at most 2^(-A/(16q')).
  Dividing these quotients by 2^(M-t-h) places both factors and their
  sum in [0,1) on that dyadic grid, without wrapping. The remaining
  residue E=(c+alpha*S(s)) mod V identifies the first h bits of s;
  the exact full carry is r+2^t*(V*Zp+E). No independence between E
  and Zp or bound on the signed closing functional is asserted.
status: proved
tier: 0
depends_on:
  - L889
  - L890
created: 2026-10-20T23:19:32Z
updated: 2026-10-20T23:19:32Z
---

# theory/g0_cycles/L892_prefix_conditioned_coarse_gain

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L892_prefix_conditioned_coarse_gain/_proof|_proof]]: Exact prefix conditioning leaves two fixed-weight suffix factors;
a uniform binomial entropy bound and coarse integer multiplicity
give an explicit gain on every such fiber, with no rejected mass.

***

**Standing.** Author-recorded proof by Plasma AI, tier 0, in
[the proof](_proof.md). The two elementary dependencies,
[[theory/g0_cycles/L889_central_balanced_carry_envelope/_index|L889]]
and [[theory/g0_cycles/L890_dyadic_carry_address_covariance/_index|L890]],
are likewise author-recorded. No external inverse theorem, independent
review or formalization is consumed.

**Role.** This supplies a coarse norm estimate after retaining a specified
linear number of actual low binary addresses. Every prefix at the stated
depth is included with its exact probability; no exceptional probability
is dropped. It replaces the failed demand for smoothing after the whole
left half has been identified by its remainder.

The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/conditional_flattening/phase_interface|signed
interface]] uses `r+2^t*(V*Zp+E)` at the global conductor. Marginalizing
`E` is not authorized by this bound. Repeated words remain in the product
law and in the central rotation cover.

**Evidence.** The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/conditional_flattening/evidence/_index|exact
driver]] checks the prefix table identities and the parameter inequalities.
The uniform all-length gain rests on the proof, not the finite checks.

## Roadmap

The stated conditional coarse estimate is proved at author standing.
A signed argument still has to use the remaining compatible addresses;
successive full conditioning cannot be assumed to retain this gain.
