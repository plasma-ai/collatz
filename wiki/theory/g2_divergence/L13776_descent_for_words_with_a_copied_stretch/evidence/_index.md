---
name: theory/g2_divergence/L13776_descent_for_words_with_a_copied_stretch/evidence
desc: |
  Exact replays of the two endpoint divisions, the recurrence when the
  tape changes, and the multiset counts on native integer followers.
  Checks the constants, a complete octal cube window, a changed odd
  deposit, and the collapse of every quotient on the rational cycle
  through 9/17.
tags: []
sources: []
created: 2026-12-11T16:27:12Z
updated: 2026-12-11T17:13:09Z
---

# theory/g2_divergence/L13776_descent_for_words_with_a_copied_stretch/evidence

[[theory/g2_divergence/L13776_descent_for_words_with_a_copied_stretch/_index|..]]

[[theory/g2_divergence/L13776_descent_for_words_with_a_copied_stretch/evidence/main.py|main.py]]: ...

***

## What is checked

[The program](main.py) checks the identities and finite examples in
[[theory/g2_divergence/L13776_descent_for_words_with_a_copied_stretch/_index|L13776]]
with integers and exact fractions. Given a prescribed word $w$ of length
$n$, it solves $9^nM_0\equiv qD(w)\pmod{8^n}$ and chooses a positive
representative. It then iterates the map and compares each native digit
with the prescribed one. Here $q=1$ except in the scaled macro check.

- **Descent and changes of tape.** Each marked stretch is checked against
  the rotations of its first $b$ digits. Its two observed integer states
  give both sides of (1) of [the proof](../_proof.md). Every transition is
  checked against (2), including the digits between successive stretches.
  For $b=2$, $s=2$ the program exhausts both successive period words, the
  two intervening digits and all three positions of the stretch. This is
  $192$ two-block windows at $a=3$ in quick mode. Full mode adds $a=4$
  for $384$ windows. Both endpoints of the signed interval for $v_i$ occur.
- **Distinct sums.** With $d=2$ and $63$ complete blocks, the program
  enumerates every multiplicity vector on $Y_0,Y_1,Y_2$ at the maximum
  budget $K$. A length-$16$ cube with $k=1$ gives $1596$ distinct sums.
  The length-$9$ square and border give $120$ and $6$. Full mode also
  reaches $65341$ distinct sums on the length-$32$ cube. Each count is
  compared with $\binom{K+2}{2}$, and each entrance height is tested
  against (3).
- **Fixed suffix and odd deposit.** On $62$ blocks of length six ending
  in $10$, the ordinary boundary states give $5778$ distinct sums at
  the full budget. The affine identity for that suffix is checked on
  every block. On $63$ length-$16$ binary cubes an integer follower with
  deposit $17e$ satisfies the divided recurrence with forcing $17v_i$
  and gives $1596$ distinct sums at the original budget.
- **Cube windows with the stated time schedule.** Both modes replay the
  binary window at $t=1$, $k=7$, and the octal window at $t=12$, $k=16$.
  The octal instance has $44$ blocks of length $256$ and uses all eight
  digits among the prefixes $u_i$ and among the $44$ different period words
  $v_i$. Explicitly, put $c(i,j)=(j+i+\lfloor j/8\rfloor(1+\lfloor i/8\rfloor))
  \bmod8$. Block $i$ uses $u_{i,j}=c(i+1,j)$ and $v_{i,j}=c(i,j)$, starting
  both indices at zero. The earlier $12$ digits are $(3+j)\bmod8$. The
  check also verifies the fixed starts $2,\ldots,7$. Full mode checks
  $63$ binary blocks at $t=25$, $k=20$. The replays start
  before time $t$, enumerate the sums at mass seven, and check the full
  budget, the entrance interval and the time inequality by integer powers.
  At these $t$ the time inequality and the entrance inequality hold
  trivially. For $M_0=2$ the time inequality can first fail at
  $t=38088$, where the window has $11614400$ digits.
- **Numerical constants.** Integer powers verify the horizon and the
  cube, square and border gains, including their schedules at $t=2^8$
  and $2^{20}$ (also $2^{12}$ and $2^{16}$ in full mode). At $t=2^{20}$
  the cube uses $k=81$, $d=12946$ and $318814704$ digits.
  Rational upper and lower sums of the logarithm series bound
  $\log_9(81/64)$ strictly between $107210739/10^9$ and $107210740/10^9$.
- **Negative control.** Read $1,0$ from $9/17$ back to $9/17$ and follow
  its alternating word for the scheduled window at $t=2$, $k=8$. All
  $44$ quotients and all $43$ forcings must vanish. The same multiset
  counter used on integer followers must return one distinct value for
  the eight multisets of mass seven on $Y_0,Y_1$.

## What the run cannot show

Each long replay uses a specified word and a corresponding integer lift.
The large-budget time-scheduled windows are sampled at mass seven. For
$d=1$ the full count also follows from the observed nonzero step of the
arithmetic progression of sums. Exclusion at arbitrarily late times and
the exact threshold for positive exponential gain use the inequalities in
the proof.

## How to run

From the repository root run

```sh
.venv/bin/python -O \
  wiki/theory/g2_divergence/L13776_descent_for_words_with_a_copied_stretch/evidence/main.py
```

The default run and its `--quick` variant each take a few seconds or less.
Both use the repository evidence harness, return a failing exit code on
a failed check, and read and write no data files.
