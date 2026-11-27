---
name: theory/models_computation/recursive_capture/L5860_unbounded_trit_supplier/_proof
desc: "Exact author argument and scope for L5860."
tags: []
sources: []
created: 2026-10-28T08:30:00Z
updated: 2026-10-28T08:30:00Z
---

# theory/models_computation/recursive_capture/L5860_unbounded_trit_supplier/_proof

***

This is an unbounded-depth guarded supplier. It is an unconditional family of
literal certificates, not a theorem that an arbitrary original enters one.

### Construction for arbitrary E

Fix E>=3 and start an auxiliary inverse calculation at 7. Take exactly E
inverse divisions by 3. Whenever the current integer is 1 mod 3 first take P;
then take U at residue 0 or V at residue 2. A P step changes residue 1 to 0, so
at most one P is used per division. Let the resulting word be G_E and write

    G_E(x)=(2^e x+c)/3^E.

All its guards hold on the entire cylinder x=7 mod 3^E. Its length is at most 2E
and e<=4E. Choose s>=1 with

    2^(e+s) < 3^(E+s).

One may take s<=5E, since 2^(9E)<3^(6E). The actual V^s guard is

    x = a_E mod 3^(E+s),
    a_E = -(c+3^E) * (2^e)^(-1) mod 3^(E+s).        (2)

It reduces to x=7 mod 3^E. On this guard the complete inverse word G_E V^s
ends at

    m = [2^(e+s)x + 2^s(c+3^E)-3^(E+s)] / 3^(E+s). (3)

The endpoint is an actual nonnegative integer. For any inverse word in the
coordinate x+1, its affine form is lambda(x+1)-D with D>=0: P,U,V have
nonpositive offsets in that coordinate. Therefore a total slope lambda<1
forces m<x for every positive guarded x. No convergence oracle, density
argument or rational endpoint is involved. The word has at most 7E letters
and at most 6E inverse divisions. This proves a contracting inverse cylinder
inside every depth-E reverse-minimum cylinder, with unbounded E allowed.

At E=3 the construction gives exactly the PUPUU V^9 supplier. The
argument genuinely removes its fixed-depth restriction; it does not assert
that the union of these cylinders contains every x=7 mod 27. The reference 7
itself cannot belong to any paying cylinder, by its completed smaller orbits.

### Nested powers and the binary hole

For h odd put n_h=8^(2^h)-3=64^(2^(h-1))-3. Modulo 3^F, h modulo
2*3^(F-3) parametrizes n_h=7 mod 27 bijectively, for F>=3. An elementary
proof lifts one trit at a time: increasing h by 2*3^t changes n_h by a number
of exact 3-adic valuation t+3. This follows from the binomial valuations
v3(4^(3^t)-1)=t+1 and v3(64^(3^t)-1)=t+2; the three next lifts have three
distinct next trits.

Consequently (2) has an explicitly computable odd h class. CRT intersects it
with h=1 mod 16384, preserving the known binary hole. Every h in the resulting
arithmetic progression gives the same literal inverse certificate for its own
unchanged positive n_h. This is a symbolic proof about finite integers; it does
not materialize their astronomical forward orbits.

For E=32, the computed data are

    G_32 = PUPUUUUVVVPUPUPUVUVUPUVVPUVPUUUPUVUUUVVUPU,
    e=73, s=39, F=71,
    a_E=5892250912559856015180758108931670,
    3^F=7509466514979724803946715958257547,
    h=3690067633884387947053027821439631361
        mod 4556855532645474488439370157781172224.

The complete word has 81 letters,112 binary factors and 71 ternary divisions.
Its endpoint formula is

    m = [2^112 n - 4451282779052623612273104946505611] / 3^71 < n.

It lies inside n=7 mod 3^32 and h=1 mod 16384. This h is a NEW explicit guarded
original, not the previously retained h=696308463521251329. The latter is
still unresolved by these suppliers.

`deep_guard_supplier.py` tests E=3,5,9,13,20,23,27,32,48,64, including full
integer inverse replays, affine identities, unique trit lifts and three h
representatives of each resulting progression. The displayed formulas and
linear word-length bound, rather than this finite list, prove arbitrary E.

### Delayed stems retain their earlier original

Use the same construction from reference 207 at E>=5 and choose s so the final
slope is <1/2; s<=5E+2 suffices. Its new residue is 207 mod 243. For every r>=1,
choose the exact q progression modulo 3^(E+s) making x=8^r q-3 satisfy that
residue and the full V guard. Put R=8^r q and

    N=(64R-237)/81,       x=R-3.

The literal stem oouu sends N to x because R=210 mod 243. The inverse word
ends at m<x/2, whereas N=(64x-45)/81>x/2 for these positive guarded inputs.
Thus m<N, with N kept as the original throughout. There is no reset to x as
a new induction threshold. `delayed_deep_guard.py` replays 50 exact instances
at E=5,8,16,32,64 and r=1,2,7,32,64, with two q representatives per pair.
The proof applies to arbitrary E,r on the stated guard.
