---
name: research/g2_divergence/coset_minimum_reduction_l568/routes/yah_termination_certificates/evidence/stage_b/RULE_SCHEMA
title: Stage-(b) finite local rule schema (lead draft)
desc: |
  The 72 mixed-base digit-transition rules (3r+a = qy+r', q in {4,8})
  with the carry-state bound and parity head, drafted before execution.
tags: []
sources: []
created: 2026-07-31T11:31:03Z
updated: 2026-07-31T11:31:03Z
---

# Stage-(b) finite local rule schema (lead draft)

***

## 1. Arithmetic configuration

A round-boundary configuration has the form

    L_d  a_1 a_2 ... a_D  R  #  u^c  #

where `d in {1,2}`, each `a_i in {0,1,2}`, the ternary word (leading zeros allowed) has value `b` with `0<b<3^D`, and the unary counter has `c>=0` tokens. It denotes the exact canonical state `(b,3^D,d)` and available scaled quota capital `c`. The alphabet is finite; D and c occur only as word lengths.

A nondeterministic branch chooses `delta=d_next in {1,2}`. Put `e=1+delta` and `q=2^e in {4,8}`.

## 2. Affine append: multiplication by 3^d and the +1 deposit

A finite right-sweep controller crosses the D ternary digits. At `R` it performs one of the two finite macros

    d=1:  [a_1...a_D]  -> [a_1...a_D, 1]
    d=2:  [a_1...a_D]  -> [a_1...a_D, 0, 1].

Thus the new D'=D+d digit word has value `A=3^d b+1`. The cone bound is exact:

    0 < A <= 3^d(3^D-1)+1 < 3^(D+d).

The deposit is an oriented sign-site. Deleting it changes the last appended digit from 1 to 0; the smoke test registers this mutation.

The sweep and its return to L are finite local rules (`S a -> a S`, `a T -> T a`) with a position measure that decreases after the turn. No base conversion or exponent evaluation occurs.

## 3. Finite mixed-base division rules

For q in {4,8}, remainder `r in {0,...,q-1}`, parity accumulator `p in {0,1}`, and input ternary digit `a in {0,1,2}`, define uniquely

    3r+a = q*y+r',   y in {0,1,2},  0<=r'<q.

Use the local rule

    H(q,r,p) a  ->  y H(q,r', p xor (y mod 2)).

At L, branch finitely over initial carries `j=0,...,q-1`:

    START(q) L -> L H(q,j,0).

At R, only `H(q,0,p) R` has a completion rule; `r!=0` has no rule and is a harmless failed branch. On completion the emitted D' ternary digits have value

    b' = (A+j*3^D')/q.

The accepting j is unique because `3^D'` is invertible modulo q. The cone bound above and `j<q` give `0<b'<3^D'`, so the output is the canonical representative, not merely a congruent lift. Since `3=1 mod 2`, the accumulated digit-sum parity equals `b' mod 2`.

There are only `2*(4+8)*3=72` digit-transition instances (the factor 2 is parity state), plus 12 initial-carry branches and four accepting end rules. State count is independent of D.

## 4. All-odd restriction and next round

The accepting end state carries `(delta,p)`. If `p=0`, rewrite to terminal `FIRE` (the desired parity event). If `p=1`, enter the quota phase and, if that phase succeeds, return to `L_delta` on the exact output word. Both depth choices are present, so an infinite restricted rewrite chooses an adaptive depth word rather than a pre-fixed periodic word.

## 5. Unbounded quota-counter interface

The registered raw credit is `+2905` for `delta=2` and `-7095` for `delta=1`, with lower barrier `-10000*slack`. Divide by 5 and shift the initial capital:

    c_0 = 2000*slack,
    delta=2: c <- c+581,
    delta=1: c <- c-1419, allowed only when c>=1419.

A local increment controller has states `I_0,...,I_581`, appends one u per step, and exits at `I_581`. A local decrement controller has states `J_0,...,J_1419`, deletes one u per step, and exits at `J_1419`; encountering `#` early has no rule. These are finitely many rules over an unbounded tape. Each quota phase has a fixed finite step bound (581 or 1419), so it cannot itself create an infinite rewrite.

## 6. One-round faithfulness lemma (candidate proof sketch)

For every round-boundary state and chosen delta:

1. The append phase produces exactly A and D'.
2. Exactly one initial carry j reaches remainder zero, namely `j=[-A(3^D')^{-1}] mod q`.
3. The division rules are ordinary long division, so their emitted value is exactly `(A+j3^D')/q`; the cone inequality makes it the canonical representative.
4. The parity state is exact; the counter phase enforces exactly the registered prefix-quota inequality after scaling by 5.
5. Every auxiliary phase terminates under a lexicographic measure (phase rank, unscanned digits, remaining fixed counter steps). Hence an infinite restricted rewrite completes infinitely many arithmetic rounds and projects to an infinite all-odd, quota-admissible canonical path; conversely such a path selects the unique accepting carry each round and yields an infinite rewrite.

The smoke test below checks items 1-4 on the registered finite carrier. Item 5 and the quantified equivalence remain a candidate-proof obligation for adversarial audit; no termination certificate is claimed.

## 7. Fence and standard killers

- **Locality fence:** D is a word length; no rule asks for `bin(3^D)`. Carry states range only over q=4 or 8. The quota word is unbounded.
- **+1 sign-site:** the append digit 1 is load-bearing. The twin deposit -1 requires a different borrow rule and is not accepted by this plus system.
- **Twin control:** known `3x-1` cycles belong to that distinct deposit-minus rule system, so a plus-system certificate has no right to terminate them; stage-(a)'s fresh driver retains the registered twin checks.
- **Ghost control:** round-boundary states require the exact canonical relation and append identity; L34's constant-stride ghost has no such configuration.
