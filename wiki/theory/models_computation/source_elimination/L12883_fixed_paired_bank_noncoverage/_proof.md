---
name: theory/models_computation/source_elimination/L12883_fixed_paired_bank_noncoverage/_proof
title: "Every finite concrete paired bank misses ordinary sources: proof"
desc: "A negative virtual guard and an exact binary isometry obstruct every finite concrete selected-head bank, without producing a bad infinite positive orbit."
tags: []
sources: []
created: 2026-10-29T19:45:00Z
updated: 2026-10-29T19:45:00Z
---

# Every finite concrete paired bank misses ordinary sources: proof

***

The ordinary entrance, including all original clocks and native words, is
proved in the linked
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/paired_carry/traces|entrance and trace page]].
Here a centered relation means an identity between affine maps of v:
F(1+v)-1=lambda*(G(1+6561v)-1) for a constant positive rational lambda.
It is not the vacuous choice of a new numerical ratio at one value of v.
Such an identity is equivalent to equality of the affine preimages of 1.

Use the virtual parameter v=-3. The virtual source is -2, with native
path E followed by O forever, remaining at -1 after its first letter.
Its prefix E O^s has map and root

```text
F_s(1+v)=3^s*(v+3)/2^(s+1)-1,
r_s=4*(2/3)^s-3.
```

For s>=2 this exceeds 1+v at every v>0: the slope difference is
at least 9/8-1 and the constant difference at least 27/8-2, both
positive. Hence only source clocks 1 and 2 could strictly decrease.

At source clock 2, the root is -1/3. A matching head word would take
the integer 1+6561*(-1/3)=-2186 to 1. An integer-to-integer E/O
word must be native at that input: the first wrong parity introduces
a binary denominator that subsequent odd multipliers cannot cancel.
But the native 3x+1 map preserves negative integers. No such word exists.

At clock 1, the root is 1, so a matching head word would take 6562 to
1. If it also follows the virtual head -19682, its length M is at most
2. Indeed two integers with the same length-M native parity word are
congruent modulo 2^M: their difference after the common word is their
initial difference times an odd power of 3 divided by 2^M. Here the
initial difference is 26244=4*6561. The only virtual head prefixes
of length at most 2 are empty, E, EO; at 6562 they give respectively
6562, 3281 and 4922, never 1. This excludes every decreasing centered
pair along the virtual streams, including arbitrary head length.

There is no uniform affine merger either. The virtual source takes only
-2 and -1. The actual negative head orbit from -19682 has 40 transient
steps and then the cycle

```text
-61,-91,-136,-68,-34,-17,-25,-37,-55,-82,-41.
```

Its full 51 distinct states contain neither -2 nor -1. The
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/paired_carry/evidence/_index|exact checker reconstructs this finite trajectory and its closing cycle]].
An affine merger identity would remain a merger at v=-3, a contradiction.

To realize each finite guard with ordinary positive inputs, put
A=3^(243*2^3940). The elementary binary lifting formula gives
v2(A-1)=3942 and, for nonzero integers d, v2(A^d-1)=3942+v2(d),
interpreting negative d in the odd-denominator rationals. Consequently

```text
W(t)=(A^t-1)/2^3942,
v2(W(t)-W(s))=v2(t-s),
v2(v(t)-v(s))=v2(t-s).
```

Thus t -> v(t) is a permutation modulo every 2^K. Its odd residues
have odd preimages, and each has infinitely many positive odd preimages
in one arithmetic progression. Choose K>=3 at least as large as all
bank word lengths and impose v=-3 modulo 2^K. Every bank word that
is native on these inputs follows the corresponding virtual stream.
No centered decreasing identity is possible by the preceding argument.
Each nonidentity numerical merger is one affine equation in v and
therefore removes at most one value. Delete these finitely many values
from the progression.

Finally a source prefix of length at most K after the entrance follows
at most 3942+K letters from 3^N-1. Every positive native step is at
least half its input, so its endpoint is at least
(3^N-1)/2^(3942+K). For all sufficiently large t in the progression
this exceeds 2^N>n. An explicit sufficient bound is
N>=2*(3944+K)+1: here N is odd, and with N=2m+1 the inequality
3^N>2^(N+m) follows from 3*9^m>2*8^m. The spare powers of 2
absorb the subtraction of 1. This excludes original-price descent.

Infinitely many positive ordinary inputs remain. The selected input
depends on the finite bank. No single positive orbit has been shown
to avoid every unbounded adaptive bank. In particular another smaller
original, a noncentered decreasing macro or a parameterized clause with
unbounded word lengths is outside the conclusion. The virtual negative
input is used only to prescribe finite native guards.

**First adaptive repair.** For actual v>0, put H=v2(v+3) and
v+3=2^H*w with w odd. Unlike the virtual v=-3, this valuation is
finite. Source E O^(H-1) reaches 3^(H-1)*w-1. For H>=5 and
3^(H-1)*w=3 modulo 4, exactly one E follows and the endpoint
(3^(H-1)*w-1)/2 exceeds 2^H*w-2=1+v, since
3^(H-1)>2^(H+1). The isometry realizes these finite guards with
positive originals. The exact first fixtures H=5,8,12,16 use respectively
t=17,689,15793,241073. This unbounded first-exit rule is outside the
finite-bank theorem but still does not provide decrease. Later packets
and other originals remain open possibilities.
