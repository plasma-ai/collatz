---
name: research/spine_potential/g1_tower_kill_l527/leads/guarded_three_lift_system
desc: |
  A finite pass-density lower operator for guarded reverse Collatz
  trees rooted at a residue class mod 3^k: three lifts keep the
  ternary digit single-integer rooting loses, saturated D3/exit
  registers undercount the guarded forest (candidate proof), and
  rational Collatz-Wielandt certificates leave rho = 1 only on
  pass-free doubling, every pass-carrying component subcritical at
  each tested cap. A uniform theorem needs an R-to-infinity source
  of high exit-register mass. Tier 0 throughout.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-31T10:45:06Z
updated: 2026-10-07T20:55:23Z
---

# research/spine_potential/g1_tower_kill_l527/leads/guarded_three_lift_system

[[research/spine_potential/g1_tower_kill_l527/leads/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/leads/guarded_three_lift_system/evidence/_index|evidence/]]: Exact verification of the guarded three-lift lower operator: transfer
construction, exhaustive ternary-lift class audits, pathwise integer
dominance against the exact guarded forest, and rational
Collatz-Wielandt spectral certificates.  Standard library only; exact
integer and rational arithmetic throughout (floating point only
proposes eigenvector candidates).

***

**Status: candidate proof awaiting adversarial audit for the finite
undercount statement; computational evidence for the displayed
enclosures; tier 0 throughout.**

This page constructs a finite PASS-DENSITY lower operator for guarded
reverse Collatz trees.  It is not a uniform-in-\(V\) theorem and makes no
claim about divergent orbits.

## Setting and sign-site

For the positive shortcut map
\[
T(x)=
\begin{cases}
(3x+1)/2,&x\text{ odd},\\
x/2,&x\text{ even},
\end{cases}
\qquad
D_3(x)=\max_{j\ge0}\{3v_2(T^jx+1)-2j\},
\]
one has the exact recursion
\[
D_3(p)=\max\{3v_2(p+1),D_3(Tp)-2\}.                 \tag{1}
\]
For odd \(x\), put \(d(x)=v_2(x+1)\) and let
\(\epsilon(x)=D_3(T^{d(x)}x)\) be its exit clearance.

The \(+1\) enters the pinch at the odd inverse
\[
p=(2x-1)/3,
\]
which is the rearrangement of \(x=(3p+1)/2\).  It consumes one ternary
digit and injects \(3v_2(p+1)\) into (1).  The operator tests the guard at
every anchor-creating even inverse, so its pass count is not sign-blind.

## Finite lower operator

Fix \(V,k\ge1\), a register cap \(R>V+2\), a run cap \(d_{\max}\), and
\(D\) with \(3D-2>V\).  A class root consists of all positive integers
which realize the parity word
\[
w=(1^D0)^3
\]
and lie in a fixed residue \(r_0\bmod 3^k\).  Every finite joint binary
and ternary refinement is nonempty by the Chinese remainder theorem.
The word gives the genuine lower bounds
\[
D_3(x)\ge3D,\qquad \epsilon(x)\ge3D-2.              \tag{2}
\]

Let \([z]_R=\min(R,\max(0,z))\).  A state is
\[
s=(r,\pi,d,q,e),
\]
where \(r\in\mathbb Z/3^k\mathbb Z\), \(\pi\) is the parity, \(d=0\)
when \(\pi=0\) and is the current odd-run depth otherwise,
\(q\in\{0,\ldots,R\}\) is a lower bound for \(D_3\), and \(e\) is a
lower bound for the exit clearance on an odd run.  Set \(e=\bot\) on
even states.  An odd state passes when
\[
q>3d\quad\text{or}\quad e>V.                        \tag{3}
\]
The first alternative proves that the point is non-pd; the second gives
the required strict clearance.

The root is first preceded by its compulsory even inverse.  The start
state is therefore
\[
s_*=(2r_0\bmod3^k,0,0,[3D-2]_R,\bot).               \tag{4}
\]
The following transitions are deliberately pruned.

1. If \(\pi=0\), or if \(\pi=1\) and (3) holds, include the even inverse
   \[
   (r,\pi,d,q,e)\longmapsto
   (2r\bmod3^k,0,0,[q-2]_R,\bot)
   \]
   with weight \(1\).

2. An odd inverse exists only for \(r\equiv2\pmod3\).  For each
   \(t\in\{0,1,2\}\), set
   \[
   \widehat r_t=
   \frac{2(r+t3^k)-1}{3}\pmod{3^k}.                 \tag{5}
   \]
   If the current state is even, let \(d'=1,e'=q\); if it is odd, let
   \(d'=d+1,e'=e\).  When \(d'\le d_{\max}\), include
   \[
   (r,\pi,d,q,e)\longmapsto
   \left(\widehat r_t,1,d',
   [\max(3d',q-2)]_R,[e']_R\right)                  \tag{6}
   \]
   with weight \(1/3\).  Discard larger run depths.

Let \(M=M(V,k,R,d_{\max})\) be the resulting rational matrix and put
\[
\mu_0=\mathbf1_{s_*},\qquad \mu_{h+1}=\mu_hM.       \tag{7}
\]

## Candidate undercount statement

**Claim.** At every finite depth, every positive-weight path in (7)
corresponds to a guard-legal path in the exact class-rooted reverse
forest.  Consequently, the total mass given by (7) is at most the exact
guarded class mass.

**Candidate proof.**  The initial registers are genuine by (2).  Suppose
inductively that \(q\le D_3(x)\), and, on an odd run,
\(e\le\epsilon(x)\).

For the even inverse \(p=2x\), \(v_2(p+1)=0\), so (1) gives
\[
D_3(p)=\max(0,D_3(x)-2)\ge[q-2]_R.
\]
If \(x\) is odd, prepending this edge makes \(x\) an anchor.  Test (3)
then proves either \(D_3(x)>3d(x)\), so \(x\) is non-pd, or
\(\epsilon(x)>V\).  Hence every retained anchor-creating edge is
guard-legal.

For the odd inverse \(p=(2x-1)/3\), (1) gives
\[
D_3(p)\ge\max\{3v_2(p+1),q-2\}.
\]
If \(x\) is even then \(p\) starts a run of depth one with exit \(x\),
so \(e'=q\) remains a lower bound.  If \(x\) is odd, \(p\) extends the
same run and preserves its exit, so \(e'=e\) remains valid.  Saturating
a lower bound at \(R\) preserves the lower-bound direction, and deleting
the branch at \(d_{\max}+1\) can only lose paths.

Finally, conditional Haar mass on a class modulo \(3^k\) splits exactly
and equally among its three lifts modulo \(3^{k+1}\).  Formula (5)
consumes that next digit.  Thus its \(1/3\) weights are exact class
disintegration, not an independence assumption.  Every finite path
cylinder is nonempty: realizing a length-\(\ell\) \(T\)-parity word is a
single congruence condition modulo \(2^\ell\) --- exactly one residue
class modulo \(2^\ell\) realizes each word --- so a path's binary
constraint and its ternary constraint (one class modulo \(3^{k+m}\)
after \(m\) odd inverses) have coprime moduli, and the Chinese remainder
theorem realizes their intersection.  Distinct positive-weight paths of
equal depth carry disjoint mass: different edge words realize different
parity words, hence disjoint classes modulo \(2^\ell\), and equal edge
words with different lift tuples lie in disjoint classes modulo
\(3^{k+m}\).  Induction therefore proves the claimed inclusion path by
path, and summing the disjoint realized cylinders gives the total-mass
inequality.
\(\square\)

This argument uses no divergence statement.  It also does not replace
the three lifts by a single integer root; the latter is excluded by the
known freeze mechanism.

## Exact calibration and independent checks

An exhaustive checker chooses all higher ternary lifts in three finite
class blocks, realizes the binary word by CRT, computes each terminating
integer orbit exactly, and compares the lower language path-by-path with
the exact guarded forest.  The final audited layers are:

| \(V\) | \(k\) | depth | root lifts | lower paths | exact paths | exact \(A_h/O_h\) |
|---:|---:|---:|---:|---:|---:|---:|
| 5 | 1 | 9 | 19683 | 73179 | 73454 | \(605/22538\) |
| 8 | 2 | 6 | 729 | 4644 | 4644 | \(1/13\) |
| 10 | 2 | 5 | 243 | 1404 | 1404 | \(1\) |

The positive slack \(275\) in the first row demonstrates the conservative
undercount direction; zero slack in the other two rows is equality only.
A second checker, which does not construct the fixed-\(k\)
operator, exhausts all \(3^8=6561\) higher ternary lifts in two instances
and independently reproduces eight layers of the \(E_h,O_h,A_h\) masses.

The transfer identity
\[
E_{h+1}=E_h+A_h
\]
is checked in exact rational arithmetic at every operator layer: every
even state contributes its even inverse, and a passing odd state
contributes exactly the anchor-creating even inverse.

## Certified finite spectral enclosures

For every reachable cyclic strongly connected component \(C\), the
checker finds a positive integer vector \(z\) and evaluates the exact
Collatz--Wielandt interval
\[
\min_i\frac{(M_Cz)_i}{z_i}
\le \rho(M_C)\le
\max_i\frac{(M_Cz)_i}{z_i}.                          \tag{8}
\]
Floating point is used only to propose \(z\); all endpoints and
comparisons in (8) use rational arithmetic.

| \(V\) | \(k\) | \(R\) | reachable states | global \(\rho\) | upper bound for every pass-carrying SCC |
|---:|---:|---:|---:|---:|---:|
| 5 | 1 | 12 | 630 | \(1\) | \(3778368283982/5504894492337\) |
| 5 | 2 | 12 | 1890 | \(1\) | \(103457943301549/150733072973238\) |
| 5 | 3 | 40 | 53703 | \(1\) | \(297738620609/367225687554\) |
| 8 | 1 | 16 | 1125 | \(1\) | \(263049033686851/419894865961821\) |
| 8 | 2 | 16 | 3375 | \(1\) | \(29227670409651/46654985106871\) |
| 10 | 2 | 20 | 4131 | \(1\) | \(94748112556538/152220417903229\) |

Each displayed pass-component bound is strictly below \(1\).  The global
eigenvalue \(1\) is carried only by pass-free doubling components.

## Exact obstruction

These finite enclosures do not show that class rooting is rate-dead.  At
\((V,k,d_{\max})=(5,3,50)\), the certified pass-component upper bound is
approximately \(0.6864,0.7708,0.8008,0.8108\) at
\(R=12,20,30,40\), respectively.  No cap-stability theorem is available.

The failed closure is therefore precise: a depth-only finite register
contains only finitely financed clearance.  It leaves a pass-free
doubling component at spectral radius \(1\), while its pass-carrying
components are subcritical at every tested cap.  A uniform theorem needs
an \(R\to\infty\) lower bound on the mass entering high exit-register
strata, or an equivalent size-coordinate source.  A single finite Perron
calculation cannot create that source.

## Coded source brick, restricted kill, and the re-posed obligation

**Candidate proof awaiting adversarial audit for the algebra; tier 0.
Computational evidence for the finite ledgers; tier 0.**  The pathwise
reading consumes B1 on this lead (the finite lower operator (7) and its
candidate undercount statement above), itself tier 0 and load-bearing.
Nothing below is a divergence theorem or a uniform witness theorem.

### Exact source interface

Fix \(V,R\), and a five-register B1 state

\[
s=(r,p,d,q,e),\qquad r\pmod {27}.
\]

An inverse odd move has relative ternary Haar weight \(1/3\).  An even
move out of an odd state is retained only if

\[
q>3d\quad\text{or}\quad e>V. \tag{G}
\]

For a finite prefix-free family \(\mathcal W_R(s,t)\) of guard-legal
inverse blocks, each containing an even exit from an odd run, define

\[
K_R(s,t)=\sum_{w\in\mathcal W_R(s,t)}3^{-o(w)}, \tag{1}
\]

where \(o(w)\) is the number of odd inverse moves.  If all blocks have
length \(L_R\), a positive rational vector \(z\) and rational
\(\lambda>1\) with

\[
K_Rz\geq\lambda z \tag{2}
\]

give a checkable Collatz--Wielandt certificate \(\rho(K_R)\geq\lambda\).
Pathwise B1 undercount gives

\[
K_R\leq(M_R^{L_R})_{H_R,H_R},
\qquad
\rho(M_R)\geq\rho(K_R)^{1/L_R}. \tag{S}
\]

The exact uniform source obligation is: there are \(c>1\), unbounded caps
\(R\), finite high strata \(H_R\), equal lengths \(L_R\), and positive
rational \(z_R\) such that

\[
K_Rz_R\geq c^{L_R}z_R. \tag{Source}
\]

A capwise \(\lambda_R>1\) is insufficient if \(\lambda_R^{1/L_R}\to1\).
This criterion concerns only the named coded class; it is not a statement
about all \(\mathrm{DIV}^*\cap H1\) words.

### A nonzero unbounded-cap brick at V=5

For every \(d\geq6\), put \(R=3d\) and

\[
h_d=(1,1,d,R,R-10).
\]

The class

\[
C_d=\{x>0:x\equiv1\pmod {27},\quad
          \operatorname{parity}_{[0,2d+6)}(x)=1^d0^5 1^d0\} \tag{3}
\]

is nonempty by CRT.  Its first run proves \(q\geq3d=R\); from its exit,
the second depth-\(d\) run is five clocks away and proves
\(e\geq3d-10=R-10>5\).  Thus \(h_d\) is an actual class-coded lower-bound
state.  The checker constructs a least positive CRT representative.

Consider

\[
A_d=EOEEEO^d,\qquad B_d=EOEOEO^d. \tag{4}
\]

From \(h_d\), the common \(EO\) prefix has \((q,e)=(R-4,R-2)\).  The
respective middle words \(EEE\) and \(EOE\) reach the same even state
with \(q=R-10\).  After \(j\) final odd moves,

\[
(p,d,q,e)=
\bigl(1,j,\max(3j,R-10-2j),R-10\bigr). \tag{5}
\]

At \(j=d\) this returns to the high stratum.  Every guard is strict.  The
cases \(d=4,5\) fail exactly because \(R-10=2,5\) is not strictly above
\(V=5\).

Writing an inverse word as \((2^Lx-c)/3^o\), direct recurrence gives

\[
\begin{array}{c|c|c}
 &\text{mass per target residue}&\text{mass into all 27 residues}\\ \hline
A_d&3^{-(d+1)}&3^{-(d-2)}\\
B_d&3^{-(d+2)}&3^{-(d-1)}.
\end{array}
\]

Both require starting residue \(1\pmod{27}\), and the last three free
ternary digits hit every target residue once.  Hence the combined mass is

\[
\frac4{3^{d-1}}. \tag{6}
\]

Restricting the target back to residue 1 makes the grammar renewable, but
its scalar coefficient is

\[
\kappa_d=\frac4{3^{d+2}}<1. \tag{7}
\]

Thus the construction is a nonzero guard-legal brick at caps
\(R=3d\to\infty\), not a supercritical source.

### Complete kill of the shortest returns to \(h_d\)

The depth cap forces every length-\(d+5\) return to \(h_d\) to have the
form

\[
P O^d,\qquad P\in E\{E,O\}^3E. \tag{8}
\]

All eight register paths are guard-legal.  Their exact row sums group as

\[
\begin{array}{c|c|c}
\text{start residue}&P&\text{row sum}\\ \hline
1&EOEEE,\ EOEOE&4/3^{d-1}\\
11&EEOEE,\ EEOOE&4/3^{d-1}\\
13&EOOEE,\ EOOOE&4/3^d\\
16&EEEEE,\ EEEOE&4/3^{d-2}.
\end{array} \tag{9}
\]

The other 23 rows vanish.  Therefore

\[
\rho(K_d^{\min})
\leq\max_r\sum_tK_d^{\min}(r,t)
=\frac4{3^{d-2}}<1
\qquad(d\geq6). \tag{10}
\]

This exhaustively kills the two-block grammar and every
shortest-return-to-\(h_d\) grammar in this family.  It kills neither
longer first returns to \(h_d\) nor returns into other exit-register
strata (e.g. \(EO^d\) reaches \((1,d,R,R-2)\) in \(d+1\) moves with row
mass \(3^{3-d}\), itself subcritical); a grammar over several strata is
inside (Source)'s finite high strata \(H_R\) and remains open.  The
re-posed obligation is precisely a pass-bearing, prefix-free coded return
grammar — longer returns to \(h_d\), or returns across several
exit-register strata — satisfying (Source).

### Sign-site, finite ledger, and fences

Forward, \(T(x)+1=\tfrac32(x+1)\) creates the positive carry.  Backward,
the \(-1\) in \(O(x)=(2x-1)/3\) consumes one ternary digit and creates
the depth appearing in \(3d\); guard \(G\) is tested at the even step
ending that run.

Exact integer/Fraction arithmetic checks \(d=4,\ldots,20\): it rejects
\(d=4,5\), constructs every \(d=6,\ldots,20\), verifies the CRT classes,
register paths, masses, first-return distributions through horizon
\(2d+25\), and all 27 rows of (9).  At \(d=20\), the brick mass is
\(4/1162261467\); the cumulative first-return mass through that finite
horizon is

\[
\frac{5464859822158617792004}
     {1570042899082081611640534563}.
\]

An independent tuple/CRT implementation audits \(d=6,10,15,20\).
Finite ledgers do not prove the all-\(d\) formulas; the algebra above
does.  Nothing here invokes a TENDING conclusion, proves H1, crosses the
tape, or asserts a uniform positive rate.

The evidence driver (`python3 evidence/main.py --output-dir OUTPUT`)
invokes `evidence/saturated_mass_source.py`,
`evidence/independent_source_audit.py`, and the two transport checks
below in addition to the existing evidence legs; each child driver
accepts its report destination explicitly and must print `PASS`.

## COMPOSE C1: a source-to-entry weld with its exact remaining interface

**Conditional result; tier 0 throughout.**  The finite transport lemma
below is a candidate proof awaiting adversarial audit, backed by two
exact implementations.  C1 does not prove the pivot statement: the
V-uniform source and the whole-history selection interface remain open.

### Inputs and verify debt

For a threshold \(V\geq1\), put

\[
D=\left\lceil\frac{V+7}{3}\right\rceil\geq3.
\]

The first input is THEOREM W on
[[research/spine_potential/g1_tower_kill_l527/leads/post_tape_entry_theorem/_index|post_tape_entry_theorem]]
(tier 0): on a Mersenne seed \(n=2^{2q}-1\), the steering class

\[
v_2(q-u_*)=D,
\qquad u_*=\log_9(-7)\in\mathbb Z_2,
\tag{W}
\]

gives the post-tape exit \(y=(9^q-1)/8\), whose first run has parity word
\(1^D0\), while the pre-tape first pd link has clearance \(>V\).

The second input is the source criterion above: a prefix-free coded
inverse-return grammar with an exact rational macro matrix \(K_R\), equal
macro length \(L_R\), and positive rational vectors satisfying (Source)
along unbounded caps.  Its pathwise reading uses B1, which is tier 0 and
is load-bearing here.

Three parts of L600 are also load-bearing, all at tier 0 and therefore
all carrying fresh-verification debt:

1. **THEOREM 1/2** realizes any prescribed finite odd-start post-tape
   word on a Mersenne orbit and its full arithmetic progression of
   representatives.
2. **LEMMA C** gives \(y\equiv-8^{-1}\pmod{27}\) once \(2q\geq3\).
3. **CLEARANCE FENCE** says finite positional realization does *not* make
   pd flags or clearances stable; those read the unbounded future.

### Transport lemma, jointly compatible with THEOREM W

**Lemma T (candidate proof).**  For every \(D\geq3\), after the mandatory
THEOREM-W word \(1^D0\), the fixed exit residue

\[
y\equiv-8^{-1}\equiv10\pmod{27}
\]

is at residue \(13\pmod{27}\).  The shortest continuation from \(13\) to
\(1\pmod{27}\) in the conditional shortcut-\(T\) residue automaton is

\[
0010,
\qquad 13\longmapsto20\longmapsto10\longmapsto2\longmapsto1.
\tag{T}
\]

The endpoint may be required odd by appending the first \(1\) of the
source brick.  Every resulting finite word has a unique Mersenne exponent
class modulo the corresponding power of two, and this class still
satisfies (W).

*Proof.*  On an odd step, \(T(x)+1=\tfrac32(x+1)\).  Starting from
residue \(10\), after \(D\geq3\) odd steps the residue plus one is
divisible by \(3^D\), hence by \(27\); the residue is \(26=-1\pmod{27}\).
The following even step gives \(13\).  Exhausting the two conditional
residue maps

\[
r\mapsto r/2,
\qquad r\mapsto(3r+1)/2
\pmod{27}
\]

from \(13\) shows that residue \(1\) is absent at depths \(0,1,2,3\),
while the word \(0010\) gives the displayed depth-four path.  L600
THEOREM 1 gives the unique exponent class for the concatenated odd-start
word.  Equivalently, the bitwise lift in `evidence/residue_transport.py`
computes that class and separately lifts \(u_*\); the initial word
\(1^D0\) then gives \(v_2(q-u_*)=D\), so finite-word realization has not
discarded THEOREM W's steering condition.  This is the point at which the
\(+1\) enters the pinch: forward it creates the factor \(3/2\); backward,
the \(-1\) in \((2x-1)/3\) consumes one ternary digit.  ∎

For the source's \(V=5,d=6\) brick, \(D=4\), and the complete checked
word is

\[
1^4 0\;0010\;1^6 0^5 1^6 0,
\]

of length \(H=27\).  The exact lift gives

\[
q\equiv131602343\pmod {2^{27}},
\qquad
u_*\equiv27656791\pmod {2^{27}},
\qquad v_2(q-u_*)=4.
\]

The joint \(27\cdot2^{27}\) replay reaches residue \(1\) at an odd point.
Flipping that entry bit produces an even point of the same residue and is
rejected.  A second mutation records the tempting shorter word
\(10\,1^6 0^5 1^6 0\): it has \(q\equiv595337\pmod{2^{20}}\), but
\(v_2(q-u_*)=1\), so it is incompatible with every THEOREM-W depth
\(D\geq3\).  This mutation is essential: 3-adic reachability and generic
2-adic realizability alone do not compose with THEOREM W.

### Orientation of an inverse source word

Suppose an inverse word \(a_1\cdots a_m\), \(a_i\in\{E,O\}\), is applied
from a source root toward a predecessor.  The corresponding forward
parity word from that predecessor back to the root is the *reversal*
\(a_m\cdots a_1\), with \(E\leftrightarrow0\) and \(O\leftrightarrow1\).
For a finite concatenation of renewal blocks one must reverse the entire
concatenation, including block order.  Since the coded source restricts
both ends to residue \(1\pmod{27}\), the forward reversal starts at the
residue-1 endpoint of (T), returns to residue 1, and may then be followed
by the brick \(1^d0^5 1^d0\).  L600 THEOREM 1 realizes each such *finite*
composed word.  It does not realize one infinite grammar tail, and C1
does not require that stronger assertion.

### The three interfaces and their standing

**C1-a: V-uniform source — open.**  The source section proves a nonzero
brick only at \(V=5\) and proves that its two-block and complete
shortest-return-to-\(h_d\) grammars are subcritical.  C1 needs (Source)
either uniformly in \(V\) or for an explicitly constructible family of
parameters at every \(V\).  The exact remaining source problem is a
pass-bearing, prefix-free first-return grammar — longer returns to
\(h_d\), or returns across several exit-register strata — whose ternary
entropy beats its guard cost.  If a future source uses a modulus larger
than \(27\), Lemma T must also be repeated at that modulus; the present
transport closes the fixed-mod-27 interface only.

**C1-b: placement, 2-adic compatibility, and orientation — closed at
modulus 27.**  Lemma T closes the residue placement for every THEOREM-W
depth \(D\geq3\), not merely for an unconstrained Mersenne word.
Reversal closes the direction of any chosen finite inverse-source path.
This rung consumes L600 THEOREM 1/2 and LEMMA C at tier 0; their
verification debt is load-bearing.  The machine instance checks
\(D=4,d=6\), while the displayed \(D\geq3\) algebra is the uniform part.

**C1-c: whole-history selection/no hijack — open and logically
necessary.**  For a chosen finite composed representative one must verify
from the complete orbit that

1. the first two target anchors after the tape are actually pd;
2. each has strict clearance \(Q>V\); and
3. every earlier pd anchor belongs to the same compliant prefix.

This is finite and decidable for each terminating representative, but
existence of a passing representative in the Mersenne progression is not
proved.  B1 guard legality only says, at each created anchor, **non-pd OR
clearance \(>V\)**.  It does not select the clearance alternative, does
not prove that designated returns are pd, and does not bound gaps between
pd anchors.  Therefore (Source) as currently formulated does **not by
itself** imply the pivot.  Treating a pass-bearing block (merely a block
containing an even exit from an odd run) as a compliant pd anchor would
be circular.  This is exactly where L600's CLEARANCE FENCE is
load-bearing: finite positional data cannot certify the future-reading
pd/clearance predicates.

One instrument narrows C1-c without closing it: THEOREM H on
[[research/spine_potential/g1_tower_kill_l527/leads/rooted_growth_certificate/_index|rooted_growth_certificate]]
(the forced-tail certificate) discharges check 1 and the clearance floor
of check 2 for the two designed anchors by ONE exact integer comparison,
(HC2), read at the chain's start clock — when it fires.  It supplies
neither a \(V\)-uniform source (C1-a), nor a representative on which
(HC2) holds, nor the earlier-history check 3.  One firing instance is
recorded there, found by search rather than supplied by the certificate:
\(n=1\,176\,298\,809\) at \(V=1\), post-tape at tape margin exactly
zero, not a Mersenne seed, its earlier-history guard failing at every
\(V\ge2\).  No integer \(n\le4\times10^6\) satisfies all of THEOREM H's
hypotheses with its chain post-tape (start clock at least the seed's
bitlength), and the filed frontier witnesses miss (HC2) by 164–280
bits.  C1-c therefore remains open; any composition consuming THEOREM H
lists representative non-emptiness and prior harmlessness as distinct
hypotheses.

### Exact conditional statement

**C1 (conditional result).**  Assume, for every \(V\geq1\):

1. C1-a supplies a finite source path in a modulus-27 coded family;
2. C1-b places its reversed forward word after a THEOREM-W prefix; and
3. C1-c supplies a representative whose complete orbit passes the three
   whole-history checks above.

Then that representative has at least two post-tape compliant pd anchors
at threshold \(V\).  This conclusion is immediate from the definition of
the compliant prefix.  Its value is bookkeeping: it isolates the exact
open mathematics without pretending that the existing source criterion
proves C1-c.

The transport re-runs are

    python3 evidence/residue_transport.py --c 3 --d 6 --D 4 \
      --output OUTPUT/residue_transport.json
    python3 evidence/independent_transport_audit.py \
      --transport-report OUTPUT/residue_transport.json \
      --output OUTPUT/independent_transport_audit.json

and both must exit zero and print `PASS`.

## Evidence

Run from this directory:

```sh
python3 evidence/main.py --output-dir output
```

The driver accepts an arbitrary output directory.  It runs the transfer
construction, exact class-lift audit, pathwise integer dominance audit,
and rational spectral certificates; a zero exit status is the evidence.

## Relation

- [[research/spine_potential/g1_tower_kill_l527/leads/rooted_growth_certificate/_index|rooted_growth_certificate]]
  poses the demand this operator serves: its uniformity pin re-poses
  the missing guarded three-lift theorem as a sustained positive
  pass-density statement, and its width identity
  \(E_{h+1}=E_h+A_h\) is the transfer identity checked here at every
  operator layer.
- [[research/spine_potential/g1_tower_kill_l527/routes/deficit_correlation_closure/_index|deficit_correlation_closure]]
  carries the class-rooting repair this construction obeys:
  single-integer rooting is rate-dead, so the operator roots at a
  residue class mod \(3^k\) with the three-lift disintegration, never
  at one integer.
- [[research/spine_potential/g1_tower_kill_l527/leads/lift_bit_law_of_record/_index|lift_bit_law_of_record]]
  is consumed, not re-derived: a depth-\(D\) run pins an explicit
  coset reading the entry state, which is why the construction keeps
  the ternary lift digit rather than a fixed bit string.
