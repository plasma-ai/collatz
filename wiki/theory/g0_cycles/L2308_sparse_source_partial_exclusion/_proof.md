---
name: theory/g0_cycles/L2308_sparse_source_partial_exclusion/_proof
desc: "Exact source reconstruction, valuation bounds and literal determinant sieves certify only the declared finite classes."
tags: []
sources: []
created: 2026-10-27T11:09:00Z
updated: 2026-10-27T11:15:00Z
---

# theory/g0_cycles/L2308_sparse_source_partial_exclusion/_proof

All calculations use the exact word on the owning card and actual states
$x_i=n_i/d$. The source reconstruction checks every numerator is odd and
greater than $d$, every $3n_i+d$ has precisely valuation $a_i$, and the
last row closes. It verifies $\gcd(S,2^E-3^K)=1$ and
$\gcd(K,E)=1$. A shorter state period would make a repeat count greater
than one divide both $K$ and $E$, so every labelled state is distinct.
The denominator has 301,971 bits and is prime to six. There are 102 low
labels, 900 labels with $h<400$, and 189,637 high labels; $H=80681$.

Only numerators below height 400, residues modulo $2^{192}$ and $3^{96}$,
integer heights, and outward 128-bit leading-numerator intervals need be
stored. They are all regenerated from the literal rows. No output cache
is an input warrant.

## All ordinary pairs

If two future exponent rotations first disagree after a common prefix
of sum $s$, their difference has 2-adic valuation
$s+\min(a,b)$, where $a,b$ are the first different exponents. At the
first difference, the two successors are odd and $3$ is a unit at 2;
backwards propagation through the equal rows adds their exponents.

The largest valuation against a fixed rotation is attained by a
lexicographic neighbor. A nearer rotation on either side shares at least
as much prefix. If it shares more, the additional positive exponent
exceeds the previous divergence minimum; if it shares the same prefix,
the nearer divergence letter gives at least the same minimum. Exact cyclic
rank doubling and prefix sums compute every per-state maximum. The largest
is 4,948.

Separately, reproduce all numerators modulo $3^{4096}$ through the literal
rows and refine their residue cylinders at depths $8,16,32,\ldots$.
A singleton at depth $r$ has pair valuation at most $r-1$ against every
other state. All states separate; the largest bound is 1,023. No residual
collision is discarded.

Sort the outward numerator intervals. Every adjacent pair involving a
high state has real gap larger than $d$ times the product of the larger
endpoint 2-adic and 3-adic bounds. There are 189,637 such checks. For any
pair with a high endpoint, that endpoint's nearest gap in the direction
of the other state is already large enough for its own valuation bounds,
which bound the pair. The remaining 404,550 pairs of states below height
400 are checked exactly. All are nonstrict. Direct small-word replays
also compare the cyclic-rank and residue-cylinder bounds with full
numerator differences.

## Low supports and primitive division

Changing from the low subannulus to the original annulus multiplies all
values by one power of two, without changing norms or primitive vectors.
The low triangle scan evaluates all 171,700 literal determinants, with
the fallback for three equal weights. It records 130,307 distinct nonzero
norms and checks every potentially close pair exactly; none has gap less
than two. Compact keys are only indexes: every coincident key is checked
for actual equality, and a collision aborts the calculation.

For a nondegenerate triangle and a pair sharing just one label, the new
pair label has coefficient of absolute value $|p|$, so the combined gcd
divides $p$. If both pair labels are in a nondegenerate triangle, their
equal weights force all three weights equal. The fallback $(1,-2,1)$
and coprimality of $p,q$ then make the combined gcd divide two. Thus actual
primitive division removes only two-prime units in this bounded range.
Of 16,444,960 nondegenerate presentations, 16,444,889 are excluded by
outward real bounds with exact prime valuations; 71 use full integer
evaluation. All are nonzero and nonstrict.

A degenerate triangle reduces to a pair, but its bounded sum with another
pair need not. The checker therefore treats all legal distinct pairs
among the 128 low same-height pairs separately. This includes disjoint
pairs at different heights, when the shared triangle label has zero
coefficient. All 110,894 presentations are nonzero and nonstrict, with
32 full integer fallbacks. Distinct pairs have coefficient gcd one.
Identical pairs give the original pair after primitive division, or zero.
High pairs meeting a low triangle at a zero coefficient are not covered.

## Two low labels and one high label

Order the heights $h_i<h_j<60\le400\le h_k$, and put
$a=h_j-h_i$, $b=h_k-h_j$, $R=2^a-1$, $g=2^{\gcd(a,b)}-1$.
The actual primitive triangle value is, up to sign and a power of two,
$B/(gd)$, where

$$
B=2^b C+E+Rn_k,\qquad
C=2^a(n_i-n_j),\qquad E=n_j-2^an_i.
$$

The genuine divisor $g$ is retained. With $y_k=x_k/2^{h_k}$ and
$\rho=2^a(x_j-x_i)/(R2^{h_j})$,

$$
B/d=R2^{h_k}(y_k-\rho)+E/d.
$$

Outward 80-bit intervals show $|y_k-\rho|>2^{-64}$ in every case.
Since $|E/d|<2^{h_j}$, it follows that
$|B|/d>R2^{h_k-65}$. Complete modular scans at $2^{128}$ and $3^{39}$
find no zero, so $v_2(B)\le127$ and $v_3(B)\le38$. Therefore

$$
N(B/(gd))>\frac Rg\frac{2^{h_k-192}}{3^{38}}
\ge\frac{2^{208}}{3^{38}}>2^{147}.
$$

The scan covers all $5023\cdot189637=952546651$ presentations.
Dividing by $g$ cannot invalidate this conservative bound: its two- and
three-parts only improve the norm beyond division by $g$ itself.

For a low same-height pair $(t,s)$ at $t=i$ or $j$, write
$\Delta=n_t-n_s$. A bounded correction has value, up to a power of two,

$$
\frac Z{gd},\qquad Z=qB+pg2^{h_j-h_t}\Delta.
$$

The new coefficient gcd divides $p$ and is a two-prime unit. The real
estimate becomes $|Z|/d>R2^{h_k-66}$, since the correction is smaller
than $3g2^{h_j}$. Modular nonvanishing must be checked anew. For each
low pattern and each actual divisor $\gcd(a,b)$, form exact forbidden
targets for $B$. Odd $q$ is inverted modulo $2^{128}$; $q=\pm2$
requires divisibility before using modulus $2^{127}$. At three, invert
$q$ prime to three modulo $3^{39}$, and divide first for $q=\pm3$
before using $3^{38}$. This retains all signs and primitive divisors.

The 951,977,740 profile queries represent 66,245,513,936 bounded
presentations, with no zero at either prime. Hence

$$
N(Z/(gd))>2^{207}/3^{38}>2^{146}.
$$

## One low label and two high labels

For $h_i<60$, $400\le h_j<h_k$, put $a=h_j-h_i$, $c=h_k-h_i$.
The same determinant can be written

$$
B=(2^a-1)(n_k-n_i)-(2^c-1)(n_j-n_i).
$$

For each fixed low $i$, attach coordinates
$(D_j,N_j)=(2^{h_j-h_i}-1,n_j-n_i)$ to every high $j$.
Remove their common 3-adic content $3^{c_j}$. Use slope $N_j/D_j$
when $D_j$ is a unit; otherwise use $D_j/N_j\in3\mathbb Z_3$.
Different charts give unit determinant; in a common chart,

$$
v_3(B)=c_j+c_k+v_3(\text{slope}_k-\text{slope}_j).
$$

All contents are at most ten. Actual residues modulo $3^{39}$ therefore
retain 29 digits of slope. Noncolliding slopes bound $v_3(B)\le48$.
There are 352 different-height collision groups; replaying all 8,133
pairs in them modulo $3^{96}$ gives maximum valuation 41 and no unresolved
case. Equal-height high pairs are degenerate and use the pair bound.

Outward real intervals give minimum separation of high normalized states
$4,352,429,517,603,961,456\cdot2^{-80}>2^{-64}$. Since

$$
\rho=y_j+\frac{y_j-y_i}{2^a-1},\qquad a\ge341,
$$

the determinant estimate is $|B|/(gd)>2^{h_k-66}$, with
$g=2^{\gcd(a,c)}-1\le2^a-1$. The forward valuation bounds satisfy
$\min_{j\text{ high}}(h_j-v_{2,\max,j})=341$ and
$v_{2,\max,j}<h_j-59\le a$. In

$$
B=(n_j-n_k)+2^a[(2^{c-a}-1)n_i-2^{c-a}n_j+n_k],
$$

the second term has larger valuation, so $v_2(B)=v_2(n_j-n_k)$.
Applying the endpoint-$k$ bound gives

$$
N(B/(gd))>2^{275}/3^{48}>2^{198}.
$$

This covers 1,834,045,695,912 different-height high-pair triangles.
It does not bound their sums with a low pair or gaps between their norms.

## Complete phase pencils at the stated anchors

Apply [[theory/g0_cycles/L2309_phase_union_reduction/_index|L2309]] to
represent the whole phase pencil by at most two values per third label.
Use exact prime residues and outward dyadic norm intervals. Keep every
potentially overlapping interval active; a long interval cannot be
forgotten after its immediate neighbor. Every unresolved real or modular
cancellation must be refined, or the check fails.

For all 72 low anchors there are 21,743,352 union values, no zero, no
strict norm and no close distinct norms. Each anchor represents 111,457
phases and 21,236,459,495 phase/third-label presentations. Intermediate
and high third labels are included.

The 15 additional anchors, together with a repeated check at anchor zero,
have 848,753 interval candidates. Of these, 29 use a single third label
in disjoint phases. The signed equal-valuation pair-gap bound of L2309,
using the all-pair result proved above, removes 848,617. Full literal
integer replay settles the remaining 107 as exact norm equalities.
Every equality is also derived as a local affine identity, in 11 distinct
patterns including the $121$ alias. There are no strict-gap certificates.
This proves the per-phase assertion at the 87 distinct specified anchors.

## Evidence and limitations

Run the complete [[research/g0_cycles/dyadic_hole_lifting/unit_selection/sparse_sources/evidence/_index|shared evidence]].
It rebuilds the source, all-pair premise, real bounds, modular profiles,
projective refinements and all phase candidates in one invocation, and
propagates any failure under `python -O`. Deliberate machine-loop hits and
collisions are checked against direct Python arithmetic. These are author
cross-checks, not independent verification.

All states here belong to one proper rational source. Integrality would
enter a target proof only after selecting a nonzero actual integer value,
whose norm cannot be below one. The finite statements supply no such
uniform selection. The global bounded supplier, full original canonical
norm-gap supplier and pair-or-full-pencil supplier remain open.
