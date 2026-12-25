---
name: theory/g0_cycles/L15011_closing_word_strip_from_balanced_minimum/evidence
desc: |
  Exhaustive exact checks of the rotation bound, the least elements
  and the closing count on every cell with A <= 16, and of Q <= M
  and the comparison with L13573(b) on every cell with A <= 300, with
  pinned values of Q and M.
tags: []
sources: []
created: 2026-12-24T08:49:58Z
updated: 2026-12-24T08:49:58Z
---

# theory/g0_cycles/L15011_closing_word_strip_from_balanced_minimum/evidence

[[theory/g0_cycles/L15011_closing_word_strip_from_balanced_minimum/_index|..]]

[[theory/g0_cycles/L15011_closing_word_strip_from_balanced_minimum/evidence/main.py|main.py]]: ...

***

Run from the repository root.

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/L15011_closing_word_strip_from_balanced_minimum/evidence/main.py
~~~

The full run takes about a minute; `--quick` takes a few seconds
and uses the smaller ranges named below. The program uses the
standard library and the repository checker. All arithmetic is in
Python integers and fractions; $M$ is computed from a decimal guess
and then fixed exactly by the test of Lemma 1.1 of the proof of
L13573 ($m\le M$ exactly when $2^Am^K\le(3m+1)^K$, or
$(3m-1)^K\le2^Am^K$ on cells of negative conductor) at $M$ and
$M+1$.

**What is checked.**

- *Every word, both signs* (cells $1\le K\le A\le16$; $A\le12$ in
  the quick run). For each word the carries of all rotations are
  computed from the definition. The least of them is at most
  $\rho_-$, as is the carry at the rotation that Lemma 1 of the proof
  constructs, and the largest least carry over the words of a cell
  is $\rho_-$ itself. For the closing words, the least elements of
  the cycles met are odd and at most $Q$, $H\le A\lceil Q/2\rceil$,
  and on cells with $\Delta>0$ and $A\ne2K$ the bound with a cutoff
  holds for $X_0=0,1,\dots,30$ and $X_0=1000$; the program first
  checks that every positive integer up to 1000 reaches 1 under $T$.
  Witness rows: at $(3,2)$, $H=3$, least element 5 and $Q=5$; at
  $(11,7)$, $H=11$, least element 17 and $Q=27$; at $(8,4)$, $H=2$,
  least element 1 and $Q=1$.
- *The count of odd integers.* For $0\le Q\le200$ and the same
  cutoffs, $\max(0,\lceil Q/2\rceil-\lceil X_0/2\rceil)$ equals a
  direct count of the odd integers in $(X_0,Q]$, and it is 0 exactly
  when $Q\le X_0$, or $X_0$ is odd and $Q=X_0+1$.
- *Every cell, both signs* (cells $1\le K\le A\le300$; $A\le80$ in
  the quick run). $Q\le M$ by the exact test above, and, where
  $Q\ge1$, the unrounded inequality of section 3 of the proof,
  $2^A\rho_-^K\le(3\rho_-+D)^K$ or $(3\rho_--D)^K\le2^A\rho_-^K$.
  The comparison of section 5 of the proof holds:
  $\lceil Q/2\rceil\le M$, and
  $\max(0,\lceil Q/2\rceil-\lceil X_0/2\rceil)\le\max(0,M-X_0)$ for
  the same cutoffs, with $M$ computed exactly. For $A\le60$
  ($A\le30$ in the quick run) the one-phases of the balanced word
  have carry at least $\rho_-$, as (3.2) of the proof says, and
  their product is the one of (3.1). The least $Q$ on a strip cell
  is 2, first at $(12,7)$. It is met at 802 strip cells (53 in the
  quick run), and $M\le4$ at each.
- *Pins.* $(Q,M)$ is $(5,5)$ at $(3,2)$, $(27,35)$ at $(11,7)$,
  $(24,31)$ at $(8,5)$, $(867,1192)$ at $(65,41)$ and
  $(72058,99780)$ at $(485,306)$; the full run adds
  $(206178386,285817586)$ at $(24727,15601)$ and checks that $Q/M$
  lies strictly between $0.7213$ and $0.7214$ there.

**How the checks can fail.** Replacing $\lfloor jA/K\rfloor$ by
$\lceil jA/K\rceil$ in $\rho_-$ fails the sharpness check, the
comparison with $M$ and the pins. Counting the odd integers in
$[1,n]$ as $\lfloor n/2\rfloor$ in place of $\lceil n/2\rceil$ fails
the closing count at $(1,1)$ and the direct count. Subtracting
$\lfloor X_0/2\rfloor$ in place of $\lceil X_0/2\rceil$ fails the
direct count and the comparison with L13573(b).

**What is not checked.** No nontrivial cycle of $T$ is known, so on
cells with $\Delta>0$ the only closing words in range are those of
the cycle $\{1,2\}$ on the cells $A=2K$, which the program also
checks; there the count is tested only on that cycle, and the
conditional sentence of clause (c) is tested only where $H=0$: its
right side is tested as a count, and no example with a cycle above
the cutoff is known. The items F3 and F4 are not tested as such.
The claim for all cells rests on the proof. The decimal guess for
$M$ is not trusted: only the exact tests decide it.
