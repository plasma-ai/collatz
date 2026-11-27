---
name: theory/g0_cycles/L10337_window_repeat_energy_supplier/_refutation
desc: "A primitive rational unit cycle passes every prescribed window, every repeated-block size cost and all local three-ascent energies, while every record is steep."
tags: []
sources: []
created: 2026-10-29T20:32:00Z
updated: 2026-10-29T20:32:00Z
---

# theory/g0_cycles/L10337_window_repeat_energy_supplier/_refutation

***

## Exact input and standing

The explicit eight block arrays in
`research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/repeated_blocks/evidence/assets/decorated_blocks.json`
determine a counterexample. The claim has a rational domain. The
constructed cycle is nonintegral and fails shared integer occupancy;
it refutes neither an ordinary integer bound nor the cycle conjecture.
All certification is at author tier 0.

Write the retained blocks as

$$
B_{d,b}=P\,1^{38}C_d1^{38}D_d1^{38}\,(64+b)\,S,
\qquad d\in\{0,1,2,3\},\quad b\in\{0,1\}.
$$

Here $|P|=143$, $|S|=38$, and each 30-letter code $C_d,D_d$
contains 24 ones and six twos. All blocks have length $L=356$ and
sum $564+b$. Their unique exponent above 34 is the marked drop
$64+b$ at index 317. The code prefixes and suffixes distinguish all
four decorations. The evidence checks all these facts from the arrays.

Let $J=459513$, $h=113339$. Take the first $J-1$ letters of the
fixed point starting at zero of the substitution
$0\mapsto012$, $1\mapsto02$, $2\mapsto1$, and append a single 3.
These are decorations $d_i$; set
$b_i=\lfloor(i+1)h/J\rfloor-\lfloor ih/J\rfloor$.
Concatenate $B_{d_i,b_i}$. The resulting counts and strict enclosures are

$$
K=163586628,\quad E=259278671,\quad
136016246231<H<136016246232,\quad t=38,
$$

$$
1543209887<y_0<1543209888,\qquad
1543209887<\text{every block dip}<3086415121.
$$

Every vertex exceeds 1543209887. Outward intervals with a 176-bit
fractional grid establish the fixed point and every dip. The checker
uses only integer arithmetic and exact fractions; rounding is outward.
It computes the affine block maps from the input, encloses $\rho$ and
the accumulated affine term by following the stated schedule, divides
by the positive interval for $1-\rho$, then replays all dips. No cached
success data, expanded long word or searched parameter is trusted.

A period of the exponent word preserves marked positions and is a
multiple of $L$. The distinct codes then preserve the decoration word,
whose unique 3 forces full period $J$. The exponent word is primitive.
The rational vertices have odd numerator and denominator, so each row's
exponent is its exact 2-adic valuation. Equal vertices would force a
smaller exponent period by determinism. The cycle is therefore simple.

## All prescribed windows

For a length-$t$ window of sum $F$ and affine numerator $N_V$, its
least positive odd ordinary source is

$$
r(V)=[(2^F-N_V)3^{-t}]_{2^{F+1}}.
$$

All blocks share their first $t$ symbols. Thus each crossing window
depends only on its starting block, and eight finite computations
cover all $K$ windows. Pulling $y_i\ge r(V_i)$ back to the dip
gives threshold 1410123943 for bit zero and a threshold below
2377049121 for bit one. Exact affine iteration around the actual
schedule gives margin greater than 133085944. All original windows
hold at the required height-dependent depth.

## All repeated-block costs

The first $J-1$ decoration symbols are checked square-free by an
exact Z-array divide-and-conquer algorithm. Its implementation is also
compared with brute force on all 9841 ternary words of lengths zero
through eight. To see its coverage, split a word at position $m$.
For each candidate period $p\le m$, compare positions $m-p$ and $m$
in both directions; for $p\le n-m$, also compare $m$ and $m+p$.
The Z arrays give the maximal matching lengths $l,r$ to the left and
right. A square exists across that comparison when $l+r\ge p$;
the returned substring is checked directly. Every square crossing the
split has its middle at or to one side of $m$, and the corresponding
comparison lies in its length-$p$ equality interval, so one of these
two tests detects it. Recursion covers squares entirely on either side.
Appending the unique 3 makes the cyclic word square-free
for substrings of length at most one period: a tandem containing that
symbol would contain two copies, and any other tandem lies in the
checked linear prefix.

An exponent tandem containing a marked drop has period $kL$. At its
cut inside a block, either the prefix contains one complete distinguishing
code or the suffix contains the other. Equality of the copies forces a
square of $k$ decoration labels, impossible. The checker verifies both
code distinctions and the separating positions, including cuts inside
a code. Every repetition of total length at most $K$ therefore avoids
marked drops and lies in one of the four length-355 intervals
$SP1^{38}C_d1^{38}D_d1^{38}$.

Propagate the common minimum dip backward through $S$ and forward
through the rest of each interval to obtain lower bounds on its
actual sources. Enumerate every anchor and base length, including
imprimitive bases, at its maximal repetition count. All 6659 expanding
tests have $(Qx+N)/(2B^j)>1539$, using the notation of
[[theory/g0_cycles/L10336_repeated_block_lattice/_index|L10336's exact size cost]].
Shorter repetition counts have larger charges, so these tests cover
all claimed costs.

## Every record is steep, and integer occupancy fails

At a homogeneous record the source is below $H$ and each proper
prefix gain is greater than $\rho$. The affine formula gives

$$
\frac{y_i}{u_i}<H+\frac{K-1}{3\rho}<\frac H\rho,
\qquad u_i>\frac{\rho y_i}{H}.
$$

At the start of the last 38 ones of any block decoration, the
outgoing window is $1^{38}$. The certified lower bound

$$
\frac{3\rho y_i(1-1/H)}{2^{39}3^{38}}>2275653614>1
$$

forces exposure above one at every record, using
[[theory/g0_cycles/L2626_exact_row_zones/_index|L2626's row criterion]].
There are $J>1$ distinct selected phases, so at least one is outside
the single closing row. This proves the failed conclusion.

The same witness cannot satisfy shared integer occupancy. Every dip
has outgoing class $r=1410123943$ modulo
$M=18014398509481984$. For any record with source $y_*$, the allowed
source interval's upper endpoint at a dip obeys

$$
u_iH+\beta_i\le\frac{y_iH}{y_*}
<\frac{3086415121\cdot136016246232}{1543209887}
<272032082201<r+M.
$$

Here $\beta_i\ge0$ and $y_*<H$ justify the first inequality.
Any positive integer occupant at a dip must thus equal $r$, if it
exists. The $J$ distinct dips cannot receive an injective assignment.
This is a bound on the allowed intervals, not just on the actual dips.

## All local three-ascent energies

For each eligible triple define the actual shared cofactors by

$$
3^{a+1}v+2^{e-1}-1=2^{b+e}v',\qquad
3^{b+1}v'+2^{f-1}-1=2^{c+f}w,
$$

and $R=(3/2)^{b+c-2a}/v^2$, $J_c=R^5w^3$.
All 64 ordered pairs of block types cover every full triple beginning
in their first block. The longest such triple has 63 letters, less
than $L$. The common final exponent of the preceding block and the
complete next block supply all boundary information. Starting each
affine path at 1543209887 gives a strict lower source bound.
The exact finite comparisons comprise 1600 full triples, 2944 full
ascent cofactors and 1040 relevant initial energies. They prove

$$
R\le\frac{497664}{2197265659218750133225}<1,\quad
J_c<10^{-47},\quad J_{c_0}<10^{-48},\quad
\frac{16v}{2^{b+e+f}}>180,\quad v,w>1539.
$$

The $v$ lower bound holds for every full positive ascent, even one
outside an eligible triple. In fixed exponents $R$ decreases with
source. Since $w=(Pv+C)/M$ with $P,C,M>0$, the energy is a positive
constant times $(Pv+C)^3/v^{10}$ and also strictly decreases with
source. The cofactor lower bounds increase. All comparisons therefore
transfer from the lower path to the actual rational cycle.

Starting $s$ letters later in the first ascent replaces
$(a,v)$ by $(a-s,3^sv)$ and divides $R$ by $4^s$.
Shortening the final run decreases $R$ and multiplies $J_c$ by
$256/243$ per removed letter. At most 62 letters are removed, and
$(256/243)^{62}10^{-47}<1$. For a partial first run, its relevant
initial length $c_0$ decreases by at most $2s$. Compare with the
checked state at the smaller of the full length and the original
$c_0$. The total energy factor is at most
$4^{-5s}(256/243)^{2s}\le1$. Thus partial triples and their initial
energies are covered too. The same actual middle cofactor is retained.

Despite these inequalities, every block has a 317-step prefix whose
gain $u$ satisfies

$$
\lfloor u\rfloor=1794648509095950556139407870204879782,
\qquad u^4>6^4(136016246232)^9.
$$

Since $3^8<2^{13}$, $p=2\log_2 3-1<9/4$, so $u>6H^p$.
These prefixes start below $3086415121<H$ and have 40, 41 or 42
ascent runs. Local real energy inequalities do not propagate to the
required global gain bound even with a low actual source.

## Controls, dependencies and roadmap

The proof uses L2626 for the definition and criterion of a steep
record, and L10336 for the source cost. The finite certificate imports
the outward power-interval helper and reads the protected blocks from
the evidence of L10323; it recomputes the new certificate and assumes
no conclusion about that earlier witness.

The checker replays 43 eligible ordinary triples from the named sources
27, 31, 703, 9663 and 1410123943. At $(a,b;e,f)=(2,3;2,3)$ the
unit canonical source has $(r,W,\ell,R)=(205,1752,3,9/168100)$,
whereas offset five gives $(1,12,2,3/2)$. Changing the offset changes
the real estimate. Negative forcing changes the sign of $C$ and
invalidates the positive-height argument. Multiplier five has shifted
source $3x+1$ and different constants. The trivial unit orbit has no
positive ascent triple. No control is excluded by a purported universal
integer theorem here.

The failed supplier omits the common integer lattice. A repaired
argument must use it to force a deficient cut or a different strict
inequality. The ordinary valuation bound, arbitrary-run propagation,
least-cycle flatness and flat integer exclusion all remain open.
