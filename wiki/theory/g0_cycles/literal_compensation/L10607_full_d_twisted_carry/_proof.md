---
name: theory/g0_cycles/literal_compensation/L10607_full_d_twisted_carry/_proof
desc: "Twisted carry identities retain the full determinant; separate cyclotomic zero tests can lose shared prime powers."
tags: []
sources: []
created: 2026-10-29T01:36:28Z
updated: 2026-10-29T01:36:28Z
---

# theory/g0_cycles/literal_compensation/L10607_full_d_twisted_carry/_proof

***

All powers of 2 and m are units modulo d. The Bezout equation gives

    t^k=2*rho^v,             t^a=m*rho^u.

Substitute these into each summand m^(K-1-i)2^S_i. Its exponents of t
and rho are respectively a(K-1)-H_i and -u(K-1)+J_i, proving the
identity. Taking d=abs(D) retains every prime power. The determinant of
the integer coordinate map (i,S) -> (ai-kS,ui-vS) is ku-av=1.

If d divides a homogeneous cyclotomic factor Phi_delta(X,Y), then
Phi_delta(rho)=0 modulo d, since Y is a unit. The polynomial identity
rho^delta-1=product_(j|delta) Phi_j(rho) proves rho^delta=1. No claim
about exact order follows without further hypotheses.

For e=(1,1,3)^5 one has X=32, Y=27 and

    Phi_1=5, Phi_5=3841105, D=19205525,
    C(e)=72980995=19*3841105.

Both factors divide C(e), but C(e)/D=19/5. The actual repeated literal
cycle has phases(19,31,49)/5. Each factor test separately retains only
the maximum of their overlapping prime valuations; D requires their
sum. Full admission requires

    v_p(C(e)) >= sum_(delta|g) v_p(Phi_delta(X,Y))

for every prime p, or simply the one congruence modulo abs(D).

For a repetition w=z^n, direct composition gives C(w)=E C(z), where
E=D(w)/D(z). Thus d|C(w) iff d/gcd(d,abs(E))|C(z). At the full
determinant, D(w)=E D(z), so full ordinary admission of the repetition
is equivalent to that of its shorter word. The shared-prime example
also shows why a factor present in D(z) cannot be tested without this
gcd reduction. This rederives the repetition accounting used by L10604.

The evidence checks the full-D identity on4450 words in five specified
slices and the displayed counterexample. These finite checks supplement
the algebraic proof; they are not its universal warrant.
