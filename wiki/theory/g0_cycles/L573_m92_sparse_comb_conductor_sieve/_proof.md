---
name: theory/g0_cycles/L573_m92_sparse_comb_conductor_sieve/_proof
desc: |
  Proof of L573 (M92+-SC): word shape and distinctness, the
  crossing-level expansion and the exact one-bit location, the
  conductor reduction to C_t + D_h z^r at p = 17218217, and the
  emptying of every exceptional progression by certified base floors
  and the r >= 145 tail guard.
tags: []
sources: []
created: 2026-07-29T13:37:02Z
updated: 2026-10-07T20:26:59Z
---

# theory/g0_cycles/L573_m92_sparse_comb_conductor_sieve/_proof

[[theory/g0_cycles/L573_m92_sparse_comb_conductor_sieve/_index|..]]

***

Candidate proof, in the statement's notation (cell constants K, A, L,
Delta, T, F, q = 2/3, X*; family (SC); every displayed certificate is
checked by `evidence/main.py`).

## 1. Word shape

Before the final letter, (SC) has 91 isolated letters equal to 2: one
at t, and 90 at r, r+h, ..., r+89h. The inequalities on r leave at
least one 1 between every two such letters and between the last one
and the final letter; t >= 2 gives a_1 = 1; the final letter is
L - 90 >= 2. The excess above the all-ones sum is
91 + ((L-90) - 1) = L, so the total weight is K + L = A, and the 91
isolated blocks plus the final block give exactly 92 cyclic maximal
blocks of letters >= 2 (the word-rung of L370's definition). The
parameters are recoverable from the word -- t is its first nonunit
position, r its second, h the gap from second to third -- so distinct
triples give distinct words, and the family count is the exact product
count 69431718702602833040578557.

## 2. Exact one-bit location

Put G(s) = 2^s 3^{K-s} - 2^K. The deviation levels of (SC) are s_1 = t
and s_{j+2} = r + hj (0 <= j <= 89), and the crossing-level expansion
(an algebraic rearrangement of S, re-derivable by telescoping) gives

    S(w_{h,t,r}) = (3^K - 2^K) + G(t) + sum_{j=0}^{89} 2^{j+1} G(r+hj),
    S(w_{h,t,r})/3^K = 1 + q^t + 2 q^r sum_{j=0}^{89} (2q^h)^j - 2^{91} q^K.   (1)

Since h >= 2 (so 2q^h <= 8/9), t >= 2, and r >= 16,

    q^t + 2 q^r sum_j (2q^h)^j < 4/9 + 18 (2/3)^16 = 2256836/4782969 < 1/2,

so (1) < 3/2; with the certified integer floor(T) = 11235001691093021257301
and 3(floor(T)+1) < 2X*, this gives x < 3T/2 < X*. For the lower side,
t <= 26 and 2^{91} q^K < q^{26} <= q^t (cube bound (2/3)^3 < 1/2 with
K - 26 > 3*92), so (1) > 1, i.e. x > T > F; sharper, the exact integer
comparison floor(T) * 2^26 > (2^58 + 1) * 3^26 gives x - F > 2^58.
This proves F + 2^58 < x < 3T/2 < X*.

## 3. Conductor reduction

Exact certificates give p = 17218217 prime,
p - 1 = 2^3 * 53 * 40609 with prime cofactors, p | Delta with
2^A == 3^K == 5853653 (mod p), and z = 2 * 3^{-1} (mod p) of exact
order p - 1 (the evidence certifies primitivity by prime-cofactor
exponent tests: z^{p-1} == 1 and z^{(p-1)/q} != 1 for each prime
q | p - 1, the `primitive_checks` list of evidence/main.py). Reducing
(1) modulo p and collecting the r-dependence:

    S(w_{h,t,r}) == C_t + D_h z^r  (mod p),                            (2)
    C_t = 3^K (1 + z^t) - 2^{K+91},
    D_h = 2 * 3^K sum_{j=0}^{89} (2 z^h)^j.

Exact modular summation certifies D_h != 0 for all 13506 spacings and
C_t != 0 for all 25 levels. Because z is primitive, (2) vanishes in
exactly one class r == e_{h,t} (mod p - 1) per pair; all 337650
classes carry substitution certificates C_t + D_h z^{e_{h,t}} == 0
(mod p), and a second, structurally different route (direct summation
of the defining sum over the word's 92 constant-deviation runs, each
collapsed by sum_{i<=m} 3^{m-i} 2^i = 3^{m+1} - 2^{m+1}) agrees on
controls spanning the box and vanishes exactly on the exceptional
samples. Since p | Delta, nonvanishing mod p implies Delta ∤ S(w):
every word with r !== e_{h,t} (mod p - 1) is nonintegral.

## 4. Emptying the exceptional progressions

For fixed (h, t), split (1) as

    x_{h,t,r} = b_t + 2 T q^r sum_{j=0}^{89} (2q^h)^j,
    b_t = T (1 + q^t - 2^{91} q^K),

where b_t depends on neither h nor r. A 400-fractional-bit sandwich
for T, rebuilt from directed integer series for log 2 and log 3
(never a remembered decimal), certifies for each t = 2..26 an integer
n_t with

    n_t + 1/100 < b_t < n_t + 99/100.                                  (3)

The class census certifies that every class's first admissible
representative is >= 154 (minimum attained at (h,t) = (5846, 11), and
the eight smallest first representatives are all >= 154). The exact
integer comparison

    1800 * 2^{74+145} < 3^{145}                                        (tail guard)

with T < 2^74 gives, for every r >= 145,

    0 < 2 T q^r sum_j (2q^h)^j <= 18 T q^r < 1/100.                    (4)

(3)-(4) put every exceptional candidate strictly inside
(n_t, n_t + 1): none is integral. The tail guard's threshold is exact
-- it holds at r = 145, fails at r = 144, and is monotone -- and the
census minimum 154 clears it with ratio ~38.6.

Items 3 and 4 together exclude every word of (SC). ∎

The unit-interval conclusion in step 4 is deliberately scoped:
only the exceptional progressions use (3)-(4), so only their fixed
points are asserted to lie in the 25 intervals. Nonexceptional words
are excluded by the conductor congruence in step 3, which proves
nonintegrality without locating their fixed points in those
intervals. Thus the all-member conclusion is nonintegrality, and that
conclusion alone implies zero integer measure.

## 5. Candidate relevance under the repaired fence

For a hypothetical corner cycle in L229's window,
n+1 < 2^74 < 2^A, so the explicit cell hypothesis
v_2(n+1)<A in
[[theory/g0_cycles/L575_corner_deviation_gap_fence/_index|the repaired
L575]] holds. Its corner caps give r=s_2<=114 and, at that level,
h<=138. Hence at most 2397*137=328389 triples from (SC) can be
candidate words. Every exceptional progression begins at r>=154, so
all candidate-relevant triples are nonexceptional and step 3's
conductor-prime argument excludes them. This is the only use of
L575; it uses the repaired statement with its fence, never the
predecessor's false unconditional cell translation.

## Sign-site and saturation

For the affine family 3x + c the closure is x Delta = c S(w); the +1
is consumed exactly where the proof demands Delta | S(w), then
p | S(w). At the saturation value c* = Delta the equation has
x = S(w) for every word -- divisibility is automatic and the sieve
cannot transport. The exact control at (K, A) = (5, 8), Delta = 13:
all 35 words fail c = 1 closure, all 35 realize at c = 13. The twin
controls (the 3x-1 17-cycle at (7,11) letter word (1,1,1,2,1,1,4),
x = 5, 7 at (2,3), x = 1 at (3,3)) are untouched by the mechanism.

## Method frontier

The h <= 13507 cutoff is exactly where the uniform one-cent finish
stops: at (h, t) = (13508, 9) the class representative is 97 and
2 floor(T) (2/3)^97 > 1/100. That candidate is separately nonintegral
(the evidence places it just above 11527249867988800892277); what
fails is the uniform tail argument, not the exclusion. Extending (SC)
requires an exception-specific interval branch or a second conductor
factor -- and, per the design fence
[[theory/g0_cycles/L575_corner_deviation_gap_fence/_index|the repaired L575]], any
extension worth building must first be checked candidate-relevant.
