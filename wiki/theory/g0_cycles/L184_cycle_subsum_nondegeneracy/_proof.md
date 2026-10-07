---
name: theory/g0_cycles/L184_cycle_subsum_nondegeneracy/_proof
title: Proof of L184 (cycle subsum nondegeneracy; boundary sharp)
desc: |
  Proof of L184: the four-case subsum table with exact minimum
  min_i T_i >= 2^(k-1); the sign proof (single positive term); the
  sign-blind valuation proof (v2 ties only {T_Q, T_0}, v3 only
  {T_P, T_(k-1)}) with the canonical-instance lemma making the
  pattern engine k-uniform; and the boundary construction (candidate
  law, witness families, minimal witness) showing degeneracy appears
  the moment solutionhood is dropped.
tags: []
sources: []
created: 2026-07-23T17:00:00Z
updated: 2026-10-07T20:13:07Z
---

# Proof of L184 (cycle subsum nondegeneracy; boundary sharp)

***

Map convention: the odd map T(n) = (3n+1)/2^{v2(3n+1)} on the odd
positive integers, and its twin U(n) = (3n-1)/2^{v2(3n-1)}. A k-cycle
n = n_0 -> n_1 -> ... -> n_k = n_0 carries halving exponents a_i
(so 3 n_i +- 1 = 2^{a_i} n_{i+1}) and cumulative sums
b_i = a_0 + ... + a_{i-1}, giving 0 = b_0 < b_1 < ... < b_{k-1} < A =
sum a_i.

## Setting: the term system

Unrolling the step identity 2^{b_{i+1}} n_{i+1} = 3 * 2^{b_i} n_i
+- 2^{b_i} around the cycle gives the exact identity

n * 2^A = n * 3^k + sum_{i=0}^{k-1} 3^{k-1-i} 2^{b_i} (odd map T),

n * 3^k = n * 2^A + sum_{i=0}^{k-1} 3^{k-1-i} 2^{b_i} (twin U).

This is the cycle equation of
[[theory/g0_cycles/L2_cycle_equation_admissibility/_index|L2]] read in
odd-map coordinates: L2's shortcut-T traversal of period n_L2 with
odd positions q_1 < ... < q_k becomes the present data under
n_L2 = A, q_i = b_{i-1}, and x_0 (2^n - 3^k) = rho_n is the first
display rearranged (in the literature this arrangement is the
[[../library/bohm_sontacchi_1978_cycles_given_length/proposition_5|Boehm-Sontacchi form, Atti Accad. Naz. Lincei
Rend. Cl. Sci. Fis. Mat. Nat. (8) 64 (1978), 260-264; card claims
checked, proof not verified]]). Positivity of the sum forces
2^A > 3^k for T and 3^k > 2^A for the twin (L2's admissibility
consequence). Every cycle element is odd by definition of the maps
and coprime to 3 because each element is a successor:
3 n_i +- 1 = 2^{a_i} n_{i+1} gives 2^{a_i} n_{i+1} == +-1 mod 3.

Write the identity as a vanishing signed sum of k + 2 terms,

+T_P - T_Q - T_0 - ... - T_{k-1} = 0 (T),
+T_Q - T_P - T_0 - ... - T_{k-1} = 0 (twin U),

with T_P = n 2^A, T_Q = n 3^k, T_i = 3^{k-1-i} 2^{b_i}. Following the
uniform-counting convention for S-unit equations (Evertse,
Schlickewei, Schmidt, *Linear equations in variables which lie in a
multiplicative group*, Ann. of Math. 155 (2002), 807-836 -- the
uniform bounds there count only nondegenerate solutions), a solution
of a vanishing N-term sum is **degenerate** iff some proper nonempty
subsum vanishes; degenerate solutions escape the uniform counts and
can form infinite families. This page decides whether the cycle
instance has that escape hatch.

## A. Theorem (nondegeneracy is automatic; both twins, every k >= 1)

Every solution of the cycle equation (n a positive integer,
admissible exponents 0 = b_0 < ... < b_{k-1} < A) is nondegenerate.
Quantitatively, for a proper nonempty subset J of the k + 2 term
slots, write S = J cap {0..k-1} and S^c for its complement inside
{0..k-1}, and Sigma_X = sum of T_i over X. In the T arrangement (the
twin is symmetric under swapping T_P and T_Q):

- J contains neither T_P nor T_Q: |sigma_J| = Sigma_S.
- J contains T_P only: |sigma_J| = n 3^k + Sigma_{S^c}.
- J contains T_Q only: |sigma_J| = n 3^k + Sigma_S.
- J contains both: |sigma_J| = Sigma_{S^c}.

(The two cases containing T_P use the cycle equation once; properness
makes each right-hand side a nonempty sum.) Hence the minimum over proper
nonempty J of |sigma_J| equals min_i T_i, and

min_i T_i = min_i 3^{k-1-i} 2^{b_i} >= min_i 3^{k-1-i} 2^i >= 2^{k-1}

using b_i >= i pointwise. The bound is tight: at the k = 1 traversal
of the trivial T-cycle and at the twin fixed point {1}, T_0 = 3^0 2^0
= 1 = 2^0.

## B. Proof 1 (sign; needs only n > 0)

Exactly one term of the arrangement is positive: T_P for T (because
2^A > 3^k puts n 2^A alone on its side), T_Q for the twin. Suppose a
proper nonempty subsum sigma_J vanished. Since the total sum is zero,
sigma_{J^c} = -sigma_J = 0 too, and J^c is also nonempty. One of the
two parts omits the unique positive term, and a nonempty sum of
strictly negative terms is negative, not zero. The quantitative table
of section A is the same argument run with values instead of signs.
QED.

This is the sign story in its sharpest form: positivity of the cycle
equation's right-hand side -- the same fact that forces the
2^A-versus-3^k inequality -- is exactly what buys nondegeneracy.

## C. Proof 2 (valuations; sign-blind)

Hypotheses: n odd and coprime to 3. Both are forced by the cycle
equation alone, so they hold on the theorem's full scope (every
solution, not just cycle elements): rearranged as
n (2^A - 3^k) = sum_i 3^{k-1-i} 2^{b_i} (T; the twin carries the
opposite sign), the right side has 2-adic valuation exactly
b_0 = 0 and 3-adic valuation exactly 0 (unique minima at the i = 0
and i = k - 1 terms respectively), while 2^A - 3^k is odd and
prime to 3 — hence v2(n) = v3(n) = 0. This proof never reads
signs, so it survives any
re-signing of the term system (a counting lemma applied to a
rearranged version of the sum meets the same conclusion).

A vanishing sum of nonzero integers attains its minimal 2-adic
valuation at least twice (otherwise the sum has exactly that
valuation and is nonzero), and likewise its minimal 3-adic valuation.
Across the k + 2 terms:

- v2 list: A (T_P), 0 (T_Q), b_0 = 0, b_1, ..., b_{k-1};
- v3 list: 0 (T_P), k (T_Q), k-1, k-2, ..., 1, 0.

Oddness of n fixes v2(T_Q) = 0 and v2(T_P) = A; coprimality to 3
fixes v3(T_P) = 0 and v3(T_Q) = k. Each list is pairwise distinct
except for exactly one tie: v2(T_Q) = v2(T_0) = 0 and v3(T_P) =
v3(T_{k-1}) = 0. A vanishing subsum J must therefore contain both of
{T_Q, T_0} and both of {T_P, T_{k-1}}; and since the complement of a
vanishing subsum also vanishes, J^c must contain the same four slots
-- impossible, as J and J^c are disjoint. QED.

**Canonical-instance lemma** (what makes the finite engine
k-uniform). The order-and-tie pattern of both valuation lists depends
only on the ordering 0 = b_0 < b_1 < ... < b_{k-1} < A and on
v2(n) = v3(n) = 0; the canonical instance b_i = i, A = k realizes it
exactly. A subset pattern's obstruction status (single-sign /
v2-min-unique / v3-min-unique) is therefore decided for all
admissible exponent tuples of that k at once by evaluating the
canonical instance. The machine engine enumerates every proper
pattern for k <= 12 on both twins and confirms: zero patterns J with
J and J^c both unobstructed -- and still zero when the sign
obstruction is switched off entirely, matching this proof.

## D. Boundary sharpness: drop solutionhood and degeneracy appears

Ask instead only that some proper subsum vanish over cycle-shaped
**data**: admissible exponents, n a positive odd integer coprime to
3, the full equation *not* imposed. The three necessary conditions of
sections B-C now apply to J alone (without the equation, sigma_J = 0
no longer forces sigma_{J^c} = 0): J must contain the positive slot
and a negative one, both of {T_Q, T_0}, and both of {T_P, T_{k-1}}.
The surviving patterns are exactly

J >= {T_P, T_Q, T_0, T_{k-1}}, J proper

-- possible only for k >= 3, and numbering 2^{k-2} - 1 per k (any
proper subset of the middle slots). Such a J vanishes iff n satisfies
the **partial cycle equation** n (2^A - 3^k) = Sigma_S with
S = J cap {0..k-1} >= {0, k-1} proper (T side; the twin mirrors with
n (3^k - 2^A) = Sigma_S). Divisibility D | Sigma_S automatically
yields an admissible witness: v2(Sigma_S) = b_0 = 0 (unique minimum
inside S) makes the quotient odd, and v3(Sigma_S) = k - 1 - max(S)
= 0 makes it coprime to 3.

Witnesses exist. The box search (T side: k <= 8, A <= 26; twin:
k <= 10, A <= 26) finds 45 witness families for T (by k: 3 -> 1,
4 -> 2, 5 -> 11, 6 -> 5, 7 -> 8, 8 -> 18; 105 raw exponent tuples --
a family leaves the out-of-S middle exponents free) and 20 for the
twin (k = 7 -> 13, k = 9 -> 7; 63 raw). Minimal witness:

k = 3, A = 5, S = {0, 2}, b_0 = 0, b_2 = 4, n = 5:
5 * 2^5 - 5 * 3^3 - 3^2 * 2^0 - 3^0 * 2^4 = 160 - 135 - 9 - 16 = 0,

independent of the free b_1 in {1, 2, 3}. Among the twin families is
one at the frame of the realized twin 17-cycle -- k = 7, A = 11,
n = 17, S = {0,1,2,3,5,6}, exponents (0,1,2,3,5,9) on S, so that
Sigma_S = 2363 = 17 (3^7 - 2^11): against the cycle's own tuple
(0,1,2,3,5,6,7), index 4 is freed (the ordering forces b_4 = 4), b_5
moves from 6 to 5 and the final exponent from 7 to 9.
Witness families sit directly adjacent to realized solutions.

**Consequence.** Nondegeneracy is a property of solutionhood --
equivalently of the single-positive-term sign structure -- and not of
cycle shape. Any hypothesis of the form "cycle-shaped {2,3}-power
sums have no vanishing subsums" is false as stated and becomes true
exactly when it consumes the equation or its sign structure. An
amplifier argument that wants nondegeneracy must therefore consume
solutionhood; it cannot get it from shape for free.

## E. Machine protocol

`evidence/main.py` re-derives everything finite: the pattern engine
(k <= 12, both twins, canonical instance; zero solution-level
patterns with and without the sign obstruction; the candidate law
with its exact count), the solvability sweep (T box k <= 6, A <= 22:
109,927 tuples, 5,522,060 proper subset instances; the 2^A- and
3^k-divisibility channels empty; 41 admissible witness instances, all
at candidate patterns; twin box empty below k = 7), the candidate
boxes (witness family counts above; the minimal and 17-cycle-adjacent
witnesses pinned), the full-equation solutions in the boxes (8 for T,
27 for the twin -- every one a traversal or rotation of a realized
cycle, every one verified nondegenerate with exact minimum min_i T_i
and orbit-closed), realized controls, and a falsifiability battery
(each valuation obstruction is individually load-bearing; tampered
witnesses and solutions are rejected). All arithmetic is exact
integers; exit 0 iff all checks pass.
