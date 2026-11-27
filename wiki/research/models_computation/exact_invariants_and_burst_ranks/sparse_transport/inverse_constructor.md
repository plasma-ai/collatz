---
name: research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/inverse_constructor
title: "Guarded inverse transport beyond the ternary reserve"
desc: "Complete finite-odd-budget construction, fixed-shadow cuts, a wider paid excursion family and the exact low-secondary-carry production gap."
tags: []
sources: []
created: 2026-10-26T19:35:00Z
updated: 2026-10-26T19:35:00Z
---

# Guarded inverse transport beyond the ternary reserve

***

The target is an estimate for the full positive occupation of every
integer source. The inverse constructor provides literal smaller-source
rules with exact parameter guards. It has no global production theorem.
The substantive repair is a larger paid excursion family; the main
remaining instance has a low secondary valuation that this family misses.
All mathematical results here are author-recorded, tier 0.

Use the [[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/_index|source transport conventions]]:
H(j,v)=2^j v-1, Q(j,v)=pi(oddpart(3^j v-1)), absorber o=(1,1),
a(j,v)=2^-j v^-2, and killed pushforward L. The original label and
its weight survive every change of representation.

## The proof sketch and the moved link

1. The exact finite quotient and positive initial-source reduction are
   held in L5150. Energy o(N), full occupation in c0, and convergence
   are equivalent; these implications construct no estimate.
2. L5155--L5157 provide a countable head grammar with a bounded total
   correction. The new [[theory/models_computation/sparse_transport/L5162_paid_excursion_extension/_index|L5162 family]]
   enlarges its admissible domain while keeping the same numerical
   occupation-error bound. Its changed charge scale is explicit below.
3. [[theory/models_computation/sparse_transport/L5160_finite_odd_inverse_constructor/_index|L5160]]
   supplies a complete finite constructor for any prescribed odd budget
   at an actual later endpoint, with all even tails retained.
   [[theory/models_computation/sparse_transport/L5161_first_fixed_shadow_cut/_index|L5161]]
   separates every first fixed-shadow cut from the fractional exits.
   Literal ladder class certificates are another held producer in
   [[theory/models_computation/sparse_transport/L5163_exponent_ladder_certificates/_index|L5163]].
4. [GAP production] Force each remaining original source to a smaller
   partner at some actual endpoint, with a well-founded height induction.
   The finite constructor bounds neither the needed odd excess nor
   the endpoint. A finite catalogue or a positive measure of guards
   does not establish this statement for one arbitrary integer.
5. [GAP energy] Alternatively bound the entire residual positive
   occupation by o(sqrt(N)) in ell2. The bounded correction comparison
   then gives the requested full-source estimate. No estimate on this
   residual, including its diagonal and unequal-time mergers, is held.

The weaker statement that a particular guard admits a paid rule is
proved. Neither remaining whole-source gap is claimed strictly weaker
than convergence, and no keystone status is assigned.

## Complete incoming states and bounded-odd construction

A target (h,u) has odd fiber m_i=2^i3^(h-i)u-1, 1<=i<=h.
Every incoming state is obtained from

\[
2^\ell m_i+1=3^r w,\qquad \ell\ge1,\quad r\ge1,\quad (w,6)=1.
\tag{1}
\]

This includes all halving tails. To find every incoming state with
H(r,w)<B, put J=floor(log2 B). Then 2^r w<=B, r<=J, and
3^r w<=B(3/2)^J. Thus (1) need only enumerate ell with
2^ell m_i+1<=floor(B3^J/2^J). This is a proved height-to-tail
bound, not a selected exponent cutoff. A direct enumeration at B=1024
checks 342 source states and 194 distinct targets against this inverse
formula.

For an arbitrary later actual endpoint M>=H>1 and at most K inverse
odd letters, L5160 gives the first-crossing bound

\[
2^d<\frac{H}{M((2H-1)/(3H))^K}
\tag{2}
\]

on the even count d. Every inverse word has a parse into runs
I_O^r(n)=2^r(n+1)/3^r-1, r<=v3(n+1), separated by inverse E.
The implementation enumerates every such run and ending inside a run.
It has no height cutoff or total-clock cutoff beyond (2). A node cap
means incomplete; a negative conclusion requires exhaustion.

If H=2^j v-1 and the forward word has a=j+h letters with b odd
letters, the whole binary class v=v0+2^h z fixes those a letters.
The exact coupled progression is v=v0+2^h3^D z. It has

\[
H(z)=H_0+2^a3^D z,\qquad M(z)=M_0+3^{b+D}z.
\tag{3}
\]

The terminal parity may change with z; this is an actual shortcut
clock and need not be a complete-burst endpoint for every lift.
The parameter reserve is b+D. Each inverse odd letter beyond it
selects one exact ternary digit. The complementary shadow becomes
fractional already at q=b+1, so odd excess and extra guard depth are
different quantities. The implementation retains both.

Each guard has an affine positive predecessor and an exact integer
interval where it is smaller than the original H(z). Pruning uses
both slope and intercept. A successful tail certificate may leave
finitely many smaller parameters unresolved; these are reported, not
counted as negative. All thresholds in the large coupled test below
are zero, with no finite-only certificates.

## Fixed-shadow and ladder branches

Write the root as M=(3^b/2^h)v-c0 after its initial j odd letters.
The reduced denominator of c0 is exactly 2^h. Every first inverse
c=1 visit is at clock h and has value 3^(b-q)v-1. Test all
0<=q<=min(b,h) by literal h-step replay. L5161 proves this is
complete even for paths later entering the fractional region.
If k=b-q>=1, the cut supplies the canonical state (k,v); k<j
is the exact smaller-state condition. No path can return to c=1
after leaving it by an inverse E.

The same constructor recovers three different mechanisms:

| Source | Frozen complete-burst layer | Forward (a,b) | Inverse (q,d) | Smaller partner |
|---|---:|---|---|---|
| (19,1) | 2 | (23,20) | (34,11) | 459759, the W head |
| (55,1) | 7 | (86,63) | (57,19) | state (51,1) |
| (1459,1) | 9 | (1487,1470) | (1467,15) | state (1457,1) |

The W head changes the unit; the two ladder witnesses retain it. At r=19,
the smaller W witness ends with complementary value 10211081/3^14.
Its c=1 cuts give only k=20,19, so a fractional exit is essential.
At r=55 the smaller cuts are k=52,51, and at r=1459 they are
k=1458,1457. The exact integer partners and complete literal words
are retained in the evidence, which recomputes each root.

L5163 also gives uniform slope-matched class identities for
(r,k,post-burst times)=(55,3,25;22), (163,7,308;305),
(487,7,177;171), and (1459,1,22;20). The first identity is valid
on a depth-26 class of Z=3^r v. For v=1 this includes
r=55 mod 2^24, which meets every specified ternary exponent class
of compatible parity by CRT. Thus the straight-excursion complement
is not a general obstruction to the frame.

At a matched pair, write
X_t=lambda(Z-1)+C_x and Y_s=lambda Z-3^k lambda+C_y.
The carry constants are nonnegative, with C_x=0 when there are no
odd letters. Expanding the positive carries gives

\[
X_t-Y_s=\lambda(3^k-1)+C_x-C_y,\qquad
0\le C_x\le\frac{X_t}{2}\sum_{p<t,\ O}\frac1{X_{p+1}}.
\tag{4}
\]

The inequality follows because the suffix slope times X_(p+1)
is at most X_t. This bounds a difference if a matched pair occurs;
it does not force that difference to vanish. A zero-drift model for
the difference of odd counts is only a heuristic. Uniform mixed-unit
families such as OOE disprove uniqueness of the ladder mechanism.

## The retained hard progression

A coupled corner fixes a long initial burst, a binary condition
3^j v=-1 mod 2^m, and an original ternary condition
2^j v=2 mod 3^D. CRT produces positive unit progressions with all
three conditions. They do not contain v=1 when m>=3, since 3^j
is 1 or 3 modulo eight. At exact binary depth m, put
3^j v=2^m u-1 with u odd. The k=1 ladder reduces exactly to
meeting of the orbits of 2^(m-1)u-1 and u: its other burst endpoint
is (2^(m-2)u-1)/3 and reaches u in m-2 shortcut steps.
This pair reduction is an exact reformulation, not a termination proof.

The principal hard progression is

\[
\begin{split}
j&=16,\quad v=28223+2^{60}81z,\quad z\ge0,\\
H_0&=1849622527,\quad M_0=17573819923,\\
a&=76,\quad b=50,\quad h=60,\\
c_0&=-687788056178365321/2^{60}.
\end{split}
\tag{5}
\]

It keeps exact binary corner depth m=8 and at least ternary depth
D=4. The representative endpoint is at Q layer 15. All first fixed
cuts have k=21,20,17,16 and are not smaller than the original source.
The finite exhaustive coupled searches give:

| Odd excess E=q-b allowed | Parameter modulus | Covered residue classes | Is z=0 covered? |
|---:|---:|---:|---|
| 8 | 81 | 3 | no |
| 12 | 6561 | 559 | no |

These are exact congruence certificates at a frozen clock. The remaining
classes have no smaller ancestor within the stated budget at that clock.
They are not deleted from the source measure. No density-to-pointwise
inference or norm estimate follows. The first successful guard is
z=12 mod 27. Its head to H is

\[
11110101010,\qquad p=(2048H-2939)/2187.
\tag{6}
\]

Seven binary classes are also exhausted at E=0. Their (j,m; Q layer)
are (16,8;15), (12,12;16), (24,12;11), (16,16;13),
(32,16;16), (24,24;11), and (48,24;15). Exact least units and
roots are in the inputs; their negative conclusions include every
unit lift in that class but allow no odd excess. None excludes a
later endpoint or larger odd budget.

## The paid repair exposed by the guard

The successful head (6) is an excursion with d=4 and s>=3. The
condition s>=d in L5156 is sufficient but unnecessary. L5162 proves
for every d>=1,s>=0 that

\[
P=\left(s+1,\frac{1+2^{2d-1}u}{3^s}\right),\quad
Q^dP=x,\quad
H(P)+1=\rho t+2(2/3)^s(1-(4/3)^d),\quad
\rho=\frac{2^{2d+s}}{3^{d+s}}.
\tag{7}
\]

The larger domain 4s>=3d has correction norm d and satisfies
rho^8<=(8/9)^d. Use positive integer charges g, ||k||_1<=g,
and the original-label guard

\[
9^g R_{\rm new}^8\le8^g R_{\rm old}^8.
\tag{8}
\]

Give the new excursion charge d; give every old rule eight times its
old charge. This still bounds the total weighted correction by
8J/log(9/8) and the occupation error by 16J/log(9/8). The stored
record is never increased by subsequent forward growth.
For x=(2,1175), the new partner (4,275) returns to x after four Q
steps. Reapplying that reset is forbidden because the record is already
4400, even though the current source height has grown back to 4699.
This exact rejection is tested with coalesced original labels.

The qualitative domain rho<1 is larger than (8)'s paid family.
The pair d=7,s=5,u=4558 contracts but fails the charge-d eighth-power
guard. On the least contracting s, the coefficient's logarithmic
contraction stays bounded while d grows. Additional payment structure
would be needed for that near-neutral part; it is not presumed.

## Exact failure scopes and the next production problem

[[theory/models_computation/sparse_transport/L5159_all_clock_ternary_reserve/_index|L5159]]
excludes smaller ancestors at interior root (3/2)^i t-1 through
q<=i+D whenever t=2 mod 3^D, at every clock. Together with the
ladder bad point Z=-1, this obstructs the recorded bounded catalogue
of first/interior heads and binary ladder certificates. For a fixed
later window inside the second long odd burst, its root is larger
than H by an unbounded factor as j grows; a bounded inverse word
cannot bridge that factor. These statements concern bounded rule
parameters and a specified bounded later window, not all adaptive
rules. The first fractional carry and unbounded changing endpoints
are outside their hypotheses.

At the least source in (5),

\[
t=1849622528,\quad d=4,\quad u=22834846,\quad s=1.
\tag{9}
\]

Its excursion predecessor has H(P)+1=3897147052>t. Its canonical
integer is divisible by three, so every literal predecessor of that
integer is a doubling. This blocks composing another head at that
canonical integer; other quotient fibers are distinct possibilities.
The attempted repair tests every smaller incoming Q state at every
pi(n_i), 0<=i<=d, n_i=1+4^i3^(d-i)u, using (1)'s complete
halving bound. It finds no partner for (16,28223), (55,1),
(163,1) or (24,1104508127). These are four complete finite tests
of the one-additional-head repair, not an all-depth obstruction.

The next construction to attempt is a guarded two-head rule or a rule
at a changing endpoint on the low-secondary branch (d,s)=(4,1), with its
cost tested against the original record. Its first test must retain
(5)'s least source after the known q<=b+12 failure and the complete
single-fiber test. An unbounded odd excess or later clock cannot be
replaced by an unstructured finite panel and called coverage.

A nonterminating original label can make only finitely many admitted
record decreases, then retains an actual positive tail. The synchronous
diagonal remains sum_y a(y)^2 min(N,tau(y)). The native 3x-1
cycles 5 and 17,41, and 5x+1 cycles 13 and 17,27 retain quadratic
energy; a simple ray retains linear energy. Every rule here uses
literal 3,+1 arithmetic, and no positive atom disappears on a control.

The [[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/inverse/_index|retained executable evidence]]
recomputes the finite scopes and guards. Global production and the
positive residual energy estimate both remain open.
