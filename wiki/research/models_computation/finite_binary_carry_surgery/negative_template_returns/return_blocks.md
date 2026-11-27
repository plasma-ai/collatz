---
name: research/models_computation/finite_binary_carry_surgery/negative_template_returns/return_blocks
desc: "Reciprocal odd clocks and three source windings give two fully closed negative-template substitutions with strict minimum descent."
created: 2026-10-27T22:25:00Z
updated: 2026-10-27T23:01:52Z
---

# research/models_computation/finite_binary_carry_surgery/negative_template_returns/return_blocks

These are author-derived conditional constructions for the shortcut map
T(x)=x/2 on even integers and T(x)=(3x+1)/2 on odd integers. They preserve
the literal unit offset, every original-source divisibility condition, and
the complete cyclic boundary. They restrict a hypothetical nonterminal
integer cycle of least minimum; they do not supply a universal source
decomposition. The chart laws are in [[research/models_computation/finite_binary_carry_surgery/negative_template_returns/chart_calculus|chart calculus]], and two other
source languages are in [[research/models_computation/finite_binary_carry_surgery/negative_template_returns/block_substitutions|block substitutions]].

For a literal word w of length p with k odd letters, write

    T_w(x)=(3^k x+c_w)/2^p.

A positive periodic input has 3^k<2^p. If a closed output has the same
total length and odd count, its unit carry is positive, so its initial
value and then every row are positive. If the input is a nonterminal
ordinary unit cycle, its minimum is at least three and

    2^p = product over odd rows x of (3+1/x) < 4^k.

Consequently 2k-p>0. A same-type output cannot be a terminal repeat,
whose excess is zero. This applies also when several source windings
are used.

## Reciprocal odd clock at the native phase -91

Use the chart H(x)=(2x-91)/3 and the blocks

    N = 10001111011       -> N,
    P = 0011101101101101  -> U = 1111101101011000.

The native negative cycle of N, starting at -91, is

    -91,-136,-68,-34,-17,-25,-37,-55,-82,-41,-61,-91.

Both source blocks end in an odd letter. Thus at every cyclic block
boundary the actual source is 2 mod 3, since it has just been produced
by an odd unit step. This pays H's denominator three on the original
source; it is not a choice of a new residue lift. The full physical
guards and affine maps are

| Source | Full guard | Source map | Output map |
| --- | --- | --- | --- |
| N | x=6053 mod 6144 | (2187x+12649)/2048 | same |
| P | x=43676 mod 196608 | (59049x+407300)/65536 | (59049x+74761)/65536 |

The guards combine the indicated source parity word with x=2 mod 3.
For each row, changing x by its guard modulus changes H(x) by a
multiple of 2 raised to the output length, preserving every output
parity. Direct substitution gives T_N H=H T_N and T_U H=H T_P.
Thus a cyclic N/P source gives a literal closed ordinary output, with
all joins paid by its own preceding odd steps. Its block excesses are
three and four, so the output is nonterminal.

Here H has generalized exponents r=h=-1: its slope is 2/3. Negative
odd clocks are therefore useful when their denominator is paid by the
actual source's past. They need no denominator clearing.

Let m be the source minimum. If it lies in N, the corresponding output
row is (2m+v_i)/3<m, where v_i is the negative phase displayed above.
Source and output both follow N, so this identity holds at every phase.

Within P, the minimum is its row after the initial two zero steps. If
t is the block start, that row is m=t/4: every subsequent prefix of
P with those initial zeros removed has multiplier at least one and
nonnegative carry. Suppose this is a global minimum. The following
block is either P or N.

- A following P has local minimum

      (59049m+101825)/65536 >= m,

  so m<=101825/6487.

- A following N has, at its fourth source step, the row

      (177147m+321859)/262144 >= m,

  so m<=321859/84997.

Both upper bounds are smaller than 91/5. The output at the current P
start is H(t)=(8m-91)/3<m. It is positive and integral by the completed
literal output already constructed. Hence every such ordinary source
has a smaller-minimum nonterminal output.

The source P is a cyclic rotation of the AAAC fixture.
Its normalized source minimum is 101825/6487 and its output minimum is
74761/6487. An exact finite check of all 2046 N/P strings of one through
ten blocks found 1579 positive fixed points and strict descent in all
1579. The proof above is not limited to that census.

## A three-winding return at the native phase -37

Set F(x)=(x-37)/2 and

    N = 11011100011       -> N,
    S = 11000111,
    P = S S S            -> U = 111100111111011011010000.

The negative N phases are

    -37,-55,-82,-41,-61,-91,-136,-68,-34,-17,-25,-37.

All source blocks start in one. Their complete guards include the first
one of the following block:

| Source | Full guard | Source map | Output map |
| --- | --- | --- | --- |
| N | x=4059 mod 4096 | (2187x+5143)/2048 | same |
| P | x=30973379 mod 33554432 | (14348907x+138787199)/16777216 | (14348907x+24469883)/16777216 |

Both identities are T_output F=F T_source. The source guards pay F's
factor two and every output parity. A cyclic N/P word supplies its own
following ones and therefore closes the output exactly. Positivity
follows from the completed same-type word, and the block excesses three
and six exclude terminal output.

At any minimum in N, the corresponding output is (m+v_i)/2<m. For a
minimum in P, the source minimum in each S copy occurs after its first
five steps:

    m_j=(9t_j+5)/32,
    m_(j+1)=(243m_j+211)/256,       j=0,1.

For ordinary source rows, these are indeed the local minima: the only
other potential minima occur before the two initial odd steps or after
the later odd steps and are larger. Equivalently, compare each explicit
S prefix with (9t+5)/32 for t>=1. For positive rational block cycles the
same conclusion follows from F(t)>0, which gives t>37 at the block
start; T_S maps t>37 back into t>37.

The valley return map has fixed point 211/13. If the minimum in P is
at most this value, it can be chosen as the first valley m=m_0. The
output at P's start is

    F(t_0)=(16m-169)/9 < m,

because 211/13<169/7. If the minimum is above 211/13, the three valleys
strictly decrease, so it is the last valley m=m_2. The next block cannot
be P, since its first valley would be (243m+211)/256<m. It is N. The
start of that N is (27m+19)/8, and at its ninth step its source row and
actual output row are respectively

    z=(6561m+6913)/4096,
    (z-17)/2=(6561m-62719)/8192 < m.

This completes the source-to-output minimum proof, including the cyclic
join after P. It does not assert a maximum decrease.

The reason for using three source windings is visible in the native
offset-13 control. The one-block source has rows

    211,323,491,743,1121,1688,844,422

over denominator 13. Starting at its row 743/13, F gives 131/13. The
complete output numerator cycle is

    131,203,311,473,716,358,179,275,419,635,959,1445,
    2174,1087,1637,2462,1231,1853,2786,1393,2096,1048,524,262.

The source has type (8,5), while this primitive output has type (24,15).
Three traversals of the same original source close the chart. The minima
decrease from 211/13 to 131/13, but the maxima increase from 1688/13 to
2786/13. No numerator in this example is treated as an ordinary unit row.

All 2046 N/P strings through ten blocks were checked; 1857 had positive
fixed points and every one had smaller output minimum. This is a finite
check of the identities and inequalities, not a universal supplier.

## Controls and scope

At native offset s, the charts are (2x-91s)/3 and (x-37s)/2. For s=-1,
the positive cycles obtained by negating the displayed negative cycles
are fixed by the corresponding phase charts. The strict inequalities
using negative v_i then fail, as they must. For multiplier five the
constant identities for P and U are nonzero residuals; the ternary
construction does not apply to its native cycles through 13 and 17.

All output rows in these constructions are ordinary integers when the
input is one ordinary unit cycle. Rational controls retain their odd
denominator, and multiplying their numerators also multiplies the native
offset. These are restrictions on least-minimum counterexamples, not
proofs that every cycle in a displayed language is independently absent:
the output may leave that language.

The local finite checks and their limits are described in [[research/models_computation/finite_binary_carry_surgery/negative_template_returns/evidence/_index|the evidence page]].
