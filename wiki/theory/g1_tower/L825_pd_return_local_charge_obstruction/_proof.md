---
name: theory/g1_tower/L825_pd_return_local_charge_obstruction/_proof
desc: |
  Exact selected pd returns, carry-cycle constraints, and convergent
  terminal completions proving the all-threshold local-charge obstruction.
tags: []
sources: []
created: 2026-10-20T11:47:35Z
updated: 2026-10-20T11:47:35Z
---

# theory/g1_tower/L825_pd_return_local_charge_obstruction/_proof

The statement and standing are on
[[theory/g1_tower/L825_pd_return_local_charge_obstruction/_index|L825's claim card]].
All integers below are ordinary integers. No hypothesis that a divergent
orbit exists, and no theorem about convergence of arbitrary orbits, is used.

## The selected return is an exact operation

For every positive integer `n`, each branch satisfies

```text
T(n)+1 <= (3/2)(n+1).
```

On the odd branch this is equality. Since `2^(d(x))<=x+1`, induction gives

```text
2^(3d(T^k(n))-2k) <= (n+1)^3 (27/32)^k.
```

The right side tends to zero. In particular every nonnegative score is
attained before any integer `H` with
`32^H>(n+1)^3 27^H`. The score at zero is nonnegative, so the global
maximum exists and its least maximizing index `tau(n)` is computable
by this finite integer comparison.

If `k=tau(n)` and `y=T^k(n)`, maximality implies, for every `j>=0`,

```text
3d(T^j(y))-2j <= 3d(y).
```

Thus `y` is pd. Applying this selection after one mandatory step defines
`F(n)=T^(1+tau(T(n)))(n)`, always a pd state. Its time increment is
positive. Repeated applications therefore select an unbounded sequence of
orbit times. This is a selected return, not a claim that it is always the
next pd time.

The same estimate makes a proposed pd state decidable: after
`2^(3d(n)) 32^H>(n+1)^3 27^H`, every later score is strictly below its
time-zero score. This bound justifies a finite pd check; an arbitrary
lookahead cutoff would not.

## Long initial runs expose multiplication by three

Fix a positive odd integer `m` and put `n=2^d m-1`. Choose `H` with

```text
32^H > (3m)^3 27^H
```

and take `d>=H+1`. The first `d` steps from `n` are odd, because

```text
T^k(n)+1 = 2^(d-k) 3^k m     (0<=k<=d).
```

For `0<k<d`, the score is `3d-5k`, below its initial value.
For `k>=H`, the preceding real bound also makes the score smaller than
`3d`. These ranges cover every positive `k`. The same argument applies
to `T(n)=2^(d-1)(3m)-1`: its initial odd run has length `d-1>=H`.
Consequently both states are pd, and `tau(T(n))=0`, so

```text
F(n)=T(n),     m(F(n))=3m,     d(F(n))=d-1.
```

Assume, for a contradiction, the certificate in L825 exists. The integer
`d` can also be chosen at least `D`. Its descent inequality then forces
the following bound for every positive odd `m`, with the same coefficients:

```text
a[Z(3m)-Z(m)] + b[O(3m)-O(m)] + c[R(3m)-R(m)] <= e-1.    (1)
```

The choice of `d` may depend on `m`. The right side of (1) does not.

## Four repeatable carry cycles force the charges

Multiplication by three has a least-significant-bit-first transducer.
For an input bit `u` and carry `q`,

```text
output bit = (3u+q) mod 2,
new carry = floor((3u+q)/2),     q in {0,1,2}.
```

The initial carry is zero. After the finite input, flush the carry by
feeding zeros until it is zero, retaining the resulting output digits.
This computes exactly `3m`: after `r` input digits the processed-input
value times three equals the processed-output value plus `2^r q`.

Augment the carry by the previous input and output bits. From the first
input bit `1`, the augmented state is `s=(1,1,1)`. The prefix `11`
reaches `t=(2,1,0)`. A transition counts output `00`, `11`, `01` pairs
minus the corresponding input pairs. For canonical odd binary words,
`R=1+#01`, so the `01` difference is the difference of one-run counts.

The following cycles return to their stated augmented state. Input and
output strings are written in reading order, least significant bit first.
The gain includes the edge from the previous bits in the state.

| State | Input | Output | Gain in `(Z,O,R)` |
| --- | --- | --- | --- |
| `s` | `001` | `101` | `(-1,1,0)` |
| `t` | `101` | `100` | `(1,-1,0)` |
| `s` | `01` | `11` | `(0,2,-1)` |
| `s` | `10001` | `00101` | `(-1,-1,1)` |

These are direct substitutions in the displayed transducer. For example,
the first cycle has successive augmented states
`(0,0,1)`, `(0,0,0)`, `(1,1,1)`.
Every cycle ends with input `1`, so the prefix followed by `r` copies,
for any `r>=1`, is the canonical expansion of an odd positive integer.
The fixed prefix and carry flush contribute a constant independent of
`r`: `(0,1,0)` for the three cycles at `s`, and `(1,-1,1)` for the
cycle at `t`. Thus its full count difference is exactly that constant
plus `r` times the listed gain.

Apply (1) for arbitrarily large `r`. Each scalar cycle gain must be
nonpositive. The first two give `a=b`; the third gives `c>=2b`;
the fourth gives `c<=a+b`. Hence

```text
a=b,     c=2a.                                             (2)
```

No sign assumption on the coefficients was used.

An odd binary word begins and ends in `1`. It has `R-1` pairs of
each kind `01` and `10`, so

```text
Z(m)+O(m)+2R(m)=ell(m)+1.
```

The alleged potential therefore reduces to

```text
V(n)=a(ell(m(n))+1)+e d(n)
    =a ell(n+1)+(e-a)d(n)+a.                              (3)
```

Every affine sum of individual bit counts and adjacent-pair counts on
this word reduces to the same four-coordinate class: the counts of ones
and zeros are respectively `O+R` and `Z+R-1`, and `#01=#10=R-1`.
The theorem still requires a fixed linear charge on `d`; it does not
cover arbitrary functions of depth or of the ordered word.

## Terminal completion realizes a prescribed prefix

Let `v` be a finite binary word of length `L`, containing `O>=1` ones.
Define its positive carry by

```text
C_0=0,     C_(k+1)=3^(v_k) C_k + v_k 2^k.
```

Write `C=C_L`. If the last one occurs at position `r`, the carry sum
modulo three leaves only that one's contribution, so `C=2^r (mod 3)`.
Thus `C` is a unit modulo `3^O`.

The integer `2` generates the unit group modulo `3^O`. Here is the
elementary order argument. The valuation

```text
v_3(2^(2*3^j)-1)=j+1
```

holds for `j=0`. If `X=1+3^(j+1)u` with `3` not dividing `u`, expansion
of `X^3-1` proves the next case. The order of `2` divides the group
size `2*3^(O-1)` and is even, while the valuation formula excludes every
smaller even divisor. Its order is therefore the whole group size
(and the assertion for `O=1` is immediate).

Choose `h>=1` satisfying

```text
2^(L+h) = C (mod 3^O),     2^(L+h)>C.
```

Such `h` exist in an unbounded arithmetic progression with difference
`P=2*3^(O-1)`. Define

```text
n=(2^(L+h)-C)/3^O.                                       (4)
```

This is a positive integer. It realizes `v`, including every branch
guard, and `T^L(n)=2^h`. To justify the guards, for each prefix of length
`k` the seed congruence is

```text
3^(O_k)n+C_k = 0 (mod 2^k).
```

The final congruence from (4) reduces to all of these: later recurrence
terms are multiples of `2^k`, and their accumulated odd factor is
invertible modulo `2^k`. Inductively the state
`x_k=(3^(O_k)n+C_k)/2^k` is integral; the next congruence says
`3^(v_k)x_k+v_k` is even, which is equivalent to `x_k=v_k (mod 2)`.
The formal affine branch is therefore the actual branch. The terminal
identity follows by substitution in (4).

Consequently the full parity word is known, not guessed from a finite
prefix:

```text
v 0^h (10)^infinity.
```

This construction is used below to test a universal local certificate.
These words converge to the trivial cycle and fail H1.

## A selected return that raises both depth and length

For any `d>=4`, put

```text
b_d=floor((5d+2)/3),     v=1^d 0 1^(b_d),
L=d+1+b_d,              O=d+b_d,
C=3^(d+b_d)+2^d 3^(b_d)-2^(d+b_d+1).
```

The displayed `C` follows by composing the two odd runs and the one
intervening even step. Apply (4). The depths on the two one-runs are
`d,d-1,...,1` and `b_d,b_d-1,...,1`; all intervening and terminal zero
positions have depth zero. In the eventual `(10)` tail the depths
alternate `1,0`.

Along each one-run the score decreases by five per step. The later
peak is at `k=d+1`, with score `3b_d-2(d+1)`. Since

```text
5d <= 3b_d <= 5d+2,
```

that peak is no larger than `3d`. All zero positions and all trivial-cycle
scores are smaller. Thus the initial state `n` is pd.

Measured instead from `T(n)`, the initial peak is `3(d-1)`, and the
second peak is `3b_d-2d`. The latter is strictly larger, because
`3b_d>5d-3`. The strictly decreasing scores inside the runs and the
explicit terminal tail show that this is the unique global maximum.
Writing `y=T^(d+1)(n)`, we have exactly

```text
F(n)=y,     d(y)=b_d>d.
```

The positive carry on the first odd run gives

```text
y = (3^d n + 3^d-2^d)/2^(d+1),
y/n > 3^d/2^(d+1) >= 81/32 > 2.
```

As `y,n` are integers, `y+1>=2(n+1)`, so
`ell(y+1)>=ell(n+1)+1`.

For fixed `d`, increasing `h` by multiples of `P` gives unbounded
positive seeds with precisely the same two peaks and selected return
description. In particular their bit lengths tend to infinity while
their initial depth stays `d`.

## The contradiction, including signed charges

Choose `d>=max(D,4)` in the terminal family. If `a<0`, formula (3) tends
to minus infinity as `h` increases, since `d` is fixed and
`ell(n+1)` tends to infinity. These seeds are all pd and have depth at
least `D`, contradicting the assumed lower bound `B`. Hence `a>=0`.

Now apply (1) with `m=3`. Since `ell(9)-ell(3)=2`, (2) gives

```text
2a <= e-1,     hence e-a >= a+1 > 0.
```

On any of the terminal witnesses at this `d`, (3) yields

```text
V(F(n))-V(n)
  = a[ell(y+1)-ell(n+1)] + (e-a)(b_d-d)
  > 0.
```

This contradicts the required upper bound `-1` and proves L825.
An added constant in the potential cannot change the conclusion.

## Exact witness and finite scope

At `d=4`, the parameters are

```text
b_4=7,  L=12,  O=11,  C=208043,  3^O=177147,  h=5103,
n=(2^5115-208043)/177147.
```

This seed has 5098 binary digits; its selected return after five
steps has 5099. Their depths are `4` and `7`. The first state's
two peak scores are `12` and `11`; from its successor they are `9`
and `13`. The checker reconstructs the integer and its full
terminating orbit from these compact parameters.

For comparison, the four small pd transitions in the retained asset
have weighted feature sum `(33,0,0,0)` with positive integer weights
summing to `44`. They already contradict nonnegative charges when
`D<=2`. This finite dual alone says nothing about a larger threshold.
The repeatable carry cycles and terminal family are what prove the
all-threshold statement and the extension to signed charges.
