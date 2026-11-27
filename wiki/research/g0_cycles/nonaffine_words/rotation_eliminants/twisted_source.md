---
name: research/g0_cycles/nonaffine_words/rotation_eliminants/twisted_source
desc: "Weighted reanchoring retains the actual paired-half admission as an integer floor polynomial."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# research/g0_cycles/nonaffine_words/rotation_eliminants/twisted_source

***

## Exact twisted normal form for the actual antiperiod source

The integer two-frequency construction retains the wrapper. For w=4,8,
write P_w=(2,5,4,1^[w+3],2,1) and
Q_w=(3,1,1,2,5,1^[w],3,1,1), where an exponent in square brackets
denotes a repeated letter. The original halves are
U=(1,1,3)P_sigma(0)...P_sigma(n-1)(2,1,3) and
V=(5,1,1)Q_sigma(0)...Q_sigma(n-1)(1,1,2). Their literal family
and complete E cancellation are supplied by
[[theory/g0_cycles/L11668_antiperiod_fold_coalescence/_index|the antiperiod construction]].
Here C(W)=sum_i 3^(K-1-i)2^P_i uses length K and exponent prefixes P_i;
the prefix notation P_i is separate from the loop name P_w.
Take s loops P_0,Q_0 of type (0,0,4) and p loops P_1,Q_1 of type
(0,0,8), in Christoffel order, with gcd(s,p)=1. Write n=s+p and let

    Z=(2,1,3,1,1,3), Z'=(1,1,2,5,1,1).

Rotating U past its prefix (1,1,3) and V past its prefix (5,1,1) gives
U'=P_sigma(0)...P_sigma(n-1)Z and the analogous Q word V' ending in Z'.
Their half counts remain (t,R), with H=2^R-3^t. The original admission
is exactly preserved by the *weighted* rotated sum:

    C(U)+C(V) == (32/27)(C(U')+4 C(V')) (mod H).          (10)

The weight 4 cannot be omitted; the two rotated prefixes have different
exponent sums. Complete E cancellation is retained independently.

Let mu_b=2^a_b/3^k_b, mu_Z=2^11/3^6, modulo H. The exact relation is

    mu_0^s mu_1^p = mu_Z^(-1).

Let ell be the inverse of p modulo n in 1,...,n-1, and set
x=(1+s*ell)/n, y=x-ell. Thus px+sy=1. Define Theta=mu_0^x mu_1^(-y).
For v_j=j*p mod n, the prefix multiplier of the loop word satisfies

    lambda_j = Theta^v_j mu_Z^floor(ell*v_j/n).           (11)

Proof: if a_j,b_j are the two prefix block counts, then
v_j=p*a_j-s*b_j and the needed twist exponent is -y*a_j-x*b_j.
It equals (ell*v_j-j)/n=floor(ell*v_j/n), because j=ell*v_j mod n.
Multiplying (11) by the next block multiplier proves the same recurrence;
the terminal product is mu_Z^(-1). All powers are integers. No root of
mu_Z in the residue ring is assumed.

Consequently C(U')+4C(V') is, modulo H, the explicit polynomial

    sum_(v=0)^(n-1) f(v) Theta^v + J,

    f(v)=3^(t-k_b)(C(P_b)+4C(Q_b)) mu_Z^floor(ell*v/n),
    b=0 for v<s and b=1 otherwise,
    J=3^(t-6)(C(Z)+4C(Z')) mu_Z^(-1).                    (12)

Together with (10), vanishing of (12) is **equivalent to the full H
admission condition for this family**, not just a congruence at one prime.
It is still the admission equation, not a target cycle.

Absorb J into f(0). Multiplication by Theta-1 yields the boundary term
f(n-1)Theta^n-f(0), plus the interior terms

    sum_(v=1)^(n-1) (f(v-1)-f(v)) Theta^v.                (13)

The executed first test on (s,p)=(35,197), half counts (3578,5671), has
ell=53, (x,y)=(8,-45), twist heights 0 through 52, and 54 nonzero
interior differences, with a nonzero boundary. Its original full-H gcd
is 7. Three smaller pairs (1,1),(2,3),(3,5) also satisfy every identity.
This establishes the construction and disproves a three-boundary
collapse for this example. It does not prove that a useful eliminant
bound cannot be obtained from its structured floor coefficients.

The [[theory/g0_cycles/L11674_balanced_twisted_family_exclusion/_index|balanced Euclidean elimination]]
supplies a nonzero small numerator for this exact coding under its stated
ordinary-source inputs. Arbitrary loop orders and sources without an
actual half have no supplied reduction to this coding.
