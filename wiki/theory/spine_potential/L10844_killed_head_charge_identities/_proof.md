---
name: theory/spine_potential/L10844_killed_head_charge_identities/_proof
desc: "Finite head boundaries give a signed-defect telescope and a positive carry charge without a coercive norm estimate."
tags: []
sources: []
created: 2026-10-28T22:37:23Z
updated: 2026-10-28T22:37:23Z
---

# theory/spine_potential/L10844_killed_head_charge_identities/_proof

***

**Verification.** Author-recorded complete identities and conditional argument.
The positive-defect finiteness hypothesis is unproved.

The source and root law are those of
[[theory/spine_potential/L10843_sampled_half_descent_renewal/_index|L10843]],
and the notation is fixed in the [claim](_index.md). The root z is a permanent
label: a later current state x does not replace the head's threshold z/2.

## Guarded transfer and finite boundary

Iterating the deterministic kernel gives

```text
f_g(z,x)=b(z)lambda_tau_g(z)^sigma 1_(g<gamma(z))1_(x=R^g(z)).
```

An ordinary even predecessor of y is 2y, with coefficient 2^(-sigma).
An odd predecessor is (2y-1)/3, with coefficient (3/2)^sigma, only when
y=2 mod 3 and that predecessor is a positive odd integer. Reverse h steps
with these guards and retain x only when ell(x)=h. These are the exact
variable-window inverse rules, followed by the survival test y>z/2.
There is no fresh parity distribution in this kernel.

Finite reindexing proves KF_N=F_N-f_0+f_N. It holds with original source,
ordinary time, and odd count retained as separate formal labels. A head's
exit is removed only from that head; its full continuation is retained in
the next root's b. A head without an exit continues indefinitely.

Every fixed B_H has finitely many roots, finite b(z), and finite window
coefficients at every finite age. Hence all U_(H,g) are finite. Pairing
the finite identity with 1 and reindexing gives

```text
(1-rho)sum_(g<N)U_(H,g)
 =U_(H,0)-U_(H,N)+sum_(g<N)[U_(H,g+1)-rho U_(H,g)].
```

The outgoing U_(H,N) is retained. A finite total of positive defects bounds
the left side by sum_H b(B_H) plus that total. Monotone convergence over
finite H and N then proves D<infinity. Conversely each positive defect is
at most U_(H,g+1), so its total is at most D if D is finite. This proves
the equivalence, not a source price for either side.

## Carry pairing

Positive carry gives C_R(x)>=1 and, for q(z,x)=x^(-sigma),

```text
K^*q(z,x)=x^(-sigma)C_R(x)^(-sigma)1_(R(x)>z/2).
```

Pair KF_N=F_N-f_0+f_N with q. The result is precisely the charge identity
on the card. First restrict root bands and then pass to their union:
all charges are nonnegative and the terminal q-mass is at most its initial
mass sum_z b(z)z^(-sigma)<infinity. Thus no infinite unweighted quantities
are subtracted. The charge does not dominate the desired unweighted mass;
[[theory/spine_potential/L10848_uniform_surviving_carry_charge/_index|L10848 gives the exact failure of uniform coercivity]].

## Image and even-ray guards

Every R(x) is nonzero modulo 3. For x>=2, either its first floor(log_2 x)
inputs are all even, in which case x is that power of 2 and R(x)=1,
or an odd step occurs and lands at 2 mod 3. Every subsequent even or odd
step preserves nondivisibility by 3. Also R(1)=2. Thus b(z)=w(z) at every
multiple of 3, since no completed sampled reset can land there.

For x>=2 and k>=0, the first window of 2^k x has k extra halvings, so
R(2^k x)=R(x). All subsequent sampled states agree and, for g>=1,
the cumulative lambda of 2^k x is 2^(-k) times that of x. Therefore
S(2^k x)=1+2^(-k sigma)(S(x)-1) as an extended nonnegative sum.
The exception x=1 is necessary. This formula retains the original source
price and the even conjugation; it does not reprice the source at x.
