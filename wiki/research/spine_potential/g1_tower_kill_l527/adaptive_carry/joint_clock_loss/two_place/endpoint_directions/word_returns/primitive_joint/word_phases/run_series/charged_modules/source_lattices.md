---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/run_series/charged_modules/source_lattices
desc: "The source-class lattice is explicit, full primitive closure loses extra word restrictions, and derivatives or gcd families retain their exact root charges."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/run_series/charged_modules/source_lattices

***

All new arguments here have author standing. Finite controls do not supply a cofinal estimate or settle L527.

The fixed-divisor lattice is [[theory/g1_tower/L12065_source_class_polynomial_lattice/_index|L12065]]; unrestricted primitive closure is [[theory/g1_tower/L12069_full_rank_primitive_closure/_index|L12069]].

For K>=1,V>=0 and degree at most n, define

    L_(n,V)(rho,K)={P in Z[M]: deg P<=n,
                    2^V divides P(rho+2^K t) for every integer t}.

Let

    B_j(M)=product_(h=0..j-1)(M-rho-h2^K), B_0=1,
    E_j=max(V-Kj-v2(j!),0).

Then {2^E_j B_j:0<=j<=n} is a Z-basis, and

    det L_(n,V)=2^[sum_(j=0..n)E_j].                      (13)

Proof: the monic B_j are a unit-triangular integral basis. Write
P=sum a_j B_j with integral a_j. On the source class,
B_j(rho+2^K t)=2^(Kj)j! binom(t,j). The Newton criterion for
divisibility of every value is exactly divisibility of every
a_j 2^(Kj)j!. This proves the basis and determinant.

The word module is a sublattice. Any saturation needs its own divisibility justification; odd saturation is treated separately.
For Thue--Morse at n=10, V=1279,K=296: the ambient binary determinant
exponent is 3430. The computed index has binary valuation 941 and
an odd part of 4637 bits. Those factors remain paid.

Full rank and short vectors still do not prove a nonzero evaluation.
If one positive M_0 realizes every prefix, eventually rho=M_0, and

    nu(P)-log2 H(P)>degree(P)log2 M_0 ==> P(M_0)=0.         (14)

At an unnormalized fixed level V, all degree-at-most-n vectors with
H<2^V/M_0^n lie in the evaluation hyperplane P(M_0)=0 of dimension n.
A full-rank basis must contain a more expensive direction. This is a
necessary root alternative, not a proof that an H1 word realizes it.

### Actual controls retain one unchanged integer

The full module test uses the actual shifts y=(p-2)x+s.

- Seed seven has M=1. At n=6, 36 of 49 selected primitive polynomials
  vanish at 1; the best admissible margin is 0. At n=8 all 49 vanish.
- Seed 27 has M=7. At n=8, 49 selected polynomials vanish at 7; the
  best nonzero margin is 2.77984<log2 7.
- Seed 703 has M=11. At n=8, 36 selected polynomials vanish at 11;
  the best nonzero margin is 3.43852<log2 11.
- The 3x-1 cycle at x=5 has zero generators in the tested sizes.
  The 5x+1 cycle at x=1 has 25 selected source roots at n=6; its
  nonzero certificates have negative margins. At n=8 all 25 vanish.

The positive unmasked five-cycle margin before checking its source is
correctly rejected: its value is zero. No admissible root is deleted.

**Open link:** on cofinal prefixes of one hypothetical H1 integer
history, select positive-degree P in the word-derived module with
P(M)!=0 and (nu(P)-log2 H(P))/degree(P) tending to infinity. The finite
construction improves height but does not establish this statement.
Coefficient positivity would suffice for source-independent nonvanishing;
the translated-sign test also suffices if proved to succeed cofinally.
Neither has a uniform theorem here.

For complete words, the same fixed-divisor algebra applies to
v_j=(3^S_j M+T_j)/2^S_j with actual A_i,N_i,S_i and the entire
source class. The TO defect extraction itself is not silently extended
to shallow bursts. This remains a sufficient supplier, not a certified
strictly weaker K claim. The new object is an explicit integer module,
not a new name for a proved height bound.

## Paid derivatives and common-root tests

For P in Z[M], degree e, source class rho modulo 2^K, and exact fixed
divisor 2^nu, put P_j=P^(j)/j!, an integer polynomial. Then

    v2(P_j(M)) >= nu-Kj-v2(e!)                            (15)

on that entire class, with zero interpreted as having infinite valuation.
To prove this, expand R(t)=P(M+2^K t) in binomial polynomials.
Every Newton coefficient is divisible by 2^nu. Multiplication by e!
makes every coefficient of every binomial polynomial integral. The
coefficient of t^j is 2^(Kj) P_j(M), which proves (15).
Also H(P_j)<=binom(e,j)H(P). Primitive reduction must still remove
the whole content, and the exact divisor can be recomputed afterward.
Thus differentiation is a paid repair, losing as much as one full
source clock per derivative; it does not freely remove an admissible root.

There is a separate simultaneous consumer. If P_1,...,P_s have no
common positive integer root, each has degree e_i>0 and fixed divisor
2^nu_i on the SAME source class, then

    log2 M >= min_i (nu_i-log2 H(P_i))/e_i.                (16)

At least one value is nonzero; apply the integer norm inequality to
that value. Polynomial gcd 1 proves the hypothesis, as does a gcd with
one sign in its nonzero coefficients, or a linear gcd whose root is
not a positive integer. This does not need a sign test on each P_i.

The complete derivative lists and gcd tests were run on all eight
irregular module rows from the nonlinear module table and all unchanged-source controls.
Two original module polynomials already have gcd 1 in each irregular
case. Their bounds at n=10 are approximately 79.146 (Thue--Morse),
81.196 (mechanical), 37.910 (square root), and 67.636 (increments
0 or 2). Derivatives improve none of the eight best bounds.
For seed seven the admissible bound remains 0, including after
derivatives repair the rank-deficient n=8 list. Seeds 27 and 703
remain below log2 7 and log2 11. The five-cycle remains at a
nonpositive bound. All positive source roots were retained.

**Standing:** (15) and (16) are proved. The tested root filters work
as finite consumers. Their success on every H1 prefix, with a bound
tending to infinity, is still unknown. In particular, a common-root
test does not itself supply a cofinal valuation-minus-height estimate.

### Full primitive closure loses the extra module restriction

Let L be any full-rank integer sublattice of Z^(n+1), representing
coefficient vectors of polynomials of degree at most n. For every
primitive polynomial Q of that degree there is a nonzero integer c
such that cQ lies in L: multiply by the lattice index, or use the
adjugate of an integer basis matrix. Dividing the full coefficient
gcd of cQ returns Q, up to sign.

Consequently, if arbitrary integer combinations and subsequent full
primitive reduction are allowed, the possible primitive outputs of
a full-rank module are ALL primitive polynomials of that degree.
When their divisors are then recomputed solely from (rho,K), this
output family carries no further word restriction. This statement is
about the unrestricted closure. It does not say the finite LLL list
enumerates that closure, nor that coefficients of combinations with
an independently retained valuation bound are free.

The apparent gain in the nonlinear module table therefore needed an endpoint-only
control. That control is much stronger on the same finite examples.
Reduce the two-dimensional lattice

    {(b,a) in Z^2 : a rho+b == 0 (mod 2^K)}.

For a primitive linear P(M)=aM+b, nonvanishing on the positive source
class is decided exactly: its rational root must either be nonintegral,
nonpositive, or outside that class. This root test retains every actual
admissible integer, including seed seven. The best tested linear bounds
are approximately:

| word | n=8 endpoint bound | n=10 endpoint bound |
|---|---:|---:|
| Thue--Morse error | 102.256 | 147.806 |
| mechanical error | 101.836 | 147.625 |
| square root | 55.248 | 73.167 |
| increments 0 or 2 | 92.849 | 133.086 |

Every value exceeds the corresponding nonlinear module bound. These
are not stronger Collatz theorems: the endpoint control has used no
restriction on the word beyond its source congruence.

The generic mechanism is elementary. Put Q=2^K. Minkowski's square
argument, or the equivalent pigeonhole argument, gives a nonzero
linear form in this lattice with H<=3 sqrt(Q), for K>=4. Its slope
is nonzero because a nonzero constant in the lattice has height at
least Q. If g is its full content, primitive reduction gives

    nu(P)-log2 H(P) >= K/2-log2 3.

Here the odd part of g only improves the inequality. If the primitive
form has a positive integer root in the class, that root is at least
rho and its height is root+1. Hence when rho>3 sqrt(Q), the short
form is automatically nonzero on the entire positive integer class.
Large finite residues therefore produce large linear certificates
without any H1 input.

As a diagnostic about ALL binary precisions, every 2-adic integer
other than a nonnegative ordinary integer has infinitely many leading
nonzero binary digits, and hence cofinally rho>=2^(K-1). The preceding
generic construction then gives unbounded margins. Conversely, for a
fixed positive integer M, every admissible nonzero certificate is
bounded by log2 M. This is a source-location reformulation, not a
new estimate for actual reset clocks. It supplies no permission to
assume the required leading digits occur on a hypothetical H1 integer
history. The finite classes 1/3, -5, and 2^(K-1)+1 also pass with
large bounds; the unchanged integer class 7 does not.

**Consequence for the sketch:** the finite module gain alone does not
move the quantitative H1 supplier. A useful module theorem must retain
a word-dependent valuation/height restriction AND force a nonzero
direction, instead of relying on unrestricted primitive closure.
This is the scope of the restriction-loss obstruction. It is not a theorem that source-lattice methods cannot
prove L527.
