---
name: theory/models_computation/relational_induction/L8248_early_ternary_merger/_proof
desc: "A full-carry native merger gives a smaller original head at ternary depth nineteen inside a finite zero direction."
created: 2026-10-28T01:11:29Z
updated: 2026-10-28T01:11:29Z
---

# theory/models_computation/relational_induction/L8248_early_ternary_merger/_proof

***

Let n be a positive integer satisfying

    n=43675 modulo 65536,
    n=950376159 modulo 1162261467.

The second modulus is 3^19. Define

    h=(2^30*n+36529461)/3^19,
    P=OOEOOOOEOOOEEEOO,
    Q=OOOOEOEOOEOOOOOOOEOOOOOEOEOOEOEOOEEOOOEOEOEEEE.

The ternary congruence makes h integral. Since
0<36529461<3^19-2^30, every positive guarded n gives 0<h<n.
The binary congruence is exactly the native guard for P on n and
also exactly the native guard for Q on h, after its odd denominator
is inverted modulo the necessary power of two. Full affine composition
gives T_P(n)=T_Q(h). The evidence reconstructs both native residues
and compares both affine coefficients and constants from these words.

This is therefore a sound smaller-head clause on the whole displayed
CRT progression. Its least positive n is 11293482789531, and the
retained literal replay checks both trajectories for that source.

The first word is OOE V OO, where V=OOOOEOOOEEE. Also the
ternary class has v3(n)=7. Thus a finite ternary screen that has not
resolved this direction cannot infer persistent noncoverage at larger
depth or later endpoints. No general coverage assertion follows from
this single complete clause. Verification remains author-recorded.
