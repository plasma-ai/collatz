---
name: theory/g1_tower/L13772_weighted_deep_run_bound_and_tower_share/evidence
desc: |
  Exact checks of the proof steps of L13772 on real orbits: the bridge
  identity and its odd toll, groups of bridges and their real size, the
  cut by a residue class, the first maximizer of the score after the
  exit of a pd run, and the count of runs by even exits. Two controls on
  rational starts violate clause (1) and the estimate (U). The theorem in
  print and the three clauses themselves are not tested.
tags: []
sources: []
created: 2026-12-11T00:07:49Z
updated: 2026-12-11T00:07:49Z
---

# theory/g1_tower/L13772_weighted_deep_run_bound_and_tower_share/evidence

[[theory/g1_tower/L13772_weighted_deep_run_bound_and_tower_share/_index|..]]

[[theory/g1_tower/L13772_weighted_deep_run_bound_and_tower_share/evidence/main.py|main.py]]: Exact integer and fraction checks of the proof steps of L13772, with two controls on rational starts.

***

Run from the repository root:

```sh
uv run --no-sync python -O \
    wiki/theory/g1_tower/L13772_weighted_deep_run_bound_and_tower_share/evidence/main.py
```

Exit status 0 means every check passed. The full run takes about five
seconds and `--quick` under one. All arithmetic is exact, in Python
integers and fractions; the program has no bare `assert` and reads no
data file. Every tested start is followed until it reaches 1.

**What is checked.** The numbers are those of the full run, with the
quick run's in brackets.

1. **Constants.** $3^5<2^8$, which is $1/\theta-3/5>1/40$;
   $3^3<2^5$, by which the scores tend to $-\infty$; $3^2>2^3$ and
   $2^{100}>3^{63}$ with
   $(63/100)^2-(7/200)(63/100)>1/3$, for the constant of clause (3b);
   and $3^{63092}<2^{100000}<3^{63093}$, for the digits of $p$ and of
   $1/\theta-3/5$ on the card.
2. **Section 1 of the proof.** For every start $n\le8191$ [$511$] and
   five selections of its runs (all runs; the first run with the runs
   of depth $d\ge D$ and $d\ge\eta h$ for $(D,\eta)=(2,1/2)$,
   $(3,1/3)$, $(2,1/4)$; the first run with every third run): the
   bridge identity (1.4), the toll computed by its recursion and by
   its closed form (1.2), the toll odd and within (1.3), and for every
   group of at most 4 consecutive bridges the composed identity (1.5),
   the exponent (1.6), the first term odd, all terms positive, the
   part prime to 6 of each term at most its bank or its toll, and the
   real size (1.7). 243,273 bridges and 771,944 groups [10,316 and
   30,445].
3. **Section 2 of the proof.** On the same selections and
   $k=1,\dots,5$: the class of interior indices with the least product
   of banks has its product to the power $k$ at most the product of
   all interior banks, its cuts leave groups of at most $k$ bridges,
   and there are at most $N/k+2$ groups. On the selections by
   $(D,\eta)$: the bank height bound $m^a\le2^{(b-a)d}$ for
   $\eta=a/b$, the counting (2.3) and the bound (2.2). 187,100 cuts
   [10,520].
4. **Section 3 of the proof.** For every start $n\le50000$ [$3000$],
   with exact scores and future maxima: at every pd run whose even
   exit is not pd, the first maximizer after the exit is the start of
   the next pd run, no time between is pd, and (3.1) and (3.2) hold.
   477,926 exits [20,156]; 272,480 exits that are themselves pd are
   set aside, since the lemma does not apply to them. Of the exits
   checked, 266,170 have the next exit at least $2d'$ later, so $5/2$
   in (3.2) cannot be replaced by $2$.
5. **Section 4 of the proof.** For every start $n\le8000$ [$500$] and
   every $t$ up to the first repeat: the accounting at $t^*$, the
   bound on the runs of depth below $D'$ for $D'=2,3,5,8$, and the
   passage from $t^*$ to $t$. 456,131 pairs $(n,t)$ [18,528]. Then,
   for three periods after the first repeat,
   $E_t=E_{\sigma+r}+qE_{\rm cyc}$ and $2^L>3^K$.
6. **The cutoff is not 1.** On the orbit of 1 through $t=2000$ every
   run has $d=1=h$ and the depths add up to the 1000 odd steps.

**Controls.** Each must violate the statement it is set against, and
the run fails if it does not.

7. **Against clause (1): rationals with odd denominator.** On the
   cycle of $x=(3^K-2^K)/(2^N-3^K)$, for $(K,N)=(5,8)$, $(8,13)$,
   $(20,32)$, $(41,65)$, the point returns to itself after $N$ steps,
   every run has depth $K\ge h/2$, and every odd step lies in such a
   run. So with the height of $x$ in place of $b(n)$ the bound of
   clause (1) fails; the run exhibits the period from which it fails
   for $\zeta=1/10$ and $B=1000$.
8. **Against (U): starts in $\mathbb Z[1/5]$.** For $r=16,64,256$
   [$16,64$] the program builds $x=2^6v/5^l-1$ with
   $2^{46}\le x<2^{47}$, in lowest terms, that follows the word
   $(1^60)^r$ with no repeated state; every run has depth $6<h/7$, so
   the mass of (U) for $D=6$ and $\eta=1/7$ is $6r$ at $t=7r$. With
   47 bits in place of $b(n)$ the inequality of (U) fails for
   $B=1,5,30$ in turn. The integers that follow the word are one
   class of banks, confirmed by enumeration for $d=2,3,4$ and
   $r=1,2,3$; the least of them for $d=6$ has at least $7r-10$ bits
   and satisfies the inequality with $B=1$.
9. **The comparison with 2/5.** $(3/2)^5<3^2$, and $(5/2)^5>5^2$ for
   the multiplier 5.

**What the run cannot show.** Clause (1) for all orbits rests on
[the proof page](../_proof.md) and on Theorem 2 of Evertse (1984) at
its library read status (claims checked; proof not verified); its
constants $D$ and $B$ are not computed, so no finite run tests it.
Clause (2) is about an orbit that is not known to exist. Clause (3)
is two implications from the estimate (U), which is not proved; the
controls show only that (U) and clause (1) are false for rational
starts. The checks of sections 3 and 4 use that every tested start
reaches 1.
