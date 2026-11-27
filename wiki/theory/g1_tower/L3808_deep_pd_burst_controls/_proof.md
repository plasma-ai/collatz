---
name: theory/g1_tower/L3808_deep_pd_burst_controls/_proof
desc: Actual deep pd departures from normalized bank one have unbounded ternary-to-binary clock ratio, and arbitrary finite deep continuations can be phase-compatible.
tags: []
sources: []
created: 2026-10-28T15:10:00Z
updated: 2026-10-28T15:10:00Z
---

# theory/g1_tower/L3808_deep_pd_burst_controls/_proof

***

For every K>=6 choose even D>=2^(K-1) satisfying

```text
3^D == -7+2^K (mod 2^(K+1)).                         (5)
```

Existence is elementary: v_2(9^(2^t)-1)=t+3 by induction by squaring.
Thus even powers of three run through every residue 1 mod 8 modulo
2^(K+1), including the right side. Adding the period 2^(K-1) to D
ensures the stated lower bound without changing (5).

Set d=d'=K-3, z=D-1, v=D-K+2 and

```text
x_0=2^d 3^v-1,    m'=(3^D+7)/2^K.
```

The initial odd run of x_0 has exactly d letters and lands at 3^z-1.
The next parity letters are 010. In y=x+1 this complete stretch has
G=3, o=1, A=7, and ends at

```text
x+1=(3^D+7)/8=2^(K-3)m'.
```

Equation (5) makes m' odd, and 7 makes it prime to three. The normalized
edge is 2^K m'=3^D*1+7. It satisfies the floor and 5G=15<=3K-1.
Both depths tend to infinity and D/K>=2^(K-1)/K tends to infinity.
Therefore actual complete pd membership plus a fixed NORMALIZED bank
does not imply bounded D/K. This counterfamily concerns that local repair,
not L527, L3797, or the departure lemma.

The original integer source has height roughly aD and changes with K.
The first edge alone forces c>=a(D-K) in the normalized growth envelope,
since m'>3^D/2^K. It is not a family with both one fixed M and one fixed c.
`deep_bursts.py` materializes and replays K=6,...,18 and checks the modular
construction for K=32,64,128,256 without materializing their gigantic banks.
`deep_bursts.json` records exact D,K and the distinction between these checks.

### The next phase is forced; a finite repair still exists

The delivered phase is z'=K-3. If the next stretch is again 010 with toll
seven, D_next MUST equal K-2. On the smallest chosen representatives in the
preceding test, next K is only one or two. Choosing its D independently
would change the orbit.

There is a repair beyond that failed continuation. Fix arbitrary finite
successor depths d_1,...,d_r>=3 and form

```text
010 1^d_1 010 1^d_2 ... 010 1^d_r 0.                 (6)
```

Let L be the length and t its unique parity residue modulo 2^L. The first
three letters imply t=2 mod 8. Hence t+1=3 mod 8 lies among the odd powers
of three modulo 2^L. Choose z with 3^z=t+1 mod 2^L, and add its period
if needed. The ordinary integer 3^z-1 realizes ALL of (6). Restore an
initial odd run of any 3<=d_0<=z by taking 2^d_0 3^(z-d_0)-1.

All normalized tolls are seven and all banks are units modulo six. The
exponents and clocks are

```text
D_0=z+1; D_i=d_i+1 for i>=1; K_i=d_(i+1)+3.
```

Every adjoining phase is the one produced by the preceding edge; every
edge is pd and obeys the floor. This gives arbitrary finite coupled deep
extensions of the first burst, also above any chosen fixed depth floor.

`source_phase.py` tests d_i=3,...,r+2 for r=1,2,3,4,8,16. Their parity
lengths are 7,14,22,31,77,217. Exact source phases and modular parity checks
are in `source_phase.json`. No huge bank is materialized in this test;
the positive formulas and congruences prove the finite integrality.

The first exponent, original integer and needed allowance grow with r.
Thus an arbitrary fixed number of coupled deep pd edges cannot exclude
bursts without charging the original phase or prefix. This is not a barrier
to a GLOBAL estimate retaining those charges. The exact missing input is
control of the entire history with one fixed original phase and allowance;
the finite compatible lifts do not supply it.

The named finite checkers and their disposable outputs belong to the linked joint-cut evidence owner. The ordinary shortcut map is T(x)=(3x+1)/2 for odd x and x/2 for even x. Positivity makes every constructed ordinary source valid; the initial phase changes with the finite word.

**Verification scope.** Author-recorded argument, with finite controls only; no independent tier is inferred.
