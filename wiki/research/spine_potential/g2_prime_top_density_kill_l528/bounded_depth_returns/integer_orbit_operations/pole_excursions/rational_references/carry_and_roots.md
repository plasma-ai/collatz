---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/rational_references/carry_and_roots
title: "Completion roots and original carry surgery"
desc: "A finite terminal-root family, a guarded 34-to-27-step contraction, and a bounded original-source carry potential."
tags: []
sources: []
created: 2026-10-28T03:20:00Z
updated: 2026-10-31T22:10:48Z
---

# Completion roots and original carry surgery

***

## Completion roots do not prohibit descent

Set P_n(t)=3^O_n(t)/2^t and K_n(t)=(T^t(n)+1)/P_n(t). Odd steps leave K
unchanged; even steps at s add 1/P_n(s). Thus K_n(t)=n+1+S_n(t).
[[theory/g1_tower/L3924_uniform_completion_comparison/_index|L3924 gives finite kappa(n)=lim K_n(t)]] and [[theory/g2_divergence/L4676_completed_carry_excess/_index|L4676 gives P_n(t) tending to infinity]] on
every divergent ordinary orbit.

If T^L(a)=T^t(n), then kappa(a)/kappa(n)=P_n(t)/P_a(L), and already at
finite scope P_a(L)>=P_n(t) implies a+1<=K_n(t). A grand orbit therefore
has a least completion: any comparison cap leaves finitely many positive
sources. A strict competitor exists exactly when n is not a completion
minimum in its grand orbit. Once present, it persists with a constant ratio
at all later cuts. Both divergence and H2 are common-tail properties.

This equivalence is a reduction, not a refutation of the supplier. At a
hypothesized least divergent H2 source, obtaining a competitor is the desired
contradiction. Labeling that conditional implication "false by definition"
would confuse a reductio with a counterexample. The finite candidate set does
not itself give a terminating decision procedure for their eventual mergers.

The original-source bound uses positive injection. For 5x+1 the corresponding
shift is 1/3 and finite completion must be supplied separately. For 3x-1,
(x-1)/P decreases; its positive cycles with multiplier above one have zero
completion, so this upper-bound argument fails.

## Arbitrarily large finite roots at terminal full depth zero

For r>=2 put H=3^(r-1), x=2^H, and

    b=2^r*(2^H+1)/3^r-1.

The identity v3(2^(3^(r-1))+1)=r follows inductively by factoring z^3+1;
the second factor z^2-z+1 has valuation one when z=-1 modulo three.
Thus b is positive, v2(b+1)=r, and T^r(b)=x through r odd steps, with
multiplier (3/2)^r.

Any ordinary ancestor of x with at least that multiplier is at most b, by
the finite K bound. The endpoint x is nonperiodic and has an explicit
halving future to 1, so each source visits it at most once. The maximum over
this finite nonempty set of possible multipliers is attained. Choose its
smallest maximizing source a, at clock L.

Then P_a(L)>=(3/2)^r; all prefix multipliers P_a(s) for s<=L are at least
one, since otherwise the suffix gives a better ancestor of x. No earlier
cut has a strict competitor, or an equal-price competitor with smaller
source: either would extend to contradict the chosen terminal optimum.
The full terminal depth is D(x)=0, because all depths before reaching 1
are zero and its first depth-one contribution is 3-2H<0.

All these sources converge. They become unbounded as r grows, because a
finite family of convergent sources cannot reach unbounded powers of two.
For r=2,3 the complete maximizing sources are 3,151 at endpoints 8,512.
This is an all-parameter existence theorem, not a claimed effective bound
for finding every maximizer.

Thus large price, every earlier forward floor, an unrestricted inverse
optimum, ordinary integrality and shallow **full-future** depth do not force
a gain at that finite cut. One source across unbounded time, or a further
stated arithmetic hypothesis, is indispensable. The examples do not refute
such a fixed-source condition.

## A complete original contraction outside the B/U prefixes

For any finite word Z and integer input u, integrality of F_Z(u) implies
that Z is the actual parity word of u. Indeed, the affine numerator modulo
two forces the first parity; take that integral first step and apply the
same argument to the suffix. This induction also permits negative inputs.
Every nonpositive integer remains nonpositive under T, so a word with
positive integral endpoint and integral input must have positive input.

Let

    W=1111111101111011101101011000100100,
    V=1101101110011011010110110110110101,
    U=110111011010110110110110101.

For F_Z(n)=(3^O(Z)n+C_Z)/2^|Z|, the exact data are

    (|W|,O(W),C_W)=(34,22,36621226265),
    (|V|,O(V),C_V)=(34,22,162145464701),
    (|U|,O(U),C_U)=(27,18,1203200269).

They satisfy

    C_V-C_W=4*3^22,
    C_W=128*C_U-303*3^18.

For every positive original n following W,

    a=n-4,
    m=(81n-303)/128,
    T^34(a)=T^34(n)=T^27(m),
    0<m<a<n,
    P_n(34)/P_a(34)=1,
    P_n(34)/P_m(27)=81/128.

The cylinder is n=15231450879 modulo 2^34. Its initial odd bits pay
n=127 modulo 128, and its eight leading ones give n>=255, proving
integrality and positivity of m. The exact endpoint equation pays all
eighteen inverse divisions by three against the original's twenty-two odd
bits. For an integer input, endpoint integrality fixes a word's unique
binary cylinder, so the alternative words are literal. Both W and V have
prefix multiplier floors one. All costs are from the unchanged original;
no extra residue or padding is selected after it is fixed.

One example is

    n=32411320063, a=32411320059, m=20510288475,
    common endpoint=59203103123.

Its common future reaches 1 after 166 more steps. Twelve separate cylinder
lifts have literal checked histories and complete finite futures. The
identities are all-cylinder algebraic statements; those finite futures are
not a divergent realization. A literal merge transfers divergence and H2,
and the strict identity has completion ratio 81/128 on a divergent source.

The equal-price pair refutes the assertion that two distinct equal-price
words with all prefix floors cannot merge. It is not a tie between
unrestricted maxima: the U shortcut uniformly dominates it. No uniqueness assertion for unrestricted inverse maxima is made here.

For unchanged 3x-1 words, multiplying endpoint residuals by 2^34
gives -8*3^22 for the neutral pair and -606*3^18 for the strict pair. For 5x+1 both
residuals are 4 modulo five; the strict residual also has slope
5^18*(81-5^4) in n. The same contraction therefore fails in both controls.
This arithmetic distinction does not force W to occur on an arbitrary H2
source.

## A fixed-source integer carry budget

For a word W of length t and weight A define

    Delta(W)=max{(C_V-C_W)/3^A:
                 |V|=t, O(V)=A, C_V=C_W modulo 3^A}.

On the actual prefix W_t of one fixed positive n, the maximizing word gives
the integral source a=n-Delta(W_t), with the same actual endpoint and price.
It is positive: endpoint integrality makes its word literal, and a
nonpositive ordinary source cannot reach that positive endpoint. Hence

    0<=Delta(W_t)<=n-1.

Appending the common next bit preserves every available normalized carry
saving. Thus Delta(W_t) is a nondecreasing integer sequence and stabilizes.
Each increase is a paid decrement of the original source. The full carry
sets obey the exact recurrence

    C_(t,A)=C_(t-1,A) union (3*C_(t-1,A-1)+2^(t-1)),
    C_(0,0)={0}.

Keeping maxima separately in each residue modulo 3^A gives an arithmetic
recursion for the savings. Its odd alternative requires residue
2^(t-1) modulo three and then passes to the corresponding residue modulo
3^(A-1). The W,V construction is a tested successful surgery in this
recursion; it also exposes the stronger U shortening.

The proposed coverage attack is to force another saving on an eventually
canonical divergent H2 tail, or a strict-price gain in the larger actual
residue recursion. At general inverse length L and odd count a, that residue
is 2^L*T^t(n) modulo 3^a. For a>O_n(t), it reads the original's deeper
ternary digits. They must remain fixed, not resampled.

No growth/occurrence estimate is supplied. A cumulative growth theorem would
contradict the positive integer cap; at a completion-and-source minimum,
one positive saving already suffices. Either supplier is target-equivalent,
not a weaker keystone. The terminal-root family above refutes a finite-cut
guarantee from high price and shallow depth; formal 110 repetition is not one positive ordinary source. A successful estimate must use the fixed
positive ordinary source through unbounded time. A catalogue alone is not
coverage.



**Verification record.** Author-recorded arguments. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/rational_references/evidence/_index|The owned evidence checks the exact words, finite fixtures and controls]]. No independent tier or infinite positive realization is supplied.
