---
name: theory/g0_cycles/L2131_nonnegative_carry_sufficiency/_refutation
desc: "A complete 4-by-4-by-3 residue calculation isolates the sole integral target and its six negative carries."
tags: []
sources: []
created: 2026-10-27T03:11:31Z
updated: 2026-10-27T03:11:31Z
---

# theory/g0_cycles/L2131_nonnegative_carry_sufficiency/_refutation

***

Take d=5063 and the word

```text
w=(1,1,1,1,1,5,1,1,1,3,1,1,2,4).
```

Its ordinary cycle values, in order, are

```text
6137,11737,20137,32737,51637,79987,7657,
14017,23557,37867,14833,24781,39703,31043.
```

Direct substitution gives every transition and closure. All values
are distinct, positive and odd, so the primitive period is 14.
Here t=7,a=12,D=1909=83*23 and d=83*61. The normalized data are

```text
h=(-1,-1,-1,1,1,1,-2),
alpha=(1,1,2,1,1,3,3), H=(1,1,1,1,1,1,2),
S=(26291,47031,78141,62403,101199,159393,61671),
U=(-1743,-83,2407,3071,2075,581,-415),
B=(14017,23557,40274,32737,51637,79987,31043),
c=(729,486,324,432,288,192,512).
```

Since gcd(d,D)=83, target integrality is exactly 23 dividing N(q).
Admissibility says that (q_0,q_1,q_2) and (q_3,q_4,q_5) are
nondecreasing binary triples; q_6 may be 0,1,2. The other edge
inequalities are automatic. There are exactly 4*4*3=48 lifts.

The following table gives each block's contribution to N modulo 23.

| binary triple | first block | second block |
|---|---:|---:|
| 000 | 21 | 15 |
| 001 | 0 | 0 |
| 011 | 3 | 12 |
| 111 | 19 | 7 |

The last contribution is 6,12,1 for q_6=0,1,2 respectively.
The only sum of one entry from each column and one last contribution
that vanishes modulo 23 is 19+15+12. Thus the unique integral lift is

```text
q=(1,1,1,0,0,0,1), N(q)=5014=23*218,
v=(1,1,1,1,1,4,3),
y=(6649,12505,21289,34465,54229,83875,16043),
R=(13298,25010,42578,34465,54229,83875,32086),
k=(719,-1453,-2304,-1728,-2592,-3888,-1043).
```

The displayed y is an ordinary positive literal forcing-d cycle.
Every R lies strictly between zero and its S. Six carries are
negative. There is no other integral lift to choose, so the
nonnegative-carry conclusion is false. Changing the cut only
rotates the complete lift set and cannot remove the obstruction.

For the complete local and cyclic error formulas one obtains

```text
E=(-5063,-249,0,0,0,3320,8881),
sum_i c_i E_i=1372571=1909*719.
```

The full signed-carry formulation therefore succeeds on this same
example. The retained executable evidence checks both the 48 lifts
and every ordinary vertex of the strip return graph independently.
The latter has just one fixed state, R_0=13298.

One also has

```text
2R-S=(305,2989,7015,6527,7259,8357,2501)>0.
```

Thus any nonzero nonnegative weighted sum of phase values is larger
on this target than on the source's half-weight average S/2.
This comparison concerns a normalized flow relaxation, not another
literal target. It supplies the explicit cost comparison used in the
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/flow_rounding|flow-rounding analysis]].
