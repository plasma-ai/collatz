---
name: theory/models_computation/annular_gluing/L9307_binary_macro_reserve_bounds/_proof
title: "Proof of bounded reserve variation on binary expanding blocks"
desc: "Complete author-recorded argument at the exact scope of the owning statement."
tags: []
sources: []
created: 2026-10-28T14:00:00Z
updated: 2026-12-09T08:21:53Z
---

# Proof of bounded reserve variation on binary expanding blocks

***

## Block identities and the retained original

Direct composition gives

\[
 M_0:\ 128n'=243n+287,\qquad M_1:\ 128n'=243n+251.
\]

The odd valuation lists are 12112 and 11212. Their partial linear
multipliers are respectively (3/2,9/8,27/16,81/32,243/128) and
(3/2,9/4,27/16,81/32,243/128). Each exceeds one, and every additive
term is positive, so every intermediate odd value exceeds the block source.

For b_i in {287,251} denoting the actual blocks, original-scale composition
gives

\[
 x_{5h}=\alpha^h,\qquad
 E_{5h}=\sum_{i=0}^{h-1}\frac{b_i}{243}\alpha^i.
\]

The geometric sum yields the two carry bounds because 243-128=115.
Moreover

\[
 x_{5h}(n_{5h}+1)=m+E_{5h}+\alpha^h
 \le m+\frac{287}{115}-\frac{172}{115}\alpha^h
 <m+\frac{287}{115}.
\]

## Total positive variation

The native identity W_next-W=x(4-2^a)/3 is positive for a=1 and zero
for a=2. Those are the only valuations in the two blocks. Every increment
therefore contributes to the positive-variation sum, which telescopes to

\[
 W_{5h}-W_0=E_{5h}+1-\alpha^h
 \le\frac{402}{115}(1-\alpha^h)<\frac{402}{115}.
\]

The cost 5h is not bounded by this expression. No implication from bounded
variation alone to a finite native clock is used.

## Arbitrarily long finite positive realizers

For a prescribed h-block word, write its shortcut composite as
(243^h*m+B)/128^h. Its parity cylinder is one residue modulo 128^h:
for the shortcut map, the parity of an integer chooses the unique branch,
and backward induction with odd multiplier 3 gives one residue for every
finite parity word. (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.) Prescribing the terminal residue 3 modulo 4 adds the
next two odd parities, giving the residue

\[
 m\equiv(3\cdot128^h-B)(243^h)^{-1}\pmod{4\cdot128^h}.
\]

Choose a positive representative. The inverse exists because 243 is odd.
This realizes all shortcut parities and makes the last odd valuation exact.
It is a single actual positive integer for this entire finite word. It
does not produce a common ordinary integer for all lengths.

## Controls and scope

The same literal blocks for 3n-1 have intercepts -287,-251. For 5n+1
they have multiplier 3125 and intercepts 1187,1087. No native-five
skip-free hypothesis is used. Bounded normalized quantities do not pay
the unbounded time in the native control cycles. The theorem proves no
infinite-source exclusion and no universal continuation bank.
