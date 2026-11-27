---
name: theory/g1_tower/L10762_unit_toll_exact_closure/_proof
desc: |
  Author proof of L10762, with integrality and control scope explicit.
tags: []
sources: []
created: 2026-10-28T21:43:06Z
updated: 2026-10-28T21:43:06Z
---

# theory/g1_tower/L10762_unit_toll_exact_closure/_proof

***

Put $a_0=0$ and $a_i=K_0+\cdots+K_{i-1}$. Iterating the affine edges gives

$$2^N m_t=Q^t m_0+\sigma S_w,\qquad
S_w=\sum_{i=0}^{t-1}Q^{t-1-i}2^{a_i}.$$

Since $Q$ is odd and $N\ge1$, $\Delta_w=2^N-Q^t$ is nonzero and coprime
to $2Q$. There is exactly one rational periodic point,
$p_w=\sigma S_w/\Delta_w$. The numerator $S_w$ is positive and odd, so
positivity is equivalent to $\sigma\Delta_w>0$ and the reduced denominator
is $|\Delta_w|/\gcd(S_w,\Delta_w)$.

Let $Rw$ move the first letter to the end. Direct expansion yields

$$2^{K_0}S_{Rw}=Q S_w+\Delta_w.$$

Both $2$ and $Q$ are units modulo $\Delta_w$, so all rotations have the
same numerator gcd. If $p_w$ is integral, each rotated point has odd
denominator from the displayed rational formula, and denominator a power
of two from the edge recurrence. It is therefore integral. Its reduced
numerator is odd, hence the bank is odd. In each edge, reduction modulo a
prime divisor of $Q$ gives $2^{K_i}m_{i+1}\equiv\sigma$, so every bank is
coprime to $Q$. Positivity holds for every rotation. The following bank is
odd, which makes $K_i=v_2(Qm_i+\sigma)$ exact. This also proves every
prefix divisibility, rather than merely the initial return equation.

Splitting the sum at a block boundary proves

$$S_{AB}=Y_B S_A+X_A S_B,\qquad
\Delta_{AB}=X_A\Delta_B+Y_B\Delta_A,$$

where $X_A=2^{\sum A}$ and $Y_B=Q^{|B|}$. In particular, repetitions have
the same rational point as their base word. The integral banks of one
closed word are the objects used here; no compatible infinite orbit is
inferred from a family of words.

The proof is unchanged for $(Q,\sigma)=(3^d,-1)$ and $(5^d,1)$ on their
natural unit domains. The sign of $\Delta$ must be retained: replacing
$|\Delta|$ by $\Delta$ in the denominator criterion would lose the
negative-three control.


## Verification record

Author-recorded complete argument for the statement above. The shared exact evidence checks the specified identities, fixtures, and finite domains. It is not an independent review or a proof by finite enumeration. The dependency roles on the claim card identify all imported mathematical premises.
