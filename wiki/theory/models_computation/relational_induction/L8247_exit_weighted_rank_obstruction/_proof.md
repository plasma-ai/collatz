---
name: theory/models_computation/relational_induction/L8247_exit_weighted_rank_obstruction/_proof
desc: "Two native affine pair returns exclude every fixed rank t*2^(a*v2(t))*3^(b*v3(t)) on their full positive guards."
created: 2026-10-28T01:11:29Z
updated: 2026-10-28T01:11:29Z
---

# theory/models_computation/relational_induction/L8247_exit_weighted_rank_obstruction/_proof

***

Let J(t) denote the assertion that 9t-5 and 27t-10 co-orbit under
the shortcut 3x+1 map. For positive integer t both entries are positive.
Direct native word calculation gives two sufficient reductions:

    J(8u) follows from J(9u), u>=1,
       source OOE, companion EOO;
    J(256u+180) follows from J(243u+171), u>=0,
       source OOOOEEOE, companion EOEOOEOO.         (1)

For example, the first source starts at 72u-5 and ends at 81u-5;
its companion starts at 216u-10 and ends at 243u-10. The second
source starts at 2304u+1615 and ends at 2187u+1534; the companion
starts at 6912u+4850 and ends at 6561u+4607. Reconstructing their
native residues shows that the displayed words require no additional
guard on u. This checks full carries as well as coefficients.

The second parameter decreases by 13u+9. The first increases by a
factor 9/8, although any consecutive run of it terminates because v2(t)
decreases by three. This local run fact is not a global rank.

Suppose fixed real a,b make

    mu(t)=t*2^(a*v2(t))*3^(b*v3(t))

strictly decrease under both parameter transitions in (1), for every
allowed u. For the second transition put t=256u+180 and
t'=243u+171. Always v2(t)=2 and v3(t')=2.

First choose u so that v2(t') grows without bound while v3(t)=0.
These conditions are compatible by CRT: the arbitrary binary condition
on 243u+171 and a choice u=1 modulo 3 are independent. Choose
positive representatives tending to infinity. The ordinary ratio t'/t
tends to 243/256, while the ternary rank ratio is fixed. If a>0
the binary factor grows without bound, contradicting descent. Therefore
a<=0.

Next choose u even and v3(t) growing without bound. CRT again permits
this, and u even makes t' odd. The binary rank ratio is now fixed,
while v3(t')=2. If b<0, the ternary rank ratio grows without bound,
again contradicting descent. Hence b>=0.

Apply the first transition to u relatively prime to 6. Its rank ratio is

    mu(9u)/mu(8u)=(9/8)*2^(-3a)*3^(2b)>=9/8.

This contradicts strict decrease. No such fixed real pair a,b exists.
The proof excludes exactly this rank family on both full guards. It
does not exclude a state-dependent or piecewise rank, a restriction to
smaller reachable guards, or a different collection of pair relations.

Two concrete checks are useful: 2484 maps to 2358 under the second
parameter return and raises the 3-free part from 92 to 262; 1972 maps
to 1872 and raises t*2^v2(t) from 7888 to 29952. These examples
illustrate the obstruction but are not its universal proof.

The validity of the word reductions does not prove J for every t.
The author evidence also retains a control: for 3x-1, at t=1 the
analogous entries 4 and 17 reach disjoint cycles. No generic cyclic
proof principle is being used to conclude the missing helper theorem.
