---
name: research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/full_m_transfer
desc: "Twisted source signs and periodic target heights isolate the full ordinary-source gap; cofactor, size, parity and negative-multiplier repairs retain exact limits."
tags: []
sources: []
created: 2026-10-27T04:08:23Z
updated: 2026-10-27T04:08:23Z
---

# research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/full_m_transfer

***

The open supplier must use ordinary S and U from the same positive
literal unit source. The equations below isolate that requirement.
They prove neither statistical independence of the two conductors
nor an impossibility of transferring information between them.

## Source signs and target heights have different seams

Take 3^t<2^a<4^t, D=2^a-3^t and M=2^a+3^t. Let alpha be a
positive t-periodic word of total a and H a nonconstant nonnegative
integer t-periodic profile, with beta_i=alpha_i+H_(i+1)-H_i positive.
Set

$$A_j=\sum_{i<j}\alpha_i,\qquad c_j=3^{t-1-j}2^{A_j},$$

$$F=\sum_{j<t}c_j(1+2^{H_j}),\quad
g(s)=\sum_{j<t}c_js_j(2^{H_j}-1),\quad
N(q)=\sum_{j<t}c_j2^{q_j}.$$

For a source, s_i is a sign with s_(i+t)=-s_i. Define
h_i=s_i H_i, ell_i=H_i[s_i<0], r_i=H_i[s_i>0], and

$$e_i=\alpha_i+\ell_{i+1}-\ell_i,\qquad
e_{i+t}=\alpha_i+r_{i+1}-r_i\quad(0\le i<t).$$

Require all 2t letters to be positive and the resulting word e to
be primitive. A sign at zero height is immaterial. The seam has
ell_t=r_0 and r_t=ell_0. Consequently the two half totals are
a+h_0 and a-h_0. Telescoping across any t letters recovers a+h_i,
so the prescribed h is the actual half-height profile. Conversely
each scoped source gives this reconstruction by
[[theory/g0_cycles/L2100_coupled_height_decomposition/_index|L2100]].

For the rational cycle specified by that same word, its coordinates
satisfy DS_0=F and MU_0=g(s). Since gcd(D,M)=1, both are ordinary
integers exactly when D|F and M|g(s). In this common-source
setting, those two congruences give ordinary source values:

$$x_0=(S_0+U_0)/2^{\ell_0+1},\qquad
x_t=(S_0-U_0)/2^{r_0+1}.$$

These formulas have only dyadic denominators, whereas the rotated
source formula has odd denominator DM. Thus x_0 and x_t are
integers, and the same forward-versus-rotated argument makes all
phases integers. Positive rotated numerators give positivity. Every
literal equation has even left side, so every x_i is odd and each
e_i is its exact valuation. Two independently selected coordinate
loops without a common source word do not justify this argument.

A target requires a different seam:

$$q_t=q_0,\qquad 0\le q_i\le H_i,\qquad
v_i=\alpha_i+q_{i+1}-q_i\ge1. \tag{1}$$

For a boundary target q_i=H_i[sigma_i<0], sigma is periodic when
checking (1). Pointwise expansion gives

$$2N(q)=F-g(\sigma).$$

With D|F, boundary target integrality is therefore D|g(sigma).
The source's antiperiodic sign legality cannot replace this
periodic target legality.

For example, rotate (1,1,2,2,1,1,3,3) by four places. At t=4,a=7,

```text
h=(1,1,1,0,-1), alpha=(1,1,3,2),
ell=(0,0,0,0,1), r=(1,1,1,0,0).
```

The first source half is (1,1,3,3), of total eight. Closing ell
periodically instead gives (1,1,3,2), of total seven. Original
source halves are generally twisted boundary paths, not closed
strip targets.

The quantities F and the target set depend on (alpha,H). The
available g(s) values use precisely the same weights c_j and H_j;
also D and M share the powers 2^a and 3^t. Legality is not the
only connection. Coprimality is not statistical independence.

## The exact open implication and its consumer

For the domain above, the missing implication is

$$D\mid F,\quad M\mid g(s)
\quad\Longrightarrow\quad
\exists q\text{ satisfying (1) with }D\mid N(q). \tag{2}$$

The fully legal antiperiodic s must specify one primitive source.
Equation (2) is the full strip supplier, equivalently the supplier
of a compatible integral signed cyclic carry in
[[theory/g0_cycles/L2130_signed_cyclic_carry_identity/_index|L2130]].
It is sufficient for the original half-target selector. A converse
placing an arbitrary successful half target in this particular
strip is unproved.

Once q exists, sum v=a and 2^q_0 rho(v)=N(q). The oddness of D
makes D|N(q) equivalent to D|rho(v). The target starts at
rho(v)/D; forward dyadic and rotated odd denominator descriptions
make every phase integral and odd. All rotated numerators are
positive. For R_i=2^q_i y_i, the periodic forcing of S-R is
1+2^H_i-2^q_i>0, so 0<R_i<S_i. This is the
[[theory/g0_cycles/L2123_dyadic_strip_target_consumer/_index|L2123 consumer]].

The source's nontrivial ordinary values exceed one. Multiplying
its literal equations gives a<2t. A target through 1 would have
v_i=2 everywhere and a=2t, impossible. Its primitive period
divides t and is below 2t; a shared value would identify the two
deterministic cycles, contradicting their different primitive
periods. These remaining obligations are supplied by
[[theory/g0_cycles/L2111_half_cell_target_equivalence/_index|L2111]].
There is no further period or positivity gap after (2).

**Standing:** (2) is open. No counterexample here satisfies its
full ordinary unit-source hypothesis. Coefficient reconstruction
after selecting an already-integral target does not supply q.

## Size and a proper conductor cofactor are insufficient

[[theory/g0_cycles/L2134_cofactor_size_half_target_supplier/_index|L2134]]
refutes a proposed weakening of M|g(s): retain ordinary S and
source values greater than nine, but omit one prime of M. Its
twenty-letter witness has exact denominator 24917, conductor
M=5*24917 and minimum 240235/24917>9. The entire (t,a)=(10,16)
unit half cell is empty. A smaller (4,7) witness has denominator
11 and minimum 13/11, with M=11*19. Both satisfy the nontrivial
cofactor condition; both have nonordinary U.

These examples reject those universal relaxations. They do not
exclude stronger size-and-lattice restrictions, a theorem for a
specified prime, or an argument using the complete ordinary U.

## Archimedean product test

For every positive rational literal cycle, division and telescoping
of 3x_i+1=2^e_i x_(i+1) give

$$\prod_{i<2t}\left(1+\frac1{3x_i}\right)
=\frac{2^{2a}}{3^{2t}}. \tag{3}$$

Also |U_i|<S_i is exactly positivity of the two normalized rational
coordinates. Neither is an extra ordinary-integer closure defect.
The exact first test on sixteen retained ordinary-S rational words
has zero defect in (3) throughout. For the two cofactor examples,
the pairs (|U_0|/S_0, max_i |U_i|/S_i) are respectively

```text
(3/55, 2/33),
(944/373755, 10823/971763).
```

Adding |U_i|>=1 alone still fails under an ordinary-S relaxation:
the denominator-1753 word of
[[theory/g0_cycles/L2132_near_source_primewise_selector/_index|L2132]]
has minimum 2599/1753>1, all |U_i|>1, the local crossing bounds
and separate-prime target solutions, but an empty half cell.

**Failure point:** a nonzero defect in (3) is unavailable. A new
estimate using the actual ordinary-U lattice jointly with these
equations remains unproved; these tests do not refute all such
estimates.

## Half-swap parity test

Let W_2(t,a;d) be the rooted positive words of length 2t and total
2a for which (2^(2a)-3^(2t)) divides d rho(w), with d positive
odd. Half-swap is an involution: it is rotation of the ordinary
rationally specified cycle. Fixed words have the form vv and
rho(vv)=M rho(v), so they correspond exactly to forcing-d half
targets W_1(t,a;d). Hence

$$\#W_2(t,a;d)\equiv\#W_1(t,a;d)\pmod2. \tag{4}$$

A nonfixed source contributes a pair; its existence gives no odd
count. Restricting W_2 to primitive words removes every fixed
word. The exact first test counts four complete cells:

| (t,a) | d | rooted full words | fixed words / half targets |
|---|---:|---:|---:|
| (3,5) | 1 | 0 | 0 |
| (3,5) | 59 | 36 | 0 |
| (4,7) | 1 | 0 | 0 |
| (4,7) | 11 | 8 | 0 |

The inhabited changed-forcing cells disprove the inference from
symmetry and source existence alone to a fixed word. They do not
equate the unit and changed-forcing counts.

**Failure point:** an independent unit-specific odd-count invariant
or another arithmetic count is open. Equation (4) supplies none.
The separate target component in
[[theory/g0_cycles/L2133_normalized_source_flow_obstruction/_index|L2133]]
is consistent with this obstruction to the immediate counting rule.

## Odd half-period conjugation

For odd t set V_i=(-1)^i U_i. The antiperiodic U becomes periodic
V and satisfies

$$2^{\alpha_i}V_{i+1}=-3V_i+b_i,\qquad
b_i=(-1)^is_i(2^{H_i}-1).$$

Unrolling gives

$$\sum_{j<t}(-3)^{t-1-j}2^{A_j}b_j=g(s),\qquad
2^a-(-3)^t=M.$$

Integrality is still M|g(s), with the same denominators. The
forcing is variable and signed. This rewrite does not give a
positive literal +1 target or transfer a congruence to D.

The first test checks the unit and denominator-scaled versions of

```text
w=(1,1,1,2,1,4), d=59, (t,a)=(3,5),
w=(1,1,1,1,3,1,1,1,4,2,3,3,3,2,1,1,1,4),
d=2741, (t,a)=(9,17).
```

Both have nonconstant H. For the first,
V=(-47,-9,43,-47)/59 and b=(-3,1,-1). Scaling by 59 makes V
ordinary with forcing (-177,59,-59). For the second, the scaled
V starts at 10835, is periodic and changes sign; its conductor is
150755 and forcing is

```text
(-19187,8223,0,-8223,41115,-19187,19187,-19187,19187).
```

Both scaled half cells are empty, checked by all positive
compositions. Their scaling denominators are coprime to D.

**Failure point:** rectifying this signed forcing while closing a
positive literal target is open and unconstructed. Periodic
variable-forcing solutions at multiplier -3 are not that operation.
No general negative-multiplier method is refuted.

## Consequence for the proof sketch

The conductor encoding, twisted source reconstruction and target
consumer are established at the stated scopes. The cofactor-size
supplier is false. The product, parity and conjugation tests do not
supply (2); the full ordinary-source implication remains unknown.
Repeating their finite censuses would add no missing unit-sensitive
arithmetic. No concrete next construction of q follows here.

Boundary orientation at zero seam defect and the distributed
literal-Y edit retain their separate open inputs. They are not
proved equivalent to (2). In particular, direct exclusion of every
scoped source implies the original selector, which implies
exclusion of a globally least nontrivial cycle in that domain.
These implications are not known strict. Odd-gcd, coprime and
unguarded constant-height source classes are not covered.

The [evidence](evidence/_index.md) retains the exact inputs and
checks for all first tests. The arguments are author-recorded;
there is no independent strength ruling or keystone assertion.
