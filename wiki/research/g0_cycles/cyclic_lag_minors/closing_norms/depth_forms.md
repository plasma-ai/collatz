---
name: research/g0_cycles/cyclic_lag_minors/closing_norms/depth_forms
desc: "Coprime depth identities, unequal norms, a bounded-range counterexample and the exact failure of direct relative-norm descent."
tags: []
sources: []
created: 2026-10-29T07:00:00Z
updated: 2026-10-29T07:00:00Z
---

# research/g0_cycles/cyclic_lag_minors/closing_norms/depth_forms

***

For w=(a_0,...,a_(K-1)), write A=sum a_j, B_j=sum_(i<j)a_i,
D=2^A-mu^K and S=sum_j mu^(K-1-j)2^B_j. Native rows are
mu x_j+c=2^a_j x_(j+1). The unit target has c=1 and x_0=S/D.

Assume gcd(A,K)=1. Rotate so e_j=K B_j-Aj>=0 with e_0=0, and put
f(z)=sum_j z^e_j, beta^K=2, alpha^A=mu, mu an odd prime. The residues
e_j mod K are distinct.

For J=(z^K-2,z^A-mu), D belongs to J. Since gcd(D,2mu)=1, 2,mu and z
are units modulo J. Choosing uK-vA=1 gives z=2^u mu^(-v) in that quotient.
Constants therefore generate it. Conversely rho=2^u mu^(-v) in Z/D
satisfies rho^K=2 and rho^A=mu. The two maps are inverse, giving

    Z[z]/J = Z/D,
    mu^(-(K-1))S = f(rho) mod D.

Thus D|S is equivalent to divisibility of f(beta) by beta^A-mu in Z[beta],
and to divisibility of f(alpha) by alpha^K-2 in Z[alpha]. Summing the
ordered rows gives the actual identity

    (beta^A-mu) sum_j x_j beta^e_j = c f(beta).              (DF)

The power-basis coefficient at e_j mod K is 2^floor(e_j/K)x_j; the
constant coefficient is x_0. This proves the beta integrality interface
without discarding a denominator. Eisenstein at two, or at mu for alpha,
makes the rings domains. A positive real value then implies that every
conjugate is nonzero. Multiplication determinants give divisor norm |D|.

For the upper Christoffel word, f(beta)=sum_(j<K)beta^j=1/(beta-1), a
unit. This supplies the unit-norm exclusion at the stated coprime scope. L375 and its exceptions retain
their present standing; no external novelty claim is made.

Primitivity does not imply coprime totals. The primitive word (1,3) has
lowest-path rotation (3,1), e=(0,2), D=7,S=11, f(sqrt(2))=3, but
beta^4-3=1. The beta ideal imposes no condition. Excluding D|S for every
primitive positive unit word other than the trivial word (2) is the odd-cycle
form of L526. The coprime depth-form restriction covers only a subset of
those words and is not automatically equivalent to the entire target.

The two numerator norms are different. For the 19/5 source rotated to
(3,1,1), f=z^4+z^2+1, beta^3=2, alpha^5=3, and

    N_beta(beta^2+2beta+1)=9,
    N_alpha(alpha^4+alpha^2+1)=91.

For (2,3,1,1), A=7,K=4, the norms are 23 and 1600. Equal quotient
orders do not identify numerator norms. The first exact comparison of 70
small necklaces found 30 excluded only by the beta small-norm bound,
none only by alpha, and 36 by neither; it proves no general dominance.

For forcing c, ordinary closure implies

    D | c^K N_beta,       D | c^A N_alpha,

not necessarily D|N_beta. The 19/5 clearing has c=5 and N_beta=9.
Literal q-clearing costs q^K and q^A in the respective norms.

## Fourier identity and the range obstruction

For a positive unit cycle let lambda_j=log(1+1/(mu x_j)), Lambda=sum
lambda_j and phi_j=sum_(i<j)lambda_i-j Lambda/K. Then

    r_j=2^(e_j/K)=(x_0/x_j)exp(phi_j).

The beta conjugates are the DFT of r_j with frequencies permuted by -A
modulo K. The anchor is not necessarily the maximum. For example the
positive unit rational word (4,3,1,1,2) has lowest-path e=(0,9,13,7,1)
and labels (31,7,5,17,35)/19. Its anchor is below its maximum.
Between any two phases the bridge increment has absolute value at most
Lambda. Thus max(r)/min(r) is within factors exp(+-Lambda) of x_max/x_min.
This comparison does not bound the spectral product independently of K.

Write f(beta)=sum u_c beta^c, u_c=2^nu_c, and reduce (beta-1)f to
sum v_c beta^c, where v_0=2u_(K-1)-u_0 and v_c=u_(c-1)-u_c for c>0.
Since beta-1 is a unit, Parseval and AM-GM give the precise sufficient bound

    |N f(beta)| <= (sum_c v_c^2 2^(2c/K))^(K/2).            (E)

No theorem forces energy below |D|^(2/K) on arbitrary ordinary cycles.
A small range does not suffice. `evidence/assets/range_word.json` retains an explicit
primitive positive rational word at A=149,K=94, all nu_c<=1, with

    range=5309060136367339914058132314385174012249313089
          /2035332451395613728127066927084748274318786875 <3,
    N_beta=14844298876376083469555539104258982466879129543
          >3^94=706965049015104706497203195837614914543357369.

It is constructed by disjoint 12-to-21 swaps of a mechanical word. The
final norm and range are checked exactly; FFT only found the candidate.
This refutes a range-below-three implication, not an ordinary-only bound.

The complete stress words are retained. Numerical Fourier spectra suggested
candidates but have no certified outward error, so they are not premises.
The exact 94-step witness alone supplies the range refutation.

The native 3x-1 and 5x+1 cycles retain their own multipliers and signs;
no bound using positivity alone may exclude them. The range-based route remains open only with a new
ordinary-positive-unit restriction. L2921 bounds the minimum, not the
maximum or this range, and supplies no such restriction by itself.

## Relative norm and unit descent

Let K=d k and t=beta^d, t^k=2. For gcd(A,K)=1, multiplication over the
d conjugates gives

    N_rel(beta^A-mu)=(-1)^(d+1)(t^A-mu^d).

An integral quotient has an integral relative norm. This is a necessary
divisibility condition for multiplier mu^d; it is not a construction of
its ordered unit rows or a smaller ordinary source.

For (2,3,1,1), A=7,K=4,d=2,

    f(beta)=1+beta+2beta^2+beta^3,
    N_rel f=5+t,       N_rel(beta^7-3)=9-8t,       t^2=2.

The numerator has norm 23. Every two-odd-step unit word with total A=7
has lowest-path numerator 1+2^n t, n=0,1,2; its absolute norm is 1,7,31.
Algebraic units have norm one up to sign, and native localization at two
and three cannot remove the nonnative prime 23. Thus even this normalized
repair cannot produce the proposed target. Other tests give -7-14t and
7+55t, displaying failures of positivity and the binary coefficient alphabet.
The exact multiplication determinants and signs are in `evidence/util/depth_audit.py`.

This refutes the direct relative-norm map and its native-unit normalization.
It does not refute a different source-preserving descent. None is supplied
here beyond the existing L2990 scope, so the ordinary descent gap stays open.

[[research/g0_cycles/cyclic_lag_minors/closing_norms/evidence/_index|The exact evidence declares its finite inputs and arithmetic]] recomputes both counterexamples and the exact field comparisons. All statements here are author-recorded.
