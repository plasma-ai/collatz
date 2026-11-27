---
name: theory/g0_cycles/shifted_gcd/L2745_restricted_digit_potential/_proof
title: "Fixed digit potentials on the exact all-phase domain"
desc: "Author-recorded argument for L2745."
tags: []
sources: []
created: "2026-10-27T14:30:00Z"
updated: 2026-10-27T14:38:35Z
---

# Fixed digit potentials on the exact all-phase domain

***

Author-recorded, without independent review. The proof works on the actual
common-q, all-phase integer domain. It is a
barrier to a particular proposed proof mechanism, not a cycle exclusion.

Fix delta>=2, M=2^delta-1, and 0<q<M with gcd(q,6M)=1. Put r=q/M.
The vertices are positive ordinary integers u coprime to q. An edge u->v
has an integer k>=0 and satisfies

    2^(1+delta*k) v = 3u + q (2^(delta*k)-1)/M.

These are the literal rows for n=2M u-q. In this domain every n is
positive, odd, greater than q, and reduced over q. No independently
selected residues are used below.

## Statement

For a fixed W>=1 let w(0)=0 and

    F(u)=sum_(j>=0) w(floor(u/2^j) modulo 2^W).
    P(u)=a bit_length(u)+F(u)+R(u),

where a,w are real and R has finite image. If P is nonincreasing on every
admissible edge above any fixed finite threshold, then F is a bounded
binary boundary term and a=0. Consequently P cannot be strictly decreasing
on every admissible edge with k=1. In particular it cannot supply strict
descent on every contracting edge of this partial map.

The same result holds for additive windows with weights periodic in the
bit position, and for a potential applied to n=2M u-q instead of u. Thus
fixed base-2^delta digit weights, finite head/tail corrections, and finite
residue corrections are included. For an arbitrary bounded R, the proof
excludes a uniform positive decrease on contracting edges; finite image is
needed for the stronger pointwise strictness conclusion stated above.

## 1. Actual integer inverse chains

Let B=2^(delta+1) and A=B-3=2M-1. Both are fixed here; A is prime to
three. The k=1 branch is

    B v=3u+q.

For any chain length h, choose a large integer endpoint z satisfying

    A z=q modulo 3^h,       z=1 modulo q.

CRT applies because q is prime to three; when q=1 the second condition
is empty. Define t=(A z-q)/3^h and

    u_j=(q+B^(h-j)3^j t)/A,       0<=j<=h.

Since B=3 modulo A and q+3^h t=A z, each u_j is an ordinary integer.
Every adjacent row is B u_(j+1)=3u_j+q, including its exact dyadic
valuation in n coordinates. Every u_j is coprime to q: the row preserves
that property in both directions, since B and three are units modulo q.
Taking z large makes the entire chain positive and above any prescribed
threshold. This works even if q shares a factor with A; no cancellation
of A modulo q is made.

The endpoint z can have any prescribed repeating binary word in all but
a bounded number of its low bits. To see this for a prescribed word Q,
repeat Q to length N, clear a low field of length ell with
2^ell>2q3^h, and put the CRT residue into that field. With h fixed this
changes O_h(1) windows. If the repeated word has asymptotic value
alpha*2^N, then

    z=alpha*2^N+O_h(1),
    u_0=(B^h/3^h) alpha*2^N+O_h(1).

For Q all zeroes use the isolated leading digit 2^N; for Q all ones
use 2^N-1. Clearing and refilling a bounded low field preserves their
limiting window means. This is a finite ordinary-integer construction,
not just a 2-adic existence argument.

## 2. The periodic means collapse

Let a(Q) be the mean of w on the cyclic W-windows of Q, and let

    a_U=2^(-W) sum_b w(b).

Monotonicity along the chain in section 1 gives

    P(z)<=P(u_0).

First let N tend to infinity with h fixed. Length/N tends to one at
both ends and R/N tends to zero. Once h exceeds the fixed power of
three in alpha's numerator, the rational (B^h/3^h)alpha is nondyadic.
Its binary period has bounded runs of either digit, so the O_h(1)
perturbation changes only boundedly many trailing digits. Hence

    a(Q)<=a(alpha/3^h).

The binary W-block frequencies of a fixed odd-denominator rational
alpha divided by 3^h tend to 2^(-W). For completeness, write its reduced
denominator b*3^s with gcd(b,6)=1. Choose an even J with 2^J=1 modulo b.
The elementary identity v_3(2^J-1)=1+v_3(J) implies that the powers of
2^J modulo 3^s fill one residue class modulo a fixed power of three.
CRT makes the normalized residues a uniform grid of mesh tending to
zero. Partitioning a binary period into its J phase classes shows that
each dyadic W-cylinder has its interval length as the limiting frequency.
This elementary grid argument makes no assertion about normality of the
digits of powers of three.

Let h tend to infinity only after taking N to infinity. It follows that
a(Q)<=a_U for every periodic Q. On the binary de Bruijn graph, put edge
weight a_U-w(b). Every circuit has nonnegative weight. Shortest-path
potentials therefore make each edge weight a nonnegative reduced cost.
Summing over all edges gives zero, since every vertex has equal in- and
out-degree and sum_b(a_U-w(b))=0. Each reduced cost vanishes. The zero
loop and w(0)=0 force a_U=0. Thus w is a coboundary. Summing its windows
telescopes to a bounded function of the low W-1 bits.

This derives the implication with the actual branch
B v=3u+q and the exact denominator constraint. It does not assume that
the old full-map theorem automatically applies to a restricted domain.

## 3. Length and finite boundary corrections cannot repair it

After section 2, P(u)=a bit_length(u)+H(u), with H of finite image.
There are arbitrarily long admissible expanding chains

    u_j=3^j 2^(h-j) v,       0<=j<=h,

where v is positive and coprime to q. They consist of exact k=0 rows.
The endpoint length difference is h log_2(3/2)+O(1). Monotonicity
forces a<=0. The inverse chains of section 1 consist of h contracting
k=1 rows and have endpoint length difference
-h log_2(B/3)+O(1). Choosing their integer parameter sufficiently large
keeps every state above the threshold. Monotonicity forces a>=0.
Thus a=0. A strictly decreasing chain of arbitrary length cannot lie
in the fixed finite image of H. For a bounded infinite-image H, the
same argument rules out a uniform positive decrease, as stated.

## 4. Periodic position weights and physical numerators

For position period s, give each phase zero weight on the all-zero window.
Take N and the inverse-chain length h to be
multiples of s. Then the binary shift B^h changes no position class.
In the grid argument choose J divisible by 2s. Each position class
still has uniform W-window frequencies after division by 3^h. Replace
the de Bruijn graph by its product with the s-phase cycle. It is strongly
connected and has equal in- and out-degree. Every circuit spells a word
of length divisible by s, so the same nonnegative-cost argument applies.
The zero circuit visits all phases and forces the uniform mean to zero.
Its coboundary telescopes to a bounded boundary term, which can include
length modulo s. If windows are instead summed only below the bit length, normalizing
nonzero zero-window weights adds a linear length term and such a bounded
periodic remainder. Section 3
then applies. This includes counting base-2^delta digits.

For a potential of n=2M u-q, prescribe the high binary digits of the
endpoint n, choose u in the corresponding interval of length greater
than q3^h, and satisfy the same CRT conditions as section 1. Thus the
endpoint n has leading value alpha*2^N while its initial n has leading
value (B^h/3^h)alpha*2^N. The low-field changes remain bounded at fixed h.
The mean argument and both length comparisons are unchanged. All these
n are the actual common-denominator numerators, with n=-q modulo 2M.

## Checks and limits

The shared evidence replays 450 exact inverse chains across six parameter
pairs, five prescribed binary patterns and lengths one through fifteen.
Ten retained duals balance window counts exactly over rational weights,
for widths one through four in both coordinates and position-period-three
width-three windows. The proof above supplies the unbounded quantifiers;
these finite checks test its formulation. No floating solver is used in replay.

This is a barrier to the stated potential class, not a cycle exclusion.
It preserves all sign, multiplier and offset controls because it supplies
no exclusion for any map. It leaves open potentials required only on
cycles, adaptive or unbounded windows, nonadditive functions and arguments
using the closing equality to control exceptional edges.
