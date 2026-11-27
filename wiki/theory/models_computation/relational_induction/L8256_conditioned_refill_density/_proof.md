---
name: theory/models_computation/relational_induction/L8256_conditioned_refill_density/_proof
desc: "Full native congruences give conditional density; exact integer valuations exhibit arbitrarily long guard avoidance."
created: 2026-10-28T04:55:00Z
updated: 2026-10-28T04:55:00Z
---

# theory/models_computation/relational_induction/L8256_conditioned_refill_density/_proof

***

Words act from left to right under E(x)=x/2 on even integers and
O(x)=(3x+1)/2 on odd integers. A word with length d, k odd letters,
and carry c has affine map (3^k x+c)/2^d.

Use the full words and finite carry certificate of L8242:

    V=OOOOEOOOEEE, B=EO V^5, A=3^36, D=2^57,
    f(Y)=(A Y+19*3^34)/D,
    n=(2^(11r+3)w-47)/3, Y0=3^(7r)w.

Fix r>=37 and t>=1. Let F_(r,t) be the positive w satisfying

    2^(11r+3)w=47 mod9,
    n --OOE V^r B^(7t)--> 3Y_(7t)-17.

The B^(7t) condition is one native binary progression of w of depth
399t, and already makes w odd. This is an ordinary infinite integer
progression after CRT with the mod9 guard.

L8242's merger words P,Q have lengths 86,88 and guard

    Y_(7t)=R mod2^86, R=20025090426969388782219717.

Impose also 2^(11r+3)w=47 mod27. Then

    h=(8n+27)/9,       0<h<n,
    n --OOE V^r B^(7t) P--> x,
    h --OOEO V^r (R_0...R_6)^t Q--> x.                    (3)

The full source word in (3) has binary depth 399t+86 in w. Its native
residue reduces to the base residue. There is exactly one mod27 lift of
the base mod9 class. Therefore the relative natural density, inside
F_(r,t), of this certified subfamily is exactly

    delta=1/(3*2^86).                                   (4)

This is the fraction covered by the displayed certificate, not a claim that
no other members are covered. If the original mod27 donor condition is
included in the base family instead, the fraction is 2^(-86).

The original h has unchanged price, and L8242 gives

    x/n > (3^54/2^89)*(2187/2048)^r*(A/D)^(7t).            (5)

The right side grows without bound, whereas (4) is constant. The identities
are checked on nine CRT instances r=37,76,150 and t=1,2,7, with all
literal words native and all original prices checked. The deepest displayed
instance has a 4534-bit n and the altitude lower bound exceeds 13056.
The algebra and native-residue counts, not those nine samples, give the
unbounded quantifiers.

The meeting word data explain the price directly: the head word has
two more O letters and three more total letters than the source word.
The original head coefficient is 2^3/3^2=8/9 at every r,t.

**What is false.** A bound by C*rho^(-lambda), with lambda>0 and C
independent of the climbing source cylinder, for this conditional
high-altitude coverage. Equations (4)--(5) contradict it.

**What remains unknown.** The unconditioned horizon-tail conjecture over
all positive integers, or coverage of each fixed residual integer. The
native cylinders F_(r,t) become sparse as r,t grow. Their conditional
fraction does not refute an aggregate decay law. This conditional statement leaves the unconditioned conjecture open.

## Limitation: a finite run need not visit the merger guard

A possible repair would use the positive fraction (4), repeated opportunities,
and the finite integer B-run budget to force P. It fails as a deterministic
inference. For every q=7t>=7, choose the full positive source progression
for B^q followed by O at the source. Equivalently choose its terminal
Y_q even. It is compatible with the donor mod27 guard by CRT.

Put Delta=A-D and C=70*3^35-17D, and

    M(Y)=Delta*(3Y-17)+C.

Then M>0 and M(f(Y))=(A/D)M(Y). At the even terminal Y_q, M(Y_q) is
odd. Hence at every B boundary j=0,...,q,

    v2(M(Y_j))=57(q-j).

But the merger residue R has v2(M(R))=59. No boundary in this entire
run can have the P guard, including its last boundary. The run has exactly
q native B blocks, and its next source letter O prevents a further B.
Literal CRT examples with q=7,14,49 and r=37 reproduce these statements.

This is a family of finite positive integers, not one infinite orbit. It
does not exclude another merger clause on those inputs. It refutes the
specific implication from arbitrary run length or a fixed positive
conditional frequency to deterministic occurrence of P.

**Remaining link.** The usable quantity is the original-price companion carried
through the run. The missing construction is a supplier or relational
reduction on its *complementary departure guards*, with a trace that survives
changes of block. Neither a frequency nor the current block's finite
valuation pays that obligation.

The consumed input is [[theory/models_computation/relational_induction/L8242_paired_refill_run_merger/_index|L8242: full guarded paired words and original price]]. Verification is author-recorded.
