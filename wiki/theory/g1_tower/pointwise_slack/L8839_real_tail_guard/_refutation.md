---
name: theory/g1_tower/pointwise_slack/L8839_real_tail_guard/_refutation
desc: |
  Complete author-recorded argument for L8839.
tags: []
sources: []
created: 2026-10-28T02:39:59Z
updated: 2026-10-28T02:39:59Z
---

# theory/g1_tower/pointwise_slack/L8839_real_tail_guard/_refutation

***

Take D_0=D_1=601, K_0=K_1=1000, C_0=1 and C_1=2^950-5.
Let R be the least nonnegative residue

```text
R=[2^2000-3^601-2^1000(2^950-5)] * 3^(-1202) mod 2^2001,
M=R if 3 does not divide R, and M=R+2^2001 otherwise.
```

R is odd, so M is positive and prime to six. The resulting two banks
are the exact integer quotients in the edge identities; their
positivity and primitivity are checked directly. Both individual
floors and both guards are integer-power comparisons. The envelope
m_j 2^B_j<=M 3^B_j holds at both endpoints, giving c=0.

Nevertheless the two-term tail is

```text
epsilon=(3^601+2^1000(2^950-5))/3^1202 > 1.
```

The exact checker validates each clause. Every positive infinite
extension, if one existed, would have at least this much tail; no such
extension is asserted. This fixed finite CRT construction is used only
to refute the stated finite deduction.

The failed reasoning bounds C_i/3^D_i below one half, but the recurrence
epsilon_i=C_i/3^D_i+(2^K_i/3^D_i)epsilon_(i+1) contains an amplifier
which the guard allows to exceed one. Controlling that amplifier is
an additional obligation.

**Verification record.** Author refutation and exact finite replay;
no independent review or formalization is asserted.
