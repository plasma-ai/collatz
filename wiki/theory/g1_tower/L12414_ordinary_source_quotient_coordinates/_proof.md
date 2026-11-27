---
name: theory/g1_tower/L12414_ordinary_source_quotient_coordinates/_proof
desc: Exact quotient denominators and full-prefix identities identify the ordinary arithmetic retained by positive-image selection.
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T00:00:00Z
---

# theory/g1_tower/L12414_ordinary_source_quotient_coordinates/_proof

***

## Exact denominator

The coefficient recurrence gives

    g_k = [3^k p + q sum_(i=0..k) 3^(k-i) 2^i c_i]
                                  / [q 2^(k+1)].

The root identity C=-F(2/3) makes the numerator divisible by 2^(k+1): all omitted source terms have binary valuation at least k+1. Its gcd with q is gcd(3^k,q), since p is coprime to q. Removing a power of two changes no odd gcd. The reduced denominator is therefore q/gcd(q,3^k).

If q=1 all coefficients are ordinary integers. Conversely g_0 has denominator q; equivalently C=2g_0-c_0. Hence an integral quotient implies ordinary C. When C>0 and c_k>=0, the recurrence g_0=(C+c_0)/2 and g_k=(3g_(k-1)+c_k)/2 also proves positivity.

## Literal rational source and orbit coordinates

Division by the odd integer Q conjugates T_Q to T_1 on rational two-adic integers and preserves every parity. In y=(x+Q)/Q coordinates, an odd step sends y to 3y/2 and an even step sends y to (y+1)/2. If a_n is the number of odd steps in the first n steps, then

    2^n y_n = 3^a_n C + sigma_n.

Each even step at time j with odd count k adds 2^j/3^k to the normalized source. Combining an even block of length e after E earlier even steps gives the literal coefficient 2^E(2^e-1) at odd-count index k. Thus the source depends only on the parity word.

The remainder 2^n y_n/3^a_n has binary valuation at least n, since y_n=(x_n+Q)/Q is two-adically integral. The limit of the whole-prefix identity proves C=-F(2/3)=(x0+Q)/Q. Positive integer T_Q orbits have infinitely many odd steps: otherwise repeated halving would eventually produce an odd integer. Thus every stated odd-count boundary exists, including for cycles.

At the boundary following all even steps at odd-count k, elapsed time is n=k+E_k and the complete prefix identity reads

    3^k C + sum_(i=0..k)3^(k-i)2^i c_i = 2^(k+E_k)y_n.

Division by 2^(k+1) gives g_k=2^(E_k-1)y_n. If E_k=0, the formula reads y_n/2; the numerator x_n+Q is even at the next-odd boundary. For Q=1 this is an ordinary positive integer. Its binary valuation is E_k+v2(y_n)-1, so quotient divisibility alone re-expresses the original orbit depth rather than bounding its archimedean size.

## Primitive odd-part price

For Q=1 and C=x0+1>=2, write A_n(X)=3^a_n X+sigma_n and h_n=gcd(3^a_n,sigma_n). The whole-prefix identity makes sigma_n a nonnegative integer. The gcd h_n is odd and divides 2^(n+d_n)m_n, hence divides m_n. The primitive polynomial B_n=A_n/h_n obeys

    B_n(C)=2^(n+d_n)(m_n/h_n),
    norm1(B_n) <= B_n(C) <= C norm1(B_n).

Taking logarithms and using v2(B_n(C))=n+d_n gives both claimed bounds. Every coefficient content is included.

The raw version has m_n in place of m_n/h_n before division by h_n. It cannot be used unchanged afterwards: C=2,n=1 gives A_1=3X, m_1=3, h_1=3 and B_1=X. The primitive surplus is 1; the incorrectly retained raw upper bound is 1-log2(3). This finite ordinary-orbit witness refutes that overextended inequality, not H1.

## Scope and verification

The positive 3x+5 cycle 1,4,2 gives C=6/5, F=3z/(1-4z) and G=3/[5(1-4z)]. Its quotient coefficients have denominator 5. A construction that reads only the word therefore transports to this rational control, but a theorem assuming integral G does not acquire an all-rational domain merely because its constructor reads only the word. An actual-integer H1 supplier remains a theorem on its stated domain.

Denominators that are powers of 3 disappear after finitely many odd steps in the rational orbit. Thus an eventual no-H1-divergence theorem for ordinary seeds also covers positive rational seeds with such denominators. No corresponding reduction is asserted for other odd prime factors.

The finite evidence reconstructs quotient denominators for four explicit rational seeds, 6400 literal state-boundary identities and 12000 primitive prefix identities. These checks confer no independent tier and prove no cofinal H1 estimate. The general statements follow from the algebra above. Signed and quinary cycle exclusions are not claimed.
