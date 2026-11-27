---
name: theory/g0_cycles/L2454_contextual_long_return_descent/_proof
desc: "An unbounded compatible row family, exact three-block cyclic memory and a complete boundary-aware exit potential."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/g0_cycles/L2454_contextual_long_return_descent/_proof

Write P=110, Q=11010 and O=1 as shortcut bits. A word has A bits,
K ones, conductor Delta=2^A-3^K and affine map
f_w(x)=(3^K x+N(w))/2^A. The numerator recurrence is
N -> 3^e N+e 2^i when bit e is appended at position i. An exit
is a cyclic pair 10.

## Complete normal rows

Use sigma_s(x)=(583x+c)/3^d for s=(d,c). The boundary states are

    a=(4,299), b=(5,137), c=(5,458), d=(5,485),
    e=(6,-28), f=(6,218), g=(6,242), z=(6,-511).

The complete P/Q rows and their exit potentials are

| State | P target, next | P potential | Q target, next | Q potential |
| --- | --- | --- | --- | --- |
| a | 000, e | 0 | 00011, b | 0 |
| b | 010, e | -1 | 01011, b | 0 |
| c | 100, g | 0 | 10010, f | 0 |
| d | 011, d | 0 | 01100, f | 0 |
| e | 101, g | -1 | 10110, f | -1 |
| f | 111, c | 0 | 11111, a | 0 |
| g | 111, d | 0 | 11100, f | 0 |
| z | 011, e | -1 | 01111, b | 0 |

Every row satisfies sigma_next f_source=f_target sigma_s. The
forced one-bit formula is

    f_bit=(e_bit+c) mod2,
    d'=d+e_bit-f_bit,
    c'=(3^e_bit c-583e_bit+3^d' f_bit)/2.

All displayed states have integral c and nonnegative d. The evidence
checks both affine coefficients and positive ordinary realizations of
every row; it retains all original and inserted vertices.

## Every long return, without a length cutoff

An R_j row is allowed from a,b,f,z, and ends at z for every j>=3.
Let q_s be the Q output in the normal table. Its complete output is

    q_s 0 h_s 110 101 T_j,

where h_f=011, h_a=h_b=h_z=111, and

    T_3=11000,
    T_4=110 01010,
    T_j=110 010 (110)^(j-5) 11010,       j>=5.       (1)

Here spaces only separate the proved pieces. The compatible states
after QO are u=(6,-86) from a,b,z and v=(5,157) from f. They obey

    u --P/111--> h1=(5,116),
    v --P/011--> h1,
    h1 --P/110--> h2=(5,-82),
    h2 --P/101--> h3=(5,-244),
    h3 --P/110--> h4=(5,-487),
    h4 --P/010--> h5=(6,-730),
    h5 --P/110--> h5.

Finally h3 --Q/11000--> z, h4 --Q/01010--> z and
h5 --Q/11010--> z. These identities prove (1) for every j,
including arbitrarily long successive returns of different lengths.
Every R_j row has potential

    -1_[s in {b,z}] -1_[j>=4].                    (2)

## Complete cyclic coverage

P never ends at an allowed R entry. Every Q does, and every R ends
at z, which is allowed. Thus the entire state graph has exactly the
grammar in the statement: an R cannot follow P. There is no further
restriction on normal P/Q continuations after a return.

The state after an allowed context of three macros is independent of
the initial allowed state. Replacing every R_j by the letter R, the
complete table is

| Context | State | Context | State | Context | State |
| --- | --- | --- | --- | --- | --- |
| PPP | d | PPQ | f | PQP | c |
| PQQ | a | PQR | z | QPP | g |
| QPQ | f | QQP | e | QQQ | b |
| QQR | z | QRP | e | QRQ | b |
| QRR | z | RPP | g | RPQ | f |
| RQP | e | RQQ | b | RQR | z |
| RRP | e | RRQ | b | RRR | z |

The other six contexts contain PR and are forbidden. Each normal
row carries the state of the preceding three macros to the state of
the new three-macro context; every R_j has the same boundary effect.
The evidence checks all allowed four-macro contexts. Assign these
states on the source circle, using cyclic predecessors even when the
presentation has fewer than three macros. This closes after one
original source turn, with no repetition of the ranked source.

For the atomic formulation, mark Q O P^j Q around every O. The two
preceding Q blocks ensure that these marked intervals are disjoint:
between two marked O blocks the first Q after the earlier P run and
the last Q before the later O are distinct. The macro before any
marked interval is consequently Q or an earlier marked interval.
All unmarked blocks are P or Q. Conversely the macro grammar supplies
the two consecutive Q blocks before every O. This proves the stated
equivalence without an overlapping-window assumption.

## Every boundary in the exit comparison

For two composable rows r,s, let g(r,s) be the source exits in s
minus the internal target exits of s, minus one if the target of r
ends in 1 and that of s begins in 0. With the potentials above,
the complete finite certificate is

    g(r,s)-2*1_[s is an R row]+p(r)-p(s) >= 0.     (3)

It suffices to check all row pairs with j in {3,4,5}. Increasing j
beyond five inserts 110 at the interior fixed loop. That adds one
source exit and exactly one target exit, keeps the first and last
target bits and keeps both endpoint states and the potential. Thus
no unlisted long-row boundary remains. The exact evidence checks
every composable pair of the 28 representative rows. Summing (3)
around the source circle cancels the potentials and gives at least
2n exit savings.

The closed affine identity is

    3^d N(target)=583 N(source)+c Delta.             (4)

The positive ordinary source supplies Delta>0 and Delta dividing its
numerator. Since Delta is prime to six, (4) transfers divisibility
to the target. The rotation relation 2 n_next=3^e n+e Delta then
transfers it to every target vertex. A rational shortcut fixed point
with odd denominator has its word's literal parities, since a wrong
branch would introduce an uncancellable even denominator. Hence
all target vertices are positive ordinary integers and every row is
literal on this cycle. A<2K for every source macro and therefore
for the target; the target cannot be trivial. Its primitive root has
at most the target's presented exits, strictly fewer than the source.

## Exact scope of the two missing cases

Allowing R after P would put the first Q endpoint at f, followed by
the O state (6,400). Evaluated at the P-fixed source -5, this state
is -2515/729. Six P blocks take it to (11,180062), whose value at
-5 is +1. Thereafter the target alternates in the positive 1,2 cycle:
every two P blocks increase d by one. This is an exact infinite
state escape, so this particular operation cannot admit every P
continuation from the missing entry.

For j=2 at a permitted entry, the final Q reaches (5,-268). Five P
blocks take it to (7,728), whose value at -5 is -1. Subsequent P
blocks emit 111 and decrease d by one forever. Thus j=2 also cannot
be added to this finite all-continuations dictionary. Neither escape
is an ordinary closed-source counterexample or excludes another fold.

Minimum descent is not asserted. The positive rational word R_6 Q^5
has K=34,A=54 and source/target minima respectively

    18273443567764205/267443361963083,
    19285914527218117/267443361963083.

The target minimum is larger, although the exit count decreases.
The proof uses the original primitive exit rank throughout.

The negative ordinary cycle through -5 is merely rotated: the
P-fixed state d sends -5 to -10. The sign and multiplier enter the
state equations and the positive source-conductor transfer. The
ordinary 3x-1 and 5x+1 control cycles are replayed separately.
Nested returns, normalized aliases and arbitrary finite open
continuations are not restricted by this theorem. No maximum-height
or complete unrestricted-language bound has been supplied.
