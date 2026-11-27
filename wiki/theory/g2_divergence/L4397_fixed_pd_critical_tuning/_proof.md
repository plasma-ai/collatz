---
name: theory/g2_divergence/L4397_fixed_pd_critical_tuning/_proof
title: "Proof: Sharp critical source tuning"
desc: "Odd progression rounding preserves the nonzero evaluation and all transport rows, with exact content three and an order-uniform normalized companion bound."
tags: []
sources: []
created: 2026-10-27T16:47:25Z
updated: 2026-10-27T16:47:25Z
---

# Proof: Sharp critical source tuning

***

Use L4394's actual pd-supported selector gamma_0 before adding the
normalized companion. Its refinement h is fixed independently of m.
Take the later companion eta=e_T-e_j from L4392, with both starts
beyond the support of gamma_0. All its aligned rows through m+1 vanish.
Choose the onset so that h+k_t>=1. At endpoint T the complete pairs are

```text
A_0 z_0+B_0=3*2^(T+m),   A_0 even and divisible by three,
image(eta)=(C,-z_0 C),
C=3^(h+k_T)-2^(T-j)3^(h+k_j).
```

C is odd, nonzero and divisible by three. For every odd n, the selector
gamma_0+n eta has the same transport target and nonzero evaluation.
Its source is odd and divisible by three. Since the evaluation's odd
part is exactly three, the entire pair gcd is exactly three. Put

```text
V=2^(T+m),   a_0=A_0/3,   c=C/3,
a=a_0+n c,   b=V-z_0 a.
```

The pair (a,b) is primitive, a is odd, and a z_0+b=V. All statements
refer to the same original seed and selected indices, including zero
coefficients at omitted intervening pd starts.

For z_0>1 the real convex function f(a)=|a|+|V-z_0 a| has its
unique minimum V/z_0 at a=V/z_0. The available a form a progression
of step 2c. Its minimum is attained at one of the two points bracketing
V/z_0, equivalently the stated two odd n. One of these points is within
|c| of V/z_0, and f is (z_0+1)-Lipschitz. Therefore

```text
V/z_0 <= H <= V/z_0+(z_0+1)|c|.
```

The lower bound also follows directly from the fixed-integer consumer.
With X_t=3^k_t/2^t, exact normalization gives

```text
X_t=3^(theta_t)/(1+c_t),   0<X_t<3,
C/2^T=3^h(X_T-X_j),
|c|<3^h 2^T.
```

Substitution gives the stated uniform height bound and, after division
by V and taking logarithms, the two surplus bounds. Their difference
tends to zero with m. This optimizes the single-companion scalar family;
it cannot produce surplus exceeding the integer ceiling.

The supports are disjoint, so the full coefficient cost is exactly

```text
||gamma_0+n eta||_1=||gamma_0||_1+2|n|,
|n| <= (V/z_0+|a_0|)/|c|+2.
```

No estimate independent of the companion size or occurrence time is
claimed for this norm. The result estimates the complete primitive pair,
not a raw weighted lift after discarding a source or odd denominator.

For a literal finite test, the completed seed x_0=27 has an exact
original-pd bank in [3,37]. At h=0, its existing unit lifts multiplied
by three and later repeats j=70,T=72 give C=-36472996377170786403.
At m=4,8,12,16 the minimizing odd multiples are respectively
-221,-3551,-56821,-909141. Their primitive precisions are 76,80,84,88;
all contents are three. The differences log_2(28)-surplus are about
0.159081, 0.00365112, 0.000228068, 0.0000138568. Exact rational
height inequalities, not these rounded displays, are checked.
The finite convergent trajectory is a control; conditional infinite
availability comes from the written hypotheses of L4394 and L4392.

The algebra of source progression rounding also applies to other maps
when its hypotheses hold. Signed positive cycles do not supply DIV/H2
availability. The full-digit seed-four source-zero filter still has
primitive precision zero. No exclusion of the changed quinary map,
or of 3x+1 itself, is inferred from critical tuning.
