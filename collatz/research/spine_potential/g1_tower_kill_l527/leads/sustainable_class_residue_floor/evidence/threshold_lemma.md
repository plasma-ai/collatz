---
name: research/spine_potential/g1_tower_kill_l527/leads/sustainable_class_residue_floor/evidence/threshold_lemma
title: 'Tier-0 lead argument: exact nonemptiness threshold of the outer surrogate'
desc: |
  Self-contained candidate argument for the exact all-N nonemptiness
  threshold r_V of the outer ACCEPT surrogate: necessity from the
  all-ones-prefix gauge ceiling before the last V-dip, sufficiency by
  the constructive word 1^(r_V-1) 0 1^(N-r_V); checked adversarially at
  N = 2..13, V <= 64 (6,264,870 evaluations, zero failures).
tags: []
sources: []
created: 2026-07-30T13:37:07Z
updated: 2026-07-30T13:37:07Z
---

# Tier-0 lead argument: exact nonemptiness threshold of the outer surrogate

***

This note concerns only the finite-word `ACCEPT` predicate implemented by
the copied census source.  It is not a statement about true-orbit
realizability and not a Collatz result.

Let \(w=(w_0,\ldots,w_{N-1})\), with \(w_0=1\), and let its gauge be

\[
A_0=1,\qquad
A_{k+1}=
\begin{cases}
3A_k+2^k,&w_k=1,\\
A_k,&w_k=0.
\end{cases}
\]

For \(V\geq1\), write

\[
r_V:=\min\left\{r\geq2:
  2\cdot3^{r-1}-2^{r-1}>V2^r\right\}.
\]

## Candidate lemma

For every \(N>r_V\), the outer surrogate has an accepted odd cylinder class
at cover-start allowance \(F\) if and only if \(F\geq r_V\).

## Proof

Every acceptance branch in `test_A` supplies a run start \(r\leq F\) with
\(r>\operatorname{lastdip}_V\); this is explicit both in the completed-run
branch and in the truncated-run repair.  Hence
\(A_r>V2^r\).  The case \(r=0\) is impossible because
\(\operatorname{lastdip}_V\geq0\).  For \(r>0\), being a run start forces
\(w_{r-1}=0\).  (The case \(r=1\) is therefore incompatible with \(w_0=1\).)

Subject to \(w_{r-1}=0\), monotonicity of the gauge recurrence shows that
\(A_r\) is maximized by

\[
w_0=\cdots=w_{r-2}=1,\qquad w_{r-1}=0.
\]

After \(r-1\) successive one-bits the elementary recurrence solves to
\(A_{r-1}=2\cdot3^{r-1}-2^{r-1}\), and the final zero-bit leaves the gauge
unchanged.  Consequently every accepted word satisfies

\[
2\cdot3^{r-1}-2^{r-1}\geq A_r>V2^r.
\]

Thus \(r\geq r_V\), and therefore \(F\geq r_V\).

Conversely, set \(r=r_V\) and choose

\[
w=1^{\,r-1}0\,1^{\,N-r}.
\]

The parity-lifting recurrence used by the census assigns every length-\(N\)
word with \(w_0=1\) a unique odd residue modulo \(2^N\): at step \(k\), the
two lifts differ by \(2^k\), and the accumulated odd multiplier \(3^{O_k}\)
is invertible modulo \(2^{k+1}\).  Thus this word is an inhabited cylinder,
not merely a formal bit string.

At time \(r\), its gauge is
\(A_r=2\cdot3^{r-1}-2^{r-1}>V2^r\).  Every remaining bit is one, and
\[
A_k>V2^k
\quad\Longrightarrow\quad
A_{k+1}=3A_k+2^k>V2^{k+1},
\]
so its last \(V\)-dip lies before \(r\).  The final one-run starts at \(r\)
and is truncated by the end of the word.  The truncated-run branch of
`test_A` therefore accepts it at \(F=r\), and hence at every \(F\geq r\).
This proves the equivalence.

For the experiment's grid,

\[
r_1=3,\qquad r_2=4,\qquad r_4=5,\qquad r_8=7.
\]

The consequence is deliberately narrow: **nonemptiness has a constant,
explicit selection threshold**.  The least numerical residue in the
accepted cylinder set can still grow with \(N\), because the constructed
word represents a different residue modulo \(2^N\) as \(N\) changes.
Accordingly the lemma rules out only an emptiness/turn-on route to the
ordered-residue floor; it does not rule out the floor itself.
