---
name: research/models_computation/moving_scale_hubs/exit_returns
title: "Exact scale returns and a quadratic hub bound"
desc: "Explicit new-source births and complete return graphs reduce a hub bound to reinforced coalescence; finite potential failures preserve the open all-scale cost."
created: 2026-10-27T22:21:40Z
updated: 2026-10-28T00:18:24Z
---

# Exact scale returns and a quadratic hub bound

The [[research/models_computation/moving_scale_hubs/pair_potential|complete source-pair potential]]
retains later mergers and absorption in one convergent quadratic form.
Its finite-height reduction pays remote and light contributions but leaves
the uniform heavy-pair comparison open. It does not establish the
bounded-weight linear-error estimate described here.

The target is boundedness of every positive integer Collatz orbit. This
construction uses complete first-exit atoms of ordinary integer sources. Its
exact identities and finite obstructions are author-recorded; the uniform
upper estimate remains open.

The [[theory/models_computation/moving_scale_hubs/L8710_exact_scale_return/_index|exact birth/return identity]]
provides the source injection and the linear direct quadratic price.
The [[theory/models_computation/moving_scale_hubs/L8711_reinforced_return_bound/_index|reinforced quadratic upper estimate]]
is the open whole-target supplier. The
[[theory/models_computation/moving_scale_hubs/L8712_divergence_potential_obstruction/_index|finite interpolation obstruction]]
rules out only its named local reinforcement models.

The [[theory/models_computation/moving_scale_hubs/L5299_first_entry_fibre_consumer/_index|boxed first-entry consumer]]
turns a cofinal subfloor hub estimate into boundedness. Its
[[theory/models_computation/moving_scale_hubs/L5299_first_entry_fibre_consumer/_minima|minimum and quantifier comparisons]]
explain which safe-prefix consequences follow, and why an upper atom law alone
supplies no equivalence. The floor used through that consumer is the explicit
plus-map certificate in
[[theory/models_computation/moving_scale_hubs/L5432_boxed_floor_mod243/_index|L5432]].

The [[research/models_computation/moving_scale_hubs/evidence/_index|shared exact evidence]]
with `--scale-only` reconstructs the finite partitions, complete transfers,
proposed rational potentials and retained divergence obstructions. Its inputs
are `assets/exit_scale_potentials.json` and
`assets/exit_divergence_certificates.json` below that evidence directory.

## The concrete sufficient quadratic inequality

Keep the exact exit atoms Atom_A(e), their sizes v_A(e), and
Phi(A)=max_e v_A(e). A positive first-moment potential with weights uniformly
bounded below cannot itself be O(A^rho), rho<1: at least A/6-O(1) odd integers
in the final third of [1,A) exit the ternary band in one step. Their original
source units must all be counted. This is a failure of that proposed total
first-moment ceiling, not a lower bound of that order for the largest atom.

Instead let h_A(e) lie in [1,4] and set

    P_A = sum_e h_A(e) v_A(e)^2,        mu = 12/5.

A sufficient proposed inequality is

    P_(2A) <= mu P_A + K A                         (QP)

for all sufficiently large dyadic A, with fixed finite K. Iteration gives

    P_(2^j A0) <= mu^j [P_A0 + K A0/(mu-2)].

Thus Phi(A)=O(A^rho), rho=(log_2(12/5))/2, on those scales. The exact comparison

    12^16 < 2^21 5^16

gives rho<21/32. The fixed-root boxed-floor consumer L5299 then contradicts
an unbounded orbit. This implication is proved, conditional on QP and the
author-recorded L5432 floor. QP is OPEN; the finite test is not its proof.

For the plus map the trial h uses the cell

    (e mod 9, floor(16(e-A)/A)).

Every possible first-exit residue is 2,5,8 modulo 9 and its height bin is 0..7.
The rational candidate is 4 in every cell of residues 2 and 5. In residue 8
its bins 0..7 have weights

    (719465/262144, 4, 1, 1, 1, 4, 4, 1).

Weights were fit on transitions ending at 1024 and 4096, then exactly checked
on the other two available dyadic transitions. All four satisfy QP with K=242.
The largest exact normalized drift is

    32472423143/134217728 < 242.

Two-level telescoping, P_(4A)<=mu^2 P_A+242(mu+2)A, was checked at
A=256,512,1024. This pays the original old and newborn masses; it never
replaces several incoming atoms by one unit.

The corresponding native minus and quinary fits both gave K=0 on their two
training transitions, but failed on the held-out transitions. Their required
finite K values are respectively 24259/2560 and 160739/5120. This is a control
against treating a successful finite fit as an all-scale arithmetic estimate.

The natural extension of the plus candidate, with K=242, to every integer
A>=256 is FALSE. Exact partitions give

| A | P_A | P_(2A) | (P_(2A)-mu P_A)/A |
|---|---|---|---|
| 1619 | 52510242479/131072 | 39721788265/65536 | -116452513549/530513920 |
| 1620 | 20281832847/131072 | 153375915225/65536 | 215062859681/176947200 |

The final value is greater than 1215, hence greater than 242. The jump includes
a reassignment of a large atom's exit label and height price. This refutes the
stated extension at that cutoff. It does not refute eventual dyadic QP, a
different fixed K, or another joint potential. Every source tested here is
below 4096; this is a lift test inside the original panel size.

## Exact accounting before an upper estimate

Write L_f for the old mass surviving to the new exit f, b_f for newborn mass,
and d_f for the sum of squared masses of the old atoms going to f. With
E_A=sum v_A(e)^2, exact bookkeeping gives

\[
 E_{2A}=E_A-\sum_{e\text{ absorbed}}v_A(e)^2
       +\sum_f(L_f^2-d_f)+2\sum_f L_fb_f+\sum_f b_f^2.    \tag{QID}
\]

For plus the four rows are:

| A | E_A | absorbed square | old-merge cross | old/birth cross | birth square | E_(2A) |
|---|---|---|---|---|---|---|
| 256 | 2160 | 113 | 684 | 3888 | 1566 | 8185 |
| 512 | 8185 | 125 | 12208 | 24924 | 8128 | 53320 |
| 1024 | 53320 | 644 | 43212 | 111562 | 33335 | 240785 |
| 2048 | 240785 | 3382 | 218698 | 498610 | 138121 | 1092832 |

There is also a uniform dyadic-ray identity: in each atom at 2A, the number of
sources in [A,2A) equals the number of its odd sources. Each odd ray
r,2r,4r,...<2A contributes exactly one source in that upper half. This identity
was checked atom by atom on all three native maps. It does not bound the atom.

A cell alone does not determine a completed future. At A=1024, exits 1025 and
1079 have the same cell (8,0); their old masses are 5 and 226. The former is
absorbed below 2048, while the latter exits at 2429. Similar native witnesses
are in the data. This disproves a deterministic quotient by those cells, not
a valid inequality using them as potential labels.

## Uniform two-step birth formula — proved

For T_c(n)=n/2 on even n and (3n+c)/2 on odd n, c in {1,-1}, and A>=8, every
source in [A,2A) leaves that band in at most two steps. An even source halves
below A. An odd source either exits above 2A immediately, or its first image
is in the band. If that image is even, the next image is below A; if it is
odd, the next image is at least (9A-5)/4>=2A.

The number of newborn sources whose first departure from the band lands at
u<A is exactly

\[
 k_A(u)=1_{2u\ge A}+1_{4u\ge3A+c,\ u\equiv c\pmod3}.    \tag{BIRTH}
\]

The first source is 2u. The possible second source is (4u-c)/3: the residue
condition makes it an odd integer, the inequality puts it above A, and
u<A puts its intermediate value 2u below 2A. These are disjoint original
sources. No visit is counted as a new source.

Direct departures to a terminal f>=2A come from at most one one-step odd
source and at most one two-step odd source, so their multiplicity d_A(f)<=2.
For 5x+1 the corresponding statements hold with

    k_A(u)=1[2u>=A],                 d_A(f)<=1,

since every odd band source exits above 2A in one step. These identities hold
at all the stated scales, not just the panels. They supply no absorption law.

Set

    c_A(e)=sum_(u in Atom_A(e)) k_A(u),     w_A(e)=v_A(e)+c_A(e).

Newborns landing in old trapped components are absorbed with that exact mass.
For each old exit e, follow its at-most-two-step band departure. If it reaches
f>=2A, declare f terminal. If it lands at u<A, either its old component is
trapped, or draw the edge e -> e_A(u). For quinary exits already >=2A, take
e itself as terminal. This finite functional graph is constructed using only
the old complete partition and literal arithmetic in the band.

Follow graph edges to a terminal or to a cycle. Every internal graph edge
represents a positive number of actual forward orbit steps. A cycle therefore
certifies a bounded actual orbit below 2A, rather than a zero-time rewrite
loop. Let G_A send each node to its terminal and discard only these completed
absorption cases. Then the exact identity is

    v_(2A) = G_A [v_A+c_A] + d_A.                        (LIFT)

Each old original source and each newborn original source appears once.
Multiple old nodes may join a terminal and their full masses add. Independent
direct classification at 2A verified LIFT on every retained native panel;
that classification was not used to construct G_A.

Let H_f=(G_A w_A)_f. For any new-scale weights in [1,4],

    P_(2A) - sum_f h_(2A)(f) H_f^2
      = sum_f h_(2A)(f) d_A(f)[2H_f+d_A(f)]
      <= 32 A                                                (DIRECT)

for ternary maps, and <=16A for quinary. Indeed d<=d0 and
d(2H+d)<=2d0(H+d); total surviving mass is <=2A-1. The unweighted costs are
<=8A and <=4A respectively. This bound keeps the cross term with old mass.

Thus a specific sufficient remaining estimate is

    sum_f h_(2A)(f) [G_A(v_A+c_A)]_f^2
          <= (12/5) P_A + K0 A,                              (RETURN)

uniformly on sufficiently large dyadic A, with fixed finite K0. RETURN plus
DIRECT proves QP with K=K0+32. RETURN is OPEN: no bound on its coalescing heavy
term has been proved. LIFT is an exact construction, not that bound.

The plus numerical checks separate that heavy term from the direct term:

| A | low births | low births absorbed immediately | direct births | reinforced mass later absorbed | sum H_f^2 | direct quadratic cost |
|---|---|---|---|---|---|---|
| 256 | 149 | 49 | 107 | 70 | 7506 | 679 |
| 512 | 299 | 93 | 213 | 90 | 52103 | 1217 |
| 1024 | 597 | 158 | 427 | 211 | 237340 | 3445 |
| 2048 | 1195 | 297 | 853 | 494 | 1085683 | 7149 |

No return-graph cycle appeared in these panels; absence of a cycle was neither
assumed in the construction nor extrapolated to all scales.

## First reinforcement repair and its exact failure

The proposed shortcut c_A(e)<=v_A(e)/2 is FALSE. At A=256, exit 350 has
v=44 and c=25. At A=1024, exit 1376 has v=19 and c=13. At A=2048, exit 2780
has v=15 and c=10. These are fully resolved plus atoms. It is still possible
in principle that a controlled additive or weighted correction works.

The next attempted repair was a discrete divergence. Put q_A(n)=2k_A(n)-1.
If a function F_A satisfies, on every node of every exit atom,

    q_A(n) <= F_A(n) - sum_(0<u<A : T_c(u)=n) F_A(u),       (DIV)

then summation over one atom cancels every internal edge and yields

    2c_A(e)-v_A(e) <= F_A((2e-c)/3).

There is exactly one boundary source (2e-c)/3. All inside predecessors of a
node of that atom are in the same atom. This proves the conditional telescoping
identity without independence. Also, exact edge counting gives

    # odd sources in Atom_A(e)
       = 1 + # {n in Atom_A(e): n == 2c (mod 3)}.

This flux identity was checked on all ternary atoms but supplies no required
quantitative DIV potential by itself.

First test: F_A(n) constant on (n mod 9, floor(16n/A)). Even the observed
integer constraints are infeasible. An explicit plus contradiction uses
A=4096 and the four actual source rows n=4090,1399,2798,2045:

| cell | child cells | q_A(n) |
|---|---|---|
| (4,15) | none | 3 |
| (4,5) | (8,10) | -1 |
| (8,10) | (2,7) | 1 |
| (2,7) | (4,15), (4,5) | -1 |

Sum the inequalities: the F terms cancel and require 0>=2. Thus arbitrary
signed cell values also fail. These are not four vertices forming an actual
orbit cycle: for instance the child 1865 of 2798 shares a cell with 2045,
and the child 1363 of 2045 shares a cell with 1399. The contradiction is to
the specified potential ansatz, not to ordinary dynamics.

Refining the universal compatible-lift inequalities to 32 bins/mod 9, 64
bins/mod 9, and 64 bins/mod 27 gives exact positive-weight Farkas certificates,
with normalized negative charges -1/2,-3/7,-3/7. These cover a safe superset
of child-bin combinations. Consequently those full compatible-lift systems
fail; the latter failures alone are not assertions that every combination
used occurs for one integer. All knot-free cell coefficients cancel in these
certificates too. The observed 16-bin example above has that
additional actual-row warrant.

For the compatible-lift system at L bins and modulus M, write A=Lm and
n=jm+r for a dyadic A>=L. An even child occupies bin 2j or 2j+1 when j<L/2.
An odd child occupies one of the bins from floor(2j/3) to floor((2j+1)/3),
and its residue is determined by n modulo 3M. The only possible downward
boundary shift for c=1 would require r=0 and j divisible by 3, when the odd
predecessor integrality condition fails. The upper endpoint remains strict
for both signs. Taking every combination of those child bins is therefore a
safe superset, not an assertion of simultaneous realizability. The charges
are -1 below the half, 1 above it, and 3 in the upper quarter when n=c modulo
3; the quarter boundary itself is divisible by 3 and cannot cause a sign
exception. The exact input rows are in `assets/exit_cell_duals.json`.

## Continuous-height repair, including absorption

To avoid the discontinuous-bin defect, the next test made each residue's
F_A(n) a continuous piecewise-linear function of n/A. Its knot values are
free variables at j/L, j=0..L. Rows use the exact rational interpolation of
each actual source and its actual children, on the same five source panels.

The L=16 and L=32, modulus-9 plus systems both fail. More importantly, they
still fail after removing every row belonging to a trapped component. This
allows DIV to be required only where its telescoping consumer needs it.
Rational certificates then give:

| native map | bins | rows in the exact dual | normalized negative charge |
|---|---|---|---|
| 3x+1 | 16 | 21 | -3012508284548267/6587069889889039 |
| 3x+1 | 32 | 32 | -3161078516551271/6992453770941484 |
| 3x-1 | 16 | 16 | -5697769297/12309687270 |

Each dual has positive rational weights summing to one and zero coefficient
at every knot. Thus the summed inequalities demand zero be at most a strictly
negative rational number. The solver-free checker also reclassifies every
selected source and verifies that it actually exits its stated cutoff.
All knot coefficients cancel, so allowing F either sign cannot repair these
particular systems. The proofs are finite counterexamples to an ansatz meant
to include these scales; they do not preclude an eventual potential avoiding
these scales or a potential retaining further state.

These certificates also exclude a small uniform weakening of DIV. Replacing
q by q-gamma changes the dual right side by gamma. The first plus certificate
therefore requires gamma at least 3012508284548267/6587069889889039, over 0.45.
The resulting naive reinforcement multiplier 3/2+gamma/2 already exceeds
the coefficient useful for QP, before any return-graph mergers are charged.
This concerns this additive divergence supplier, not a direct joint RETURN
estimate that can credit completed absorption and correlate masses.

A 64-bin/mod-27 continuous interpolation was also tested. Floating-point
optimization reported infeasibility, but exact rational reconstruction did
not validate its proposed certificate. Its mathematical infeasibility is
UNPROVED HERE. No exact certificate for that case is retained as mathematical evidence.
It is not used in any conclusion. The exact 16/32 results alone support the statements
above. No further resolution is claimed from an optimizer status.

## Controls, remaining gap, and the next link

BIRTH, LIFT, and DIRECT are deterministic identities or bounds on actual
ordinary source integers. They do not import a word law, density, independent
branching, or 2-adic surrogate. The c sign enters the residue and threshold in
BIRTH and every graph edge; the multiplier 5 changes both the birth term and
the return graph. The predecessor exponent used by the QP consumer is the
literal plus-map certificate L5432. No corresponding floor was silently
transferred to a control. Three-minus cycles are treated as bounded absorption.
The quinary panels are completely resolved first exits, not claims about
eventual convergence or divergence.

No separating plus-map upper theorem has been found. The structural direct
birth estimate also holds for the controls and cannot alone prove boundedness.
The native countertests expose finite fitting and aggregation errors while
leaving that exact arithmetic separation as part of RETURN's open problem.

The live target link is now RETURN. Its consumer, its source injection, its
completed absorption convention, and its direct-birth price are explicit.
Its missing input is an all-scale bound on the quadratic mass after repeated
boundary returns and mergers. A per-cell deterministic map is false, an
unweighted half-reinforcement bound is false, and the tested bounded divergence
potentials cannot provide a useful replacement. None of those failures bounds
the actual joint graph cost from below in a way that refutes RETURN.

The next construction can keep the complete return graph and its actual
v+c masses in the quadratic potential, rather than first bounding reinforcement
alone. LIFT and the four exactly evaluated heavy terms are its first test.
It must control whole return components, including their sources and completed
absorption, and cover every relevant integer lift. Further residue or height
resolution by itself is not a supplied argument. A direct inequality such as
RETURN is a sufficient whole-target supplier, not an independently established
strictly weaker keystone. The original eventual-hit remainder and long-clock
suppliers remain open; this construction bypasses their
clocks but does not prove them.
