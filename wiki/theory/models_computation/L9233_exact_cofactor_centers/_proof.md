---
name: theory/models_computation/L9233_exact_cofactor_centers/_proof
title: "Proof of the exact center and boundary formulas"
desc: "Recurrence, root uniqueness, sharp cancellation and ordinary integer successor transport."
tags: []
sources: []
created: 2026-10-28T03:46:30Z
updated: 2026-10-28T03:46:30Z
---

# Proof of the exact center and boundary formulas

## Limit and root

Squaring \(9^{2^h}=1+2^{h+3}A_h\) gives

\[
A_{h+1}=A_h+2^{h+2}A_h^2,\qquad A_0=1.
\]

Each \(A_h\) is odd. Successive differences have valuations \(h+2\), so the
limit exists and \(v_2(L-A_h)=h+2\). In particular \(L\equiv5\pmod8\).
The convergent logarithm series, divided by \(2^{h+3}\), identifies
\(L=\log(9)/8\): the higher logarithm terms tend to zero in this quotient.

For distinct exponents of the same parity, the binomial expansion of
\(9^a\), initially for integers and then by continuity, gives

\[
v_2(3^a-3^b)=2+v_2(a-b).
\]

Thus the even residues modulo \(2^N\) map bijectively to \(1+8\mathbb Z_2\)
modulo \(2^{N+2}\). Since \(-1/(27L)\equiv1\pmod8\), the root \(\eta\)
exists and is unique. This also justifies bit lifting: at every new bit exactly
one compatible even lift solves the congruence. The retained independent check
gives \(\eta\equiv1120710636\pmod{2^{32}}\).

## Exact correction and cancellation

For positive odd \(u\), \(A_h(u)=uLE(2^{h+3}uL)\). If \(u\equiv1\pmod8\),
then \(A_h(u)\equiv5\pmod8\) for \(h\ge2\). Its corresponding even root is

\[
x^*=\eta-\frac{\log u}{\lambda}
              -\frac{\log E(2^{h+3}uL)}{\lambda},\qquad
3^{x^*+3}A_h(u)=-1.
\]

Subtracting this identity from the value at \(h\) and applying the similarity
proves \(s(h,u)=v_2(h-x^*)\). The analytic power series gives

\[
x^*=\eta(u)-2^h u-\frac{2^{2h+1}}3u^2L
                    +\frac{2^{4h+4}}{45}u^4L^3
                    +O(2^{6h+10}).
\]

For completeness, write \(\log E(z)=z/2+\log(\sinh(z/2)/(z/2))\).
The latter logarithm is even, and its first terms are \(z^2/24\),
\(-z^4/2880\), and \(z^6/181440\), by direct series multiplication.
The degree-six term, after division by \(\lambda\), has valuation
\(6h+10\). For higher terms, the coefficient of degree \(n\) in
\(E(z)-1\) has valuation at least \(-n\). Expanding the logarithm therefore
bounds its degree-\(n\) coefficient below by
\(-n-\lfloor\log_2 n\rfloor\ge-2n+1\).
Only even degrees occur beyond the linear term. For even \(n\ge8\),
substitution of \(v_2(z)=h+3\) and division by \(\lambda\) gives valuation
at least \(n(h+1)-1\ge6h+10\) when \(h\ge2\). This proves the stated
remainder without a transcendence or Bernoulli-number premise.
Only the weaker first-order fact
\(x^*-\eta(u)=-2^hu+O(2^{2h+1})\) is needed for the claim; it also follows
directly from the logarithm series without Bernoulli numbers.

The correction has valuation exactly \(h\). Unequal valuations give the two
nontie cases. In the tie case the two leading odd units cancel, giving only
\(s\ge h+1\). Direct modular powers for

```text
(h,u,k,s) = (2,57,2,3), (4,97,4,5), (6,345,6,7),
            (8,3537,8,9), (10,7561,10,11)
```

prove sharpness. These are finite integer witnesses, not digit-pattern evidence
for any uniform estimate.

## Actual successor

For an odd input, adding one makes \(o\) act by multiplication by \(3/2\).
After the even letter at \(Z\), the value plus one is
\((3^{h+3}A_h(u)+1)/4\). Dividing out exactly its \(2^s\) gives
\(3^sw-1\) after exactly \(s\) odd steps, with the stated positive odd \(w\).

More generally, at the positive even state \(B=3^s w-1\), the actual even
letter gives value plus one equal to
\((3^{s+\epsilon}w+1)/4\). This numerator is divisible by four precisely
because \(\epsilon\) chooses the literal branch. Its valuation is finite,
so the next \(t\) and \(w_{\rm next}\) are nonnegative and positive odd
integers respectively, and exactly \(t\) odd letters reach
\(3^tw_{\rm next}-1\).

For \(h=4,u=1\), \(A_4=14476720225405\), the pair is
\((s,w)=(3,989393347905023)\), and the next pair is
\((2,5008803823769179)\). Modulo \(2^{32}\), this \(w\) is \(386631167\),
whereas \(A_3(w)\) is \(253414627\). This explicitly rejects exponential
family closure.

Every prescribed pair \(s,t\ge0\) is realized on the \(u\) branch by taking
a positive odd \(w\) with

\[
3^{s+1}w\equiv2^{t+2}-1\pmod{2^{t+3}}.
\]

For \(\Phi(s,w)=\alpha s+\beta\log_2 w\), where this logarithm is real and
\(\beta>0\), the change is

\[
(\beta\log_2 3-\alpha)s+(\alpha-\beta)t
+\beta(\epsilon\log_2 3-2)
+\beta\log_2(1+(3^{s+\epsilon}w)^{-1}).
\]

Arbitrarily large \(s\) at fixed \(t\), and vice versa, force incompatible
conditions \(\alpha\ge\beta\log_2 3\) and \(\alpha\le\beta\) for universal
decrease. This excludes this local linear rank, not ranks on completed returns.
