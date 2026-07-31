---
name: spine_potential/L527_g1_tower_kill/leads/guarded_three_lift_system
desc: |
  A finite pass-density lower operator for guarded reverse Collatz
  trees, rooted at a residue class mod 3^k: the three-lift device
  keeps the ternary digit the single-integer rooting loses, the
  saturated D3/exit registers undercount the exact guarded forest
  (candidate proof), and exact rational Collatz-Wielandt certificates
  enclose every finite truncation -- global rho = 1 carried only by
  pass-free doubling components, every pass-carrying component
  subcritical at every tested cap, with the caps rising in R.  The
  exact obstruction to a uniform theorem: an R-to-infinity source of
  high exit-clearance register mass.  Tier 0 throughout.
tags: []
sources: []
status: open
created: 2026-07-31T10:45:06Z
updated: 2026-07-31T10:51:37Z
---

# spine_potential/L527_g1_tower_kill/leads/guarded_three_lift_system

[[spine_potential/L527_g1_tower_kill/leads/_index|..]]

[[spine_potential/L527_g1_tower_kill/leads/guarded_three_lift_system/evidence/_index|evidence/]]: Exact verification of the guarded three-lift lower operator: transfer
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

## Evidence

Run from this directory:

```sh
python3 evidence/main.py --output-dir output
```

The driver accepts an arbitrary output directory.  It runs the transfer
construction, exact class-lift audit, pathwise integer dominance audit,
and rational spectral certificates; a zero exit status is the evidence.

## Relation

- [[spine_potential/L527_g1_tower_kill/leads/rooted_growth_certificate/_index|rooted_growth_certificate]]
  poses the demand this operator serves: its uniformity pin re-poses
  the missing guarded three-lift theorem as a sustained positive
  pass-density statement, and its width identity
  \(E_{h+1}=E_h+A_h\) is the transfer identity checked here at every
  operator layer.
- [[spine_potential/L527_g1_tower_kill/routes/deficit_correlation_closure/_index|deficit_correlation_closure]]
  carries the class-rooting repair this construction obeys:
  single-integer rooting is rate-dead, so the operator roots at a
  residue class mod \(3^k\) with the three-lift disintegration, never
  at one integer.
- [[spine_potential/L527_g1_tower_kill/leads/lift_bit_law_of_record/_index|lift_bit_law_of_record]]
  is consumed, not re-derived: a depth-\(D\) run pins an explicit
  coset reading the entry state, which is why the construction keeps
  the ternary lift digit rather than a fixed bit string.
