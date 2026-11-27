---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/literal_joint_renewal/renewal_schedules/value_provenance/native_repairs
title: Native window, repetition and shadow tests
desc: "Exact finite native tests and formal-tape controls preserve the distinction between bounded symbolic depth and one positive integer orbit."
tags: []
sources: []
created: 2026-10-29T12:00:00Z
updated: 2026-10-29T12:33:55Z
---

# Native window, repetition and shadow tests

***

**Declared native construction.** At every actual full-pd cut of depth
at most 4, from bank entry until first descent, use all future window
lengths 1 through 12. The raw closing row for a word w is

    r_w=(2^|w|-3^#1(w), -C_w),
    r_w(X)=2^|w|(X-X_after_w).

Include all two-row combinations with both coefficients in {-2,-1,1,2},
and all three-row combinations of lengths 1 through 8 with coefficients in
{-1,1}. Divide the COMPLETE coefficient gcd, fix positive leading sign,
discard constant/zero rows, and deduplicate primitive rays. Pull every
survivor to the same unchanged original and pay (SV).

This is an optimistic native-operator diagnostic. It does not assert literal
positive partial-clearing provenance or replace the commission by full-kernel
optimization.

| Source | First descent | Tested cuts | min PK<=X^(3/4) | Pair M<X | R^2<=X at C=1 |
| --- | --- | --- | --- | --- | --- |
| 4194303 | 54 | 16, from 22 through 48 | 4 | 0 | 15 |
| 63728127 | 376 | 174, from 32 through 374 | 37 | 0 | 174 |
| 129999294555010143092735 | 100 | 14, from 77 through 96 | 0 | 0 | 14 |

The two rows minimizing M and the two minimizing R are selected separately,
each with distinct primitive directions and nonzero values. Every declared
combination is checked. At 4194303,t=22 the best R^2/X is about 648.048,
so a universal C=1 claim for THIS window family is false. Other finite
common-cut passes prove neither an all-letter schedule nor a uniform budget.
Absence of M<X also does not refute R<=C X^theta with its fixed n^2
conversion: these finite sources are large.

Consequence: bounded-window combinations furnish exact rows but no uniform
fixed-source recurrence bound. Enlarging height without paying its full cost
would repeat the discarded proxy mistake.

## Repeated-word aliases and bounded-depth formal tapes

For a word map F_w(x)=(P_w x+C_w)/H_w, put
G_w(x)=(H_w-P_w)x-C_w. Exactly,

    G_w(F_w(x))=(P_w/H_w)G_w(x).

Every copy of the same word therefore pulls G_w back to the SAME primitive
original ray. Q and the non-native core are unchanged. Long repetition may
provide one temporarily cheap direction; it does not acquire an independent
second direction. Repetition alone therefore does not supply renewal.

The retained replay: enumerate every repetition of 1,10,110,1110 beginning before
first descent. For each run of at least two copies, check the original ray,
Q and K at every block endpoint, including the last. All aliases agree.
Maximal repeat counts in that word order are

    4194303:                    (22,2,0,0),
    63728127:                   (9,5,3,2),
    129999294555010143092735:    (22,5,8,0).

**Repair attempted:** force repeatedly acquired, different bounded-word cycle
directions from bounded depth and positive drift. Those combinatorial
properties alone do not force arbitrarily high powers of a bounded word.
Here is an exact control, not a divergent ordinary-orbit counterexample.

Let alpha=sqrt(2)-1, d_i=floor((i+1)alpha)-floor(i alpha). Prefix three
copies of 110, then encode 0 by 110 and 1 by 101. This infinite tape has
odd density 2/3, odd runs at most 3, and every prefix has 3^s>=2^t.
The initial blocks ensure that even the 3/4 interior prefix of a later
101 block stays above the initial homogeneous floor. Bounded depths give
cofinal formal full-pd cuts.

For any q>=1, the rotation shift q alpha is nonzero modulo 1. The symbol
indicators at x and x+q alpha disagree on a nonempty open interval.
Irrational rotation hits that interval with uniformly bounded gaps: density
of every orbit and compactness give a finite subcover by its translates.
Thus the mechanical sequence has no arbitrarily long q-periodic interval.
A binary q-periodic interval would also be 3q-periodic and would decode on
aligned triples to a q-periodic macro interval. Hence the coded tape has
no arbitrarily high powers of ANY one fixed binary word.

The retained replay constructs exact ordinary realizers of 32,128,512 macro prefixes.
They have 105,393,1545 bits; every actual specified prefix remains above its
own starting value. Maximal powers for lengths 1 through 12 are identical:

    (3,2,5,2,1,3,1,1,2,1,1,1).

These are DIFFERENT source integers. No infinite ordinary source or full
future-pd assertion is claimed for a finite realizer. The missing arithmetic
is precisely that one fixed positive integer must exclude this tape-like
behavior or supply another correlation. Bounded depth and drift alone do
not do so. The corresponding native fixed-source assertion stays **OPEN**.

## Shadow comparison and its missing positive term

For a row X-m=2^alpha 3^beta K the shadow identity is

    X_after_alpha=T^alpha(m)+3^(o+beta)K,

where o counts the odd steps in the common prefix. Small K and a shadow
endpoint below n do not alone force the original endpoint below n.
The required comparison is exactly

    3^(o+beta)K < n-T^alpha(m).

Countercheck: original n=7 has X_2=17. Take m=1,
17-1=2^4, beta=0,K=1. Four common letters take the shadow to 1<n
but the original to 10=1+3^2>n. Its prefix through that endpoint has
never fallen below 7. It descends later. Thus the algebraic inference in
from shadow descent to original descent is false without the displayed comparison; this is not a
counterexample to L528. Whether permanent no-floor and full pd force that
comparison for a useful choice of shadow is **OPEN**.

## Storage after an odd-run deadline

An intrinsic search restricted to nonnegative deadline offset
$\nu-t$ omits legal originals after their binary deadline. Such an original
pays $2^{\max(t-\nu,0)}$; it need not immediately lose storage.
For $n=4194303=2^{22}-1$, the original $(A,B)=(1,1)$ has
$E=2^{22}$ and $Q=2^{21}$. At $t=23$ its local row is $(2,1)$,
$X_t=15690529804$ and $N_t=1/1048576$. It meets $N_t^4\le X_t$.
The exact [replacement replay](evidence/_index.md) checks the same
original at every letter 1 through 53: it stores through 49 and first
fails storage at 50. At 49 the local row is $(134217728,-217042295)$.
A restricted search failure at 23 therefore is not intrinsic non-storage.
The repair is to include negative offsets with their exact deadline price.
This does not prove perpetual storage.

## Necessary sparse conditions do not supply a schedule

The [complete value-price bound](_index.md) gives
$N_t\ge P_tK_t/n$. Thus storage with fixed $C,\theta$ implies

$$\mu(X_t)\le n\sqrt C X_t^{\theta/2}.$$

The density bound of L11336 applies to this condition without a uniform
quality lower bound. It remains only a necessary condition at each storage
letter; neither a rare-set visit nor bounded gaps between visits supplies
literal provenance or pays a mixed switch.

In particular, $P_t\ge1$ gives only
$Q\ge1/(\sqrt C X_t^{\theta/2})$. A fixed lower bound $Q\ge\epsilon>0$
is an additional hypothesis. For the odd original core $J$ one has
$QJ\le n$, so $J\le n/\epsilon$ follows only with that hypothesis.
Replacing storage by approximation to smooth values with uniformly bounded
$J$ leaves a quality-supply gap.

Write $\eta=v_2(A)$, $\nu=v_2(E)$ and $\zeta=v_3(A)$.
Primitivity gives $\eta>0\Rightarrow\nu=0$; then SF gives
$N_t\ge2^{t+\eta}/n$. The threshold excluding this case under storage
is $t>\log_2(n\sqrt C X_t^{\theta/2})$. For $E<0$, SF instead gives
$N_t\ge X_t/n$. After those cases are excluded, put
$u=\nu-t$, $b=s_t-\zeta$ and $A_0=A/3^\zeta$; then

$$\frac{\vartheta}{S_t}=\frac{2^u3^bJ}{A_0X_t}.$$

These are necessary approximation bounds, with both signs of $u,b$
retained. They do not construct a literal original or reverse the
implication from storage to a sparse set.

Nor does the angle factor $L_t$ simply scale by $X_u/X_t$:
$S_t=2^tX_t/3^{s_t}$ varies. For $n=3$, original $(1,4)$ has
$\vartheta=7$ and $L_0=4,L_1=11/2$, while $X_0=3,X_1=5$.
The proposed scaling would give $20/3$ instead. The actual fixed-original
expiry argument of L11334 uses the binary deadline and growth bound.

## Moving sizes in a full-depth run comparison

At a full-pd cut $j$ with depth at most $V$, the definition gives

$$v_2(X_{j+k}+1)\le V+2k/3.$$

If a later run has depth at least $\log_2 X_{j+k}-c$, this comparison
involves its later state, not $X_j$. Since $X_{j+k}\ge2^{-k}X_j$,
the resulting bound in terms of the initial state is only

$$k\ge\frac35(\log_2 X_j-V-c).$$

Using $\frac32(\log_2 X_j-V-c)$ would replace the moving size
without justification. A run straddling $j$ has at most $V$ odd letters
left, but that observation does not price every original supplied by an
earlier or future endpoint. A cofinal window excluding every such supplier
needs additional arguments. Random-parity negative mean drift is likewise
not a deterministic inequality for the one ordinary source. No particular
three-map supplier follows from these algebraic comparisons.
