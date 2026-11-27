---
name: research/g0_cycles/shared_integer_values/cyclic_norms/neutral_coordinates
desc: >-
  Neutral and torsion coordinates, positive-label height components, and exact limits of norm and denominator-descent repairs.
tags: []
sources: []
created: 2026-10-27T12:01:00Z
updated: 2026-10-27T12:01:00Z
---

# research/g0_cycles/shared_integer_values/cyclic_norms/neutral_coordinates

***

The literal unit source has D=2^E-3^K and N=P_0(3). The
[[theory/g0_cycles/L2485_cyclic_torsion_quotient/_index|torsion quotient]]
encodes D dividing N for every count pair. Its coprime specialization
makes several proposed norm estimates explicit, while exposing which
information a norm forgets.

## Coprime coordinates and a valid conditional bound

Assume gcd(K,E)=1. Choose uE+vK=1 and tau=3^u*2^v modulo D.
Then tau^K=2 and tau^E=3, and tau is the unique simultaneous unit
root: any such root equals (tau^E)^u*(tau^K)^v. Write

```text
r_j=K*ceil(jE/K)-Ej,
h_j=S_j-ceil(jE/K),  h_min=min h_j,
a_(r_j)=2^(h_j-h_min),
P(t)=sum_(r=0)^(K-1) a_r t^r.
```

The residues r_j permute 0,...,K-1. In R=Z[t]/(t^K-2),
|Norm(t^E-3)|=|D| and R/(t^E-3)=Z/(D). Evaluation gives
P(tau)=2^(-h_min)*3^(1-K)*N modulo D. Thus D dividing N is
exactly membership of P in the principal ideal (t^E-3), not merely
norm divisibility.

For the ceiling word h_j=0, P=1+t+...+t^(K-1) and (t-1)P=1.
So N is coprime to D. For general coefficients set F=(t-1)P reduced
modulo t^K=2. Its coefficients are
c_0=2a_(K-1)-a_0, c_r=a_(r-1)-a_r. Since t-1 is a unit and
P is nonzero in the Eisenstein field,

```text
0 < |Norm P| = |Norm F|
  <= (sum_r c_r^2 * 4^(r/K))^(K/2).
```

The inequality follows from the discrete Fourier Parseval identity at
the K conjugates and arithmetic-geometric mean applied to their squared
absolute values. A strict upper bound below |D| rejects ideal membership.
It is a conditional test, not a uniform estimate. A rational upper
enclosure for each 4^(r/K), certified by integer K-th powers, suffices
for any numerical use; floating comparisons are unnecessary.

Rotating these neutral norms supplies no extra odd information. With
beta=2^(E/K) and W_j=sum_i 2^(S_i^(j))/beta^i, exact cyclic
prefix transport gives W_(j+1)=beta*W_j/2^e_j. After dyadic
normalization the norms differ only by powers of two. Their odd parts
are identical. The added norm construction in [[theory/g0_cycles/L2487_cyclic_added_norm_consumer/_index|L2487]] keeps an
affine forcing term and therefore escapes this redundancy.

## The positive-label two-level repair

For the ceiling word b_j=ceil((j+1)E/K)-ceil(jE/K) in the strip
log_2(3)<E/K<2, choose h_0=h_K=0 and h_j in {0,1}. The actual
labels are e_j=b_j+h_(j+1)-h_j. They are positive exactly when
h_j<=h_(j+1) at every b_j=1 edge. Such edges are isolated in this
strip; each internal pair has choices 00,01,11 and each free singleton
has choices 0,1. The endpoint constraints remain fixed.

Writing W_j=3^(K-1-j)*2^ceil(jE/K), the exact numerator is
N(h)=N(base)+sum_(1<=j<K) h_j W_j. Each connected one-edge chain
therefore contributes a suffix choice, with its exact residue and bit
mask. A meet-in-the-middle selector stores all residues from one half
of the components and looks up the complementary residues from the
other half. This tests the actual matching constraints; independent
subset choices would admit zero labels.

At (K,E)=(41,65), there are 5,509,980,288 such anchored choices.
The balanced selector uses 104,976 and 52,488 half-assignments and finds
no full-denominator zero. Its implementation is checked against direct
height enumeration in 13 small cells (816 admissible words). This is
only a finite positive-label avoidance result. At modulus 19*29*17021
it does find a source, retained as an exact word, with

```text
D=420491770248316829, N=1111593133704987772777,
gcd(D,N)=9378571, min y=30646633681357/44835377399>1.
```

Thus all three listed small primes can cancel together. A proof using
only a choice among those primes would miss this actual source. Full
prime-power avoidance remains necessary.

## Why Farey-parent divisors do not carry a descent

For E_1*K_2-E_2*K_1=1 set D_i=2^E_i-3^K_i and let D be the
combined denominator. Then D_1,D_2 are coprime. Indeed a common
modulus has units two and three; raising the two defining congruences
to the exponents K_2 and K_1 and dividing forces 2=1 modulo it.
Also D=2^E_2*D_1+3^K_1*D_2, and the symmetric identity gives
coprimality of D with each parent divisor. Source cancellation cannot
therefore be forced through either parent denominator.

Explicit admissible height excursions cancel 19 at (41,65), whose
parents are (29,46),(12,19), and 929 at (306,485), whose parents are
(253,401),(53,84). Raise heights 1 through 15 in the first word,
and 8 through 102 in the second. These factors are coprime to the
parent products. The affine composition does not produce a smaller
integer recurrent component. A different return-preserving operation
would be needed to reopen this descent.

## Two bases and the remaining loss of roots

Define delta_j=K*S_j-E*j and
H(X)=sum_j X^(delta_j-min delta). Its exponents are distinct modulo
K and modulo E, the latter using the strictly positive actual labels.
Rotation translates every discrepancy equally, so H is unchanged.
Both X^K-2 and X^E-3 are Eisenstein; H is positive at their positive
real roots. Thus R_2=Res(X^K-2,H) and R_3=Res(X^E-3,H) are nonzero.
The actual simultaneous root tau shows that D dividing N forces D
to divide both resultants, including prime powers.

Their gcd can still use unrelated roots at the same prime; the
[[research/g0_cycles/shared_integer_values/cyclic_norms/failed_variants|twenty-two-state witness]] demonstrates this
even at a closure prime. The proposed bound gcd(|R_2|,|R_3|)<D
is not disproved on the actual above-one domain, but has no uniform
proof. The cyclic added norms are the main continuation because they
retain phase transport that H discards.

For completeness, the crossed pencils Res(X^K-2,H+s(X^E-3)) and
Res(X^E-3,H+s(X^K-2)) have joint content gcd(D,N). Their leading
coefficients have absolute value D. At each p dividing D the simultaneous
root is unique, and one of K,E is prime to p. Factor off that anchor's
simple lifted root. The other resultant factors are units modulo p;
the varying linear factor has coefficient valuation v_p(D), and its
constant term agrees with H(tau) modulo p^v_p(D). The minimum
coefficient valuation is therefore min(v_p(D),v_p(N)), as in the local
proof of [[theory/g0_cycles/L2486_consecutive_norm_pencil_content/_index|L2486]]. A separate pencil can overcount; the retained
23-state word gives contents 11 and 121. The consecutive-degree
construction removes the count-coprimality requirement entirely.
