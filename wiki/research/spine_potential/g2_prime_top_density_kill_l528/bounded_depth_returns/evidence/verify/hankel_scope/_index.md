---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/evidence/verify/hankel_scope
title: Scope ruling on the formal Hankel supplier
desc: |
  The formal aligned Hankel-height supplier implies L528 and also
  excludes rational seeds on its formal tape class. Its converse from
  L528 remains open; the positive-counterexample version is equivalent.
tags: []
sources: []
created: 2026-10-26T04:20:46Z
updated: 2026-10-26T04:35:06Z
---

# Scope ruling on the formal Hankel supplier

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/evidence/verify/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/evidence/verify/hankel_scope/main.py|main.py]]: ...

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/evidence/verify/hankel_scope/produce.py|produce.py]]: ...

***

**Ruling.** The formal-tape height supplier in
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/hankel_height|the Hankel-height gap]]
is **at least as strong as L528**. The implication to L528 is proved
below. The converse is open; neither equivalence nor strict strength is
established. In particular this is not a strictly weaker keystone. Its
version quantified only over hypothetical positive divergent H2 seeds is
equivalent to L528.

The deciding test is implication between the exact quantified assertions,
with primitive height and nonvanishing kept on the same indices. There is
also an additional consequence: either formal supplier defined below
excludes **every rational two-adic seed** on its tape class, not merely
positive integers. This consequence identifies a further demand in the
unsettled reverse direction. It is not a strictness witness.

**Review scope and standing.** This is a focused referee examination on
2026-10-26, from a fresh context distinct from the construction and its
supervision. It checks the scope of the supplier, the qualitative
nonvanishing and divisibility used in the implication, and the unrestricted
certificate comparison. It is not a whole-statement audit of the cited
claims and makes no tier assertion. The extension to rational seeds and
the signed control implications are derived here. No height theorem and
no solution of L528 is claimed.

## Exact win and formal step

Let T(x)=x/2 for even x and T(x)=(3x+1)/2 for odd x. For a
positive integer n put x_t=T^t(n) and d_t=v_2(x_t+1). A time t is
present-dominated, abbreviated pd, when

```text
3d_(t+u)-2u <= 3d_t   for every u>=0.
```

H2 means that some finite V bounds the depths at cofinally many pd
times:

```text
there exists V such that for every K there is t>=K
with t pd and d_t<=V.
```

The win W is
[[theory/spine_potential/L528_g2_prime_top_density_kill/_index|L528's exclusion]]:
there is no positive integer n whose T-orbit tends to infinity and
satisfies H2. The pd convention is
[[theory/spine_potential/L527_g1_tower_kill/_index|L527's checkpoint convention]].

For an infinite binary tape omega, write O_t=sum_(j<t) omega_j and

```text
P_t=3^O_t/2^t,
S_t=sum_(j<t, omega_j=1) 2^j/3^O_(j+1).
```

Formal depth d_t is the number of consecutive ones starting at t;
it is zero at a zero bit. Formal pd and H2 use the same inequalities
as above. Let D be the class of tapes that are not eventually periodic,
satisfy H2, and satisfy DIV*: P_t(1+S_t) tends to infinity. Thus
"aperiodic" here excludes an eventually periodic tail. All depths are
finite on D. No integer realizer is part of this definition.

Every tape has one compatible two-adic seed

```text
xi = -sum_(j>=0, omega_j=1) 2^j/3^O_(j+1) in Z_2.
```

Indeed the length-t prefix has residue -S_t modulo 2^t. Of its two
lifts modulo 2^(t+1), exactly one has the required next parity, since
the endpoint slopes have odd numerator. Induction gives the nested
residue classes and their unique two-adic limit.

For each s>=2 use exactly
[[theory/g2_divergence/L1011_full_tape_primitive_seed_hankel/_index|L1011's full-tape construction]]:

```text
b_t=3^(-O_t),               c_t=(1-omega_t)b_t,
h_t(Z)=Z+sum_(j<t)2^j c_j,  H_s(Z)=det(h_(i+j)(Z))_(0<=i,j<s),
D_s=3^O_(2s-2).

N_s(Z)[0,0]=Z,
N_s(Z)[0,j]=N_s(Z)[j,0]=c_(j-1)                    (j>=1),
N_s(Z)[i,j]=2c_(i+j-1)-c_(i+j-2)                  (i,j>=1),
det(D_s N_s(Z))=alpha_s Z+beta_s.
```

Let I(omega) be the indices where (alpha_s,beta_s) is not (0,0).
Only at these indices define

```text
g_s=gcd(alpha_s,beta_s)>0,
a_s=alpha_s/g_s,        b'_s=(alpha_s+beta_s)/g_s,
L_s(X)=a_s X+b'_s,      height_s=|a_s|+|b'_s|,
mu_s=min_(pi in Sym(s)) sum_(i=0)^(s-1) d_(i+pi(i)),
nu_s=2s-2+mu_s-v_2(g_s),
q_s=nu_s-log_2(height_s).
```

The formal assertion F_all, the literal all-nontrivial-index form of the
gap, is:

```text
for every omega in D, q_s tends to +infinity as s tends to infinity
through I(omega).
```

In particular the limiting threshold may depend on omega. This is an
eventual assertion, not q_s>0 at every index.

The explicitly permitted selected-index alternative F_sel is:

```text
for every omega in D, there are s_j tending to infinity such that
L_(s_j)(xi)!=0 and q_(s_j) tends to +infinity.
```

Nonzero here means nonzero at the same canonical two-adic seed. Merely
requiring s_j in I(omega), or selecting good-height and nonzero indices
separately, does not state this alternative. The arguments below prove
F_all implies F_sel, and both imply W. They do not identify the two
formal suppliers with one another.

The positive-seed assertion F_pos instead quantifies over each positive
integer n with a divergent H2 orbit and demands such an aligned sequence
with L_(s_j)(n)!=0. Then F_pos is equivalent to W. The all-nontrivial-index
version restricted to those same positive seeds is equivalent as well.

## Direct implication and rational-seed consequence

This proof does not assume the induced-return argument, a global depth
ceiling, a gap bound between anchors, real convergence of a seed series,
or the quantitative nonvanishing estimate of L1017. Its arithmetic steps
are given here rather than imported as unexamined links.

First, subtract consecutive columns of the H_s matrix in decreasing
column order, then consecutive rows in decreasing row order. The
increment of h_t is 2^t c_t. Factoring powers of two from the resulting
rows and columns gives

```text
H_s(Z)=2^((s-1)(s-2)) det N_s(Z),
g_s L_s(xi)=D_s^s 2^(-(s-1)(s-2)) H_s(xi+1).        (1)
```

All denominators divide the odd number D_s. Thus (a_s,b'_s) is an
integral primitive pair. The compatible two-adic orbit satisfies

```text
h_t(xi+1)=2^t 3^(-O_t)(T^t(xi)+1).
```

Its shifted coordinate has valuation d_t: an odd step multiplies it
by 3/2, and the first subsequent even position has odd shifted
coordinate. Each determinant summand therefore has valuation at least
s(s-1)+mu_s. Equation (1) gives

```text
v_2(L_s(xi)) >= nu_s                                  (2)
```

whenever the value is nonzero. This includes the full even content
loss. The larger raw quadratic valuation is not available again.

Second, aperiodicity supplies unbounded nonvanishing even over Q_2.
Let B(X), C(X), and H(X) be the generating series of b_t, c_t, and
h_t(xi+1), respectively. As formal series over Q_2:

```text
(3-X)B(X)=3+2X C(X),
(1-X)H(X)=xi+1+X C(2X).                              (3)
```

Hence H is rational over Q_2 exactly when B is. If B were rational,
its coefficients on a tail would satisfy a fixed recurrence of some
order r. Normalize its state (b_t,...,b_(t+r-1)) by its last entry.
Consecutive ratios belong to {1,1/3}, so there are only finitely many
normalized states. The recurrence determines the next normalized state;
all actual b_t are nonzero. State repetition therefore makes the parity
tail periodic. This contradicts omega in D. Conversely, a periodic
parity tail makes B rational by a geometric-series sum.

For completeness, the leading-Hankel step needs no assumed bound on the
gaps between nonzero orders. If H_m(xi+1)!=0, solve for q_0,...,q_(m-1)
so that

```text
e_j=h_(j+m)(xi+1)-sum_(k<m)q_k h_(j+k)(xi+1)=0
for 0<=j<m.
```

If the first later nonzero residual is e_J with J>=m, column
elimination in the order-J+1 Hankel matrix gives

```text
H_(J+1)(xi+1)
 = (-1)^((J-m)(J-m+1)/2) H_m(xi+1) e_J^(J-m+1) != 0. (4)
```

The upper-right block is zero and the lower-right block has e_J on
its anti-diagonal and zeros before that anti-diagonal. If there were
a largest nonzero order m, all later residuals would vanish, giving
a recurrence for H, contrary to (3). The initial order H_1=xi+1 is
nonzero: xi=-1 has the constant all-one tape, outside D. There are
therefore unbounded orders with L_s(xi)!=0. This proves F_all implies
F_sel.

Now suppose xi=p/q is rational in lowest terms, where q>0 is odd.
At every nonzero order, a_s p+b'_s q is a nonzero ordinary integer.
Equation (2) and q odd imply

```text
2^nu_s <= |a_s p+b'_s q|
        <= max(|p|,q) height_s,
q_s <= log_2(max(|p|,q)).                             (5)
```

The inequality also holds if nu_s is negative. Both F_all and F_sel
contradict (5). Consequently either formal supplier implies that every
omega in D has irrational xi. This is a consequence about the entire
formal tape class, with no positive-real hypothesis.

Finally, an actual positive divergent H2 orbit has a tape in D.
The finite affine identity gives

```text
x_t=P_t(n+S_t),
P_t(1+S_t) <= x_t <= n P_t(1+S_t).                    (6)
```

This proves DIV* is equivalent to divergence for this fixed positive
integer realizer. The tape cannot be eventually periodic. A tail period
of length L and O ones has map x -> (3^O x+C)/2^L and rational fixed
point r=C/(2^L-3^O), with odd denominator. Iterating it k times gives
the difference (3^O/2^L)^k(x-r). Two-adic integrality for every k
forces x=r, making the orbit periodic and bounded. Thus the tape is
aperiodic. Its seed is n itself, contradicting either (5) or the
rational-seed consequence. This proves F_all -> W and F_sel -> W.

For F_pos, the same integer bound is simply q_s<=log_2 n at every
nonzero index. Thus F_pos -> W. Conversely W leaves no n in the
domain of F_pos, so W -> F_pos by vacuity. No formal-tape converse
follows from that vacuity argument.

## What remains open in the reverse direction

The open implication is W -> F_all, or W -> F_sel if the selected
alternative is the proposed step. L528 says only that every tape in D
has xi outside the positive integers. It does not state the primitive
height, the complete scalar content, or the nonzero values of this
particular Hankel family.

[[theory/g2_divergence/L1014_seed_certificate_characterization/_index|L1014 characterizes exclusion by unrestricted certificates]].
Its converse proof was checked: an irrational seed has shortest vectors
in the nested seed lattices tending to infinity, and a reduced lattice
basis supplies positive-coefficient vectors of height o(2^M). A rational
nonpositive or nonintegral seed p/q instead uses the fixed pair (q,-p).
That pair has zero two-adic value and no positive integer root.

This unrestricted result does not place the vectors in the Hankel
family, attach them to the declared nu_s, or supply the same-index
nonzero clause. In particular the rational zero-value certificate is
incompatible with the nonzero condition used in (5). Selecting arbitrary
short lattice vectors is therefore not a proof of either formal supplier.

A necessary consequence of either proposed reverse implication is:

```text
L528 implies that every aperiodic DIV*/H2 tape has irrational seed.
```

That implication is not proved here. Even if it were proved, a
family-specific height-and-alignment theorem would remain necessary.

An exact obstruction test for F_all is to construct one omega in D,
a constant C, and unbounded s in I(omega) with q_s<=C. To obstruct
F_sel one must bound q_s above at every nonzero-at-xi order; infinitely
many bad orders alone do not suffice. A finite table at bounded orders
settles neither test. An explicit noninteger seed with bad Hankel
behavior would refute the corresponding pointwise family-supply bridge;
it would not, by itself, establish a logical countermodel to W -> F
without also establishing W in the setting used for comparison.

## Controls and integrality

For T_(a,b)(x)=(ax+b)/2 on odd x and x/2 on even x, set
z=(a-2)x+b. Its odd z-branch is az/2 and its even branch is
(z+b)/2. Replace 3 by a and multiply all c-entries outside the corner
by b. The same determinant identity and dyadic argument hold, after
removing the full content of the coefficients in the original seed x.
Depth is v_2(z). A zero z needs separate treatment; it does not occur
on a divergent orbit in either control.

For a=3 and b=-1 the seed changes from xi to -xi. Up to a common
sign the primitive pair changes from (a_s,b'_s) to (a_s,-b'_s).
The full content, depth stream, height_s, and nu_s are unchanged.
The nonzero clause at the reflected seed is unchanged too.

If a positive 3x-1 orbit y_t diverges, its tape is aperiodic and

```text
y_t=P_t(m-S_t),   0<=S_t<m,   y_t<=m P_t.
```

Thus P_t tends to infinity, which implies the sign-blind DIV* used in
D. If that orbit has H2 for depth v_2(y_t-1), the original 3x+1
formal supplier would exclude its reflected negative integer seed.
Therefore each formal supplier also implies the 3x-1 divergence-only
H2 exclusion. This is an additional necessary consequence of W -> F,
not proof that the converse fails.

The positive 3x-1 cycle 5 -> 7 -> 10 -> 5 has bounded depths and
periodic parity 110. Its Hankel determinants eventually vanish. It is
outside D and does not refute either divergence-only exclusion. Notice
that its P_t grows: the sign-blind DIV* is not by itself equivalent to
3x-1 divergence. The argument above uses only the forward inclusion
from an actual divergent control orbit, not the false converse.

For 5x+1 use z=3x+1 and P_t=5^O_t/2^t with the corresponding
positive deposit sum. The analogue of (6) holds, so a formal supplier
constructed with multiplier 5 would imply its divergence-only H2
exclusion. Here H2 retains the displayed pd inequality; no assertion
that pd times recur on every 5x+1 orbit is imported. The 3-based supplier
does not automatically give this
5-based height theorem. The cycle 1 -> 3 -> 8 -> 4 -> 2 -> 1
has periodic parity 11000 and eventual Hankel vanishing. It supplies
no counterexample to a divergence-only conclusion. No divergent H2
positive 5x+1 orbit is certified in this examination, so presumed
divergence cannot be used as a strictness witness.

Formal identities and qualitative nonvanishing require only the one
compatible two-adic seed. The size contradiction (5) first requires one
fixed rational p/q and a nonzero numerator in the ordinary integers.
For L528 it specializes to one fixed positive n. Varying finite positive
completions have varying size constants and cannot supply this
contradiction. Irrational two-adic seeds have no such numerator bound.

Neither control establishes a setting where the appropriate formal
supplier holds and the corresponding win fails. Such a setting would
contradict the proved forward implication, if all its hypotheses were
preserved. Control cycles test the aperiodicity and nonvanishing
restrictions; they do not certify strict weakness.

## Examined subjects and executable checks

The exact corpus subjects are preserved under
`wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/evidence/assets/hankel_scope_subject/`.
The filenames below are relative to that snapshot directory. These are
verbatim plain-text copies of the source Markdown. Their relative links
are read in the original source directories named below, not as links
authored in the snapshot directory.

| Snapshot | Source and reading depth |
|---|---|
| `hankel_height.md.txt` | `bounded_depth_returns/hankel_height.md`, whole page; formal gap and normalization inspected |
| `returns.md.txt` | `bounded_depth_returns/returns.md`, whole page; finite affine identities, seed correspondence, DIV* comparison and controls checked |
| `l528_card.md.txt`, `l527_card.md.txt` | L528 and L527 `_index.md` cards, statement fields and pd conventions inspected; their unrelated route inventories are not audited |
| `l1011_card.md.txt`, `l1011_proof.md.txt` | L1011 `_index.md` and `_proof.md`, whole statement and proof checked for the qualitative implication above |
| `l1014_card.md.txt`, `l1014_proof.md.txt` | L1014 `_index.md` and `_proof.md`, whole statement and unrestricted-certificate argument checked |
| `l1017_card.md.txt`, `l1017_proof.md.txt` | L1017 `_index.md` and `_proof.md`, recurrence-window and integer-defect argument read and checked; not needed by the ruling |
| `l1012_card.md.txt`, `l1012_proof.md.txt` | L1012 `_index.md` and `_proof.md`, the depth/gap equivalence checked; not needed by the ruling |
| `l1013_card.md.txt`, `l1013_proof.md.txt` | L1013 `_index.md` and `_proof.md`, finite-completion proof and 27/32 cutoff checked; not a universal supplier |

Here `bounded_depth_returns/` abbreviates the owning research directory.
The full paths of the claim snapshots' sources are their linked claim
directories above and:

```text
wiki/theory/g2_divergence/L1012_shallow_pd_gap_depth_equivalence/
wiki/theory/g2_divergence/L1013_finite_pd_positive_completion/
wiki/theory/g2_divergence/L1017_quantitative_integer_hankel_nonvanishing/
```

The corpus failure boundaries were read after the target and its links.
Their finite poor-height examples and the sparse source's nonzero-order
gaps do not decide either asymptotic supplier. No external-paper theorem
is used in this ruling.

The owning `bounded_depth_returns/evidence/main.py` was executed with
its full declared ranges and returned exit 0 with 135 passing checks.
This includes the stated finite primitive forms and both control cycles;
it is supporting calibration, not an audit of every helper or a proof of
an infinite estimate.

The separate [scope control checker](main.py) was written from the
displayed formulas and executed successfully. It uses exact integer
arithmetic and exhaustively checks 3072 word/order/map cases, including
804 nonzero sign reflections, plus both literal cycles and their
eventual Hankel vanishing through order 13. Assignment minima are
computed by permutation enumeration at orders at most five, independently
of the shared assignment solver. Its arithmetic uses Python's standard
library, with the shared tools harness reporting the checks. It writes
no files. Its command and finite scope are in its docstring. The analytic
ruling rests on (1)--(6), not on the finite count.

The optional [finite supplier probe](produce.py) preserves a first test
of a possible substitution recurrence for the all-index supplier. It
uses the existing exact Tape helper, including its full content and
assignment calculation, and examines every order 2--100 for the sparse
source, blocks `1^(2+(popcount(k) mod 2))0` for k starting at zero, and
concatenated blocks `(110)^k 1110` for k starting at one. These are finite
prefix computations; the script defines each prefix and emits its exact
forms as JSON without writing files.

For the block-coded Thue-Morse source, order 53 has nu=104 and height
bit length 109, while order 100 has nu=196 and height bit length 128.
These give both unfavorable and favorable individual orders. The next
test would derive a determinant recurrence under block substitution,
including the full odd content, to decide whether an unbounded sequence
of nontrivial orders has bounded-above surplus. No such recurrence is
proved here. Even that conclusion would refute only F_all; it would
neither refute F_sel nor establish a countermodel to W -> F by itself.
