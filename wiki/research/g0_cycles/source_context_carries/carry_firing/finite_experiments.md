---
name: research/g0_cycles/source_context_carries/carry_firing/finite_experiments
desc: "Complete declared stable-carry and rotation-span tests separate admitted execution from ordinary useful-profile selection."
tags: []
sources: []
created: 2026-10-30T07:50:00Z
updated: 2026-10-30T07:50:00Z
---

# research/g0_cycles/source_context_carries/carry_firing/finite_experiments

***

These are author computations on exact rational or native integral cycles.
They supplement the [whole-target sketch](_index.md) without proving its
ordinary selector. Every positive forcing is retained when comparing
source and target. The [evidence](evidence/_index.md) regenerates each
declared finite domain; solver results are distinguished from the uniform
arguments in L13114--L13116.

## Stable carries

The complete stable-carry decoder is
$u_{i+1}=\lceil3u_i/2^{e_i}\rceil$, with
$0\le u_0\le\lfloor1+2x_0\rfloor$. The table omits the zero carry.
A Mersenne charge has $C_i=2^{H_i}-1$; legality additionally requires
$e_i+H_{i+1}-H_i\ge1$. Descent includes native admission and a strict
reduction at the anchored minimum.

| Source word | Stable carries | Mersenne | Legal | Descents |
| --- | ---: | ---: | ---: | ---: |
| $122$ | 6 | 3 | 2 | 1 |
| $11222$ | 19 | 10 | 3 | 0 |
| $1^7 2^{10}$ | 25 | 1 | 0 | 0 |
| First forty-letter word | 5 | 0 | 0 | 0 |
| Second forty-letter word | 8 | 2 | 0 | 0 |
| 306-letter word | 962 | 0 | 0 | 0 |
| 1224-letter word | 810 | 0 | 0 | 0 |

The long words are retained explicitly in `evidence/assets/words.json`.
They are native rational examples, not ordinary countercycles. The forty-letter
words and their already-admitted binary profiles are

```text
e = 1112222111221222112212122221122112221222
H = 1111111000100100001011110000000000000000

e = 1121122222112121222211122122221112122222
H = 1110000000111000000000000000000000000000
```

## Affine stable-span repairs

For stable carries $v,w$, allow all real coefficients in
$u=av+bw+tx+s\mathbf1$. At any fixed exponent type, three charge pairs
$((Mv)_i,(Mw)_i)$ in arithmetic progression must give a constant power of
two: three positive powers of two cannot form a nonconstant arithmetic
progression. If these progression directions span all within-type
differences, output powers depend only on the exponent.

For a mixed binary word write the two powers $F_1,F_2$. Expressing the
forcing as a combination of $M\mathbf1$ and $Mx$ gives, at the anchored
minimum $m$ with first exponent one,

$$y_0=m+\left(\frac{F_2}{F_1}-1\right)\frac{m+1}{2}.$$

Legality at a $12$ boundary gives $F_2\ge F_1$, so no descent is possible.
This exact linear test rejects all $463203$ pairs with replacement among
the $962$ stable carries of the 306-letter word. The residual pair counts
for $1^7 2^{10}$ and the two forty-letter words are $152,5,23$.
Their complete finite exact power encodings are all UNSAT, even before
requiring native integrality.

Completeness of those height bounds is elementary. Output height is
constant on each input-row type; after subtracting its minimum, a legal
binary height can drop by at most one per row. Thus every intermediate
height is visited, and at most $N$ distinct row types permit maximum
height at most $N-1$. The source column allows common rescaling within
the tested affine span.

The full stable span, including source and constant-state columns, has
rank $17$ on $1^7 2^{10}$. An admitted target of native minimum $2349557$
is retained in `evidence/assets/full_span_target.json`; full rank shows
that its charge lies in this span. This is a finite interpolation result,
not a uniform ordinary estimate.

For the two forty-letter words the complete original spans have ranks
$7,10$ and are UNSAT. Adding the backward rotation gives ranks $8,11$;
adding also the forward-two-step rotation gives ranks $9,12$; both
enlargements remain UNSAT. Adding rotations $(-1,2,-2,3,-3)$ instead
gives ranks $12,15$, and these are UNSAT through normalized height three.
No complete-height result is held for these last larger spans; their
unrestricted feasibility remains open. The retained entry point checks
only the complete stated domains, and never treats a solver timeout as
UNSAT.

## Exact partial execution

L13115 converts already-admitted profiles into legal partial firing scripts.
For the two forty-letter examples the native forcing is $50480223258439$.
Raise both displayed height profiles by two. The exact executions are:

| Source | Constant load | Unit firings | Native minimum change |
| --- | ---: | ---: | --- |
| First forty-letter word | 3118803176007 | 4454012411348120 | $795087143808265\to510144345284873$ |
| Second forty-letter word | 15832229084416 | 23257109933934172 | $858608434816273\to501747393515513$ |
| $1^7 2^{10}$ | 51931 | 250200754 | $3496357\to2775461$ |

The seventeen-letter example has forcing $71515$ and height $1^{12}0^5$
raised by one. All these target minima decrease while their maxima rise.
The evidence verifies each bulk action and its remaining prescribed count;
it does not loop once for every unit firing.

For the small forcing-five source $e=122$, $X=(23,37,29)$, use load $6$
and $H=(2,2,1)$. The $L$-coordinate script $(27,21,17)$ totals $65$
firings and leaves charge $(3,3,1)$. Its target is $e=113$ with native
states $(19,31,49)$. For multiplier five, the ordinary source $e=133$,
states $(17,43,27)$, uses load $6$, $H=(3,3,1)$ and $75$ firings
to realize $e=115$, states $(13,33,83)$. The latter raises the maximum
and keeps multiplier five throughout.

Three target-free orders were tested: forward maximal firing, reverse
maximal firing, and forward sequentialization of simultaneous maximal
rounds. On each of the first five multiplier-three sources in the stable
table, every load $1\le q\le256$ and all three orders were tested.
The $11450765$ bulk checkpoints give exactly $153$ useful hits, all on
$122$: each order succeeds at the $51$ loads $6,11,\ldots,256$.

The stronger test checks every unit state inside the bulks at the three
large paid loads and the small $122$ load above. At a firing site its
charge decreases arithmetically; enumerate every intermediate value
$2^h-1$ and check the only other changing site. All remaining sites are
constant. This covers every possible all-Mersenne state without sampling.
None of the three orders finds a useful target on either forty-letter
example or the seventeen-letter example, although L13115's prescribed
scripts do. The forty-letter paths have no all-Mersenne state; the
seventeen-letter paths have respectively $13,7,6$, none useful. All
three small-control paths succeed. These facts refute the named orders
as native reachability selectors, not adaptive execution.

## Restricting the load loses targets

The restricted construction fixes $q=2^h-1$ and anchors the target height
at $H_0=h$. Writing $\delta_0=0$ and
$\delta_{i+1}-\delta_i=f_i-e_i$, its original-coordinate script is
$2^h(x_i-2^{\delta_i}y_i)$. It therefore requires componentwise
nonnegative deficits and an integer difference $x_0-y_0$: the latter
has odd denominator, which multiplication by $2^h$ cannot clear.
This is a restriction on the load and height together, not on the load
alone. Such a target is called an integer-normalized neighbour here.
The complete binary minimum-anchored domain through length twelve has
$211$ positive-determinant words and no such strict neighbour; six larger
guards also have none. This restriction misses the large admitted examples.

For all positive exponent compositions with $2\le K\le10$,
$K<A<2K$ and $D>0$, the $18$ count cells contain $119518$ words.
Exactly three minimum-anchored source presentations have a smaller
same-residue neighbour, all at $(K,A)=(10,16)$. The least-numerator
neighbour in each case satisfies the componentwise deficit condition.
One has

```text
e = (1,1,1,1,2,3,2,1,1,3)
f = (1,2,1,1,1,1,1,1,1,6)
H = (3,3,4,4,4,3,1,0,0,0)
x_0 = 109193/6487, y_0 = 83245/6487, q = 7
```

Its original-$M$ script is $(32,48,72,104,152,112,42,33,53,83)$.
The conductor congruence in L13115 removes this artificial load restriction,
but still requires the target as input.

## Two-envelope and consecutive-triple tests

For a fixed two-dimensional profile span, normalize $\min H=0$.
Legality gives $H_i-H_{i+1}\le e_i-1$, hence $\max H\le A-K$.
A row of height zero and an independent row with a power from this range
determine both real coefficients. Enumerating these choices, then checking
every charge, literal exponent and native denominator, is complete.
Rank-one spans merely rescale an envelope. All relative dyadic shifts
that cause envelope crossings are included; outside that interval the
span is the original pair's span.

On $122,11222,1^7 2^{10}$, both forty-letter words, and the multiplier-five
cycles through thirteen and seventeen, the complete test has $1995$ spans
and $1865749$ normalized pivots. It finds no smaller rational target.
Each forty-letter word contributes $780$ original spans and $140$ crossing
spans. A separate all-integer-coefficient enumeration is contained in
this wider real domain; increasing its coefficients cannot repair it.

All consecutive triples of source rotations were then tested with arbitrary
real coefficients. Three independent charge rows, one of height zero,
determine the coefficients. The same normalized height bound makes the
domain finite. All $105$ triples across the seven sources give only the
small forcing-five $23\to19$ and multiplier-five $17\to13$ descents,
each in three cyclic presentations. They give none on $11222$, the
seventeen-letter or forty-letter words, or the multiplier-five source
through thirteen.

The small exact triple is

```text
Z^(0) = (23,37,29), Z^(1) = (37,58,46), Z^(2) = (29,46,37)
Z = 2 Z^(0) - Z^(1) + Z^(2) = (38,62,49)
H = (1,1,0), Y = (19,31,49).
```

Its forcing is five, not one. The triple test covers consecutive triples,
not arbitrary triples or nonlinear expressions in three profiles.

The author cross-check compares pivot enumeration with a separate exact
nullspace enumeration on $27$ small pair/triple families and $12279$
normalized masks. The dyadic power identity has its expected $24$ solutions
through exponent twelve. Among $81216$ ordinary local pairs, $76$ strict
crossings obey L13116's height-gap bound. Supplying a known strict target
also gives a positive enumerator control. These are checks by the author,
not an independent examination or a formal verification tier.

## Remaining input

The stable and two-envelope failures determine which constructors cannot
supply GAP23-C. L13115 establishes execution but leaves target selection
untouched. The triple repair passes small controls and has completed its
declared larger first tests, with no uniform estimate. A source-conditioned
signed profile identity or stopping-vector selector retaining the full
ordinary determinant is still missing.
