---
name: theory/g0_cycles/L13774_mantissa_rank_structure_of_a_cycle/evidence
desc: |
  Exact integer checks for L13774: the cells and the lift on lists of odd
  integers, the proof steps of clauses (A) and (B) on the cycles of 3x + d
  with the actual clock and their failures for d > 1, the 272 forcing sums of
  each list of clause (C), and the disjoint arcs at record pairs. No cycle of
  the claim's kind is known, so no instance of the cycle clauses is tested.
tags: []
sources: []
created: 2026-12-11T00:15:05Z
updated: 2026-12-11T00:15:05Z
---

# theory/g0_cycles/L13774_mantissa_rank_structure_of_a_cycle/evidence

[[theory/g0_cycles/L13774_mantissa_rank_structure_of_a_cycle/_index|..]]

[[theory/g0_cycles/L13774_mantissa_rank_structure_of_a_cycle/evidence/main.py|main.py]]: Exact integer check program for L13774.

***

Run from the repository root:

```sh
uv run --no-sync python -O \
    wiki/theory/g0_cycles/L13774_mantissa_rank_structure_of_a_cycle/evidence/main.py
```

Exit status 0 means every check passed. The full run takes a few seconds;
`--quick` takes under a second and prints its reduced ranges. The arithmetic
is exact: Python integers only, with every mantissa and precision kept as an
integer on one common binary scale. The program reads no input file. Every
check goes through the shared `Checker`, so the run is the same under
`python -O`.

**What cannot be tested.** The cycle clauses of (A) and (B) are about cycles
of the odd map $F$ with at least two states, and none is known. The program
tests no instance of them. It tests the steps of their proofs on objects
that exist: lists of odd integers, and the cycles of
$x\mapsto(3x+d)/2^{v_2(3x+d)}$, on which section 7 of
[the proof page](../_proof.md) says which steps hold for every offset $d$
and which are special to $d=1$.

**What is checked.**

1. **Lists, clause (A).** Every pair of odd integers $3\le x<y<800$ whose successors are distinct and greater than $1$, which makes `77693` pairs, and `2000` seeded lists of up to $16$ integers built with chains of nests. On each: every correction is one cell of a binary grid and $r_i$ is the actual clock; no two cells cross; the numbers $d_i$ and $h_i$ counted on the cells equal those counted on the inversions of $P$; $P(i)=i+A_0+d_i-h_i$; and each of the `212` nests among the pairs has $x_j=2^nx_i+v$ with $n\ge3$, $v$ odd and $0<3v+1<2^n$. The seeded lists reach depth `4` and hold `19795` nests.
2. **Cycles of $3x+d$, proof steps of (A).** The `244` cycles with $K\ge2$ met from odd seeds up to $1001$ for odd $d\le151$, each seed followed for at most $400$ odd steps below $2^{64}$. On each, with $P$ defined by the actual right ends: the mean displacement of $P$ is $A$; $P(i)=i+A+b_P(i)-a_P(i)$; exchanging neighbors in descent sorts $P$ down to the translation by $A$ in exactly $N(P)$ exchanges, each of which changes the number of cycles of the rank permutation by one, from $1$ to $\gcd(K,A)$; $N(P)\ge\gcd(K,A)-1$ with equal parity; and $d\,W_i=(2^A-3^K)U_i$ for the sums of a full return.
3. **Cycles of $3x+d$, proof steps of (B).** The `32` of those cycles with $N(P)=1$. On each: $\gcd(K,A)=2$; the inverted pair is $(p,p+1)$; the $K/2$ pairs partition the ranks; $P^{K/2}$ exchanges the ends of each pair with the shift $aK$; $d\,S=-(2^a+3^L)(U_{i+1}-U_i)$ exactly; and $(2^a+3^L)/\gcd(2^a+3^L,d)$ divides $\operatorname{str}(S)$. A named witness is the cycle of $3x+11$ through $13$: $K=8$, $A=14$, $\operatorname{str}(S)=19$ and $2^7+3^4=209=11\cdot19$.
4. **The lists of (C1).** For each of the two lists and for the orbit segment from $73254049$: the mantissa order, the membership in the relaxed class condition by condition, $A_0=27$, $P(i)=i+27$, no nest, and all `272` values of $\operatorname{str}$, with least values `6108389`, `5948261` and `6108389` against the divisor `5077565`. For the first list the successors and the three pairs that attain the least value are pinned.
5. **Record pairs, (C2).** The record pairs with $K\le700$ are recomputed by integer comparisons; there are eleven, counting $(1,2)$. For all `6` words at $(3,5)$, all `35` at $(5,8)$, and `1002`, `302`, `152`, `32` and `8` seeded words at $(17,27)$, $(29,46)$, $(41,65)$, $(94,149)$ and $(147,233)$: the states of the rational cycle are distinct, no two arcs meet on the cover, and $P(i)=i+A$. Up to $K=17$ the same is checked after clearing the denominator, for the cycle of $3x+q$, and every such $q$ is greater than $1$. The program also checks that $A-K\log_23>1/K$ at five of the eleven pairs, $(29,46)$ and $(94,149)$ among them.

**Negative controls.** Each of these must fail, and the program checks
that it does.

- **Laminarity for $d>1$.** The corrections of `156` of the `244` cycles of $3x+d$ cross.
- **The raw clock for $d>1$.** $A_0\ne A$ on `156` of them; on the cycle $5\to11$ of $3x+7$, $A_0=3$ and $A=4$.
- **The divisibility of (B) for $d>1$.** On the `32` cycles with one inverted pair, $2^a+3^L$ divides $\operatorname{str}(S)$ for no pair; on the cycle $5\to11$ of $3x+7$, $\operatorname{str}(S)=1$ and $2^2+3=7$.
- **The divisibility of a full sum for $d>1$.** On the four cycles of $3x+5$ found, through $19$, $23$, $187$ and $347$, the least $\operatorname{str}$ of a full sum is $1$, $1$, $1015513$ and $1015513$, against the divisors $5$, $5$, $5077565$ and $5077565$. A statement that excluded every list with a small forcing sum would be false for $3x+5$, as it must be, since these cycles exist.
- **The forcing estimate can hold.** On the list $35,23,61$ of the relaxed class, with divisor $5$, one full sum has $\operatorname{str}=1$. So the check of (C1) is not one that every list fails.
- **Coprime pairs that are not record pairs.** At $(4,7)$ the arcs of `12` of the `20` words cross. At $(5,9)$ the words $1,1,1,1,5$ and $1,1,1,4,2$ have $2$ and $0$ inverted pairs.

**What the run cannot show.** The statements for every list, every cycle
and every record pair rest on [the proof page](../_proof.md). The seeded
words at the larger record pairs are samples. In `--quick` mode the pairs
stop at $200$, the seeded lists at `40`, the cycles at $d\le35$ with seeds
up to $201$, and the record pairs at $(17,27)$ with `22` words.
