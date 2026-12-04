---
name: theory/g2_divergence/L4979_ordinary_short_past_family/_proof
title: "Ordinary complete-future hits with logarithmic recent pasts - proof"
desc: |
  Ordinary complete-future hits with logarithmic recent pasts.
tags: []
sources: []
created: 2026-10-27T23:40:00Z
updated: 2026-10-27T23:40:00Z
---

# Ordinary complete-future hits with logarithmic recent pasts - proof

***

This proves [[theory/g2_divergence/L4979_ordinary_short_past_family/_index|L4979 at its stated scope]].

Use the original complete starred sets of L4971 at b>=12. In the coordinate
z=x+1, put D={z>=4:v2(z) in {2,3}}, X=2^b and
f_d(z)=(3^d z+2^d)/2^(d+1). The future first crosses binary cost b+1
and ends in D. The backward word first crosses odd cost
K_b=min{k:3^k>2X}, with a positive oldest endpoint of exact depth two or
three. Terminal two is owned only when its oldest endpoint is not divisible
by three. F_b* restricts the source to [17X/16,31X/16]; P_b* restricts its
oldest endpoint to the common interval of its complete depth counts.
These are literal integer sets, with all real and endpoint guards.

Let

```text
W=(3,3,2,2,2,3,3,3), J=29,K=21,
E=10795576264, D=3^21-2^29=9923482291,
k=3824077248,
M=39693929160=4(D-1),
a_n=(k*2^(29n)-E)/D,     b_n=29n-2.                 (T1)
```

The ordinary baseline a_1=206886632 has precisely the displayed depth
word and terminal 4030963880 of depth three. The exact modular certificate
2^(29M)=1 modulo D is checked by repeated squaring; no primality claim
about D is needed. For n=1 mod M, a_n is an ordinary integer.

The branch for W is (3^21 z+E)/2^29, with negative fixed point -E/D.
The baseline proves its finite binary cylinder. The fixed-point equation
then proves the itinerary W^infinity of that two-adic point. Since

```text
a_n = -E/D mod 2^(29n),
```

the **ordinary** a_n follows W^n. The terminal value, as an exact integer,
is (k*3^(21n)-E)/D. Since M is divisible by four, its residue modulo 16
equals the baseline terminal residue 8. Positivity follows from a_n>0
and the original positive forward blocks.

All these a_n lie in the same relative interior of their prescribed bands:

```text
a_n/2^(b_n) = 4k/D - 4E/(D*2^(29n)).
```

The baseline is above 17/16 and the limiting ratio 4k/D is below 31/16,
by exact integer comparisons. The last letter of W is three, so
29n-4 < b_n+1 <= 29n. Thus W^n is the original *first-crossing* future
word, not an arbitrarily long word substituted for that cut. Its terminal,
current depth and ordinary band interval all remain as originally defined.

For r>=2 impose

```text
a_n+4 = 0 mod 3^(2r+1).                            (T2)
```

Here v3(k)=v3(E-4D)=2 and v3(a_1+4)=4. Write n=1+Mt and set

```text
B=2^(29M),
U=((E-4D)/9) * ((k/9)*2^29)^(-1)
       mod 3^(2r-1).
```

Then U=1 modulo 9, and (T2) is exactly
B^t=U modulo 3^(2r-1). The elementary binomial lifting identity gives
v3(B-1)=2: for even e, v3(2^e-1)=1+v3(e/2), and v3(M)=1.
It also gives

```text
v3(B^(3^j)-1)=j+2.
```

Consequently one and only one new ternary exponent digit solves each
successive congruence. There is a unique t_r modulo 3^(2r-3), with
0<=t_r<3^(2r-3). Choose

```text
n=1+M*(t_r+3^(2r-3)).                              (T3)
```

Adding further whole multiples of M*3^(2r-3) gives infinitely many n
for each fixed r. Formula (T3) ensures n>r as well as all forward guards.

The r ordinary inverse twos are now literal:

```text
z_(old,i)=8^i*(a_n+4)/9^i-4,       1<=i<=r.         (T4)
```

They are integers by (T2). Since a_n=8 mod16, a_n+4 has binary valuation
two; hence every displayed oldest value has depth two. They are positive:
the multiplier (8/9)^i is greater than 2^(-i), and b_n-r>=3 gives an
oldest value at least four. They are all 2 modulo 3 by the extra ternary
digit in (T2), so the terminal-two canonical guard is retained. For a
pure-two type the original common interval has no carry spread, and the
literal band endpoint relation puts the oldest value in that interval.

These are simultaneous future and shorter-past **zero hits at the same
ordinary integer**. There is no shifted translation or family of formal
words standing in for an integer.

## Size, exact first tests and scope

The selected representatives satisfy

```text
29M*3^(2r-3) < b_n < 58M*3^(2r-3)+29.
```

Therefore 2r=log_3(b_n)+O(1). In particular a replacement past odd-cost
cut at most (1-epsilon)log_3 b is met along this family for every fixed
epsilon>0 and all sufficiently large r. The original K_b is instead
linear in b; that is a fundamentally longer guard, and is not obtained.

The first eight exact lifting tests use r=2,3,4,5,8,12,32,64. For example,
r=2 gives n=198469645801 and b=5755619728227. The integer itself is
specified by (T1), without allocating its trillions of binary digits.
The integer expression, modular certificates, monotone real inequalities,
and complete word formulas are the retained evidence. This is exact CRT
cylinder construction, not a brute-force orbit census or a probabilistic
residue heuristic.

An independent modular replay finds the entire canonical recent past of
each displayed test and its next divisibility failure:

```text
r=2:       (2,2,3), then 2z-1=6 mod9;
r=3:       2^3,     then 2z-1=3 mod9;
r=4:       2^5,     then 2z-1=6 mod9;
r=5:       2^6,     then 2z-1=6 mod9;
r=8,12:    2^r,     then 2z-1=6 mod9;
r=32,64:   2^r,     then 2z-1=3 mod9.
```

Their real positivity follows from b minus the finite replay length,
and the stored ternary precision still has at least four unused digits
when it detects failure. Thus these eight examples do **not** belong to
the original full P_b*. They are concrete adversarial inputs for the
shortened-past proposal, not claimed counterexamples to the original
P5 count or to L528.

This also explains why the periodic-approximant height bound is respected:
the source a_n itself grows like 2^(29n), while its fixed approximant
denominator D is held. No one fixed positive integer is carried through
all these examples. The family says nothing about occupancy of a positive
fraction of the original lacunary labels, or about a fixed number of
oldest-end decoder checks at the *original* complete type. Those are
different assertions and must not be called refuted by (T1).

The positivity and ordinary-source construction are specific to the stated
ternary branch; no exclusion theorem is deduced for either signed or quinary
controls. The shared evidence replays their positive cycles independently.


**Verification record.** Author-recorded. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/selected_zero/band_selection/complete_prefix/type_transfer/zero_fibre/evidence/_index|The shared
finite checks]] cover the declared instances; no independent assessment is claimed.
