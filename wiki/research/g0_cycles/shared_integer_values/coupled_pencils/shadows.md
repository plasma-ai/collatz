---
name: research/g0_cycles/shared_integer_values/coupled_pencils/shadows
desc: >-
  Actual residual polynomials carry unbounded five powers and a 941 counterexample to fixed correction and period support.
tags: []
sources: []
created: 2026-10-27T21:40:00Z
updated: 2026-10-27T21:40:00Z
---

# research/g0_cycles/shared_integer_values/coupled_pencils/shadows

This page proves [[theory/g0_cycles/L2520_uniform_two_state_five_power_shadows/_index|L2520]] and refutes [[theory/g0_cycles/L2521_fixed_correction_period_divisor/_index|L2521]]. It uses the [[research/g0_cycles/shared_integer_values/coupled_pencils/carries|actual least carries]] and the [[research/g0_cycles/shared_integer_values/coupled_pencils/_index|source and certificate definitions]].

## Explicit residual polynomials and uniform full-power lift

Use ell for the second lane period, to distinguish it from the reduced
source denominator. Set

    A=3^17, B=2^27, Z=X^17,
    G_r(Z,B)=sum_(j=0)^(r-1) B^j Z^(r-1-j),
    P(X)=sum_(j=0)^16 2^T_j X^(16-j),
    H_b(X)=sum_(j=0)^16 b*_j 2^T_j X^(16-j),
    c_i(X)=2^T_1 X^15, c_j(X)=2^T_15 X,
    C(X)=2P(X)-H_b(X).

Take U=(0,0,1). Take V of odd period ell coprime to three, with two
marks a,b, and put

    V_ell(Z,B)=B^a Z^(ell-1-a)+B^b Z^(ell-1-b),
    H=(Z^(3ell)-B^(3ell))(Z-B)/((Z^3-B^3)(Z^ell-B^ell)).

The exact entry and second state are P_f=H R_0 and P_h1=H R_1, where

    R_0=(P G_3+c_i B^2)G_ell+c_j V_ell G_3,
    R_1=(H_b G_3+2c_i B^2)G_ell+2c_j V_ell G_3,
    R_1=2R_0-C G_3 G_ell.

This follows by summing the three periodic lanes; the least-carry theorem
supplies the second identity's actual h_1. At ell=65 both full polynomial
identities are checked over Z, not merely modulo five. The fixed correction
satisfies C(-3)=56290885, with v_5(C(-3))=1.

The common cyclic factor is exactly H. At a root of G_3, R_0 reduces to
c_i B^2 G_ell, which is nonzero. At a root of G_ell, it reduces to
c_j V_ell G_3; V_ell cannot vanish there, since a root of unity of odd
order cannot have a power equal to -1. At a root of Z-B, the remainder is
B^(ell+1)(3ell P+ell c_i+6c_j), a nonzero polynomial of degree 16;
X^17-2^27 is irreducible: if alpha^17=2^27, then
gamma=alpha^12/2^19 has gamma^17=2 and alpha=gamma^27, so the fields
coincide and Eisenstein at two gives degree seventeen.
These facts prove gcd(F_0,P_f)=H, and H also
divides P_h1. The unrestricted gcd of P_f and P_h1 may have an additional
factor dividing C; it is not asserted to be H without further work.

Writing

    D=B^(3ell)-A^(3ell)=H(3)S,
    S=(B^3-A^3)(B^ell-A^ell)/(B-A),
    g=H(3)*gcd(S,R_0(3)),

H(3)>0, and H has opposite and upper core norms H(3), by L2512.
Both neutral members vanish because H divides F_0 and both source
polynomials. Thus C_2/H(3) is exactly the gcd of the two upper residual
norm cores. This is the concrete smaller estimate left open.

### Construction for every t>=1

Set ell=13*5^t, M=5^(t+1), and work modulo M. Let
u=B/A. Since B-A=5*1015513, v_5(u-1)=1. The map
j -> u^j is a bijection from Z/(5^t) to the principal units modulo M.
For completeness, raising 1+5v with 5 not dividing v to 5^r has
valuation r+1 after subtracting one, by the binomial expansion. Each
successive base-five exponent digit is therefore unique. This proves the
bijection and the exact digit-lifting algorithm used in the producer.

Lift iota=2 mod5 to iota^2=-1 mod M; each digit is unique because
2*iota is a unit modulo five. For zeta=-1 or iota put

    z=A*zeta,
    L_zeta=A*(zeta-1)/(A*zeta-B).

At X=3*zeta, let P,H_b,c_i,c_j be evaluated at that point and let
G_3=z^2+Bz+B^2. Define the principal-unit targets

    eta_0=-(P G_3+c_i B^2)*L_-1/(c_j G_3), at zeta=-1;
    eta_1=-(H_b G_3+2c_i B^2)*L_iota/(2c_j G_3), at zeta=iota.

All divisions here are by units modulo five. Direct block evaluation gives
eta_0=0 mod5 and eta_1=3 mod5. Let kappa=iota^(-3), and solve

    U-V=eta_0,
    U+kappa V=eta_1.

Thus U=(eta_1+kappa*eta_0)/(1+kappa), V=U-eta_0. Both are one modulo
five, since kappa=2 mod5. Choose the unique exponents a_0,b_0 modulo 5^t
with u^a_0=U and u^b_0=V. Use CRT to choose

    a=a_0 mod 5^t, a=0 mod4;
    b=b_0 mod 5^t, b=3 mod4;
    0<=a,b<4*5^t<ell.

They are distinct. The second lane with these two marks is primitive:
any proper repetition of an odd-length binary word would repeat its two
ones an odd number greater than one, which is impossible. Together with
the primitive first lane this gives a primitive normalized unit source.

Now u^ell=1 mod M and ell=1 mod4. Consequently

    G_ell(A*zeta,B)/(A*zeta)^(ell-1)=L_zeta mod M.

The first solved equation is exactly R_0(-3)=0 mod M; the second is
exactly R_1(3*iota)=0 mod M. Since K=51ell is three modulo four,
both -3 and 3*iota annihilate F_+ modulo M, while -3 also annihilates
F_- modulo M. Evaluation of the integer resultant Bezout identity at
these common roots gives the full M divisibility, not just radical
support. Upper-anchor derivatives are units modulo five as an additional
check, though the divisibility implication does not need simplicity.

LTE (or the same binomial valuation calculation) gives v_5(D)=t+1 and
v_5(S)=t+1, so H(3) is prime to five. At X=3 the term G_ell(A,B)
vanishes modulo five and V_ell(A,B)=2A^(ell-1) is nonzero. Therefore
R_0(3) and g are prime to five. Combining this with the retained full-g
consumer proves

    5^(t+1)*g divides gcd(D,C_pm0),
    5^(t+1)*g divides gcd(D,C_2),
    v_5(g)=0.

This includes the entire five-part of D at every t. The neutral members
are zero, so there is no missing neutral observation in the C_2 assertion.
The old root genuinely fails to carry the second state's full power:
H(-3), G_3(-A,B) and G_ell(-A,B) are five-adic units, and
R_1=2R_0-C G_3 G_ell has valuation exactly one at -3. For t>=1 that is
strictly less than t+1. The second state's full shadow is at the other
root, 3*iota=1 mod5, whereas the entry root -3 is two modulo five.

### Exact first instances

`evidence/util/uniform_shadows.py` constructs and checks the actual legal
odometer, both full polynomial evaluations, both anchor roots, absence of
five from the true numerator, the old-root valuation and the source
normalization for:

| t | ell | K | E | marks (a,b) | full shadow |
| --- | ---: | ---: | ---: | --- | ---: |
| 1 | 65 | 3315 | 5265 | (16,19) | 25 |
| 2 | 325 | 16575 | 26325 | (56,39) | 125 |
| 3 | 1625 | 82875 | 131625 | (356,339) | 625 |

The proof is uniform; the three rows are exact tests of its implementation.
No full C_2 values are computed for these large sources. In particular
this table does not say C_2 reaches D. No larger count is substituted
for that missing inequality.

## Full-divisor estimate attempted and refuted

The explicit fixed correction suggests the concrete hypothesis

    gcd(D,C_2)/g divides ell*abs(C(3)*C(-3)).

This would confine the surplus to a fixed correction and one period
factor. The constant is 46017121026699025. The full residual-resultant
test in `evidence/util/cofactor_probe.py` covers all two-mark choices for
ell=5 and 7, and five specified choices at each ell=11,13,17: 46
primitive minimum-three sources in total. Every full C_2 is below D on
that domain; the only capped surpluses above one are five and 25. The
proposed divisibility passes all 46. This is a first test, not a proof.
The residual formulation keeps the polynomial degrees below those of
the full source. This optional finite grid is separate from the decisive
fixed-input counterexample checks.

A targeted repair of the shadow constructor then refutes the hypothesis.
It also refutes confining surplus primes to C(3)C(-3) and the period,
even with unrestricted powers of those supported primes. The actual word
has the same first lane (0,0,1), and

    prime P=941, ell=1645=7*235,
    second-lane marks (64,565), K=83895, E=133245.

Modulo 941, u=B/A has order 235 and iota=97 has square -1. In the two
residual root equations, eta_0=90 and eta_1=410. The chosen powers are

    u^64=714, u^565=624,
    714-624=90,
    714+iota^(-1)*624=410 (mod 941).

The marks are respectively zero and one modulo four, so the equations
give R_0(-3)=0 and R_1(3*iota)=0. The corresponding upper anchor roots
are -3 and 3*iota, and -3 also annihilates the lower anchor. The full
entry numerator at three is 416 modulo 941, not zero. The exact
denominator has v_941(D)=1, while 941 divides neither ell nor
C(3)C(-3). Therefore

    941*g divides gcd(D,C_pm0) and gcd(D,C_2),
    941 does not divide g or ell*C(3)*C(-3).

This is a counterexample to the proposed fixed-correction/period bound,
inside its literal, normalization, primitivity and minimum hypotheses.
`evidence/util/distinct_root_search.py` constructs the actual 83895-entry word, runs legal
stabilization, verifies the exact periodic odometer and both full
polynomial evaluations, and checks the anchor and numerator residues.
No gigantic resultant is needed to prove a divisibility counterexample.

The same logarithm-lifting mechanism also gives a full-square instance:

    ell=1547945=7*235*941,
    marks (58344,843745), K=78945195, E=125383545,
    M=941^2=885481, iota=456482 (mod M).

Here the solved targets are eta_0=304974 and eta_1=836018 modulo M,
v_941(D)=2 and 941 does not divide g. The compact residual identities
and the proved least-carry theorem certify the full M in both
certificates. This enormous word is not materialized; the producer
checks its exact modular formulas and its compact defining data. It
would be incorrect to describe this leg as a full-word or full-norm
computation. The smaller word above supplies the full-word replay.

The prime was found among nine eligible small primes by solving the two
linear equations for U=u^a and V=u^b, checking membership in the actual
cyclic subgroup, then lifting in the principal-unit cosets of u^235.
This is a matching-preserving constructor using the actual h_1.

Post-mortem of this estimate: the carry formula controls the second
state, but it does not confine common-resultant primes to the fixed
correction. Different roots permit new primes already at exponent one.
A numerical cofactor estimate allowing such primes remains outside
this refutation. The original strict suppliers are still open: neither
941 witness computes or asserts C_2>=D.
