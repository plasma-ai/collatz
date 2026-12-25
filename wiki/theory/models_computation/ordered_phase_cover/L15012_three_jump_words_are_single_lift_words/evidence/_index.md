---
name: theory/models_computation/ordered_phase_cover/L15012_three_jump_words_are_single_lift_words/evidence
desc: |
  Exact checks of the identification on finite cells: every
  positive word for n<=10, every single swap for n<30, the
  one-move words of s_3, s_5 and s_7, the counts quoted from
  L1064 and L1065, and witnesses for four and five jumps.
tags: []
sources: []
created: 2026-12-24T08:49:58Z
updated: 2026-12-24T11:12:54Z
---

# theory/models_computation/ordered_phase_cover/L15012_three_jump_words_are_single_lift_words/evidence

[[theory/models_computation/ordered_phase_cover/L15012_three_jump_words_are_single_lift_words/_index|..]]

[[theory/models_computation/ordered_phase_cover/L15012_three_jump_words_are_single_lift_words/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
nice -n 19 uv run --no-sync python wiki/theory/models_computation/ordered_phase_cover/L15012_three_jump_words_are_single_lift_words/evidence/main.py
~~~

The full run takes under half a minute and little memory. Append
`--quick` for smaller ranges; it takes about a second. All
arithmetic is on Python integers, and a necklace is compared by its
least rotation. A cell is a pair $(n,E)$ with $\gcd(n,E)=1$,
$n<E<2n$ and $2^E>3^n$.

What is checked, in the full run (quick ranges in parentheses):

- **Witnesses.** At $(5,8)$ the mechanical word is 12122, the
  three lift words are 11222, 11213 and 12113, and the swap that
  gives 12212 is a rotation of 12122 with one jump.

- **Lift words, $3\le n\le40$ ($n\le24$).** Each $W(l,d)$ is
  positive with jumps exactly $+1$ at 0, $-1$ at $l$ and $+1$ at
  $d$. The interval form $(n-d,n-d+l)$ and L1065's word with
  $(p,q)=(d-l,d)$ give the same necklace. The pairs give
  $C(E-n,2)$ distinct necklaces. An interval form with
  $1\le u<v<n$ is positive exactly when $u\ge2n-E$. $W(l,d)$ has
  only the letters 1 and 2 exactly when $d\le2n-E$. With $y$ the
  residue modulo $D$ with $y^n=2$ and $y^E=3$, $\gcd(D,\rho)$ for
  $W(l,d)$ equals $\gcd(D,1-y^{d-l}+y^d)$.

- **All positive words, $n\le10$ ($n\le8$).** Every composition
  of $E$ into $n$ positive parts is enumerated: 13 cells (9). The
  three-jump necklaces equal the lift necklaces, no word has
  exactly two jumps, and every cell except $(3,5)$ has a word with
  four jumps.

- **Single swaps, $n<30$ ($n<16$).** Each cell has $2(E-n)$
  letter-valid swaps. Exactly the two predicted swaps give the
  mechanical necklace, and their numerators are coprime to $D$.
  Every other swap gives the predicted $W(k,k+1)$ or $W(1,n-k)$,
  and the swaps reach $2(E-n)-3$ lift necklaces. In the full run
  the totals are pinned: 112 cells, 3534 swaps, 3310 lift words and
  224 rotations of the mechanical word.

- **Counts quoted from L1064 and L1065 (full run only).** Over the
  305 cells with $K<500$, $A=\operatorname{bitlength}(3^K)$ and
  $\gcd(A,K)=1$, a direct count of letter-valid interior swaps gives
  44864 positive and 44559 negative carries, and the sum of
  $C(A-K,2)$ is 4,347,724. Exactly one positive carry in each
  cell, 305 in all, has $pA\equiv-1\pmod K$.

- **Convergent levels.** For $j=3,5,7$, $D_j>0$ and $s_j$ is a
  rotation of the mechanical word. On every rotation of $s_j$, every
  letter-valid one-move word has one jump or the jump pattern of a
  lift word with $d\le E-n$, and exactly two have one jump. Each
  rotation of $s_j$ is the mechanical word rotated by exactly one
  $t$ with $0\le t<n$, it has exactly $2(E-n)$ one-move words, and
  these are the single swaps of the mechanical word rotated by the
  same $t$, word for word. The quick run takes $j=3,5$ and only
  $s_j$ itself.

- **Deviation runs, $n<16$ ($n<12$).** In the coordinate of the
  research lead on corner carries (standard word
  $\lfloor(sA+A-K-1)/K\rfloor$), the two-level deviation words with
  one run $[a,b)$, $0<a<b<K$, exist exactly when $b\le A-K$, and
  their necklaces are the lift necklaces.

- **Four jumps.** At $(4,7)$ the word 1114 has jumps
  $+1,-2,+1,+1$. At $(5,8)$ the four-jump necklaces are 11123 and
  11132, and both are double unit moves of 12122.

- **Five jumps.** At $(5,9)$ the five-jump necklaces are 11115,
  11133 and 11313, and only 11313 has two lift intervals.

The program tests the gcd identity for the lift words and the
two mechanical exceptions. It does not rerun the cited exclusions.
The [proof](../_proof.md) covers the cells beyond these ranges.
