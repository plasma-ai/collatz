---
name: theory/g0_cycles/L13573_closing_count_pinning_law/_refutation
desc: |
  Refutation of clause (f) of the pinning law as the closing text of
  the working notes printed it, without an exception: at the cell
  (A, K) = (1, 1), 1 + R = 1 and the clause asks 1 <= 2/3. Its
  one-line proof uses an inequality that is true and does not bound
  the maximum it must bound; the cell (12, 8) shows it. The statement
  of L13573, which sets (1, 1) aside and has a proof of its own, is
  not what is refuted.
tags: []
sources: []
created: 2026-12-05T10:30:06Z
updated: 2026-12-05T10:30:06Z
---

# theory/g0_cycles/L13573_closing_count_pinning_law/_refutation

[[theory/g0_cycles/L13573_closing_count_pinning_law/_index|..]]

***

**What is refuted.** Not the statement of
[[theory/g0_cycles/L13573_closing_count_pinning_law/_index|L13573]],
whose clause (f) sets the cell $(1,1)$ aside and is proved on the
[proof page](_proof.md). What fails is the clause that its source
printed, and the argument printed for it. The source is the closing
text of working notes of October 2026; a snapshot is kept in the
folder of L13571 as
`evidence/assets/focused_readings/judge_proofs.txt`, and P 182 means
its line 182. The notation is that of the claim: $1\le K\le A$,
$\Delta=2^A-3^K$, $D=|\Delta|$, $N=\binom AK$, $H$ the number of
closing words and $1+R=DH/N$.

## The false clause

P 182 reads:

> (f) If D >= 2^{A-1}: 1 + R lies in {0} U [D/N, (2/3) A K D/N],
> i.e. H <= (2/3) A K.

It is asserted for all integers $1\le K\le A$ with $\Delta\ne0$.

## The counterexample

Take $(A,K)=(1,1)$. The cell has one word, the letter 1, with carry
1. Then $\Delta=2-3=-1$, so $D=1\ge2^0$ and the hypothesis holds;
$N=1$; and $D$ divides the carry, so $H=1$ and $1+R=1$. The clause
asks for $1+R\le(2/3)\cdot1\cdot1\cdot1/1$, that is $1\le2/3$. The
closing word is the word of the fixed point 1 of the map $T'$, with
$T'(y)=(3y-1)/2$ for odd $y$.

So the clause as printed is refuted by a counterexample, and not only
left unproved. The closing text names this cell itself, at P 197-198,
as the one where its clause (c) holds with equality.

## Where the proof breaks

The proof printed for the clause is P 196, the line "(f)
$2^A\le2D$". That inequality is true whenever $D\ge2^{A-1}$. The
bound it is meant to feed is clause (d),
$1+R\le AK\max(2^A,3^K)/(3N)$, and the step needs
$\max(2^A,3^K)\le2D$. For $\Delta>0$ the maximum is $2^A$ and the
step holds. For $\Delta<0$ the maximum is $3^K$, and $3^K\le2D$ can
fail. The first reader's example is the cell $(12,8)$:
$D=3^8-2^{12}=2465\ge2^{11}=2048$, and $2D=4930<6561=3^8$.

So for cells of negative conductor the printed argument is invalid
whether or not the bound holds there. At $(12,8)$ the bound itself
holds: $H=3$, from the cycle 5, 7, 10 of $T'$.

## The readers' reasons

Both are in the
[[theory/g0_cycles/L13571_phase_bound_equivalences/evidence/verify/focused_readings/_index|record of the two readings]],
of 2026-12-05.

- **The first reader** (first report, line 84) gave the counterexample
  $(1,1)$, with $w=1$, $\Delta=-1$ and $D=N=H=M=1$, noted that the
  closing text identifies the cell at P 197-198, and gave the reason
  for the proof: P 196 uses $2^A\le2D$, but clause (d) involves
  $\max(2^A,3^K)$, with the cell $(12,8)$. Its verdict on the six
  clauses as printed is "broken". Its program found the cell $(1,1)$
  to be the only failure of the printed inequality among all cells
  with $1\le K\le A\le512$ and thirteen larger ones.
- **The second reader** (second report, section 3) answered yes to
  the question whether the first reader's reason is right: at $(1,1)$
  the word 1 has $\Delta=-1$, $D=N=H=M=1$ and $T'(1)=1$, and P 182
  requires $1\le2/3$; the inequality $2^A\le2D$ of P 196 is true at
  the depth asked, and its use as a bound on the maximum in clause
  (d) is wrong, as $(12,8)$ shows.

## Scope of the refutation

Only clause (f) as printed falls, and only at $(1,1)$: with that cell
set aside the clause holds, by the first reader's proof in section 7
of the proof page, which the second reader confirmed. Clauses (a) to
(e) of the closing text stand as printed. The printed clause was
never filed as a claim, so no page of the corpus rests on it.
