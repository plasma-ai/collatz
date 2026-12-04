---
name: theory/models_computation/L9717_isolated_expansion_peak_descent/_proof
title: "Boundary descent on an isolated-expansion alphabet"
desc: "Fresh states on A=P^2Q,B=PQ give an exact entry criterion and gate-free descent at expanding runs of length at least fifty-seven."
tags: []
sources: []
created: 2026-10-29T07:50:00Z
updated: 2026-10-29T07:50:00Z
---

# Boundary descent on an isolated-expansion alphabet

***

## Closure and conventions


An exponent word w has return F_w(x)=(3^n x+N_w)/2^E, with
N_w=sum_{j=0}^{n-1}3^(n-1-j)2^(a_1+...+a_j). Concatenation is in
application order. The complete maximum includes every production 3x+1.
Write P=12122, Q=1212122 and T(x)=(16x-4)/3.

For a two-state system with states H and G, use rows

| State | Source | Target | State |
|---|---|---|---|
| H | A | U | H |
| H | B | E | G |
| G | A | R | H |
| G | B | V | G |

Each row means F_target H_in=H_out F_source. The state after A is H
and after B is G, so every mixed cyclic A/B word has a closed route.
Every row below preserves both odd count and exponent sum. Thus the
whole target has the original full conductor D=2^E-3^n.

The displayed states have coefficients in Z[1/6]. At an integral source
cut the target denominator divides a power of six, while target closure
makes it divide D, coprime to six. Hence the target cut is integral.
Every target intermediate label is integral by forward dyadic and
backward triadic denominator divisibility. The cyclic equations force
all labels odd and every prescribed valuation exact. Positive states
and positive words give positivity. The unchanged E<2n excludes a
terminal target. This is the ordinary-source use; a rational fixture
does not replace it. The argument uses only the displayed identities and ordinary-source closure.

## Exact entry and full-height bounds


Set A=P^2Q and B=PQ, of types (17,27) and (12,19). Put

    c=595002959/5077565,
    a=129140163/134217728,
    b=531441/524288,
    L=16628004660076039,
    d=15617223649253376=2^11*3^27,
    H(x)=(L*x+37416555208575395)/d,
    G(x)=(L*x+20227532542445987)/d,
    U=12212121221212212,
    E=121121212132,
    R=12311212121212212,
    V=121221212212.

The four rows above hold with these words; the types agree row by
row. Both states are positive on x>c. A contracts toward c; B expands
with a negative fixed point. Every positive mixed source cut exceeds
c, and every source A/B production is bounded by, and attains,
T of that letter's ending cut. This follows by expanding its seventeen
or twelve productions and comparing slopes and values at c.
Thus M=T(X), with X the largest macro cut, following B and preceding A.

For an affine input, generate each target production by the same
recurrence as above. The non-entry productions are those of

    R at G(X), U at H(F_A(X)), V at G(F_B^-1(X)).

Every one is strictly below T(X) for X>c. Precisely, for each line
pX+q one has p<16/3 and

    (q+4/3)/(16/3-p) <= c.

The largest thresholds for the three word groups are, respectively,

    105355367503085987/1632169057952249,
    595002959/5077565,
    10466767761662627/941371945334009.

Only the middle threshold equals c. This proves the strict half-line
bound without any empirical lower bound for a hypothetical cycle.
The native maximum-cut cylinder also gives
X=586557307 modulo 805306368, from the outgoing A word and incoming
exponent 2; it was checked but is unnecessary for this height proof.

The penultimate production of E at H(z) is its exact maximum for z>c:

    B1(z)=(16628004660076039*z+68105205899674019)
          /1444408272617472
         =2*T(G(F_B(z))).

Let Z be the greatest B-run entrance. All other target productions are
strictly below M. Consequently this supplier descends if and only if
B1(Z)<T(X). It has no conductor gate.

If the B-run at a greatest entrance has length at least 57, all target
productions satisfy

    M' <= T(c)+kappa*(M-T(c)) < M,
    kappa=16628004660076039/16677181699666569 < 1.

To check the only extra word group, expand E at
H(F_B^-57(X)); every resulting line has value at c at most T(c)
and slope at most (16/3)*kappa. The same bound holds for the three
non-entry word groups. Longer B-runs have smaller entry cuts for a
given ending cut, so monotonicity proves the infinite family. A run
at the largest entrance is enough to bound every other entry; requiring
all B-runs at least 57 is a convenient sufficient grammar.

The rational fixture B^57 A B^58 A^40 has type (2077,3292), positive
native target closure and strict complete-height decrease. Its A-run
gcd is one, with an odd run, and its B-run gcd is one. Every old Q
is isolated. It therefore tests a genuine complement to the common
Q-run splitting and the even-A-run pairing grammars. It is not an
ordinary countercycle. On a hypothetical ordinary source of this
shape, the same exact identities recover an ordinary target.



## Evidence and scope

[[research/models_computation/native_offset_descent/closed_decoders/ordinary_constructors/peak_profiles/evidence/_index|The executable certificate]] checks the fixed
affine identities, every displayed production comparison and the named
fixtures. The claim is author-recorded. Universal ordinary coverage and
L526 remain open.
