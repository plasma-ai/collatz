---
name: theory/g2_divergence/L4978_p5_normalized_carry_decoder/_proof
title: "The predecessor lattice and exact complete-carry decoding - proof"
desc: |
  The predecessor lattice and exact complete-carry decoding.
tags: []
sources: []
created: 2026-10-27T23:40:00Z
updated: 2026-10-27T23:40:00Z
---

# The predecessor lattice and exact complete-carry decoding - proof

***

This proves [[theory/g2_divergence/L4978_p5_normalized_carry_decoder/_index|L4978 at its stated scope]].

Use the original complete starred sets of L4971 at b>=12. In the coordinate
z=x+1, put D={z>=4:v2(z) in {2,3}}, X=2^b and
f_d(z)=(3^d z+2^d)/2^(d+1). The future first crosses binary cost b+1
and ends in D. The backward word first crosses odd cost
K_b=min{k:3^k>2X}, with a positive oldest endpoint of exact depth two or
three. Terminal two is owned only when its oldest endpoint is not divisible
by three. F_b* restricts the source to [17X/16,31X/16]; P_b* restricts its
oldest endpoint to the common interval of its complete depth counts.
These are literal integer sets, with all real and endpoint guards.

For labels b_j=floor(12(3/2)^(j-1)), 1<=j<=J, put B=b_J,
N_i=|F_(b_i)* intersect P_(b_i)*|,
e_i(m)=#{(a,p) in F_(b_i)* x P_(b_i)*:4m divides a-p},
O_i(m)=e_i(m)-N_i, Psi(m)=sum_(i!=j)e_i(m)e_j(m), and
D_J=sum_(i!=j)N_i N_j. A path starts at m_0=4 with
m_(s+1)=q_s m_s, q_s in {9,27}. Define

```text
delta_s=Psi(m_(s+1))-Psi(m_s)/q_s,
w_s=m_(s+1)/m_T,
E_T=sum_s w_s[delta_s]_+.
```

**Author-recorded.** A legal P5 block whose source and target are both in D has
target z=32 modulo 36. Indeed

```text
f_2(z)+4 = 9(z+4)/8,
f_3(z)+4 = 9(3z+8)/16.
```

The indicated quotients are integers at the respective source depths. The
target is divisible by four, so its value plus four is divisible by 36.
Every member of the original P_b*, including its possible terminal twins
before canonical ownership is applied, therefore lies on this lattice.

Put Fbar_b=F_b* intersect {z=32 mod36}, and, on this lattice, put

```text
u=(z+4)/36.
Forward:  h_2(u)=9u/8,        h_3(u)=(27u-1)/16.
Inverse:  H_2(u)=8u/9,        H_3(u)=(16u+1)/27.       (N1)
```

The forward integer guards are u=0 mod8 for letter two and u=3 mod16 for
letter three. Their legality follows directly from z=36u-4 and the
original depth guards. This is a coordinate change of ordinary integers,
not a replacement by word multiplicity or a reset of the selected phase.

Let ebar_i(m) use Fbar instead of F*, and write r_i=e_i-ebar_i. The zero
counts are unchanged: Nbar_i=N_i. At a modulus 4m=16*3^ell with ell>=2,
every surviving edge already satisfies a=p mod9. Since p=32 mod36 and
a is divisible by four, a also lies on the predecessor lattice. Consequently

```text
r_i(m)=0 for every ell>=2.                           (N2)
```

Thus the first q=9 or 27 refinement enforces this restriction completely.
At ell=0 the exact pair identity, including its mixed terms, is

```text
Psi = Psibar + 2 sum_(i!=j) ebar_i r_j
                  + sum_(i!=j) r_i r_j.              (N3)
```

For any allowed path with at least one step, every defect after the first
is identical in the two counts. At the first step,

```text
delta_0 = deltabar_0 - (Psi(m_0)-Psibar(m_0))/q_0.
```

The positive-part function is increasing and 1-Lipschitz. Therefore

```text
0 <= Ebar_T-E_T
  <= (m_0/m_T)(Psi(m_0)-Psibar(m_0)).                 (N4)
```

The right side is at most the full original damped initial mass. At the
L4967 endpoint it is O(J_labels^2 2^(-B/180)). In particular E=o(J_labels^2)
and Ebar=o(J_labels^2) are equivalent at that endpoint. This comparison
uses the whole signed pair defect. It does not drop any cross term or A0.
It is already valid at the prescribed short endpoint, without the later
post-resolution extension used in the path argument.

Restriction of the sets does **not** monotonically reduce the positive
error. In the five retained bands and the path ell=0,2,...,12, the exact
values are E=0 and Ebar=502020848/59049. Their difference is below the
bound 43711366192/531441 from (N4). This example is far short of the
consumer endpoint; it prevents an invalid inference from ebar<=e.

For ell>=2, the original selected condition transforms exactly into

```text
16*3^ell divides a-p
  iff 4*3^(ell-2) divides u_a-u_p,
a-p=36(u_a-u_p).                                    (N5)
```

The retained native nonzero edge stays present:

```text
a=1496361244528650920, p=2286524905468081880,
u_a=41565590125795859, u_p=63514580707446719,
4*3^7 divides u_a-u_p.
```

The restriction alone is therefore an exact simplification of initial
bookkeeping, not a new asymptotic density gain. It was already implicit in
the first ternary refinement.

## One oldest grid point per full type

For a backward word w with A twos and B threes, let J=3A+4B and K=2A+3B.
The inverse map in (N1) is

```text
u_old=(2^J u+D_w)/3^K,
D_(w2)=8D_w,
D_(w3)=16D_w+3^K,                                  (N6)
```

where the K on the right is the prefix odd cost. With C_w the original
deposit, the exact relation is

```text
36D_w=4*3^K-4*2^J-C_w.                             (N7)
```

All D_w are nonnegative integers, and

```text
0 <= D_w/3^K < 1/11.
```

For the fixed type the extrema are at 3^B2^A and 2^A3^B:

```text
Dmin/3^K = (8/9)^A (1-(16/27)^B)/11,
Dmax/3^K =             (1-(16/27)^B)/11.             (N8)
```

These follow either from (N7) and the original extrema or by composing
the two positive contractions in (N1). The finite-word inequality is
strict even at A=0, since (16/27)^B is positive.

An original oldest endpoint has z_old divisible by four. Thus its u_old
lies on (1/9)Z, not necessarily Z. This distinction is essential: requiring
an integer u_old would silently delete original past histories. The whole
carry interval is shorter than the grid spacing, since 1/11<1/9.
For a fixed ordinary u and complete type there is at most one candidate:

```text
v = ceil(2^J u / 3^(K-2)),
z_old = 4(v-1),
Dtarget = 3^(K-2)v-2^J u.                           (N9)
```

It is retained only when Dmin<=Dtarget<=Dmax and all the original real,
depth, canonical-last-letter and first-crossing guards hold. An exact
integer grid point at the lower endpoint is covered by the ceiling as
well: the next grid point is too far away.

The real carry set alone supplies no additional real porosity. The two
inverse images of I=[0,1/11] are

```text
H_2(I)=[0,8/99],  H_3(I)=[1/27,1/11].
```

They overlap and cover I. For any point of I, choose successively a
preimage in I. Replacing the remaining preimage by zero makes an error
at most (8/9)^n/11 after n letters. Hence the finite normalized deposits
are dense in I when all types are allowed. This elementary assertion is
about the real support of all words, not an invariant measure theorem or
a uniform assertion about every fixed type.

## Exact carry membership, without enumerating word orders

**Author-recorded.** The target in (N9), together with A,B, determines at most
one complete word. Read the word from its oldest end, namely the last
letter of its backward order:

```text
last=2: A>0 and Dtarget=0 mod8; replace Dtarget by Dtarget/8.
last=3: B>0 and Dtarget=3^(K-3) mod16;
        replace Dtarget by (Dtarget-3^(K-3))/16.
```

Subtract that letter's counts at each step. The first guard is even and
the second is odd, so they are disjoint. Reject a negative residual or
one outside its remaining full-type interval; finish only at A=B=0,D=0.
Induction on A+B proves that acceptance is equivalent to membership in
the actual complete carry set. A successful parse reconstructs the word
uniquely. This is an exact integer decoding, not a finite-state reduction:
K and the integer powers grow with the original band.

After decoding, test the original last-letter cost
K-last<K_b<=K, z_old>=4, v2(z_old) in {2,3}, canonical ownership, and
the original common oldest interval. The relation (N7) then gives the
original whole affine equation. Its integral endpoint implies the
intermediate inverse congruences in order, by reducing modulo each
successive power of three. Positivity of the oldest endpoint and the
positive growing forward blocks keep every intermediate point positive;
each integral inverse block has the indicated exact binary depth. Thus
the accepted histories are precisely the original complete starred pasts.
No independent-residue assumption appears.

This is a valid new expression for the selected arithmetic supplier:
sum the complete decoder acceptance over the actual Fbar_b and the original
complete types. It equals N_b, with at most one accepted canonical history
per integer. The uniform bound for the resulting zero pairs is still
**open**, not established by the uniqueness assertion.

For 3x-1 the positive fixed anchor z=4 becomes zero in the corresponding
normalized coordinate and survives. For qx+c, the ordinary coordinate
v=((q^2-8)x+c(q+2))/(4q^2) is integral after a legal P5 block and has
branches q^2 v/8 and (q^3 v-c)/16. The legal quinary blocks z=28->88
and z=280->2188 give endpoints v=5 and v=124. No quinary exclusion is
inferred. In the ternary coordinate a depth-one inverse is
u_old=(4/3)u-1/18, so the integer P5 lattice does not supply a general-H2
bridge. The pd excursion z=4090->4370 has coordinates 2047/18 and 243/2.


**Verification record.** Author-recorded. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/selected_zero/band_selection/complete_prefix/type_transfer/zero_fibre/evidence/_index|The shared
finite checks]] cover the declared instances; no independent assessment is claimed.
