---
name: theory/g0_cycles/L2647_near_cell_trace_descent/_proof
desc: "Cyclotomic signed word images strictly lower the maximum under a quantitative count bound, including ties and noncoprime totals. Proof and scope."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/g0_cycles/L2647_near_cell_trace_descent/_proof

***

## A local power criterion

For dyadic monomial Q, f=(I-Q+Q^2)g has positive power coordinates
exactly when, at every coordinate, (Qg)_i equals g_i or (Q^2g)_i.
Indeed f_i+(Qg)_i=g_i+(Q^2g)_i is an equality between two sums of
two positive powers of two. Uniqueness of binary expansion says the
unordered pairs agree, including the case of equal summands.

For Q=P extend g_(i+K)=g_i/2^d; the criterion becomes
g_(i-1) in {g_i,g_(i-2)}. Literal word decoding still checks every
positive exponent including the closing letter. A positive power
vector alone is not sufficient.

The inverse of Phi(Q)=I-Q+Q^2 is (I+Q)/(I+Q^3). If
L=K/gcd(3r,K), then Q^(3L)=2^(3u/gcd(3r,K))*I. Its geometric
inverse has scalar denominator
1-(-1)^L*2^(3u/gcd(3r,K)), which is nonzero. Cancel common factors
and apply L2646's full denominator test. For Q=P this is
1-(-1)^(K/gcd(3,K))*2^(3d/gcd(3,K)). Sparsity does not remove
bad primes from that denominator.

## Positive cofactor and minimum coordinates

Let tau=2^(d/K), lambda=2^(A/K), alpha=3/lambda in (0,1), and
v_i=tau^(-i). Then Pv=tau*v. By
[[theory/g0_cycles/L2646_full_dyadic_signed_transport/_index|the full
basis identity]], Y=2^c*P^q with gcd(q,K)=1, so multiplication by
successive powers of Y visits every coordinate. The positive operator

```text
H=(Y-3I)^(-1)=D^(-1)*sum_(s=0)^(K-1) 3^(K-1-s)*Y^s
```

is the cofactor map. The unit-forcing states of a decoded vector g
are the coordinates (Hg)_i/g_i, possibly in a different phase order.
Put F_i=f_i/v_i, G_i=g_i/v_i and Z_i=(Hg)_i/v_i. With
C=lambda^(K-1)/D and W=sum_i G_i, every Z_i is a permutation of
a weighted sum of all G coordinates with weights C*alpha^s,
0<=s<K. Positivity and K>1 give strict bounds

```text
C*alpha^(K-1)*W < Z_i < C*W.
```

The same bounds hold for f using its own total sum.

Measured as powers of 2^(1/K), all F_i and G_i have exponents
K*z_i+d*i in dZ. The operator Q raises this weighted exponent by
u>0; Q^2 raises it by 2u. At a coordinate attaining the minimum
weighted exponent of G, the other two summands in
f_i=g_i-(Qg)_i+(Q^2g)_i have strictly larger dyadic valuation.
If f_i is a positive power of two, its valuation and coefficient
therefore equal those of g_i, so f_i=g_i. At every other coordinate,
all three summands have weighted exponent larger than that minimum;
their sum cannot acquire a smaller valuation. Thus F and G have the
same minimum value and the same entire set C_min of minimizers.
This coefficient argument works even in a reducible algebra and with
ties; it uses no valuation on a field quotient.

Every nonminimal coordinate is at least tau times that minimum.
The hypothesis is equivalent to alpha^(K-1)>1/tau. Comparing the
strict cofactor bounds above shows that both maxima, of Hf/f and
Hg/g, occur in C_min. This comparison for f uses sum F, and for g
uses sum G; it does not identify those totals.

At c in C_min, f_c=g_c. With eta=2^(u/K), u a positive multiple
of d, we have eta>=tau. Commutation with H gives

```text
(Hf)_c/f_c-(Hg)_c/g_c
  = (eta^2*Z_(c-2r)-eta*Z_(c-r))/G_c > 0.
```

The last inequality follows from eta*alpha^(K-1)>1 and the strict
cofactor bounds. Choose c attaining the target maximum. The source
maximum is at least its source value there and is strictly larger.
This proves the statement including tied minimum layers.

The count hypothesis can be checked using integers alone:
2^(A*(K-1)) < 2^d*3^(K*(K-1)). Positive common forcing scales
both maxima. If the source has primitive period K, the target's
primitive period is at most K, so strict maximum decrease gives
lower lexicographic rank. For an ordinary source with A<2K, the
target cannot be the fixed odd state one, whose exponents are all two.
The same proof for odd m>1 replaces three by m throughout.

## Positive amplitudes as another rank certificate

For nonnegative c_s, the transported coefficients w_(l,s) in L2646
remain nonnegative at each target phase, with the same support and
sum one. In a primitive deterministic cycle all source states are
distinct. If at least two distinct shifts have positive weight, every
target state is a strict convex average below the source maximum.
This requires no count bound, but does require an admitted integral
target before it can be used for ordinary rank descent.

## Why the signed hypothesis cannot simply be dropped

Take e=(1,2,1,2,1,2,1,5), v=(1,4,1,3,1,1,1,3), (K,A)=(8,15),
b=26207, E=1, Q=T^2. The multiplier Phi(Q)^(-1) gives
c=(4,0,-4,0,4,0,3,0)/7. Its odd denominator is a unit at the full
D, and both source and target are positive literal integer cycles.
Their maxima are 122731 and 124291 respectively. Thus full
integrality and word admission do not alone imply signed rank descent.
The count bound fails in this example. Its changed forcing means it
does not refute an ordinary-only rank or admission conjecture.

The tied-layer finite check at (K,A)=(10,16) includes a pair with
two minimizers, maximum 653 to 557 at forcing 13. Both words have
primitive period five. It tests the tied-layer identity, not existence
of a primitive period-ten source. The proof handles ties in general.
