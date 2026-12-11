---
name: theory/g2_divergence/L13775_packing_of_sums_of_states_of_a_low_follower/evidence
desc: |
  Exact counts of multiset sums on integer followers for L13775. Both
  modes include a two-step block test, all seven alphabet widths, both
  primitive ties on the four-digit prefix from 57, and the 33
  representations of 80 on the orbit of 8.
tags: []
sources: []
created: 2026-12-11T16:29:32Z
updated: 2026-12-11T17:13:09Z
---

# theory/g2_divergence/L13775_packing_of_sums_of_states_of_a_low_follower/evidence

[[theory/g2_divergence/L13775_packing_of_sums_of_states_of_a_low_follower/_index|..]]

[[theory/g2_divergence/L13775_packing_of_sums_of_states_of_a_low_follower/evidence/main.py|main.py]]: ...

***

## What is checked

[The evidence program](main.py) counts index multisets on actual integer
orbits of $f(M)=M+\lfloor M/8\rfloor$. This tests the finite examples and
the packing and multiplicity bounds of
[[theory/g2_divergence/L13775_packing_of_sums_of_states_of_a_low_follower/_index|L13775 (tier 0)]].

To realize a prescribed word $w$ of length $N$, form its integer deposit
$D=\sum_{j=0}^{N-1}9^{N-1-j}8^jw_j$. Choose the least start above or equal
to the specified minimum in the class $9^{-N}D\bmod 8^N$. Iterate $f$ and
compare all $N$ observed digits with $w$. For each tested mass the program
counts the sums of all nondecreasing tuples of indices and checks the
number enumerated against $\binom{d+K}{K}$. All comparisons use integers
or exact rational numbers.

1. **Constants.** The inequalities $(9/8)^6>2$, $(9/8)^{38}>81$ and
   $\lambda^{p(h)-1}\le h<\lambda^{p(h)}$ for $h=2,3,4,5,8,9$ are checked
   with $p(h)=6,10,12,14,18,19$, respectively, and $\lambda=9/8$.
2. **Binary followers.** For $d=2,4,8,12,16,20$, take $L=19d+24$ digits of
   each of two words. One alternates $0,1$ and the other has digit at $i$
   equal to the parity of the number of ones in the binary expansion of $i$.
   Start each at its least integer representative at least two. Check
   distinctness at every mass from one through seven, and maximum
   multiplicity at most $18$ and $342$ at eight and nine. Quick mode stops
   at $d=8$.
3. **Two-step blocks.** Take each digit $u$ of the binary digit-parity word
   above to the block $(u,1)$. Its deposit is $8+9u$. The program checks
   the deposits against the states at every second step and counts all
   $63$-sums on those states, the limit $(8^2-1)/1$. It uses $19d+24$
   blocks with $d=3$ in full mode and $d=2$ in quick mode.
4. **Wider alphabets.** For $2\le R\le7$, repeat the word
   $0,1,\ldots,R$ to length $19d+24$, using $d=8$ in full mode and $d=4$
   in quick mode. Count each mass through $k+1$ for
   $k=\lfloor7/R\rfloor+1$ and test the three bounds in (d). On the orbit
   of $8$ itself, use only the first $d$ steps, with $d=64$ or $20$,
   respectively, and test the bounds $1,6,60$ at masses one, two and three.
5. **Short binary words.** Every binary word of four digits occurs once
   among the starts $2\le M_0<8^4+2$. Retain these $16$ followers by
   iterating $f$. For each equal pair of sums from $M_0,\ldots,M_3$,
   compare the sums after one shift. At masses one through seven all $35$
   tied pairs stay equal. At mass eight exactly three pairs split, each
   with digit totals $0$ and $8$.
6. **Primitive ties.** The orbit of $57$ starts $57,64,72,81,91$, with
   digits $1,0,0,1,3$. At mass eight, $3\cdot57+5\cdot81=8\cdot72=576$.
   At mass nine, $6\cdot57+72+2\cdot81=9\cdot64=576$. In each case the
   two sides have digit totals $8$ and $0$, and one shift gives $647$ and
   $648$. The program checks primitivity by comparing all proper nonempty
   submultisets of the two sides at each common mass.
7. **Eight-digit control.** The first eight digits from $8$ are
   $0,1,\ldots,7$. The five states at $d=4$ are $8,9,10,11,12$.
   Enumeration gives $33$ representations of $80$ at mass eight and the
   two representations $8+11=9+10$ of $19$ at mass two. Both binary bounds
   fail on this orbit. The width-seven split $14+16=15+15$ has digit
   totals $6$ and $14$.

## What the run cannot show

The sampled long binary followers give multiplicity one even at eight and
nine. Two different multisets of mass at most nine with equal sums force
$M_0\le9\cdot8^d+1$, and every sampled start is far above that bound.
Items 2 and 3 and the long words of item 4 therefore check the
construction of the followers and the enumeration, and cannot test the
constants $18$ and $342$. Equal sums occur in this run only on the
four-digit followers, at $57$ and on the orbit of $8$. The
positive examples of splitting at $57$ use four binary digits, whereas
$d=3$ in the multiplicity theorem requires $81$. Uniform loss over all
starts and lengths, and the ceiling at linear mass, follow from
[the proof](../_proof.md).

## How to run

From the repository root run

```sh
.venv/bin/python -O \
  wiki/theory/g2_divergence/L13775_packing_of_sums_of_states_of_a_low_follower/evidence/main.py
```

Append `--quick` for the smaller sample. Quick mode takes under a second
and the full run takes under a minute. The program needs only the
repository environment and writes its verdict to standard output.
