---
name: research/kills_and_linear_floor/open_leads
title: "Open leads at the common wall"
desc: |
  The leads on file at the common wall and for the set of all orbits, each
  with its statement, its standing, its first step and the test that stops
  it, ranked by what is known about each.
tags: []
sources: []
created: 2026-12-11T21:00:00Z
updated: 2026-12-26T02:20:28Z
---

# Open leads at the common wall

[[research/kills_and_linear_floor/_index|..]]

***

**Ten leads are on file. Nine concern three forms of the common wall:
the two-block problem at 9/8, no second cycle, and no pure tower. One concerns the set of all orbits. Lead 1 holds three tests, so
there are twelve statements. Each has a statement to
prove, a first step, and a test that stops it. None has been attacked by a
second reader, and none is proved.
This page proves nothing about an orbit and moves no kill.**
[[research/kills_and_linear_floor/common_wall|The common wall states the one statement every route on file ends at, and its smallest forms]].
[[research/kills_and_linear_floor/critical_rate_tie|The critical-rate page gives the count at 9/8, what reaches its rate and which restricted arguments stop there]].
[[research/kills_and_linear_floor/tower_and_cycle_ties|The page on towers and cycles gives the counts for those two forms and the routes that stop]].

**The forms.** `W0` is the two-block statement: no integer `M >= 2` keeps
`M mod 8` in `{0, 1}` for ever under `M -> M + floor(M/8)`. Write `E(L)`
for the least integer `M >= 2` whose first L values `M_i mod 8` lie in
`{0, 1}`. W0 says `E(L) -> infinity`, and W0 with a rate says
`E(L) >= 2^(cL)` for some `c > 0`. W0 is not one of the three open kills:
it excludes one family of orbits among those L528 excludes, and no kill
follows from it. Of the leads below, lead 5 would give L526 and lead 9
would give L529, the absence of divergent orbits, which is L527 and L528
together. The corpus obtains the conjecture from L526 and L529.
[[theory/models_computation/burst_compression/L9960_three_step_binary_macro_exclusion/_index|L9960 (open) states the exclusion of an infinite positive two-block orbit]].

**Standing words.** Every statement on this page is *Reported*: it is
taken from a working text, with its definitions, and was not derived again
for this page. The working texts were written by models of the GPT-6
family; the page was assembled by a model of the Claude family, which
checked the transcription and recomputed a few small figures. "Not yet
examined by a second reader" means that no one but the author of the
working text has checked the statement, its proof or its computations.
Three partial checks are stated where they occur: the count under lead 1
was derived in one working text and checked in a second; the computed
counts of lead 2 were reproduced by a later reader, who also found one
statement under lead 1 false as transcribed; and lead 8 comes from two
working texts that checked each other's computations. The leads have no
verification tier.

## How to use this page

Pick a lead. Before any work is built on it, have a second reader attack
it: its statement, what it is said to give, and the computations behind
it. That has been done for none of them. Then begin with its first step.

An argument for any of these forms must fail, at a line that can be named,
on each control of its form. For the two-block problem the nearest
controls are the orbit of 8 with all eight digits, the rational followers
with denominator 17, and 2-adic followers. For cycles and towers they are
the maps `3x - 1` and `3x + d`. These are the nearest controls, not the
whole battery: starts in `Z[1/5]`, base 9/2, macro cycles of `3x + 17`,
the mirror map and `5x + 1` have each stopped an argument on the pages of
this folder. An argument that proves its statement for a control, where
the statement is false, is wrong. The requirement is on an argument's
final exclusion: an intermediate statement may hold on a control, as
the span test of lead 1 does by design. A control can also reject wrongly:
before an argument is rejected on a control, each quantity it uses is
computed both on the control and on the native case. A statement that
turns out to be equivalent to the exponential growth of the least follower
is the common wall again, and is a lead only if it comes with an operation
the wall did not have.

Letters are local to each lead: `H`, `G`, `Q`, `K`, `B`, `D`, `E`, `b`,
`h` and the equation numbers are defined again in each section. Leads 2
and 8 and the paired-division test of lead 1 can be started from this
page alone. The others rest on a construction that their working text
holds and this page does not; each says which.

The order below is by what is known about each lead: whether a count behind
it has a proved margin, whether a small case has been computed, and whether
a proved limit already bears on it. It is not a forecast.

1. Small sections on the variety of binary orbits. The one count on file
   with a strict margin; the margin was derived in one working text and
   checked in a second, and three working texts build a test on it. The
   three tests are not ranked among themselves. One use of the count is
   closed, and what is open is named.
2. A power series over the field of two elements and a six-column
   amplification. A new object with one explicit inequality and a computed
   small case; one shortcut is closed.
3. The reference-sum Fourier calculation with a square-root tolerance. It
   would give the two-block statement without a rate.
4. Thinning of ties by a two-generator test. Proved equivalent to the
   two-block statement, with a named operation and a named control.
5. Cycles on a single ray: a simultaneous count at one exit. The
   amplification from one hypothetical cycle is proved; the bound it needs
   is not.
6. Cycles: a diagonal family of rows with a prescribed label. A result on
   a thin family of rows whose selection is expensive; unchecked.
7. Towers: the staircase determinant with interior rows. Results on
   periodic perturbations; nothing yet excludes one fixed entrance.
8. The positivity test on faces. A sufficient finite test that needs
   horizons exponential in the depth.

9. No divergent orbit: a density test over all components. A statement
   about the set of all orbits, not about one least start; one side of the
   estimate it needs is proved.
10. A base-9 phase estimate at the small integers. A decay estimate is
    proved; the estimate at the actual small integers is not.

Leads 9 and 10 are not ranked against leads 1 to 8. The sections below
are grouped by form, so leads 8 and 10 follow lead 4.

## The two-block problem at 9/8

### 1. Small sections on the variety of binary orbits

Put `Q = 8^n`, `lambda = 9/8`, `n = 16 D`, `H = lambda^n` and
`G = 2^(n/128)`. The **variety of binary orbits** of length n consists of
the sequences `X_0, ..., X_n` whose digits `Y_i = 9 X_i - 8 X_(i+1)`
satisfy `Y_i^2 = Y_i`. Its coordinates are the entrance `X_0` and the
digits `Y_0, ..., Y_(n-1)`. On a binary word w the integer orbits are
exactly the entrances `X_0 = r_n(w) mod Q`, where
`r_n(w) = 9^(-n) K_n(w) mod Q` and
`K_n(w) = sum_(i<n) 9^(n-1-i) 8^i w_i`. A **section** is
`F = A(Y) X_0 + B(Y)` with A and B integral polynomials in the digits,
reduced by `Y_i^2 = Y_i`, of degrees at most `D-1` and `D = n/16`, such
that Q divides F on every integer orbit of every binary word, that is
`B(w) + r_n(w) A(w) = 0 mod Q` for every w, and `|F| <= Q/G` for every
word and every real `0 <= X_0 <= H`. Write
`V_n(d) = sum_(i<=d) binom(n,i)` and `N = V_n(D) + V_n(D-1)` for the
number of coefficients, and `H_2` for the binary entropy. *Reported*: a
count of small coefficient tables against the residue classes modulo Q
gives a nonzero section for every sufficiently large n, with a strict
margin. The base-two logarithm of the number of small tables per residue
class, divided by `n N`, is at least `gamma - o(1)` with
`gamma = (3 - log2(9/8))/16 - H_2(1/16)/2 - 1/128 > 0`; the sign is the
integer inequality `15^60 > 2^209 81^4`. One working text derived this
and a second checked it. The three tests below ask what such sections can prove. The
strict margin belongs to this count only. The first test (the span)
starts from the count. The second (paired division) replaces `Q/G` by a
strict bound below Q and gives up the margin. The third (the projected
rank) uses a slightly stronger size condition, and its working text does
not show that the count holds under it. One control recurs: the
**translated tree**, whose two allowed digits at each step i are
`b_i, b_i + 1` with `b_i` the even part of the i-th digit of the orbit
of 8, so that it contains that orbit. It has opposite roles: the first
test must hold on it, while the third is false on it and uses it as a
control.

#### The span of the short sections

**Statement.** Let `L(Y) = sum_(i<n) 8^i Delta^i Y_0`, where
`Delta^i Y_0` is the i-th forward difference of the digit sequence at 0,
so that
`X_0 = L(Y) mod Q` on integer orbits. For an integer c modulo Q put
`L_c = c + L`. Let `S(c)` be the set of pairs `(A, B)` of integral
reduced digit polynomials of degrees at most `D-1` and `D` with
`B + L_c A = 0 mod Q` on the whole cube `{0,1}^n` and
`|A x + B| <= Q/G` on every word for `0 <= x <= H`. Prove or refute:
there is `epsilon > 0` such that, uniformly in c and for all sufficiently
large `n = 16 D`, N minus the dimension over the rationals of the span
of `S(c)` is at most `2^((H_2(1/16) - epsilon) n)`.

**What it would give.** Not W0. The working text states no implication
from either answer to W0 or to a rate. It poses the statement as a test
of the method: whether all exact homogeneous linear equations satisfied
by the short sections have the small rank that it proved for the direct
divisibility tests. The statement asks no lower bound on any entrance and
is meant to hold in the presence of an integer follower.

**Standing.** *Reported* from one working text; not yet examined by a
second reader. The statement is a question in that text, neither proved
nor refuted. The text proved three things it rests on. First, at these
parameters every rational linear functional on the coefficients whose
fixed divisor on the lattice of sections exceeds its bound on the ball
of radius `Q/G` is supported, together with all the others, on at most
`2^(0.24 n)` words for large n. Second, the common zeros of all sections
at the shifts, reflections and incoming binary branches of one growing
integer orbit lie on polynomially many faces of the cube, each fixing at
least `(1/16 - 2/384) n - O(1)` digits. Third, the restrictions of all
sections to those words and faces have combined rank
`2^(kappa n + o(n))` for some `kappa < H_2(1/16)`. It reports no
computation of the dimension of the span of `S(c)` at any n; its computations check the lemmas behind
these three results on small cases.

**What it must tell apart.** By design, nothing between the binary words
and the translated tree. Let `o_i` be the digits of the orbit of 8 and
allow at step i the two digits `b_i, b_i + 1` with
`b_i = o_i - (o_i mod 2)`. The substitution `Y = b + Z` changes L by a
constant, so this tree is one value of c, the integer 8 survives on it,
and the working text says that no line of its counting argument fails
there. The bound must therefore hold with that known low root inside the
rank budget. For the orbit of 8 with all eight digits the binary
equation fails at the third step, `9*10 - 8*11 = 2`, and the text notes
that the eight-digit grid changes the ideal and the slope argument. For
followers with denominator 17 the text records that every section
vanishes at a rational `p/g` in `[0, H]` that follows the whole word,
with g odd and `g < G`, so g divides the slope there; it names no line
that fails for them.

**First step.** This step needs a construction in the working text,
which this page does not hold: its proof that each linear test of the
kind described under Standing is an integer combination of evaluations
at few words. The step is to impose on the sections the linear equations
that those tests force, and to repeat that proof for linear tests on the
sections that satisfy them. The point at issue, in the text's account,
is whether the real weights that a convex-hull argument supplies can
still be replaced by integer weights on few words once those equations
are imposed. The text says no earlier text examined this.

**Stop test.** The working text names none. On this page's reading, a
proof of the bound ends the lead, since it adds every exact homogeneous
linear equation to the closed count below. So does a codimension above
the bound that appears equally at the c of the translated tree, since
that tree carries an integer.

#### Paired polynomial division on two grids

**Statement.** Put `f(x) = x + floor(x/8)`, `q = 8^d` and
`B = floor(q/9)`. An **edge** is a pair `x -> f(x)` with `2 <= x <= B`
and `f^i(x) mod 8` in `{0,1}` for `0 <= i < d`; let e be the number of
edges. For `c = 0, 1` let `A_c` be the set of integers a such that
`8a + c` is an edge source, and `G_c(t) = prod_(a in A_c) (t - a)`. For
`k >= 1` and `b >= 0` let `P(k, b)` be the space of rational polynomials
`P(z, T)` of degree less than k in z and less than `e + b` in T such
that `G_c(t)` divides `P(z, 9t + c) - z P(z, 8t + c)` for both `c = 0`
and `c = 1`. Conjecture: for an unbounded set of d, with `k = 8d` and
`b = floor(e/k)`, `dim P(k, b) <= d`.

**What it would give.** W0. An integer `M >= 2` that follows binary
digits forever gives, for every sufficiently large d, a path of `17d`
consecutive edges (this uses `9^17 < 8^18`). Such a path forces `9d`
zero rows in a matrix K with `dim P(k, b) = k b - rank K`, and since
`0 <= e - k b < 8d` the dimension exceeds d. The working text describes
the conjecture as asking for an exponential bound on the least entrance
along a subsequence and gives no converse from W0.

**Standing.** *Reported* from one working text; not yet examined by a
second reader. This lead does not use the sections of the opening
paragraph: the text replaces the bound `Q/G` by the strict bound `< Q`
on a strip that starts at 2 and has its own length and height, with
degree at most `d + 1`, and says that this gives up the exponential
margin. It proved the rank formula and the
implication above, and that with `b = floor(e/(8d))` the
first j blocks of K have rank `j b` for `j <= c log d`, some absolute
`c > 0` and all large d. It states that this last proof cannot reach
`8d` blocks. It computed `e = 1, 1, 6, 14, 26, 51, 136, 218, 461` for
`d = 4, ..., 12`, so that `b = 0` below `d = 10`, and at `d = 10, 11, 12`
the ranks 80, 176, 384 of K with `(k, b) = (80, 1), (88, 2), (96, 4)`,
taken modulo the prime `2^31 - 1`. That is full column rank over the
rationals, hence `dim P(8d, b) = 0` at those three widths. The edge
counts were recomputed for this page; the ranks were not. The
conjecture is not proved at any unbounded set of widths.

The working text also states that `P(k, 1) = 0` for `k <= e` when only
one of the two divisibilities is imposed. As transcribed, that statement
is false: at `d = 6` two of the six edge sources, 7232 and 21896, lie on
the grid `c = 0`, and a polynomial independent of z with the roots 7232,
8136, 21896 and 24633 has degree 4, below `e + 1 = 7`, and satisfies the
`c = 0` divisibility (a later reader's enumeration). The working text may
use another count and degree limit for one grid; this page does not hold
that definition. The two-grid conjecture is not affected.

**What it must tell apart.** With all eight digits the orbit of 8 has the
whole path of `17d` edges (the text checked `d = 64`), so the zero rows
force the dimension above d: the conjecture is false on the eight-digit
graph, where the text computed rank 442 of 448 at `d = 4`,
`(k, b) = (32, 14)`. The binary graph loses that orbit at its third
digit, which is 2. For the translated tree the graph changes with time,
so the statement as written is not defined there; the text says only
that the path defeats any telescoping certificate and that no line of
its discrepancy estimate tells a translated pair from the binary one.
Followers with denominator 17 fail at the choice of integer
representatives: the cycle `8/17, 9/17` starts at `8/17` while
`r_2(01) = 8`, and `8^d/17` reads d zeros whose representative is 0.

**First step.** Write `p_(c,j)(z)` for the coefficient of `T^j` in
`P(z, T + c)`. Divide the two arrays
`sum_(j<e+b) (9^j - z 8^j) p_(c,j)(z) t^j` by the monic `G_c(t)`,
eliminate the coefficients for `c = 0` first while keeping the degree
bounds in z, and prove that the remainders for `c = 1` lose at most d
dimensions. Try first `P(7d, b) = 0` at the same b, which is necessary
at each width where the conjecture holds.

**Stop test.** Stop an argument that would also prove the bound on the
eight-digit graph, or whose only independent columns need b distinct
chains of `8d` edges; the text counts only `(2/9 + o(1)) e` two-edge
paths, too few. A family of widths with `dim P(8d, b) > d` at every
sufficiently large d refutes the conjecture.

#### The projected rank of the dual

**Statement.** Here sections are written `F = A(Y) X_0 - B(Y)` with A
and B integral reduced digit polynomials of degrees at most `D-1` and
`D`, as in the opening paragraph, and `B(w) = r_n(w) A(w) mod Q`. The
size condition is `H max_w |A(w)| + max_w |B(w)| < Q/G`, which implies
the opening paragraph's bound `|F| <= Q/G` on `0 <= X_0 <= H` and is
slightly stronger. n runs over multiples of 512 with `n >= 8192`. For a
word v of length j, `r_j(v) = 9^(-j) K_j(v) mod 8^j` is the least
nonnegative representative modulo `8^j`. Let W be the
rational span of these sections. Put `T = G H`, `l = n/512`,
`p = min{j : 8^j > 16 G T}` and `b = p - l`. A **marked prefix** is a
binary word `u v` of length p with `|u| = l` and
`lambda^l < r_b(v) <= H`. Let J be the set of indicator polynomials of
the marked prefixes, taken as rows with no `X_0` term. Conjecture: for
an unbounded set of n, `C_n < 2^l`, where
`C_n = rank(W + span J) - rank W`.

**What it would give.** W0, with no rate stated. Let V be the real
annihilator of W. `C_n` is the dimension of the projection of V onto
the masses on marked prefixes. Each integer in `(lambda^l, H]` that
follows `n - l` binary digits contributes `2^l` independent directions,
one for each incoming word u, with entrance
`(8^l M + K_l(u))/9^l`. An integer `M_0 >= 2` that follows binary digits
forever has `M_(l+1)` in that interval for all large n, so
`C_n >= 2^l`. The working text says the conjecture contains a height
exclusion and does not claim it is weaker than W0.

**Standing.** *Reported* from one working text; not yet examined by a
second reader. A functional `sum_w (t_w A(w) - m_w B(w))` is **small**
if `sum |m_w| <= G` and `sum |t_w| <= T`. The text proved (its
Theorem 1) that a small functional with values in `Q Z` on the lattice
of sections has an integral representation on at most `2G` words, each
with `0 < |m_w| <= G`, `|t_w| <= 2T` and `t_w = r_n(w) m_w mod Q`, the
ratio `t_w/m_w` being the same within each prefix of length p: the
small dual consists of individual rational followers. It proved the
rank formula for `C_n` and the lower bound used above. The conjecture
is open. The computations are in two small models, not at the
parameters above. Their rows are sections supported on words of one
window of consecutive digits, each with one integer value a of A there
(its slope). The text builds them in four families, which this page
does not hold: single words, then pairs, squares and triples of words
obtained by flipping disjoint groups of digits. At `n = 10`, `D = 8`,
`H = 63609`, `G = 9` the rows
it built have rank 1973 of 1981 in the binary case, and after two
further rows the annihilator of all short sections has dimension 6,
spanned by small functionals, with `C_10 = 0`. In the same model for the
translated tree 20 directions remain after the same four families of
rows. At `n = 9`, `H = 10000` the text's "remaining rank increment"
after one, two and three families of rows is 6, 2, 0 in the binary case
and 8, 7, 4 for the translated tree; it does not define that increment
beyond calling the model a small model of `C_n`. At fixed slope 7 the rows obtained from flips span 160 of 161
dimensions, and a signed relation on twelve words gives the last. The
text says these results give no asymptotic rate. None was recomputed
here beyond the ambient dimension 1981 and the three cut integers 3641,
7232, 9665 of the `n = 9` model.

**What it must tell apart.** On the translated tree Theorem 1 still
holds and the conjecture is false: cutting the orbit of 8 at step l and
varying the incoming digits within the translated pairs gives entrances
in `(1, 15]`, and all `2^l` directions survive every section. With all
eight digits the third step violates `Y(Y-1) = 0`; restricting sections
to the translated tree only shrinks their span, so the conjecture is
false there too. In the eight-digit case a small functional also forces
an even slope at the word of the orbit of 8, and the text proved that
no small functional does so at the zero word in the binary case.
Followers with denominator 17 give no marked direction: the cycle
`8/17, 9/17` lies below the cut interval, and `8^j/17` and `5065/17`
(which follows 1001, as 57 does) are not the integer representative
that a marked prefix requires.

**First step.** This step needs the working text's construction, which
this page does not hold: sections `8^(n-d) P(Y) (a X_0 - c_w)` supported
on a set of words w in one window of d consecutive digits, with one
integer slope a, integers `c_w = a r_d(w) mod 8^d`, and P a signed
combination of the indicators of those words of degree at most `D-1`.
The step is to find, at fixed a and `d - D + 1 = 4`, all signed
combinations that meet the two degree bounds, beyond those obtained by
flipping disjoint groups of digits (the text gives a matrix whose
kernel they form); then to eliminate across slopes and to look for an
elimination that persists as `d - D` grows, tracking `C_n` on the
binary words and on the translated tree.

**Stop test.** A family of independent marked directions of dimension
`2^l` that annihilates every section at every large n refutes the
conjecture; the same for the proposed rows only ends that family of
rows. Stop enlarging the small models if the only gain is one more
digit for each additional degree. A proposed proof that does not fail on
the translated tree is wrong.

#### What a computation shows

*Reported* from one working text; not yet examined by a second reader.
At the parameters of the small sections (`Q = 8^n`, `D = n/16`,
`H = (9/8)^n`, `G = 2^(n/128)`), for every n that is a multiple of 16
from 32 through 304, the common zeros of all small affine sections were
computed to be exactly the two fixed points, entrance 0 on the word `0^n`
and entrance 1 on the word `1^n`, and at all 18 sizes a section with odd
slope at the zero word was found. The verifier rounds H up to an integer
and G up to a sixteenth. At `n = 304` the elimination kept 277419
prefixes at length 19, 368 at 24, 6 at 29 and 2 at 30, and one block form
of length 39 with multiplier 1433 and 18 pairs of digits covers the first
change and the zero word. The same text proves that the list of two zeros
cannot persist once `G > 8`: on the word `0^(n-1) 1` every constant term
`B(w)` is then divisible by `Q/8` and smaller than it, hence zero.
Separately, the least follower `E(n)` is exact through `n = 85`:
`E(85) = 390969783458548687577724344541100016875774565447801`, exactly one
start `2 <= M < 2^170` lasts 85 digits, and none lasts 86, so
`E(86) >= 2^170`. A descent by small denominators fails on these records.
The test asks, at `X = E(n)`, for a smaller start `2 <= Y < X` lasting
`n - 4` or `n - 8` digits and coprime `0 < p < q <= 2^floor(n/2)` with
`-p <= q Y_i - p X_i <= q` at every step. The least q has 80 to 90 bits
for `n = 79, ..., 85` when four digits are dropped and 82 to 85 bits for
`n = 82, ..., 85` when eight are dropped, above the cap and above the
looser cap `2^floor(3n/4)`; at `n = 85` with eight digits dropped it is
`q = 30196332263583557237330431`.

The working text proposes paired-digit sections with exact prefix
elimination as the next computation. A block form partitions its
positions into fixed bits, disjoint pairs of equal bits and free bits;
the factor `1 - u_i - u_j` enforces the equality of two flipped bits
`u_i`, `u_j` and has absolute value one on both allowed settings, so one
degree cancels two coefficients. With single fixed bits only, the search
found nothing at 192, 208 and 224; with pairs it reached 304. A sorted
pair heuristic returned no witness at 320 through 416, which says nothing
about whether a section exists. The proposal is to reproduce 304, cross
`G = 8` on `n = 320, 336, ..., 512`, and there ask for an odd slope at
the zero word, listing the forced near-misses separately; then to look for
a recurrence in the winning multipliers and matched index sets on lengths
held out, or, if only isolated matches survive, to derive a lower bound
for this restricted class. It asks for an odd-slope construction or a
checked obstruction for a specified class, and says that a longer table
alone earns no extension. What is missing, by its own account: how a
family of sections could exclude one ordinary low orbit. Neither an odd
slope at the zero word nor a bound on the number of words with a common
zero would do that.

**Closed in this family.** Counting the zeros that one low orbit forces
against the surplus of coefficients cannot give a contradiction.
*Reported* from one working text, which proved the following at the
parameters above and for degree up to `floor(n/2000)` in `X_0`. Take
every rational linear test on the coefficients whose fixed divisor on
the lattice exceeds its size on the short sections, together with every
common zero of the short sections on the shifts, reflections and
incoming binary branches of one growing integer orbit. The coefficients
they involve have rank `2^(kappa n + o(n))` with `kappa < H_2(1/16)`,
against
`N = 2^(H_2(1/16) n + o(n))` coefficients each carrying `gamma n` bits
of surplus. So nonzero short sections exist that vanish identically on
all the words and faces involved and satisfy every such test; the
surplus even survives with every slope divisible by `2^floor(n/20)`.
The same text notes what this does not cover: equations whose divisor
grows only after earlier equations restrict the lattice, which is the
test "the span of the short sections" above. Root counting on lines is closed as well. An affine section
has one root on each word, and a section may vanish identically on
every occupied word; the working text also records, from an earlier
text it checked, that on l lines the dimension of the restrictions is
at most `D l + 1` while exceeding the root capacity needs more than
`D l` points. That last sentence is quoted as brief as it stands in the
working text and was not rederived here.

### 2. A power series over F_2 and a six-column amplification

**Statement.** Put `f(M) = M + floor(M/8)`. Work with power series over
the field `F_2` in a variable u, and put `t = 1+u`. For a series
`F = sum c_i u^i` let `Lambda_6(F) = sum c_(8i+6) u^i`, let
`U F = t Lambda_6(F(t^9 - 1))`, where `t^9 - 1` is substituted for u, and
let `l(F)` be the coefficient of `u^5` in F. Put
`G_n(X) = sum_(s>=0) l(U^n(t^s)) X^s`. For `m >= 1` and `n >= 0` let
`a_m(n)` be the largest order of vanishing at `X = 0` of
`sum_(i<m) q_i G_(n+i)(X)` over all `(q_0, ..., q_(m-1))` in `F_2^m`
other than zero. The statement to prove is the amplification (A):
`a_(m+5)(n) >= 2 a_m(n)` for all `n >= 0` and `m >= 1`. The coefficient
of `X^s` in `G_n` is 0 if `s+2` leaves the residues `{0,1}` modulo 8
before step n, and otherwise it is 1 exactly when `f^n(s+2) mod 8` is 1
or 7. So the row `s = M-2` of an integer M that stays for ever carries the
digits of M.

**What it would give.** W0, with no rate. A working text proves
inequality (1): if an integer `M >= 2` stays for ever, then for every
`m >= 1` one has `a_m(n) <= M (9/8)^(m-1) - 2` for arbitrarily large n.
The rows `s = f^j(M) - 2` with `j < m` form a Hankel matrix of the digit
sequence of M, which is not eventually periodic, and such matrices are
nonsingular arbitrarily late. Because `9^17 < 8^18`, it suffices to prove,
for arbitrarily large r, that `a_(17r)(n) >= 8^r` for all sufficiently
large n; the working text shows that this statement is equivalent to W0.
Under (A), `a_1(n) >= 5` gives `a_(1+5j)(n) >= 5 * 2^j`, which contradicts
(1) for a fixed M and large j because `(9/8)^5 = 59049/32768 < 2`.

**Standing.** *Reported* from one working text; not yet examined by a
second reader. Proved there: the action `U(t^s) = t^(f(s+2)-2)` when
`s mod 8` is 6 or 7 and `U(t^s) = 0` otherwise; the linear independence
of the `G_n`, with `a_1(0) = 5` and `a_1(n) >= 6` for `n > 0`;
inequality (1); the equivalence above; and the recursion (2) under First
step. Also proved there is the exclusion of a Frobenius shortcut. With
`c_n = (8^n - 1)/7` and `D_n = 5 * 8^n + 6 c_n`, the product
`prod_(i<n) (1 + t^(8^i/9^(i+1)))` equals `u^(c_n) V_n`, the `V_n`
converge to a unit V, and `G_n(1/(1+u)) = (1+u) u^(-D_n-1) B_n(u)`, where
`B_n` is V truncated after degree `D_n`. Relation (6) says: for
`0 <= b <= n` and polynomials `p_0, ..., p_b` over `F_2` of degree at
most H, not all zero, the congruence
`sum_(i<=b) p_i(u) B_(n-i)(u)^(8^i) = 0 mod u^(D_n+1)` is impossible
whenever `119 * 8^b * H + 8 * 8^(2b) < D_n + 1`. So no relation of that
shape with coefficients of low degree supplies the dependence; the proof
gives no such obstruction to cancellation at `X = 0` alone. (A) is
conjectured and has no proof. Computed in exact arithmetic: for all
`n >= 0`, `m >= 1` with `n + m <= 19`, the doubling
`a_(m+d)(n) >= 2 a_m(n)` failed 98, 64, 26, 0, 0, 0 times for
`d = 1, ..., 6`, each on its available range, and all 105 instances of
(A) passed (105 is the number of pairs with `n + m <= 14`). At `n = 10`,
`m = 3` the largest order of a single column is `5,545,022`, and
`G_11 + G_12` reaches `a_3(10) = 7,017,919`. The rows `5,545,022`,
`6,238,150`, `7,017,919` read `001, 010, 100` in the basis `G_11 + G_12`,
`G_10 + G_11 + G_12`, `G_10 + G_11`; on the columns `G_10`, `G_11`, `G_12`
themselves they read `011, 111, 110` (a later reader's direct iteration,
which also reproduced the six failure counts and the 105 passes), and
the working text proves from this shape that multiplying the old
cancelling combination alone cannot raise the order; this does not refute
(A). Identity checks ran through `n = 5` and modulo `u^1024`.

**What it must tell apart.** The working text names the line that fails
on each control. With all eight digits allowed, every start is legal, the
difference between n and `n+1` steps that selects the residues 1 and 7 is
zero, and so the coefficient cannot read the next digit; from 8 the
digits begin `01234567`, and the action of U sends the row `s = 8`, the
state 10, to zero. For fractional starts such as the cycle `8/17, 9/17`
and the family `8^L + 8/17`, no fixed nonnegative integer exponent s
represents the start at every precision, so there is no row; general
2-adic starts lack the ordered finite rows `f^j(M) - 2` used in (1). For
planted cycles (deposit 17 gives `8, 9, 8`; deposit 217 gives
`64, 72, 81, 64`) the exponent update and the strict growth of the states
fail, while the native map sends 9 to 10. A proof of (A) needs its own
audit against these controls: recursion (2) must change on them.

**First step.** Let `a = a_m(n)` and read the matrix with rows s in
increasing order and entries the coefficient of `X^s` in `G_(n+i)`. On
the rows before a the first m columns have rank `m-1`. Choose `m-1`
pivot columns among them, extend to `m+5` columns, and eliminate the
pivot variables. On all rows `s < 2a`, six columns remain, and (A) says
exactly that their rank is at most five. Before eliminating, use
recursion (2): for `L = sum q_i G_(n+i)`, with `L+ = sum q_i G_(n+1+i)`
and `L_[j] = sum_(k>=0) c_(9k+j) X^k` where `c_s` is the coefficient of
`X^s` in L, one has `L+ = X^6 (L_[7])^8 + X^7 (L_[8])^8`. Take a supposed
nonsingular six-row minor, pull each row through (2) while keeping the
contributions of the eliminated rows, and check whether it forces an
earlier independent row before a.

**Stop test.** One instance with `a_(m+5)(n) < 2 a_m(n)`, equivalently a
six-row minor of rank six after the elimination, refutes (A) and ends the
lead in this form. Stop also if the only bound obtained on the six
columns is a count of low followers, or if the argument needs a relation
of the shape that (6) excludes.

### 3. The reference-sum Fourier calculation with a square-root tolerance

**Statement.** Put `f(M) = M + floor(M/8)`, `lambda = 9/8`, `b = 10000`,
and take n a multiple of b, `d = n-1`, `L = 19d+24`, `K = .03n` and
`w = ceil(sqrt n)`. A **binary follower** of L digits is an integer `M >= 2`
whose first L digits `e_i = M_i mod 8`, where `M_i = f^i(M)`, lie in `{0,1}`.
Let `O_i = f^i(8)`, and take a binary follower M of L digits with
`M <= 1 + K 8^d`. A row u has integer entries
in `[0,8]` on sites 0 through d, of mass 300 in each block of b consecutive
sites; rows are drawn uniformly and independently. Write
`O(u) = sum_i u_i O_i` and `Z(u) = sum_i u_i M_i`. For two independent rows
u, v and independent uniform integers `U, U'` in `[0, w-1]`, condition on
`O(u)+U = O(v)+U'`; this weights the pair by `(w - |O(u)-O(v)|)^+`. With
`S = [x^300](1+x+...+x^8)^b`, call the level `q = 8^j` **active** if under
this conditioning `Z(u)-Z(v)` lies at distance at least `q/32` from `qZ`
with probability at least `1/(18 S^2)`. To prove: for every real A there is
`n_0` such that for every admissible `n >= n_0` every such follower has an
active level `q >= A sqrt n`. In other words `j - (1/2) log_8 n` is
unbounded above, uniformly in the follower.

**What it would give.** W0, with no rate. The working text bounds the
largest active level above by `C_b M w` with `C_b` depending only on b, so
an active `q >= A sqrt n` gives `M >= A sqrt n/(C_b w)`, which is unbounded
as A grows. Starts above `1 + K 8^d` are already large. Write `E(L)` for
the least binary follower of L digits. It is nondecreasing in L, so
`E(L) -> infinity`, which is W0. An exponential bound for `E(L)` is
not needed and is not obtained. The same text states that the weaker
Fourier form is also equivalent to W0: for each fixed A, some `q >= A sqrt n`
with `1 - Re E[exp(2 pi i (Z(u)-Z(v))/q)]` at least
`(1 - cos(pi/16))/(18 S^2)` under the same conditioning.

**Standing.** *Reported* from one working text; not yet examined by a second
reader. That text proves a conditional second-moment bound under the squared
fiber weights, for independent blocks and any additive integer and residue
labels, and from it that for large n the largest active q lies between
`c_b M w` and `C_b M w`; the lower bound uses one swap of a unit between
adjacent sites near `log_lambda(w/8)`. It deduces the equivalence with W0
and, by `1 - cos x <= x^2/2`, the equivalence of the Fourier form. It
writes the conditional character as a ratio of two integrals over x of
`|sum_(a<w) e^(2 pi i a x)|^2 prod_B |E_B e^(2 pi i (x O_B + Z_B/q))|^2`,
one at native frequency `1/q` and one at native frequency zero, the product
running over blocks B. Here `O_B` and `Z_B` are the parts of `O(u)` and
`Z(u)` on the sites of block B, and `E_B` is the mean over the uniform
choice of the row on B. It reports an exact finite check of the variance
inequality on 32 sites for octal levels 0 through 6 and noise widths 1 and
6. Three points are not explicit there: that the threshold "large n" is
uniform in M, which the equivalence needs; the word "deficit", read above
as one minus the real part of the conditional character; and how the proved
range of the largest active level, which applies at every start, is squared
with the remark that exact thinning on the orbit of 8 is zero. The text
proves no uniform deficit, and it marks as conjectured that the level can
be located from the binary digits. Its proof locates the level from the
height.

**What it must tell apart.** Binary followers from the orbit of 8. The
upper bound `C_b M w` holds with digits 0 through 7, so at `M = 8` every
active level stays within a bounded factor of `sqrt n`. An argument that
gives an unbounded offset must therefore fail on the orbit of 8. It must
also use the absolute block phases. The working text finds that the
majorant by differenced phases leaves a bounded penalty on a square of side
about `n^(-1/2)`, which is the scale of this test. The working text names
a failing line for this test only on the orbit of 8. For the rational
starts of denominator 17 (the cycle `8/17, 9/17` and its growing lifts) and
for general 2-adic followers it gives general remarks, zero growing
amplitude and no ordered real interval, and names no line of this test that
fails on them.

**First step.** Expand at `1/q`, with the triangular weight
`(w - |O(u)-O(v)|)^+`, the ratio of the two integrals over x of
`|sum_(a<w) e^(2 pi i a x)|^2 prod_B |E_B e^(2 pi i (x O_B + t Z_B))|^2`
at `t = 1/q` and at `t = 0`. Here B runs over the blocks, `O_B` and `Z_B`
are the parts of `O(u)` and `Z(u)` on the sites of B, and `E_B` is the mean
over the uniform choice of the row on B. Write each phase through the
residue formula `M_i mod 8^j = sum_(k<j) 8^k 9^(-k-1) e_(i+k) mod 8^j`,
where `e_i = M_i mod 8` are the digits of the follower. The aim is to
express the deficit, read here as one minus the real part of the
conditional mean of `exp(2 pi i (Z(u)-Z(v))/q)`, in the j digits after each
site and not in the height.

**Stop test.** Stop if every line of the argument also holds with digits 0
through 7 on the orbit of 8, where the offset is bounded; if the estimate
passes to differenced phases; or if the deficit is obtained only by
inserting the size of M, which restates the proved equivalence.

### 4. Thinning of ties by a two-generator test

**Statement.** Fix an integer `H >= 1`. For large n let `Q = 8^j` be the
least power of eight with `Q >= (nH)^4`. Take a binary word
`e_0 ... e_(n+j-1)` whose first three letters are not all equal and with
`e_(n-2) != e_(n-1)`. Let `X_i` be the states of any integer lift,
`8 X_(i+1) = 9 X_i - e_i`, and `r_i = X_i mod Q` for `0 <= i <= n`. Put
`f(M) = M + floor(M/8)`, `O_i = f^i(8)`, `delta = e_0 - 2e_1 + e_2` and
`v = (9,-26,25,-8,0,...,0)`. For `2 <= i <= n` the integer row `l_i` is
built greedily. The numbers `O_k - 8` for `1 <= k < i` start at 1, increase
and at most double; write `O_i - 8` as a sum of them, taking at most two
copies of the largest and at most one of each smaller. Then `l_i` has entry
1 at site i, minus the number of copies at each site k used, and at site 0
the entry that makes the sum zero. It is supported on sites 0 through i,
`l_i . O = 0`, `||l_i||_1 <= 2i`, and `l_2 = (1,-2,1)`. Put
`B_i = Q/(320 i H)`. The rectangle at i is the set of rows
`z = 3a l_i + b v` with integers `|a|, |b| <= B_i`. Write
`e(t) = exp(2 pi sqrt(-1) t)` and let
`Phi(r) = (1/j) sum_(0<=k<j) e(r r_k/Q)`; a **hole** is an integer
`1 <= r <= 4096H` with `Re Phi(r) <= 1/2`. To prove: for every fixed H, all
sufficiently large n and every such word with no hole, some i has a basis
of the lattice `{(a,b) : 3a (l_i . X) + b delta = 0 mod Q}` with both
lengths at most `B_i`. Then the values `3 z . r mod Q` over that rectangle
number more than `Q/3`.

**What it would give.** W0. The working text proves that "a hole occurs or
some rectangle gives more than `Q/3` residues", for every fixed H, then all
large n, then every such word, is equivalent to W0. Below, M is any integer
`M >= 2` whose digits `f^k(M) mod 8` are the letters of the word, taken as
the lift X; `E(L)` is the least integer `M >= 2` whose first L digits lie
in `{0,1}`; and `lambda = 9/8`. A hole forces
`M > Q/(16 r lambda^j)`. A rectangle with more than `Q/3` residues yields a
row c with `||c||_1 <= Q/H`, `sum c_i = c . O = 0`, `c_0 = 0 mod 3`,
`c . r = 0 mod Q` and `c . X != 0 mod 3`. This is the one extra direction.
The tails `(c_1,...,c_n)` of all such rows span a space V over the field
with three elements, with `(1,o,e)^perp` inside V inside `(1,o)^perp`,
where `o_i = 9 O_i - 8 O_(i+1)`. Hence `n-3 <= dim V <= n-2`, and the
extra row gives `dim V = n-2` and `M >= (2H-1)/7` for every integer
follower `M >= 2`. One row replaces a positive density of splits. With H
replaced by `ceil(2^(kappa n))` for some small `kappa > 0`, the rank form
is stated to characterize the exponential bound for `E(L)`.

**Standing.** *Reported* from one working text; not yet examined by a second
reader. That text proves the two inclusions for V and the height bound from
the extra row. It proves an inverse theorem: if no rectangle gives more
than `Q/3` values, a reduced rational with odd denominator `q <= 3840H` and
height at most `276480H` follows the first n digits, and if the extra
direction is missing then also 3 does not divide q. It proves the two
equivalences with W0. The supply of a covering basis on binary words is
marked conjectured there, and no uniform supply theorem is proved. Reported
finite probes: at `n = 32`, `H = 1024`, `j = 20`, of 384 nine-letter seeds
with nonconstant first triple repeated to length 52, 378 gave an extra row
and six recovered a rational path; of the 192 with the end switch, 188 gave
a covering basis and four stayed in the short-vector case. There `2j > n`,
and the text claims no bearing on the asymptotic Fourier test. At `n = 96`,
`H = 1024`, `j = 23`, the probes recovered both phases of denominator 17
and the octal start 14.

**What it must tell apart.** Binary words from the octal orbit started at
`46 = f^18(8)`. Its first digits are 6, 3, 1, so `delta = +1`, the same
unit pivot a binary word has, and it switches digits arbitrarily late. Yet
`|l_i . X| <= 7(1+46) i`, so each rectangle gives at most
`1 + 2(3 . 329 i + 1) B_i < Q/3` values for large H; at `n = 96` no hole
was found and every rectangle missed `Q/3`. A proof that uses only a unit
pivot, the determinant and bounded shadows therefore holds on 46 and is
wrong. The orbit of 8 itself has `delta = 0`, and the start 14 has
`delta = -8` with a rank defect at large H. The fixed points, the cycle
`8/17, 9/17` and small rationals of denominator prime to six must fall to
the hole or to the final integer step, not to the covering.

**First step.** Compare the reduced bases of the lattices at consecutive i,
using `9 X_i - 8 X_(i+1) in {0,1}` at each step. The inverse proof shows
that failure of the basis condition at every i forces a shortest vector of
length at most `2Q/B_i = 640 i H` at every i, and these short vectors
define one rational that follows the word. The binary constraint has to
enter in the transition between consecutive bases, beyond the pivot.

**Stop test.** Stop if the argument uses the pivot, the determinant and the
shadow bounds alone, since it then applies to 46. The search for a
counterexample is exact: a family of words with no hole and no covering
basis, for one fixed H and unbounded lengths n ending in a switch, gives by
the inverse theorem an integer that follows binary digits forever.

**Closed nearby.** *Reported* from one working text; not yet examined by a
second reader. The sparse infinite binary word with ones at
`x = [(19/16)^i]_4`, at `x + 4 . 17^j` for `4 . 17^j <= x/32`, at
`x + [x/g]_4` for `g = 512, 128, 32`, and at `[(33/32)^i]_4`, where
`[y]_4 = 4 floor(y/4)` and `i, j >= 0`, had no height bound on file,
according to that text. The text proves that every prefix of length
`n >= 17^800` forces every integer follower `M >= 2` to satisfy
`M >= 2^(n/6)`, and that this persists after deleting any subset of the
ones. The bound holds exactly under this hypothesis: for one of three rows
of states, the set S of sites `ceil(n/3) <= p < n-2` with nonzero digit
term satisfies `||(p - gamma)/H|| <= 1/13` for all p in S, for some real
gamma and some real H with `1000 log2 n <= H <= n/1000`, where `||.||` is
the distance to the nearest integer. For the first row S is the set of ones
in that range. The hypothesis holds when S is covered by m integer
translates of `D = {0} union {4 . 17^j : j >= 0}` with `7m < |I|`, or of
the set of finite sums of distinct elements `4 . 17^j` with `128^m < |I|`,
where I is the set of integers p with
`1000 log2 n <= 17^p <= n/17^4`. The word above needs fewer than 100
translates of D and has `|I| > 700`. The proof also runs with digits 0
through 7 and starts `M >= 8`, so it uses the sparse support and no
property of the binary alphabet; it gives nothing toward W0 for words
without such a spacing. The text then proves a limit of the method. There
are explicit binary words of length `n = 2^m` with `O(m^(3/2))` ones on
which the coordinate box count behind the bound, taken at any real spacing,
any shift and with separate coordinates for each equation, gives no fixed
positive rate unless the grid has fewer than `2^52` cells. This limit
concerns that count only. It does not bound the best integer relation on
those words, and grids with boundedly many cells remain open.

### 8. The positivity test on faces

**Statement.** Put `f(M) = M + floor(M/8)`, call `f^j(M) mod 8` the digit
`d_j` of M, and let `E(n)` be the least integer `M >= 2` whose first n
digits lie in `{0,1}`. For `k >= 2` each binary word w of length k is the
sequence of the first k digits of exactly one integer `r_k(w)` in
`[0, 8^k - 1]`, its marked start; the constant words mark 0 and 1, and
the other words are called mixed. For `n >= k` the cost is
`C_(k,n)(w) = sum_(j=k)^(n-1) d_j (d_j - 1)`, taken over the digits of
`r_k(w)`. A first-change face F is the set of mixed words of length k
that begin with a fixed `0^j 1` or `1^j 0`, `1 <= j <= k-1`; its
`k-j-1` remaining bits are free and `|F| = 2^(k-j-1)`. For a set S of
free positions put
`c_S = |F|^(-1) sum_(u in F) C_(k,n)(u) (-1)^(sum_(i in S) u_i)`, and
write `c_0` for the empty set. The Walsh inequality on F is
`c_0 > sum_(S nonempty) |c_S|`. Its variance form is
`(|F| - 1) Var_F C_(k,n) < (E_F C_(k,n))^2`, with mean and variance over
F. The statement to prove: for arbitrarily large k, at `n = 2^(k-1)`,
the variance form holds on every first-change face.

**What it would give.** W0. The sum of `c_S^2` over nonempty S equals
`Var_F C`, so by the Cauchy-Schwarz inequality the variance form implies
the Walsh inequality. The Walsh inequality gives `C_(k,n) > 0` at every
word of F by Fourier inversion. Positivity on all mixed words is exactly
`E(n) > 8^k - 1`, because the cost vanishes only when the digits k
through `n-1` are all 0 or 1. Since `E` is nondecreasing, the statement
gives `E(n) -> infinity`. If it held for every sufficiently large k, then
for `2^(k-1) <= n < 2^k` it would give `E(n) >= 8^k > n^3`; this
polynomial rate is a one-line consequence drawn for this page. An
exponential rate would need positivity at horizons `n <= C k`, which the
computations below do not show for this inequality.

**Standing.** *Reported* from two working texts that checked each other's
computations. Proved there: the chain of implications above, and that the
Walsh inequality is strictly stronger than exponential growth of `E` as
information about first exit. Two ways of rewriting the digits from the
first forbidden digit onward keep every first-exit time: completing with
the digit 2 makes the inequality hold eventually on each fixed face under
W0, and a second completion with digits 7 and 2 makes it fail at every
horizon for every `k >= 5`. An integer comparison map with
`E(k) = 8^(k-1)` for `k >= 2` has costs proportional to `(42, 2, 2, 2)`
on four corners, Walsh coefficients 12 and three of magnitude 10, and
margin `-18(n-k)`, for every `k >= 4` and `n > k`. For the map f itself,
neither a derivation of the inequality from W0 or from exponential growth
nor a proof that none exists was found. Computed at horizon 256: on every
face for every `2 <= k <= 28` in one text, and at
`k = 11, 12, 13, 14, 18, 28, 30, 31` in the other, the `k = 31` run
covering all `2,147,483,646` mixed words; `k = 30, 31` appear in one text
only. The Walsh inequality fails exactly on the faces with at least nine
free bits. The worst margins `c_0 - sum |c_S|` are `-44487/64` at
`k = 11`, `-148857/64` at 12, `-2410359/512` at 13,
`-23833326895393/16777216` at 28 and `-267661172408495/67108864` at 31,
while the least cost stays positive (2696, 2696, 2616, 1974, 1908); the
entries the two texts share agree exactly. At longer horizons the
inequality holds on every face: at `n = 2^(k-2)` for every
`10 <= k <= 16`, and at `(k,n) = (11,384), (12,768), (17,32768),
(18,65536)`. The largest value over faces of
`(|F| - 1) Var_F C / (E_F C)^2` was at most `5/8` at `n = 2^(k-1)` for
every tested `10 <= k <= 16`, and exceeded 1 at `n = 2^(k-2)` for each of
those k. The working texts read for this page do not state the
comparison with independent digits, and they do not define the faces in
the sections read; the definition above is the one their tables fit. The
following arithmetic was done for this page and describes a model,
not the map: if the digits after step k were independent and uniform on
`0, ..., 7`, the term `d(d-1)` would have mean 14 and variance 210, and
the variance form would read `n - k > (15/14)(|F| - 1)`. On the largest
face, `|F| = 2^(k-2)`, that is a horizon of order `2^k`, in line with the
computed values on both sides of 1.

**What it must tell apart.** The working texts list their controls for a
whole report and write out two lines for this test. First, an integer
that stays for ever has cost 0 on its own marked word in every
sufficiently large slab, so the inequality fails on that face. With all
eight digits the orbit of 8 reads `01234567`, its third digit costs 2,
and the test does not treat 8 as staying; when the two allowed digits at
each time are moved to follow that orbit and the cost is moved with them,
8 is such an integer and its face fails. Second, absolute marked
locations matter: moving a subtree or complementing the coding changes
the table. For fractional starts and planted cycles the texts name no
line; the following is read off the definitions. A fractional start such
as `8/17` is not a marked start, so the table does not contain it, and
the step from positivity to `E(n) > 8^k - 1` speaks of ordinary integers
only. A planted cycle such as `8, 9, 8` at deposit 17 is a low integer
with cost 0 in its own map, so the inequality fails on its face.

**First step.** Write `Var_F C_(k,n)` as the sum over pairs of times
`i, j` in `[k, n-1]` of the covariances over F of `d_i (d_i - 1)` and
`d_j (d_j - 1)`, and bound the terms with `i != j` at `n = 2^(k-1)`.
The input has to be a fact about the digits of marked starts after their
first forbidden digit, since first-exit times alone do not determine the
inequality.

**Stop test.** The working texts give no stop test for this lead; this
one is proposed here. Stop if exact computation at `n = 2^(k-1)` finds a
face with `(|F| - 1) Var_F C >= (E_F C)^2` at each new k tried above 16,
or if the only available bound on the covariances uses first-exit times
alone, which the two completions above show cannot decide the
inequality.

### 10. A base-9 phase estimate at the small integers

**Statement.** A residue x modulo `8^n` is legal for n steps if the
digits `e_0, ..., e_(n-1)` of `8 M_(i+1) = 9 M_i - e_i` from `M_0 = x` are
all 0 or 1. Let `S_n` be the set of odd legal residues; they are 1 modulo
8. Put `N = 8^(n-1)`. The powers `9^a`, a modulo N, run once through the
residues 1 modulo 8 modulo `8^n`; write `L_n = log_9 S_n` and
`e(x) = exp(2 pi i x)`. Let A be `L_n` with every word that is constant
from position `floor(n/2)` onward removed (positions start at zero), and
let B be the discrete logarithms of the integers x with
`|x| <= 2^floor(sqrt n)`, `x = 1 mod 8`, `x != 1`. Put
`hat A(t) = sum_(a in A) e(t a/N)` and likewise `hat B`,
`R = 2^floor((2 + 1/200) n)`, `J = N/R`, and
`b_j = N^(-1) sum_(jR <= t < (j+1)R) hat A(t) conj(hat B(t))` for
`0 <= j < J`. The statement to prove: `J sum_j |b_j|^2 < 1` for
arbitrarily large n. With `C_d = #{(a, b) in A x B : a - b = d mod N}`
and `D_R(d) = R^(-1) sum_(t<R) e(t d/N)`, the left side equals
`sum_(c mod J) |sum_(d = c mod J) C_d D_R(d)|^2`. The working text proves
that the terms with centered `|d| >= 2^(1.49 n)` contribute `o(1)`, so
what is owed is a bound below one, with a fixed margin, on the norm of
the part with `|d| < 2^(1.49 n)`, the zero shift included.

**What it would give.** The sum `sum_j b_j` is the number of common
elements of A and B, so the inequality forces A and B to be disjoint, by
the Cauchy-Schwarz inequality. The working text proves that every
positive start M other than 1 that is legal for n steps, with M or
`1 - M` among the integers defining B, puts the logarithm of M or of
`1 - M` in both A and B, for large n. So for arbitrarily large n no such
start exists up to `2^floor(sqrt n)`, and since `E(n)` does not decrease,
`E(n) -> infinity`: W0, without exponential growth of the least follower.

**Standing.** *Reported* from one working text; not yet examined by a
second reader. The text gives a proof of the decay (1): for
`t != 0 mod N`,
`|2^(1-n) sum_(a in L_n) e(t a/N)| << (N/gcd(t, N))^(-1/336)`. The proof
splits the logarithm at half the length and bounds a moment of order `2r`
of the high half, `1 <= r <= 7`; the moment ratio it reports is 2 at
`r = 1`, where the second moment fails, 63/64 at `r = 5` and 429/512 at
`r = 7`, and the fourteenth moment gives `O(2^(-n/112))` when 8 does not
divide t, by `2 (429/512)^4 < 1`. What the decay saves: in any interval
of `K >= 2` exponents, at most `O(K^((249/250)/3))` powers of 9 survive
`n = 1 + ceil((501/500) log_8 K)` steps. The text also proves that every
packet `b_j` is `O(2^(-(1/112 - 1/200) n + O(sqrt n)))`; the displayed
identity for `J sum_j |b_j|^2`; the reduction to `|d| < 2^(1.49 n)`; and
that before the constant tails are removed the test fails, because the
rational 1/9, which writes `1 0 0 0 ...`, lies at gaps -2 and -3 from 9
and 81 in the logarithmic chart and contributes at least `2 - o(1)`.
Computed: the moment ratios `2, 3/2, 5/4, 35/32, 63/64, 231/256, 429/512`
at `r = 1, ..., 7`, and a check at `n = 16, ..., 20` in which a
triangle-inequality upper bound for the square root of the test quantity
was 1000895, 1001404, 1000152, 1000113 and 1000112 millionths before the
constant tails were removed and 894, 1404, 152, 113 and 112 millionths
after; the text says this check diagnoses the pole at 1/9 and supports
no extrapolation. The inequality itself is conjectured, and the text
states that it has no bound on the remaining range.

[[theory/g2_divergence/L15045_fourier_decay_of_legal_logarithms/_index|L15045, the full logarithmic transform]]
gives exponent `1/148.93` in the character order. It also evaluates
the energy in each frequency class modulo 8 before and after
deleting the constant tails. This leaves the packet inequality
against B undecided.

**What it must tell apart.** The working text names the translated
alphabet as the control: pair the octal digits and take the even part of
each digit of the orbit of 9 as offset, the first offset being zero. The
decay (1) survives there, because the offsets cancel in the moment proof.
The inequality is false there: the growing start 9 forces
`sum_j b_j >= 1`, also after the constant tails are removed. That is the
line that fails. With all eight digits the orbit of 8 grows, and the
recovery of digit totals in the moment proof fails already for two
summands (the words 70, 10 and 01, 00 have summed deposits differing by
64). On denominator 17 the pair 8/17, 9/17 follows 0, 1 for ever; its
logarithmic target is shifted by `-log_9 17`, and the set B of marked
integers omits it. 2-adic followers exist and need no small ordinary
representative. The text states that a successful estimate must use
exactly the restriction to the actual small integers.

**First step.** Expand the square with the exact slopes of the high half
of the logarithm, which the working text gives in a formula whose symbols
are defined there and not on this page, keeping the two low prefixes and
the small signed integers together. Test congruences with the native zero
offsets before taking absolute values.

**Stop test.** Stop if the bound is unchanged under every rescaling of
the logarithm by an odd unit, or uses only absolute values of the digit
transforms. The working text proves that the average over such rescalings
of the part with `d != 0` is at most `2 |A|^2 |B|^2/R = o(1)` in mean
square, while the zero shift contributes exactly `C_0^2`, so choosing the
generator to pass the test is equivalent for large n to having no small
follower; and it states that absolute additive transforms miss a planted
point. Reject as well any proof that still works on the translated
schedule through 9. The text allows two attempts,
one deriving a bound and one trying to break it, and no extension of a
census.

**Closed nearby.** The same working text reports, with a proof it marks
as pending independent review: no natural matrix interpretation in any
finite dimension can remove even one of the eleven direct 9/8 rules. A
natural matrix interpretation is a value `V(x) = u N_(bin'(x)) c`, with
matrices and vectors of nonnegative integers read along the binary
numeral of x after its leading 1, that never increases on a legal step
and drops by at least one at every use of the rule to be removed; affine
interpretations and reverse reading reduce to it. The eleven rules are
the direct rewriting rules of the 9/8 system: the two rules at the right
end, the swaps, and the three rules at the left marker. The text proves
that for any two distinct binary blocks of equal length there are
arbitrarily long legal paths using each block linearly often with bounded
total drop, and for blocks of length one these paths use every rule
linearly often.

## Cycles

### 5. Cycles on a single ray: a simultaneous count at one exit

**Statement.** Let T be the shortcut map, `T(n)=n/2` for even n and
`T(n)=(3n+1)/2` for odd n. On the row `t>=1` keep `N=5t+2`,
`K=3t+1`, `L=ceil(K log2 3)`, `g=N-L`, and for a binary word V read
in chronological order let `S(V)` be the sum of
`2^i 3^(number of ones after i)` over the positions i with `V_i=1`.
[[research/kills_and_linear_floor/tower_and_cycle_ties|The section "A single ray equivalent to L526" defines these rows, the retained words and their graph]].
A start y has exit `x=T^L(y)`, and `O_L(y)` counts the odd terms among
`y, T(y), ..., T^(L-1)(y)`. Put `b=floor(log2 K)` and
`h=floor((log_15 b)/2)`. For an exit x, an odd count k and a class a
modulo `10^h`, count the starts `1<=y<=K` with `y=a mod 10^h`,
`T^L(y)=x` and `O_L(y)=k`. `M_t` is the maximum over `3<=x<=K` and
`0<=k<=K-2b` of the minimum of this count over all classes a. `M_t^*`
is the same number with x restricted to integers prime to three and,
in the classes `a=4 mod 8` (which needs `h>=3`), counting only the
starts y for which `y+1<=K` has the same x and the same k. To prove:
`M_t^* < K^(1/5)` for unboundedly many t.

**What it would give.** L526. The working text proves a dichotomy: if
1, 2 is the only positive cycle then `M_t^*=0` on every sufficiently
late row, and if there is a second cycle then
`M_t^* >= K^(1/4-o(1))` on every sufficiently late row, with the exit
any fixed phase of that cycle. A bound below `K^(1/5)` on an unbounded
set of rows therefore excludes a second cycle.

[[research/kills_and_linear_floor/single_ray_counts|Simultaneous counts at a fixed cycle site]]
proposes a stronger implication from the paper's local estimates.
A second cycle would give $M_t^* \gg K/(10^h\sqrt{\log_2 K})$ on every
sufficiently late row. The matching upper estimate there fixes the
cycle and leaves the maximum over exits open.

**Standing.** *Reported* from one working text; not yet examined by a
second reader. Two objects appear and their figures must be kept
apart. The first is the set of retained L-bit words of the row, whose
entrance y has no bound; `E_t` counts those ending at an integer
`x>=3`. For it the text proves that one such word already puts x on a
second cycle, so that L526 holds exactly when `E_t=0` for every t;
that a fixed second cycle forces at least `2^(eps K/4-o(K))` retained
words into each single exit x on it, with `eps>0` depending on the
cycle; and `log2(1+E_t) <= (log2 3-1)K/(2H)+O(1)` with `H=35497481`,
which still permits exponential growth. Its program found a retained
word at `t=391` with entrance `y=104899295810901231` and exit 2,
which shows that the condition `x>=3` is needed. The second object is
the count of the Statement, with starts at most K; for it the text
proves the dichotomy above, for `M_t` and for `M_t^*`, and no upper
bound. Its programs also ran the construction behind the dichotomy
with the condition `x>=3` removed and report 70 starts per class
modulo 10 at `(L,x,k)=(967,1,460)` and six per class modulo 100 at
`(6117,2,2872)`. The text does not give the range of the starts in
that run. The first row has `K=610` and cannot hold 700 starts at
most K, so these figures are not values of the count in the
Statement. The definition of `M_t^*` is not fully clear: the text does
not say whether the minimum still runs over every class modulo
`10^h`, with pairs required only in the classes `4 mod 8`, or over
those classes alone. Both readings keep the dichotomy as the text
argues it.

**What it must tell apart.** At `3x+5` and `3x+25` the cycles through
19, 23, 95 and 115 pass the ray test from `t=31` and have many
retained words (8, 64 and 512 ending at 19 at `+5`, for
`t=320,1024,2048`). The line that fails is the choice of the class
modulo five: `2^L x=3^k y+d S(V)` fixes `y mod 5` at one x and k
whenever five divides the offset d, so one class is empty. For an odd
offset `d>1` prime to 15 the text says the decimal classes alone need
not separate; the pairs do, since two starts y and y+1 with the same
x and k give `d | 3^k`, hence `3 | d` and `3 | x`. At `3x-1` (offsets
`-1,-5,-17`) the factors become `3-1/u` and the bound `3/5` below the
odd density of a cycle reverses.

**First step.** By the definition above `h=0` until `b>=225`, that
is until K is about `2^225`, and the pairs enter only at `h>=3`, that
is `b>=15^6`. On every row that can be computed there is one class,
and the count with `x>=3` is nonzero only if some start at most K has
not reached 1 or 2 within L steps. The first computation is therefore
the control: with exits 1 and 2 allowed, tabulate the starts
`1<=y<=K` by k and by residue modulo 10 on a range of rows. The
estimate itself is analytic: fix one exit x prime to three and one
k, keep `2^L x-3^k y=S(V)` and the pairs y, y+1 at that same k in
every class, and bound one class by `K^(1/5)` on rows common to all x
and k.

**Stop test.** Stop an estimate if it also excludes the starts that
the same construction gives for the exits 1 and 2 once the condition
`x>=3` is removed. Stop it also if it only saves a fixed positive
exponent in the count `E_t` of retained words.

### 6. Cycles: a diagonal family of rows with a prescribed label

**Statement.** Let T be the shortcut map and fix a row `(P,K)` with
`3^K<2^P<4^K`; the working text prescribes the upper approximants,
which it tests as `P=ceil(K log2 3)`. Put `X=1/(2^(P/K)-3)`, which is
irrational, and `f=1/(3(2^P/3^K-1))`. On a positive integer cycle of
period P with K odd steps, the factors `3+1/x` over the odd states x
have geometric mean `2^(P/K)`, so some odd state lies below X and
some above, and one factor of the product gives every state at least
f (the product floor). A crossing is an odd integer `x<X` with image
`y=(3x+1)/2>X`. With G bits omitted, the crossing image y passes the
test if for some `0<=a<=G` the state `z=T^(P-G)(y)` has
`floor(4y/3^a)-floor(z/2^(G-2))` equal to 0 or 1 and the orbit from y
to z has `K-a` odd steps. The working text does not define "marked";
it is read here as passing this test. To prove, with `G=4`: for every
crossing image y that passes, within the first `ceil(4 log2 P)` steps
from y either some state is below f, or some later crossing has an
image that fails the test. The working text states this target in one
sentence and does not fix the set of rows or say whether a multiple
`(gP,gK)` is tested at period `gP`.

**What it would give.** A part of L526: exclusion at a specified
length. A cycle of period P with K odd steps has a crossing, all its
states are at least f, and the working text proves that each of its
states passes the test for every `G>=2` (its inequality (7):
`2^G y=3^a z+S_*` with `0<=4y/3^a-z/2^(G-2)<1`, where `S_*` is the
sum `S` of the last G bits). The statement would therefore leave no
such cycle on that row. The list theorem under Standing bounds only
the number of exceptional lengths and leaves any given length free.

**Standing.** *Reported* from one working text; not yet examined by a
second reader. Its claim of a result on a family of rows has not been
checked. It claims to prove the following. At each integer scale
`m>=100000`, with `h=floor(m/2)`, there is a list `E_m` of fewer than
`2^(0.496m)` lengths such that every coprime row `(N,K)` with
`2^m<=N<512m·2^m`, N outside `E_m` and `w=2^N/3^K-1>=2^(-h)`
satisfies, for every integer `c>=1` and every binary word v of length
`cN` with `cK` ones in any order,
`D/gcd(D,S(v)) > 2^(floor(m/100))`, where `D=2^(cN)-3^(cK)` and
`S(v)` is the sum of `2^i 3^(number of ones after i)` over the
positions i with `v_i=1`. The list is built from visits of finitely
many rational trajectories to two adjacent intervals; its definition
is in the working text and not on this page. The text further claims
whole intervals of such rows with w of order `2^(-m/2)`, and one
computable binary sequence that selects intervals holding more than
`2^(m/1000)` coprime rows at each of infinitely many scales; the
labels of those intervals are defined in the working text. No
verified range of starts is used. It did not compute a list at these
scales. It computed three things. On the multiples of `(27,17)`, the
test with `G=2` on the 24 crossing images, through time 4094, leaves
only `y=182` at period 54 with `a=2`, and `182 -> 91 -> 137 -> 206`
then requires a crossing at 206 that is absent; the text presents
this as a proof, with that finite step, that no multiple of `(27,17)`
carries a cycle. At `3x+5`, after division by five, twelve crossing
images pass at period 27, among them the crossings 967, 883 of the
cycle through 187 and 787, 1003, 814, 922 of the cycle through 347,
so both 27-cycles are retained. On ten record rows with
`2<=K<=306`, the test followed by the `ceil(4 log2 P)` steps of the
Statement leaves no candidate at `G=2` and `G=4`; at `G=8` it leaves
the false survivor 155 on `(27,17)`, which has `T^19(155)=479` and
passes with `a=4` although `T^27(155)=1367`. The statement above is
not proved.

**What it must tell apart.** The working text gives one line for
`3x+5`: on the cycle through 19, the two-step suffix
`38 -> 19 -> 31` has one odd step, the native test with `G=2`,
`a=1` requires `floor(4·31/3)-38` to be 0 or 1, and the value is 3.
At offset d the error in the inequality is multiplied by d, and the
text reports the same failure at `+5` for every `G>=2`. Dividing by
d restores the inequality at the cost of a denominator d. At `3x+25`
the suffix `14 -> 7 -> 23` gives 16, and at `3x-1` the suffix
`10 -> 5 -> 7` gives -1.

**First step.** The working text gives the target and no first step.
A computation that its stop test calls for: run the test at `G=4`
with the `ceil(4 log2 P)` steps on record rows beyond `K=306`, and
keep as controls the crossings at `+5` after division by five, which
must pass, and the survivor 155 at `G=8`.

**Stop test.** A single survivor at `G=4` ends that estimate.

## Towers

### 7. Towers: the staircase determinant with interior rows

**Statement.** A run of depth a is a block of a odd steps followed by
one even step. The staircase is the schedule of run depths
`a_j=2+floor(sqrt(j))`, `j>=0`, on which the depth `d>=2` occurs
`2d-3` times; a plateau is the block of consecutive runs of one
depth. The free ramp is the schedule `a_j=D+j+eps_j` with a fixed
integer `D>=1` and bits `eps_j`. With x the first state of the plateau
of depth d, put `Y=x+1` (the entrance shifted by one), `q=2/3`,
`D_d=3^d-2^(d+1)`, `u_d=2^d/D_d`, `Z_d=Y+u_d`,
`B_d=2^(2d-3)q^(2d^2-3d)` and `v_d=6^d/(D_d D_(d+1))`, so that
`Z_d=B_d(Z_(d+1)+v_d)`. The working text gives a direction and no
exact statement, and the construction was not built: form a
determinant whose rows include the entrances of several runs inside
each plateau, subtract the transport by `3^d/2^(d+1)` per run that
the recurrence already gives, and show for a positive integer
follower that what remains is a nonzero integer whose orders at two,
at three and away from six together exceed its size. With one row per
plateau the determinant is `det[W_(d_0+i+j)]` for `0<=i,j<m`, where
`W_d` is a sequence with one value per plateau. For `d_0=m` and `W_d`
either normalized sequence `C_d^+`, `C_d^-` defined under Standing,
the text shows that the size has logarithm of order `m^4` and the
orders at two and three give only `O(m^3)`.

**What it would give.** The square-root rung of "no pure tower": a
nonzero integer determinant divisible beyond its size is impossible,
so no positive integer would follow the staircase. It would not give
the free ramp.

**Standing.** *Reported* from one working text; not yet examined by a
second reader. On the free ramp the text proves, for periodic bits
`e_s` and periodic integers `t_s` not all zero, of period
`2<=h<=7`, depths `a_s=D+s+e_s`, and a rational `X_0=A/B` in lowest
terms whose states `X_(s+1)=(3/2)^(a_s)X_s/2+t_(s+1)` are dyadic
integers through index `(h+4)n`, that
`log2(|A|+B) >= g_h n^2-O(n)` with `g_h>1/10`, n a multiple of three
(its bound (2); constant bits are the case `h=2`). Hence a positive
integer following a free ramp has bits of no period 1 through 7 on
any late interval `[s,40s)`; the lower estimate is negative at
`h=8`. For period 1, constant bits,
[[theory/g1_tower/L15006_free_ramp_constant_windows/_index|L15006(4) (tier 0) proves this on shorter windows]],
the intervals `[s,Rs]` for every fixed `R>2.5698...`; periods 2
through 7 on late intervals rest on the working text.
On staircase grids that text proves that no entrywise rescaling keeps
the mean rank of the separate future terms `T_r` bounded
(`3 sum_(r<=K) rank T_r >= mK-(m^3-m)/6` on an m-square grid over K
lags; the matrices `T_r` are defined in the working text and not on
this page), and, for a positive integer follower, the exact orders at
two and three of the determinants with `W_d=Z_d`,
`W_d=C_d^+=Z_d/(B_d v_d)` and `W_d=C_d^-=-Z_d/v_(d-1)`. It computed,
for `d_0=m=5,...,10` and all integer starts iterated formally, the
common divisor away from six of each of the last two: `5^3`, `5^4`,
`5^5`, `5^7`, `5^9`, `5^11`. The construction with interior rows was
not built and has no exact statement.

**What it must tell apart.** No control is answered: the determinant
argument holds at every fixed nonzero offset. The text states that it
holds on the same growing word for both signs and for `+5`, and uses
neither positivity nor the size of the offset, so no line fails at
`3x-1` or `3x+5`. The cycles of those maps that it checked have
bounded depths (constant depth two at `-5`; depths two and one on 23,
37, 58, 29, 46 at `+5`), so they do not test a growing schedule. It
does not use `3x+25` or `3x+27`.

**First step.** Take several interior rows per plateau, subtract the
geometric transport, clear denominators, and measure the rank that
survives and the orders at two and three.

**Stop test.** Stop a construction if its extra rows reduce to the
plateau entrances multiplied by known scalar factors.

## No divergent orbit

### 9. No divergent orbit: a density test over all components

**Statement.** Let `S x = (3x + 1)/2^(a(x))` with `a(x) = v_2(3x + 1)` on
the positive odd integers; every sum over x or y below runs over positive
odd integers. Take independent gaps `g_1, g_2, ...`, each equal to
`g >= 1` with probability `2^(-g)`, and put `H_j = g_1 + ... + g_j`,
`Y_j = sum_(1<=i<=j) 3^(i-1) 2^(-H_i)` read modulo `3^j`,
`R_j(y) = 3^j Pr(Y_j = y mod 3^j)` with `R_0 = 1`, and
`u_j(y) = R_j(y)/y`. Put `Q_m = sum_(y <= 3^m) (R_m(y) - 1)/y`, a finite
rational sum. The statement to prove is conjecture (2) of a working text:
there is a finite C with `Q_m <= C` for arbitrarily large m. Put also
`lambda = log(4/3)`, `b(x) = 3x/(3x + 1)`, `d = 1 - b` and
`D_j = sum_y d(y) u_j(y)`. The working text proves
`Q_m = sum_(j<m) (lambda/2 - D_j) + O(1)`, so the statement is its
inequality (8): `sum_(j<m) D_j >= m lambda/2 - O(1)` along a cofinal
sequence of m.

**What it would give.** L529 (no orbit diverges); a bound linear in the
starting value for the time to the first repeat (the working text states
it as `m = O(x)` for a segment of m distinct odd states from x, with total
shortcut time `O(m + log(2x))`); and finitely many periodic points. The
working text proves that a bounded upper subsequence is equivalent to
bounded `Q_m` and to the existence of c in `l^1` with `(I - A) c = A r`,
its equation (7), where `(A f)(y) = sum_(S x = y) b(x) f(x)` and `r` is
defined under Standing.

**Standing.** *Reported* from one working text; not yet examined by a
second reader. Write `J(y) = ceil(log_3 y)`, `w(y) = u_(J(y))(y)`,
`I_n = (3^(n-1), 3^n]`, `K(x) = max(0, J(S x) - 1)`, `v(x) = u_(K(x))(x)`
and `r = w - v`. The text gives proofs of four things. (a) The one-sided
estimate (1): for every `B > 0`,
`sup_(m>=n) sum_(y in I_n) (w(y) - u_m(y))_+ <<_B n^(-B)`. (b) The density
formula (6): for every real f with `|f| <= 1` and `f = f o S`,
`lim_(X -> infinity) (2/X) sum_(x <= X) f(x) = 2 C_f/lambda` with
`C_f = sum_x (w(x) - b(x) v(x)) f(x)`, uniformly in f, the weight
`w - b v` being absolutely summable; the indicator of any union of orbit
components is such an f, so every such union has a natural density given
by this one signed weight. (c) `Q_m/m -> E = sum_x r(x) b_inf(x) =
lambda/2 - lim_j D_j`, where `b_inf(x) = prod_(i>=0) b(S^i x)` is the mass
surviving the discounted walk from x, and `2E/lambda` is the natural mean
of `b_inf`. (d) `E = 0` exactly when L529 holds; if the orbit of an odd x prime to 3
diverges, then `Q_m >= c_1 m/x - C_1` for all large m, with absolute
constants `c_1 > 0` and `C_1`. It also proves that vanishing slope alone cannot give (7) by
transport that ignores the Collatz source, by an explicit chain example.
Computed: enclosures of `10^6 Q_m` for `m = 1, ..., 13`, each of width
one, with lower endpoints falling from -333334 at `m = 1` to -1292457 at
`m = 13`; `r(5) = -3/35` and `r(13) = 13576/126217`, so r takes both
signs and a sign argument fails; and `D_13 < lambda/2` (`D_13` lies in
`[0.143172, 0.143173]`, and `lambda/2 > 36263/252105`), so the bound
`D_j >= lambda/2` at each depth separately fails at depth 13. Neither
(2) nor (8) is proved.

[[theory/models_computation/tao_power_rate/L15049_harmonic_sampling_and_reflection/_index|L15049, centered harmonic sampling]]
gives an exact increment after extending the cutoff, with bounded
change to `Q_m`. A continuous comparison density has rapidly
decaying Fourier coefficients but unbounded centered samples.
It does not follow the Syracuse recursion.

**What it must tell apart.** The working text names these controls and
lines. For `3x - 1` the discount becomes `3x/(3x - 1) > 1` and the loss
argument fails already at 1. For `3x + d` with odd `d >= 5` the inverse
from `y = oddpart(d - 3)` with gap `v_2(d - 3)` is -1, so the transport
identity `u_(j+1) = A u_j` on positive integers loses a term; for `d = 3`
the routing of units fails. For `5x + 1` the entropy step fails, since
`2 log 2 < log 5`, and the logarithmic drift changes sign. For the odd map
with `2^k + 1` redirected to `2^(k+1) + 1` for `k >= 1`, where escape is
certain, the transport identity fails at `y = 1` because 5 is removed. An
argument for (8) must keep the inverse identity on positive integers, the
strict discount `b < 1` and the ternary entropy margin; the text states
that nothing in it converts local mixing alone into the upper estimate.

**First step.** Attack inequality (8) summed over depths: group the terms
by complete periods of the inverse law before estimating errors, and keep
the signed difference between successive depths. The working text gives
`D_j = integral_0^1 (1 - t^(1/3)) sum_(y odd) R_j(y) t^y dt/t`, where the
power series has denominator `1 - t^(2 * 3^j)`. A second test is to solve
(7) by summing signed contributions at common images before taking
absolute values.

**Stop test.** Stop after two attempts if the only
estimate charges each source term its entire forward lifetime, or if the
only gain comes from dropping all but one word. The bound must be uniform
in the number of periods summed. No extension of the table of `Q_m`
counts as a step.

## What this page does not give

No lead here is a proof, and none has had a full independent attack; the
partial checks are the three stated under the standing words. The statements are transcribed from working texts that the
repository does not hold; their computations were run with programs the
repository does not hold. A lead that survives a second reader's attack
belongs on a page of its own with its derivation, and a lead that fails
belongs, with the reason, on the page for its form. The ledger and the
research pages of this folder were searched on 2026-12-11 for each lead's
statement; none is on a claim card.
