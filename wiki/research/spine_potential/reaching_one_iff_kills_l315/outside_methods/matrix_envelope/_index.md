---
name: research/spine_potential/reaching_one_iff_kills_l315/outside_methods/matrix_envelope
desc: |
  A mixed binary-ternary matrix envelope gives an explicit ordered
  arithmetic state, but its proposed scalar increases at selected
  pd returns at every depth cutoff. The source's restricted
  termination certificate supplies no H1-tail rank.
tags: []
sources: []
created: 2026-10-20T13:12:00Z
updated: 2026-10-20T13:22:03Z
---

# research/spine_potential/reaching_one_iff_kills_l315/outside_methods/matrix_envelope

[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/_index|..]]

[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/matrix_envelope/evidence/_index|evidence/]]: Exact replay of the mixed-representation envelope and an actual
selected pd return where it increases. Infinite tail scores are
bounded by the witnessed entry into the trivial cycle.

***

## Source interface and candidate operation

The consumer is the missing rank in the
[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/_index|G1-K sketch]].
Unlike a finite synchronous seed transducer, this construction retains
an unbounded arithmetic state with a finite computation for each
positive integer.

The source comparison is
[[../library/yolcu_aaronson_heule_2021_automated_collatz/theorem_4_10|Yolcu–Aaronson–Heule's restricted termination result]].
Its hypothesis of avoiding `3 mod 8` is not supplied by H1:
every actual odd run of depth at least two passes through depth
two, hence through that residue. The theorem's source convention
is the unshortened map; its odd iterates agree with the shortcut
map's odd iterates. No full termination certificate is imported
as a premise here.

The final stage of the authors'
[reversed `3 mod 8` certificate](https://raw.githubusercontent.com/emreyolcu/rewriting-collatz/main/proofs/collatz-T-3mod8.log),
snapshot read on 2026-10-20, suggests the following explicit
maps on `(X,Y,Z)`:

```text
v_1=(1,0,1);
B_0(X,Y,Z)=(X+1,0,0),       B_1(X,Y,Z)=(X,Z,Z+1);
C_0(X,Y,Z)=(2X+1,2X,2X+1);
C_1(X,Y,Z)=(2X+1,2X,2X);
C_2(X,Y,Z)=(2X,Y,Z).
```

They are the log's maps `c`, `a`, `b`, `e`, `f`, `g`, respectively;
its right-marker map is `(X,Y,Z)->(Y,0,0)`. This is one stage
of a sequence of relative termination arguments, not a single
global rank furnished by the source. The construction below and
its descent test are separate mathematical work.

Represent `n>=1` by starting at `1` and appending either a binary
digit `r` (`n->2n+r`) or a ternary digit `r` (`n->3n+r`).
Evaluate the corresponding maps on `v_1`. Each appended digit
at least doubles the represented number, so each `n` has finitely
many such representations.

Let `E(n)=(X(n),Y(n),Z(n))` be their coordinatewise maximum.
Every row of every displayed map uses at most one input coordinate,
with nonnegative coefficient. Therefore those maps commute with
coordinatewise maxima, even if different maxima have different
representations. This proves the exact recurrence

```text
E(1)=v_1;
E(n)=B_(n mod 2)(E(floor(n/2)))                       for n=2;
E(n)=max(B_(n mod 2)(E(floor(n/2))),
         C_(n mod 3)(E(floor(n/3))))                  for n>=3.
```

The proposed scalar was `M(n)=Y(n)`. This is a supplied operation,
not just a named state space. Its hoped-for decrease at selected pd
returns is false.

## Bounds that make the all-threshold test possible

Put `alpha=log_3(2)`. The recurrence gives, for all `n>=1`,

```text
(1/2)n^alpha <= X(n) <= 2n^alpha-1,
Y(n)<=2n^alpha,          Z(n)<=2n^alpha.               (1)
```

For the lower bound, follow ternary divisions until the leading
digit is `1` or `2`. Each ternary map at least doubles `X`,
and `X(1)=1`, `X(2)=2`; thus
`X(n)>=2^floor(log_3 n)>n^alpha/2`.

For the upper bounds use induction. A ternary map on an argument
`k` contributes at most `2(2k^alpha-1)+1` in any coordinate
that uses `X`; this is at most `2(3k)^alpha-1`.
Coordinates copied from `Y` or `Z` satisfy the looser bound
in (1). For the binary maps the only extra unit needs

```text
2(2^alpha-1)k^alpha >= 1.
```

This holds already for `k>=1`. Indeed `alpha>3/5` follows from
`2^5>3^3`, and `2^(3/5)>3/2` follows from `256>243`.
The base cases `1,2` are direct. Taking coordinatewise maxima
preserves the bounds.

If `y>=4` and `y=1 mod 3`, the ternary digit-one branch gives

```text
M(y)>=2X((y-1)/3)>=((y-1)/3)^alpha>=(y/4)^alpha.       (2)
```

These are bounds on this particular envelope, not on arbitrary
matrix interpretations.

## A failure at every depth threshold

Use
[[theory/g1_tower/L825_pd_return_local_charge_obstruction/_proof|L825's positive integral terminal completions]]
with any `d>=8`. They give a pd state `n` whose selected return is

```text
y=F(n)=T^(d+1)(n),
y/n > 3^d/2^(d+1) > 12,
y=1 mod 3.
```

The residue follows by reducing the displayed first-run return
formula modulo three. The strict ratio bound starts with
`3^8>24*2^8` and increases with `d`. Combining (1)-(2),

```text
M(y) > (3n)^alpha = 2n^alpha >= M(n).                 (3)
```

There is such a witness above every proposed depth cutoff. These
are actual natural states with an explicitly known complete
terminating word. They defeat the universal local ranking law,
and they fail H1.

A compact separate witness is
`n=28287`, `d(n)=7`, `F(n)=241663`, return time `8`,
`d(F(n))=12`, `M(n)=922`, and `M(F(n))=3966`.
The
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/matrix_envelope/evidence/_index|exact evidence]]
checks its full orbit to the trivial cycle, the selected return,
and the envelope values. That finite witness alone would not
exclude a higher cutoff; (3) does.

## Outcome and limits

The envelope keeps the ordered digits long enough to compute a
well-defined arithmetic object, but its scalar measures a size
which the terminal completions increase. Maximizing over mixed
representations does not produce the desired descent. The source
certificate's avoidance hypothesis also cannot be obtained from
H1 by residue suppression.

This rules out the specified scalar envelope at every cutoff.
It rules out neither all matrix interpretations, all choices of
envelope, nor certificates restricted by an actual natural H1
tail. Such a restriction would need its own proof and an update
law that uses it.

The construction and bounds are author-recorded by Plasma AI.
The primary log's final matrices were read directly; the held
Theorem 4.10 statement remains at its recorded read status,
claims checked and proof not verified. No SAT proof replay,
source import or verification upgrade is inferred.
