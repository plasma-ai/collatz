---
name: research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/carry_exchange/monotone_splicing
desc: |
  Inserting ones and deleting zeros forces contraction but is rigid on
  isolated-zero prefixes. An early odd prefix with a late even insertion
  has an exact ternary cost and a fixed-seed size bound. Coupled even
  insertions can cancel part of that cost, but the entire family with
  new ones only at the beginning fails at 27. H1 availability is open.
tags: []
sources: []
created: 2026-10-21T00:54:49Z
updated: 2026-10-21T00:54:49Z
---

# research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/carry_exchange/monotone_splicing

These are author-recorded arguments by Plasma AI for the
[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/carry_exchange/_index|smaller-seed availability sketch]].
They test changes of both count and time on one actual source, rather
than choosing the source by a congruence. The first construction has
automatic contraction but a rigidity obstruction. A second construction
changes an early parity and inserts an even block later, but cannot use
arbitrarily late cuts at one fixed seed. Coupled insertions evade its
individual congruence test. None of these results forces a replacement
from the full H1 hypothesis.

For any word `w`, let

```text
F_w(x)=(3^O x+C_w)/2^N,
```

where `N` is its length and `O` its one-count. This affine expression
is defined even when the letters are not the actual branches of `x`.
An integer solution of `F_w(m)=x` at a positive integer endpoint has
`m>0` and the actual prefix `w`, by the
[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/carry_exchange/replacement_calculus|integer-endpoint induction]].
Concatenation is `F_(AB)=F_B o F_A`.

## Contraction by inserting ones and deleting zeros

Say that `v` is obtained from `w` by inserting letters `1` and deleting
letters `0`, keeping the order of all surviving letters. No other edit
is allowed in this definition. Both count and time may change.

For positive real `x`, the affine branch `F_1(x)=(3x+1)/2` exceeds
`x`, while `F_0(x)=x/2` is below `x`. All branch maps are increasing
and preserve positive reals. Inserting a `1`, or deleting a `0`,
therefore strictly increases the value of the word at every positive
input. For a proper edit,

```text
F_v(n)>F_w(n).
```

If `w` is actual at positive integer `n`, and `F_v(m)=F_w(n)` has
an integer solution, the endpoint lemma gives `m>0`. Strict
monotonicity of `F_v` then gives `m<n`. Thus integrality is the only
remaining condition for this class. Its entire future joins, including
when the lengths differ.

The operation is nonvacuous. The actual prefix `100` of `13` ends at
`5`. Deleting its two zeros leaves `1`, whose seed at the same
endpoint is `3`. This is `13 -> 3`, with lengths three and one.

## Isolated zeros make that edit class rigid

Let `n` be odd with `n` not congruent to `2 mod 3`. Suppose its actual
finite prefix `w` contains no `00`. If `v` is obtained by the edits
above and has an integer seed at the same endpoint, then `v=w`.
There is no bound on the number of proposed inserted ones or deleted
zeros in this assertion.

First, every odd run of `w` begins at a state whose successor-by-one
is a ternary unit. This holds for the initial state by the hypothesis
on `n`. Any later run follows one isolated zero. The odd step before
that zero ends at a state congruent to `2 mod 3`; halving it gives a
state congruent to `1 mod 3`. Its successor-by-one is a ternary unit.

Consequently, if a prefix ends with exactly `d` consecutive ones and
has endpoint `x`, then

```text
v_3(x+1)=d.                                             (1)
```

This includes `d=0` when the prefix ends with its isolated zero.
For `d>0`, iterate `T(y)+1=3(y+1)/2` from the beginning of that run.
For `d=0`, the endpoint is `1 mod 3`.

Now compare the words backwards. If `w` ends in an odd run of length
`d>0`, the candidate's final odd run has length at least `d`:
insertion can only lengthen it, and deleting its preceding zero
would merge it with another nonempty odd run. An integral seed with
`e` final odd steps ending at `x` requires `3^e | x+1`. Equation
(1) forces `e=d`; no insertion or merger in this final run is
possible. Strip the identical final run. If a zero precedes it, the
candidate must retain that zero.

If `w` ends in zero, (1) forbids the candidate from ending in `1`.
Thus the last zero cannot be deleted or followed by an inserted one.
Strip this common zero and continue. The same argument applies to
each remaining source prefix. At the beginning, the initial run
cannot be lengthened, by (1) and the hypothesis on `n`. Hence every
letter and every run agrees. For an empty source word, a candidate
consists only of inserted ones; `3^e | n+1` again forces `e=0`.

A least positive natural H1 seed satisfies the initial ternary
hypothesis: an odd `n=2 mod 3` has the smaller positive odd
predecessor `(2n-1)/3`, which shares its entire H1 future. But no
theorem here says that such a least seed has no `00`. The
[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/carry_exchange/scope_tests|proved infinite H1 word with isolated zeros]]
shows that H1 as a word condition does not force consecutive zeros.
Its positive natural realization is not asserted, and it does not
refute availability on natural H1 seeds.

The failed attempt had a useful sign advantage: every integral proper
edit would contract, without an extra size estimate. That advantage
does not solve the ternary guards. Allowing more of the same edits
cannot repair (1). A replacement must move or insert zeros, delete
ones, or use a new consequence of natural H1.

## A deep odd endpoint needs more odd inverse steps

There is another exact boundary for using a long odd run as a place
to make a replacement. Suppose

```text
y=2^d z-1>0,       x=T^d(y)=3^d z-1,       d>=1, z>=1.
```

Let any word of length `M` and one-count `P<=d` end at `x`.
Its carry is at most `2^(M-P)(3^P-2^P)`, obtained by putting all
its ones last. Its algebraic starting value therefore satisfies

```text
m >= 2^(M-P) (2^P 3^(d-P) z-1)
  >= 2^d z-1 = y.                                     (2)
```

The second inequality uses `M>=P`, `P<=d`, and `y>0`.
It includes `P=0`. Thus even an integral inverse word of arbitrary
length cannot lower the run's starting value using at most `d`
odd steps. A deep ternary congruence at the endpoint supplies those
steps, but a smaller seed requires additional odd steps and their
actual residue conditions. No bound on longer inverse words is
claimed.

## An early odd prefix and one later even insertion

Write an actual source prefix as `AB`. Let `A` have length `L`,
count `q>=1`, and carry `a`. Try the candidate

```text
1^e A 0^g B,       e>=1, g>=1.
```

This changes an early parity and leaves `B` to supply the common
future. Let `y` be the state after the candidate's initial `1^e`.
Inverting the common suffix and the inserted even block gives

```text
y = 2^g n + (2^g-1)a/3^q,
m+1 = (2/3)^e (y+1).                                 (3)
```

If the candidate seed is integral, all its intermediate states are
integral, so `y` is integral. Every nonempty carry is a unit modulo
three: modulo three only its last one contributes. Thus (3) forces

```text
3^q | 2^g-1,
2*3^(q-1) | g.                                       (4)
```

The order assertion follows from `g` being even and
`v_3(2^(2k)-1)=1+v_3(k)`. The latter is the elementary lifting
identity, obtained by factoring powers of `4` successively.

For a contraction `m<n`, integer positivity gives `m+1<=n`.
The actual initial odd run gives `2^e | m+1`, so `2^e<=n`.
Since `a>0`, (3) has `y>2^g n`. It follows that

```text
2^e <= n,             3^e > 2^(e+g).                 (5)
```

In particular `g<e`, and, with `b=floor(log_2 n)`,

```text
2*3^(q-1) <= g < e <= b.                             (6)
```

For a fixed source `n`, this leaves only finitely many early values
of `q`. The number of source ones tends to infinity on a positive
H1 orbit: finitely many ones would leave an integral positive orbit
halving forever, which is impossible. Therefore this construction
cannot use arbitrarily late H1 data while holding `n` fixed. This
is a bound on the specified splice, not an exclusion of natural H1.

The construction can succeed within its allowed range. At

```text
n=298935, m=147455, A=11, B empty, e=12, g=6,
```

both words end at `672605`; the candidate is `1^14 0^6`.
Here `y=64n+35` and `y+1=3^12*36`. The source is divisible by
three and its two source steps grow, so this control does not use a
smaller direct ancestor or a source forward drop in that prefix.
It does not assert H1 or global component minimality.

The post-mortem is that an early change alone does not make late
arithmetic affordable. A single even insertion must pay for the
whole preceding odd count, while the initial odd contraction is
bounded by the fixed smaller seed. Increasing its two exponents
cannot turn it into an unbounded-tail availability proof.

## A general initial prefix and the cost of a single insertion

Replacing `1^e` in (3) by an arbitrary word `U` leaves the formula
for `y` and the divisibility (4) unchanged. If `U` has `r` zeros
and is actual at `0<m<n`, put `alpha=log_2 3`. Then

```text
y+1 <= n^(alpha^(r+1)).                               (7)
```

Indeed a consecutive odd run beginning at a positive integer `s`
has length at most `log_2(s+1)`. Throughout such a run the
successor-by-one is multiplied by `3/2`, giving a final value at
most `(s+1)^alpha`. An even step decreases the successor-by-one.
Split `U` at its `r` zeros into at most `r+1` odd runs, allowing
empty runs, and apply this estimate successively. Finally
`m+1<=n` gives (7).

Combining `y>2^g n`, (4), and (7) yields the necessary inequality

```text
2*3^(q-1) <= g < (alpha^(r+1)-1) log_2 n.              (8)
```

Thus a fixed bound on the zeros in `U` also permits only finitely
many source odd counts `q`. Allowing an arbitrary initial word
does not by itself remove the cost: its required zero count must
grow as the cut moves out. Equation (8) is not an obstruction to
unbounded initial words or to multiple interleaved insertions.

There is also a size bound when even insertions are distributed over
many sites but every new odd step is still placed in the initial
`1^e`. Let `w_prime` be obtained from `w` by inserting a total of
`G` zeros. Each original one moves right by at most `G`, so
`C_(w_prime)<=2^G C_w`. At the common endpoint its algebraic seed is

```text
y=2^G n+(2^G C_w-C_(w_prime))/3^O >= 2^G n.
```

If `1^e w_prime` is an integral smaller replacement, the same
initial-run argument gives

```text
2^e<=n,       3^e>2^(e+G),       G<e<=floor(log_2 n).    (9)
```

Thus the number of inserted zeros is bounded at the fixed source
when all additional odd steps are concentrated at the beginning.
This does not bound the locations of a bounded number of insertions
and does not exclude distributed additional odd steps.

## Two insertions can cancel a cost that one insertion cannot

The one-insertion congruence must not be imposed independently at
every site of a coordinated construction. Split the actual source
as `ABC`. Let `A` have length `L`, count `q>=1`, carry `a`,
and `B` have count `r>=1`, carry `b`. For the candidate

```text
U A 0^g B 0^h C,
```

let `y` be the state after `U`. Direct affine inversion gives

```text
y = 2^(g+h)n + D/3^(q+r),
D = (2^(g+h)-1)3^r a + 2^(L+g)(2^h-1)b.              (10)
```

For integrality it is necessary that `3^r | 2^h-1`. Put
`H=(2^h-1)/3^r`. After that test, the remaining condition is

```text
2^g (2^h a+2^L H b) = a modulo 3^q.                 (11)
```

The condition on the later block pays only for the source ones
between the sites. The earlier condition combines both carries;
it is not `3^q | 2^g-1`. The state before `U` must still have an
actual ancestor below `n`; (10)--(11) do not supply one in general.

For example, take `A=11`, `B=1`, `g=2`, `h=6`. Then

```text
q=2, r=1, a=5, b=1, H=21,
D/3^(q+r)=179,       y=256n+179.
```

The earlier insertion has `g=2`, violating the one-site requirement
that it be a multiple of six. The two sites together are integral.
With `U=1^14`, the literal control is

```text
n=20701287, m=18153471,
w=111,
v=1111111111111111001000000,
T^3(n)=T^25(m)=69866846.
```

Here `y+1=3^14*1108`, so the initial odd run is also integral.
The source is divisible by three, its three displayed steps grow,
and it has no smaller direct ancestor. Its candidate has seventeen
ones and eight zeros. A single insertion after all three source
ones would require at least eighteen inserted zeros. This is an
exact cancellation and contraction control, not a uniform cover
of source residues and not a natural H1 example.

## Every insertion position is decidable when all new ones come first

Consider the whole family `1^e w_prime`, where `w` is any actual
prefix of the fixed source `n`, and `w_prime` is obtained by inserting
zeros at arbitrary positions in `w`. There is a finite exact test for
whether any member has a smaller positive seed. No convergence of the
source orbit, search-height bound, or time cutoff is needed for this
assertion.

Equation (9) bounds `e` and the total inserted-zero count `G`.
There are also only finitely many integers `0<m<n`. For each eligible
pair `m,e`, compute the actual initial odd run and its endpoint `y`.
It remains to align the source orbit from `n` with the candidate
orbit from `y`, consuming at most `G` additional candidate zeros.

At an aligned pair of distinct integer states `x,y`, a shared actual
prefix of length `s` and count `q` gives state difference

```text
3^q (y-x)/2^s.
```

Integrality requires `s<=v_2(|y-x|)`. Thus only finitely many shared
steps are possible before the next inserted zero. At any eligible
position that insertion changes `y` to `y/2`; it is allowed only when
`y` is even. Recurse with one fewer insertion. Equality of the aligned
states is already a successful join, so it stops the recursion.
Otherwise the valuation bound applies again. Induction on `G`
proves that this tree is finite and covers all insertion positions.
Appending a common suffix after a join adds no new availability.

This test does not assert an efficient uniform running time. More
substantively, it does not prove that a natural H1 seed passes the
test. It shows that this construction has only finitely many possible
first joins at each fixed `n`, even though insertion positions were
not bounded by (9) alone.

The complete family fails at `n=27`, by a particularly short exact
test. Here `e<=4`. If `G=0`, equality would require `y=27`, while
`y+1=3^e(m+1)/2^e` is divisible by three and `28` is not.
For `G>=1`, enumerate only the finite initial conditions

```text
1<=m<27, 1<=e<=4, 1<=G<e,
the first e steps of m are odd,
3^e>2^(e+G), y>=2^G*27.
```

The only surviving tuples `(m,e,G,y)` are

```text
(23,3,1,80),       (15,4,1,80).
```

In either case the source starts odd at `27`, while the candidate
starts even at `80`. It must spend its sole insertion immediately.
The resulting `40` is still even and differs from `27`, so no first
source letter can be shared and no join is possible. This rules out
all source prefix lengths and all insertion positions in this family.
It is a terminating control and gives no verdict about a natural H1
seed.

The attempted repair was to distribute the even corrections while
keeping all additional odd steps at the beginning. The two-site
control proves that its residue arithmetic is richer than independent
resets. Nevertheless, its contraction resource is finite at a fixed
source, and it does not cover every natural source. More inserted
zeros cannot escape the bound (9). Using this family for H1 would
require a theorem that the unbounded H1 floor forces one of its
finitely many early joins. No such implication is proved. Distributed
additional odd steps or an unbounded initial word remain different
replacement choices; neither is supplied by this finite test.

## Surviving obligation and verification scope

The supported choice is to leave the monotone edit class and to
coordinate the residue corrections. Treating every even insertion
as an independent reset incorrectly rules out the two-site control.
For a single even insertion, a bounded number of zeros in the
initial prefix still prevents arbitrarily late cuts, by (8).
For multiple even insertions with all new ones at the beginning,
(9) bounds the total inserted zeros. The finite alignment argument
then covers every insertion position and rejects the entire family
at `27`. This is no counterexample to H1-forced availability.

A changed construction to test coordinates an early change with
insertions and additional odd steps distributed through the actual
source, so that they are not limited by a single initial odd run.
The exact two-site equation (11) is a test for such a construction,
not an H1 consequence. The missing statement is
still availability for the fixed least positive H1 seed. No bound
on its full future has been converted into that residue access or
into a contracting candidate. No whole-H1 exclusion link is advanced
by these operation bounds.

The displayed arguments are complete at author standing and have no
independent review. The neighboring evidence entry point replays the
three joining controls, the two-site carry identity and its failed
one-site comparison, the complete initial-condition filter at `27`,
and a small exact terminal-valuation check.
The universal rigidity and size bounds rest on the proofs above;
finite checks establish no infinite H1 assertion.
