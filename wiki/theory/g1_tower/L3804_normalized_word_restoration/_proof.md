---
name: theory/g1_tower/L3804_normalized_word_restoration/_proof
desc: Complete normalized stretch membership has a finite exact test after arbitrary ternary bank factors are restored.
tags: []
sources: []
created: 2026-10-28T12:50:00Z
updated: 2026-10-28T12:50:00Z
---

# theory/g1_tower/L3804_normalized_word_restoration/_proof

***

## The shifted toll and a finite range

Use y=x+1. At an odd letter y transforms to 3y/2; at an even letter it
transforms to (y+1)/2. Starting after the initial odd run, let A_g be the
integer toll after g letters. Then

```text
A_0=0;
odd letter: A_(g+1)=3A_g;
even letter: A_(g+1)=A_g+2^g.
```

The first state 3^z m-1 is even and positive, so A_1=1. Induction gives
A_g<=3^(g-1): the odd update preserves the bound, and for g>=1 the even
update obeys 3^(g-1)+2^g<=3^g. The last letter is even, hence

```text
2^(G-1) <= A_G <= 3^(G-1).                              (2)
```

The terminal shifted state is y=2^d_prime 3^v_prime m_prime. The complete
stretch equation is

```text
2^(G+d_prime) 3^v_prime m_prime = 3^(z+o)m+A_G.
```

Thus normalization gives the conditions in the statement, including
A_G=3^v_prime C. Write ell=floor(log_3 C). Since C>=3^ell, (2) gives
v_prime+ell<=G-1. Also G<=K-1 and z=D+v_prime-o. Consequently

```text
v_prime <= K-2-ell,
1 <= z <= D+K-2-ell.                                   (3)
```

For each integer z in (3), simulate the unique positive shortcut orbit
from 3^z m-1 through at most K-1 letters. At each possible end require the
last letter even, output odd, the exact terminal valuations and outside
bank, and all three exponent/toll equalities in the statement. Necessity
has been proved. For sufficiency take any d in [1,z], put v=z-d, and start
at the positive odd integer 2^d 3^v m-1. Its initial odd run has exactly d
letters and lands at 3^z m-1. An accepted simulation supplies the requested
complete stretch. Therefore no unbounded ternary search is omitted.

After the terminal odd run the state is 3^z_prime m_prime-1. The segment
between post-run states has G+d_prime=K total letters and
`o+d_prime=D+z_prime-z` odd letters. Equal intermediate states concatenate
on one deterministic ordinary integer history. A closed transition cycle
would be an actual positive shortcut cycle.

For a minimum depth f the test uses z>=f, d_prime>=f and G<=K-f.
For an unmerged pd edge one may impose its additional bound 5G<=3K-1.
That extra condition is not valid for every merged edge and is not part of
the general membership equivalence.

## Scope and controls

The three retained generalized floor cycles each have an edge with no
accepted transition. For the seven-edge cycle the counts are
[0,0,0,0,0,8,0]. However the first edge (D,K)=(328,275) shared by the two
larger cycles does admit z=197,198,199,200, each with z_prime=14,
d_prime=12 and v_prime=2. A raw-bank-only test misses these realizations.
The finite regular, burst and two-even-letter controls retain all their
original transitions. The seed-seven edges (D,K,C)=(3,2,1),(2,7,65) and
the unit-cycle edge (1,2,1) remain admitted.

This is an additional actual-word condition. It is not silently inserted
into L3797's generalized path statement. Rejection of these three cycles
therefore does not refute L3797 and proves no loss estimate for all accepted
word paths. The use of y=x+1 and positive tolls belongs to the positive
ternary map; signed or multiplier-five analogues require their own chart
and equations.


**Verification scope.** Author-recorded proof. The [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/evidence/_index|shared exact finite evidence]] checks the stated controls; it does not confer an independent tier.
