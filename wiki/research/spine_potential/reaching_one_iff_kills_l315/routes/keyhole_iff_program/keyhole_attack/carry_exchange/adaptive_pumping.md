---
name: research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/carry_exchange/adaptive_pumping
desc: |
  Periodic corrections have exact ternary endpoint and binary seed budgets.
  A repeated mixed block gives smaller joins on a source class, but no
  source-adapted word power can undercut a fixed seed at sufficiently deep
  odd-run endpoints. Boundedly many adaptive pumps also have a finite
  length budget; unbounded switching retains the terminal-access gap.
tags: []
sources: []
created: 2026-10-21T06:38:01Z
updated: 2026-10-21T06:38:01Z
---

# research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/carry_exchange/adaptive_pumping

These author-recorded arguments by Plasma AI test an unbounded-count repair
of the
[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/carry_exchange/_index|smaller-joining-seed construction]].
The source remains one fixed positive natural seed `n`; the required candidate
has `0<m<n`. A candidate ending at an actual source endpoint must be integral,
so the
[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/carry_exchange/replacement_calculus|endpoint lemma supplies every branch and the entire common future]].
The proposed repair chooses repeated corrective blocks from the actual
endpoint's ternary phase and allows their count and time to grow. The operation
works on explicit inputs. Its fixed-period and source-adapted pumping suppliers
have the limitations proved below. Whole-H1 availability remains open.

## Two exact budgets for a repeated word

Let `R` be a nonempty binary word of length `l`, count `p`, and carry `C`.
Put

```text
a=3^p,       b=2^l,       D=b-a,       r=C/D.
```

Here `D` is nonzero and odd, including when `p=0`; it may have either sign.
The formal branch map is `F_R(t)=(a t+C)/b`, with fixed point `r`.
For every integer `k>=1`,

```text
F_(R^k)(m) = r+(a/b)^k(m-r).                         (1)
```

Consequently, for an integer starting value `m`,

```text
R^k is its actual prefix  iff  2^(kl) divides D*m-C.  (2)
```

Indeed multiplication of (1) by `D b^k` gives the numerator
`a^k(Dm-C)+b^k C`. The denominator `D` divides this numerator, since
`a=b modulo D`; it is coprime to `b`. Thus the endpoint is integral exactly
under (2), and the branch lemma then proves actualness. In particular, if
`Dm-C!=0`, the maximum possible repetition count is exactly
`floor(v_2(Dm-C)/l)`. If `Dm-C=0`, the branch lemma instead gives the actual
periodic orbit `F_R(m)=m`.

At a prescribed positive integer endpoint `x`, the inverse expression is

```text
m = r+(b/a)^k(x-r).
```

Since `gcd(D,a)=1`, the corresponding exact condition is

```text
m is integral  iff  3^(kp) divides D*x-C.            (3)
```

The same numerator argument proves (3); it is automatic for `p=0`.
When integral, `m` is positive by the endpoint lemma. Strict contraction
still requires `m<n`. Equations (2)-(3) are about the actual two integers,
not about a freely chosen source congruence. They retain the quotient in

```text
D*m-C = (b^k/a^k)(D*x-C).                            (4)
```

For a nonzero defect, (4) consumes `kl` binary valuation units at the
starting end and `kp` ternary valuation units at the endpoint. An expanding
period `a>b` makes its formal inverse contract toward a negative fixed point;
that real contraction does not remove either integer condition.

## A mixed-period positive control and its exact missing phase

Take

```text
R=111110100,       l=9, p=6, C=697, D=-217,
V=R^2,            M=18, P=12, C_V=864977.
```

For every integer `q>=0`, the source and smaller candidate are

```text
n=97959+354294q,
m=72479+262144q,
x=146939+531441q.
```

They have actual words `1` and `V`, respectively, ending at `x`. The two
endpoint identities are

```text
3n+1=2x,       3^12 m+864977=2^18 x.
```

Both follow by substitution, so the branch lemma proves the words.
The difference is `n-m=25480+92150q>0`. All source seeds are divisible
by three and hence have no smaller direct ancestor. The displayed one-step
source prefix grows strictly. The initial source depth can be any prescribed
`d>=2`: choose a nonnegative `q` with

```text
48980+177147q = 2^(d-1) modulo 2^d.
```

The coefficient is odd, so this condition is soluble and makes
`v_2(n+1)=d` exactly. This changes `n`; it does not use later H1 data
from one fixed source. The control asserts no H1 property or absence of a
drop beyond the displayed source prefix.

For this same fixed period at the one-step source endpoint, (3) reads

```text
6k <= 1+v_3(217n+537),                              (5)
```

because `Dx-C=-3(217n+537)/2`. Thus no `k>=1` works for any odd
multiple of nine: then `217n+537=6 modulo 9`, so the right side is two.
Allowing arbitrarily many copies cannot repair that source phase.
These natural inputs are not asserted to satisfy H1. The test rejects
the uniform one-step supplier, not whole-H1 availability at another cut.

## A uniform binary budget even for a source-adapted period

Let `0<m<n`, where `n>=2`. For every word of length `l`,

```text
0 <= C <= 3^l-2^l.                                  (6)
```

For a fixed count, the carry is maximized by placing all ones last, giving
`2^(l-p)(3^p-2^p)`. This increases with `p`, proving (6).
If `Dm-C!=0`, then

```text
0 < |Dm-C| < 3^l n.                                 (7)
```

When `D<0`, use `a<=3^l` and (6) to bound the absolute value by
`(3^l-2^l)(m+1)<3^l n`. When `D>0`, use
`|Dm-C|<=max(Dm,C)<3^l n`. Therefore any actual `R^k` satisfies

```text
2^(kl) <= |Dm-C| < 3^l n.                            (8)
```

Define `L(n)` as the least positive integer with

```text
4^L(n) >= 3^L(n) n.
```

For `k>=2`, (8) implies

```text
l < L(n),                 kl < 2L(n).               (9)
```

For the second inequality, substitute `n<=(4/3)^L(n)` into (8) and use
`l<L(n)`. In particular `L(27)=12` and `L(111)=17`.
The period itself may depend on the source endpoint, with no fixed catalogue
or period-length bound assumed. Equation (9) supplies the bound.
The only exception is an actual periodic seed. Such a seed cannot join
an H1 source, whose orbit is not eventually periodic.

## Deep odd endpoints exclude every single adaptive pump

Here is a bound using the original seed and the actual terminal phase.
Let `y>=n>=2` be positive, let `d=v_2(y+1)`, and put `x=T^d(y)`.
If `d>=L(n)`, there is no positive `m<n` with an actual word `R^k`
ending at `x`, for any nonempty `R` and any `k>=2`.

First,

```text
x+1=(3/2)^d(y+1).
```

Every word from `m` to `x`, with `P` ones, satisfies
`x+1<=(3/2)^P(m+1)`, since an odd step multiplies the state plus one by
`3/2` and an even step decreases it. Hence a smaller join requires

```text
P>d.                                                (10)
```

For the proposed power word, `Dm=C` would give `x=m`, impossible since
`x>=y>=n`. Thus (9) applies. If `R` consists only of ones, actualness gives
`2^P | m+1`, so `2^P<=n`. Also `2^L(n)>n`, by the defining inequality
for `L(n)`. Therefore `P<L(n)<=d`, contradicting (10).

If `R` contains a zero, the plus-one coordinate gives the exact positive sum

```text
D+C = sum_(j: R_j=0) 2^j 3^(p-O_(j+1)),
0 < D+C < 3^l,                                     (11)
```

where `O_(j+1)` counts the ones through position `j`.
The upper bound also follows from (6). Put `beta=v_3(D+C)`; then
`beta<l`. Since `3^d | x+1` and `d>=L(n)>l`,

```text
v_3(Dx-C)
  = v_3(D(x+1)-(D+C))
  = beta < l <= d.                                 (12)
```

But (3) requires `P=kp<=beta`, again contradicting (10).
No assumption that the odd core of `y+1` is a ternary unit is used.
No candidate-count, time or period-length cutoff is used in the theorem.

This is a failure of the proposed repeated-block supplier at deep run
endpoints. On a hypothetical least positive H1 orbit, all source states
are at least `n`, and the
[[theory/g1_tower/L825_pd_return_local_charge_obstruction/_proof|attained-score construction supplies unbounded pd times]].
H1 makes their depths tend to infinity. Thus every sufficiently late selected
run endpoint excludes this whole adaptive-power class. This does not exclude
an earlier join, a cut inside a run, or a non-power replacement word.

## Boundedly many adaptive pumps still give a finite budget

Allow a word formed from at most `s` blocks `R_i^(k_i)`, each `k_i>=2`,
with arbitrary nonempty, source-dependent periods `R_i`. Between the blocks
allow arbitrary connectors containing at most `c` letters in total.
Fix `n,s,c`. If such a word starts at `0<m<n` and reaches a source orbit
that is not eventually periodic, its total length has a finite bound depending only
on `n,s,c`.

Here is an explicit bound using integers only. Start with `t_0=c`. Define

```text
B_i = floor(3^(t_i) n / 2^(t_i)),
t_(i+1) = t_i + 2L(B_i)-1              (0<=i<s).      (13)
```

Then the word length is at most `t_s`. Indeed a positive trajectory from
`m<n`, after at most `t_i` steps, has state plus one at most `B_i`.
No phase can start at its period's fixed point: that would put the actual
orbit on a cycle, including the eventual common future. Applying (9) with
the seed bound `B_i` gives at most `2L(B_i)-1` letters for the next pump.
Counting every connector at the beginning only enlarges this envelope.
Induction proves (13).

The endpoint is consequently at most
`floor(3^(t_s) n / 2^(t_s))-1`. A natural H1 orbit tends to infinity:
infinitely many visits to a bounded set would give a repeated state and an
eventually periodic tail; such a tail has unbounded pd times at bounded
depths and fails H1. Thus fixed `s,c` cannot supply smaller joins at cofinally
late source endpoints. The statement permits an earlier success and does
not turn a failed cofinal supplier into a failure of all replacements.

## Why unbounded switching is a different obligation

The changed retry lets the number of corrective phases grow. The preceding
bound is not a finite resource that can simply be charged at every switch.
To see the exact issue, write `E_R(u)=D_R u-C_R`. If a phase `R^k`
takes `u` to `v`, changing the period to `S` gives

```text
D_R E_S(v)
  = D_S (a_R/b_R)^k E_R(u)
    + D_S C_R-D_R C_S.                              (14)
```

The new determinant term can cancel low bits and replenish the binary
valuation. The actual quotient, not merely the old valuation, controls it.

For the elementary periods `1` and `0`, (14) is precisely the ordinary
odd-run/even-gap reset. Writing `u+1=2^d z` and the next odd state as
`v+1=2^D z'`, with even-gap length `g`, it is

```text
2^(D+g) z' = 3^d z+2^g-1.                           (15)
```

The concrete natural control `1263 -> 3199` has `d=4,g=1,D=7`,
`z=79,z'=25`, and `81*79+1=256*25`. Its source is divisible by three,
and every displayed state through the five-step reset exceeds the initial
seed. Both marked states are pd: the exact orbit reaches the two-cycle,
and the full suffix-score maxima are their initial scores `12` and `21`.
The depths and the bit lengths both increase across this reset. The control
fails H1 on its eventual cycle. It tests replenishment, not a whole-H1
future-minimum chain.

The
[[theory/g1_tower/L825_pd_return_local_charge_obstruction/_index|existing all-threshold obstruction to fixed affine local charges]]
already prevents turning this type of local information into the proposed
bounded-below affine descent certificate. Equation (14) does not repair
that failure. It returns the unrestricted construction to an exact quotient
and finite-terminal-path obligation, with unboundedly many phases allowed.

Nor does word-level H1 bound the required repetition complexity. On the
[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/carry_exchange/scope_tests|proved complete H1 ramp]]
`1^3 0 1^4 0 1^5 0 ...`, successive zero spacings strictly increase.
Any factor `R^k`, `k>=2`, has at most two zeros. Two zeros inside one copy
would repeat their spacing in the next copy; one zero per copy permits at
most two copies. Thus a factorization with `s` pumped blocks and `c`
uncovered letters has at most `2s+c` zeros. No fixed pair `s,c` describes
arbitrarily long prefixes. This is an abstract H1 word, not a natural H1
counterexample or a restriction on every possible candidate word.

## Outcome and post-mortems

The periodic correction was meant to obtain unbounded extra odd count while
solving the actual endpoint congruence. The positive family verifies that
operation, but its exact source phase rejects all odd multiples of nine at
the one-step cut. Increasing its repetition count cannot fix the failed
valuation inequality. Changing the period was the appropriate retry.

Allowing a source-adapted period removes that fixed phase restriction but
does not provide an unlimited pump. The original small seed bounds its
binary repetition budget; at a deep odd endpoint the ternary budget then
excludes every repeated word. A bounded number of adaptive pumps and short
connectors also has a finite length bound. More repetitions, longer adaptive
periods, or a larger fixed catalogue therefore do not supply a cofinal
smaller-join law by this construction. They do not exclude earlier success
forced by some additional global argument.

Unbounded switching escapes those bounds. The attempt to obtain a finite
global budget by adding the individual pump budgets fails at the exact
replenishment term (14); the two-period specialization is the already
retained integer reset, not a new decreasing quantity. H1 supplies no bounded
repetition-complexity shortcut. No admissible unbounded policy with a proved
finite terminal join below the original `n` has been constructed or refuted
here. That is the remaining availability obligation. No positive whole-H1
exclusion link has advanced, and no exhaustion of all ordered replacements
is asserted.

The
[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/carry_exchange/evidence/_index|exact evidence replays the positive family, repetition and endpoint criteria, ternary separation and reset control]].
The uniform period, finite-factor and infinite-word conclusions are proved
above, not inferred from finite coverage. No independent review or tier
promotion is asserted.
