---
name: research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/phase_lattice/u_carries
desc: "Primitive U-pair cuts, their multiphase repair, exact annihilator integrality, and the twisted coefficient seam with necessary Euclidean remainders."
tags: []
sources: []
created: 2026-10-28T01:26:11Z
updated: 2026-10-28T01:26:11Z
---

# research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/phase_lattice/u_carries

***

Use the coordinates on
[[theory/g0_cycles/L2709_twisted_u_carry_remainders/_index|the exact carry-seam claim]].
The relevant U is the integer un-oriented coordinate of the unit source,
with U_(i+t)=-U_i. A rational source's ordinary phases at another forcing
do not supply ordinary unit S.

## Primitive pairs and their actual repair

For integer U define

```text
W_ij=(U_i*S_j-U_j*S_i)/gcd(abs(U_i),abs(U_j)).
```

Its coefficients are integers, so ordinary S makes W integral. Removing
all powers of two and three from a nonzero integer leaves magnitude at
least one. A strict mixed core is a valid consumer. At adjacent phases,
substitution of the two recurrences gives

```text
W_(i,i+1)=2^(H_i+1-alpha_i)*(x_i-x_(i+t))
          /gcd(abs(U_i),abs(U_(i+1))).
```

Thus adjacent cancellation is tied to an antipodal physical gap.
[[theory/g0_cycles/L2708_primitive_u_pair_cut_supplier/_index|Even unrestricted primitive pairs can all fail]]:
the displayed denominator-233 source has min(x)=647/233>1 and full U,
but every primitive pair core is at least one. Its three-phase repair is

```text
U_0-U_14+U_15=0,
S_0-S_14+S_15=-736/233,
mixed core=23/233<1.
```

The retained 212-record test contains the 176 sum-cut records and twelve
records from each of three signed-graph sets. Of 203 full-U records, 36
fail the adjacent test, 34 of those have min(x)>1, and 26 fail every
primitive pair. Overlap between groups is permitted. These finite facts
do not assert a universal multiphase supplier.

## The full annihilator is an S-integrality detector

Put K_U={c in Z^(2t):c.U=0}. If g=gcd(U) and b.U=g, the vectors
k^(j)=e_j-(U_j/g)b form an integer spanning set: for c.U=0,
sum_j c_j k^(j)=c. The gcd of their rational S evaluations therefore
generates the image subgroup. On the pair counterexample it is
(2/233)Z, with exact Bezout coefficients retained by the construction.

There is a simple exact equivalence in the closed-source setting:

```text
[c.S is integral for every c in K_U] iff [every S_i is integral].
```

Indeed e_i+e_(i+t) belongs to K_U and evaluates to 2S_i. The S denominators
are odd, so the forward implication follows; the reverse is immediate.
Also K_(lambda U)=K_U for every nonzero rational lambda. Primitive pair
forms are invariant up to sign when a common rescaling leaves integer
coordinates. This operation uses U's rational direction, not its absolute
ordinary-unit scale.

After clearing their missing U denominators, the denominator-11, -24917,
-1753 and forcing-59/2741 controls all have kernel image 2Z and primitive
pair minimum core one. Their S phases are ordinary. W1016 and W2337 instead
give kernel generators 2/6487 and 2/43295774645; L1077 gives 2/84997
while its U denominator is 439291. These are exact distinctions between
which conductor is missing. A strict bound on a nonzero kernel form from
the admitted source and leastness is still unproved. Computing such a form
after already detecting nonordinary S is not that supplier.

## Local U multiples are too restrictive

At reduced forcing f of a full-U rational source, test k_i=R_i-fP_i in
U_i Z at every phase. The modulus is unit U_i, not fU_i; corrections at
all phases and the correct twisted seam are permitted.

| Control | min(x) | Legal words | Targets | All-local-multiple targets | Least nonzero-remainder support |
| --- | --- | ---: | ---: | ---: | ---: |
| forcing47 | 25/47 | 312 | 7 | 0 | 2 |
| forcing2617 | 4199/2617 | 132 | 16 | 0 | 1 |
| corridor233 | 1015/233 | 84 | 12 | 1 | 0 |
| projection233 | 727/233 | 191 | 26 | 1 | 0 |
| closure2617 | 4247/2617 | 275 | 46 | 0 | 1 |

Every target set is reconstructed both by legal heights and by positive
exponent compositions. All targets avoid both source tracks at every
phase. [[theory/g0_cycles/L2710_local_u_multiple_target_supplier/_index|The forcing-2617 example refutes the size-qualified restriction]].
The forcing-47 example has the stronger two-remainder requirement but
does not have normalized minimum above one.

The gcd of all U coordinates is one in each of these five controls and
in all 203 full-U records of the specified survey. Thus allowing the whole
scalar U span admits every integer displacement there, but chooses none.
In general, for g=gcd(U) and d=gcd(H)>0 the recurrence gives
g|(2^H_i-1) at every phase, hence g|(2^d-1). At actual target gate
G=D/f, delta=gcd(G,g) divides N(0): G|F and g|(F-2N(0)), and delta
is odd. If G|g then q=0 is accepted. The observed g=1 values supply
no nontrivial cofactor and are not a universal theorem about g.

## The full remainder term and twisted seam

For a target, Euclidean division gives uniquely

```text
k_i=R_i-fP_i=A_i U_i+eta_i,
0<=eta_i<abs(U_i), A_i integral.
```

[[theory/g0_cycles/L2709_twisted_u_carry_remainders/_index|The general proof]]
retains both seams and every correction term:

```text
eta_t=eta_0, A_t=-A_0-f,
C_i=2A_i+f is odd, C_t=-C_0,
2R_i=fS_i+C_i U_i+2eta_i,
f*(2^q_i-2^ell_i)=A_i*(2^ell_i-2^r_i)
 +2^alpha_i U_(i+1)(A_(i+1)-A_i)
 +2^alpha_i eta_(i+1)-3eta_i.
```

At unit forcing, periodic integer A would require 2A_0=-1. It is the
centered odd coefficient C that is antiperiodic; its product with U is
periodic. Setting eta to zero is not an innocuous choice: it fails on
every target in three controls above. Allowing eta repairs all 107 exact
target paths, including their unedited t seams.

For example, at forcing 47,

```text
q=(1,0,0,0,0,0,1,0),
R=(286,119,101,175,143,119,202,175,286),
eta=(0,1,0,1,0,0,0,0,0),
A=(-166,-90,-79,-76,-74,-74,-333,238,119).
```

The last coefficient equals -A_0-47. The complete finite test proves that
at least two eta phases are nonzero for every target of this source.

For local source lifts with S_t=S_0+Delta, the seam is instead

```text
(A_t+A_0+f)U_0=eta_t-eta_0+fDelta/2.
```

On the three [ordinary local lifts](sum_cuts.md), U_0=1 and the resets
are -140672,-348256,-555840. An arbitrary periodic integer vector R_i=1,
used only to test this algebra, gives coefficient-seam defects
-70336,-174128,-277920. It is not called a legal target. Local ordinary
phases and the full U seam cannot erase this missing closed-S input.

## Exact remaining gap and controls

The normal form reconstructs an already accepted target. Its use as a
supplier still requires selecting legal q, integer A and bounded eta
simultaneously from one ordinary unit source and global leastness,
without assuming D|N(q). Scalar lattice saturation does not make the
forcing a power of two or close the target conductor. This selection is
open. The multiphase and nonzero-remainder repairs are tested, not promoted
to existence theorems.

The near-source unit U denominators are exactly 11,24917,1753 and,
on the changed-forcing controls, 59,2741. They fail the integer unit-U
entry condition for Euclidean division; clearing them changes the local
lattice. The projectively invariant annihilator calculation instead
survives clearing and returns ordinary forms, as explicitly checked.
L1078 gives local paired paths, not the closed source used in the seam
theorem. W1016/W2337 retain full U while missing ordinary S.

The primitive 3x-1 controls have totals (1,1),(2,3),(7,11); the 5x+1
controls have (2,5),(3,7),(3,7). None has the primitive even-even
antecedent; doubling gives U=0, outside the nonzero-U parametrization.
For multiplier m and forcing c the adjacent wedge identity acquires a
factor c, while m cancels. This algebra is not sign or multiplier
separation. All standing here is author-recorded, with the finite scope
specified in the [evidence](evidence/_index.md).
