---
name: theory/g1_tower/L838_ordered_reset_ancestry_preservation/_proof
desc: |
  Live origins cannot leave a positive flushed addition grid through
  a zero quotient cut. The carrier collects the forced block into
  the next unit bit, while exact colored mass has no normalized loss.
tags: []
sources: []
created: 2026-10-20T18:53:41Z
updated: 2026-10-20T18:53:41Z
---

# theory/g1_tower/L838_ordered_reset_ancestry_preservation/_proof

The
[[theory/g1_tower/L838_ordered_reset_ancestry_preservation/_index|claim specifies both origin conventions]].
Write `h=D+g` and `P=3^d m`.

## Exact arithmetic and all boundaries

Since `m'` is a positive integer,

```text
P mod 2^h = 2^h-(2^g-1) = 1+2^g(2^D-1).
```

Thus the product has a one at position zero, zeros at positions
`1,...,g-1`, and ones at positions `g,...,h-1`.
The empty range when `g=1` is allowed.

These data correspond to actual branches. Start at `x=2^d m-1`.
Its odd run has exactly `d` steps, since at its successive states

```text
T^k(x)+1=2^(d-k)3^k m       (0<=k<=d).
```

The exit is `P-1=2^g(2^D m'-1)`, with the parenthesized
factor positive and odd. Its even gap is exactly `g` and
the next odd depth is exactly `D`. Conversely the same
calculation proves the reset identity from actual runs.

The numerical row equations are ordinary binary addition.
The cell invariant, or summation after multiplication by `2^j`,
shows that its fully flushed output is its input plus its
shifted input, or plus the literal carrier in the last row.
No infinite upper tail occurs: two finite nonnegative integers
have a finite sum. The cut removes only zero output digits.

## Live-label preservation

Consider a label on an active incoming wire of one cell.
The cell sum is positive, so at least one outgoing wire is
active. The union convention puts that label on every active
outgoing wire. If it reaches the horizontal output it survives
the row. Otherwise follow the outgoing carry to the next cell.
The row is finite and flushed, so this path eventually reaches
an active output. This proves preservation of every input
label under addition. Multiplication first copies each active
input to two summands, so it also preserves every label.

The same argument applies to newly injected carrier labels.
After the last addition every label occurs on an active output.
No such output lies below `h`, because the sum is divisible
by `2^h`. Therefore every label survives the quotient cut.
This proof permits overlapping labels and their duplication;
it asserts no conservation of the number of label occurrences.

There is a stronger statement at the unit bit. In the last
addition, the product unit one and the carrier unit one give
sum two. The outgoing carry goes through each position
`1,...,g-1` by adding a carrier one to a product zero.
At positions `g,...,h-1` it adds to a product one instead.
Each cell again has sum two. The carry therefore reaches
position `h` and contains all labels from the product unit,
the forced block, and the entire carrier.

The carrier has no digit at `h`. Since the quotient is odd,
the output at `h` is one. Its incoming carry is one, hence
the product digit at `h` must be zero. The carry becomes
that output one without continuing. This is the quotient's
unit bit and proves the asserted union inclusion.

During each multiplication row, the input unit bit is copied
unchanged to the output unit bit: there is neither a shifted
input nor an incoming carry at position zero. Its labels
therefore pass through all `d` multiplication rows and the
last addition into the next core's unit bit. Induction proves
that the unit-bit ancestry is increasing through resets.

## Conservative colored mass

An active wire at position `j` has numerical mass `2^j`;
the carry out of that cell has mass `2^(j+1)`. Represent
the mass on a wire by nonnegative rational amounts of each
origin color whose sum is that numerical mass.

At a cell of sum `s`, the incoming total mass is `s*2^j`.
For `s=1` all colored mass goes to the output; for `s=2`
all goes to the carry. For `s=3`, give one third to the
output and two thirds to the carry. If `s=0` there is
no mass. This is an exact conservative routing in every
cell. Colors can mix and split, but no color is lost.

Copying a bit into the multiplication summands creates
one copy of its mass at the old position and twice its
mass at the shifted position. Each origin's total is
therefore multiplied by three. Conservation through the
addition cells and the full flush preserves that total.
After `d` rows it is multiplied by `3^d`.

The literal carrier adds new colors, with mass `2^j`
for its origin at position `j`. Its addition conserves
each old and new color. The quotient removes only
zero wires and rescales all remaining weights by `2^-h`.
Thus, for an old origin alpha and a new carrier origin
at `j`, respectively,

```text
mass'_alpha = (3^d/2^h) mass_alpha,
mass'_new(j) = 2^(j-h).
```

For a chain of resets put

```text
A_0=1,
A_i=product_(k<i) 3^d_k/2^(D_k+g_k).
```

The total mass of any original color at stage `i`,
divided by `A_i`, is exactly its initial mass. Including
carrier colors makes the corresponding total increase:

```text
m_i/A_i
  =m_0+sum_(k<i) (2^g_k-1)/(2^(D_k+g_k) A_(k+1)).
```

These equalities come from the complete ordered grid.
Projecting to their totals gives an invariant and positive
injections, not a decreasing resource.

## Integer outputs do not quantize the colors

Only conservation was used in deriving the originwise
identities. They therefore hold for every nonnegative
cell routing that conserves each color and has the
same multiplication copies and quotient rescaling.
The proportional rule supplies one such routing,
not a necessary extra hypothesis for the identity.

There is an obstruction to imposing integer masses
on individual colors after normalization. Give the
initial unit bit its own color of mass one. Its
total outgoing mass is `3^d/2^(D+g)`. The numerator
is odd and `D+g>=2`, so this is not an integer.
Thus integer-valued individual colors cannot obey
these conservation laws even for one reset. Before
rescaling, the old total instead grows by `3^d`;
that convention has no fixed initial numerical budget.

The actual orbit `1 -> 2 -> 1` has a reset with
`m=m'=1`, `d=g=D=1`. Its grid is

```text
1+2=3,       3+1=4,       4/4=1.
```

The share of the original color is multiplied by `3/4`
on every reset. After `k` resets it is `(3/4)^k`,
strictly positive and arbitrarily small, while the
core remains the odd integer one. Fresh carrier colors
make up the remaining mass. Thus integer normalization
does not supply a positive minimum quantum for the
colored components. This orbit fails H1; the example
refutes the proposed inference from integer outputs
alone, not a separately proved H1-specific lower bound.

For live labels the same reset preserves every old
unit label and adjoins the fresh carrier label.
Neither convention makes an origin a single-use object.
