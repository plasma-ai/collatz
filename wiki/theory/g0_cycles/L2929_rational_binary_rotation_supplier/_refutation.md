---
name: theory/g0_cycles/L2929_rational_binary_rotation_supplier/_refutation
desc: "The complete binary failure, its integer-lift separation, and a one-rotation repair."
tags: []
sources: []
created: 2026-10-27T12:03:02Z
updated: 2026-10-27T12:03:02Z
---

# theory/g0_cycles/L2929_rational_binary_rotation_supplier/_refutation

***

Let w be the concatenation of (1^s,2,2) for

    s=(0,1,0,2,1,2,1,2,2,2,2,2,1,2,2,1,1).

The exact input and the repair are retained in `evidence/assets/guard.json`.
Composing the literal branches gives

    K=58, A=92,
    rho=138009640053363185133664851703,
    Delta=241631459895276264674893207,
    g=gcd(rho,Delta)=2435041=7*541*643,
    q=Delta/g=99230961571191723127.

The word is primitive. Its full rational cycle has exact prescribed
valuations, and its minimum lies strictly between 153 and 154.
These properties are checked at every phase with exact arithmetic.

At macro i let A_before_i and K_after_i denote the actual source
prefix exponent total and suffix odd length. Define

    w_i=2^(A_before_i+s_i+1)*3^K_after_i,
    W=sum_i w_i=(rho+Delta)/7.

The source macro numerator is 3^(s+2)-2^(s+1); the first target
has numerator 3^(s+2)-2^(s+2). The second adds 3*2^(s+1).
Therefore a choice set J has target numerator

    rho_J=rho-W+3*sum_(i in J)w_i.                  (1)

Both words have conductor Delta. Its reduced target denominator
divides q exactly when g divides rho_J, or equivalently

    3*sum_(i in J)w_i-W = k*g                      (2)

for an integer k. This retains every prime power in g.

The evidence enumerates all 2^17 choices by an exact Gray traversal,
updating the integer on the left of (2), and independently computes
the cyclic residue recurrence. There are 125660 distinct residues
of 3*sum_J w_i modulo g, and none is W modulo g. The least distance
of the left side of (2) to a multiple of g is six. For example the
indicator vector

    (0,0,1,1,0,0,1,0,1,1,0,0,0,1,1,0,0)

gives

    3*sum_J w_i-W = 3028463121118177700728*g+6.

Thus the failure persists when the integer lift and its finite bounds
are retained, not only when its residues are counted. There is no
rounding of this particular near hit to an exact target. This is a
complete finite refutation of the stated universal supplier.

## The larger dictionary repairs the witness

For a one-block target write (1^j,3,1^(s+1-j)). Use

    j=(1,1,0,3,1,3,2,2,2,3,3,2,2,2,2,1,0).

Every j except the last is one of s+1,s. At the final s=1 macro,
j=0 adds the word (3,1,1). The closed target has

    gcd(rho_target,Delta)=2435041,
    den(target)=99230961571191723127,
    min(target)=11313470243492235412649/99230961571191723127.

It is primitive, positive and has seventeen exponents above one,
where the source has thirty-four. Every target row and its exact
valuation are checked. Thus this counterexample rejects the binary
dictionary, not all one-block rotations or arbitrary support.

## Integer height and interval test

Clearing the source denominator gives the ordinary 3x+c cycle
X_i=q*x_i, c=q. At macro boundaries put v_i=(X_i+c)/2. A selected
ordinary target has Z_i=6r_i-c, and the exact rows are

    2^(s_i+4)*v_(i+1)=3^(s_i+2)*v_i+7c*2^s_i,
    2^(s_i+4)*r_(i+1)=3^(s_i+2)*r_i+c*3^(s_i+1-j_i)*2^j_i.

For a closed binary target, positivity of the cyclic affine kernel
forces 2v_i/7<=r_i<=3v_i/7. With the one additional rotation the
upper bound becomes 9v_i/14. These bounds and the exact prefix
congruences give the finite interval calculation on the research page.
Six binary integer starts remain after sixteen macros; all disappear
at the seventeenth. The enlarged dictionary has one surviving start,

    r_0=10556393010002487179298,

and it returns exactly to itself. Its word is the displayed repair.
This computation retains actual ordinary states and all intermediate
size bounds, but the forcing is c=q, not one. Dividing by c returns
the nonordinary rational source. It cannot refute an integer-only
unit-forcing construction.

The retained native 3x-1 and 5x+1 cycles and negative 3x+1 cycles
are reconstructed with their own signs and multipliers. No assertion
excludes them. The missing feature of this positive rational source
is precisely full unit-forcing integrality.
