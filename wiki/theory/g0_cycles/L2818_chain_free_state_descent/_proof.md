---
name: theory/g0_cycles/L2818_chain_free_state_descent/_proof
desc: "Unequal-clock exchange identities, full phase reconstruction, absence of half cuts and an infinite primitive family."
tags: []
sources: []
created: 2026-10-28T20:12:26Z
updated: 2026-10-28T20:12:26Z
---

# theory/g0_cycles/L2818_chain_free_state_descent/_proof

Use the carry and affine-map notation of
[[theory/g0_cycles/L2817_weighted_trace_admission/_index|L2817]], including
its complete integer admission lemma. The block triples are

\[
\begin{aligned}
u_P&=(1,1,1,1,2,1,2,5),&v_P&=(1,1,1,3,1,1,3,1),\\
f_P&=(2,1,2,2,1,2,2,1),\\
u_N&=(1,1,1,1,1,1,1,2,4,2,3),&v_N&=(1,1,1,1,1,1,4,1,2,2,1),\\
f_N&=(2,1,2,1,2,3,1,2,1,1,1).
\end{aligned}
\]

For P the target counts are (8,13), the source clocks are 14,12, and
the carries are (7169,10961,22567). For N the corresponding data are
(11,17), clocks 18,16, and carries (232187,270203,956893). Both satisfy,
with their own target counts (t,R),

\[
 2C(u)=C(f)+3\,2^R-5\,3^t,\qquad
 4C(v)=C(f)+5\,2^R-3\,3^t.
\]

Equivalently, at every rational z,d,

\[
 F_{u,d}((z+5d)/2)=(F_{f,d}(z)+3d)/4,\qquad
 F_{v,d}((z+3d)/4)=(F_{f,d}(z)+5d)/2.
\]

The two states are S=(1/2,5/2,1/4,3/4) and its exchange. A state
(A,B,C,H) represents x=Az+Bd and y=Cz+Hd. Reading source exponents
e,g and emitting f changes it to

\[
 (A2^{f-e},(3B+1-A)/2^e,
   C2^{f-g},(3H+1-C)/2^g).
\]

Thus every letter, not just a block boundary, has a literal forward and
inverse row. Track exchange after each block composes the identities.
For an odd list, U and V have equal length t and clocks R+1,R-1.
The composite identities give Sigma=C(U)+2C(V)=C(F)+4D and
Delta=C(U)-2C(V)=-E. Apply L2817 with h=1, kappa=-4, s=0.
This proves equal full conductors and the three anchor formulas. All
source and target phases are positive odd integers whenever the common
conductor divides the positive odd forcing d. The state rows reconstruct
each accepted source; the retained block decomposition distinguishes its
inverse. The map is state-dependent along the orbit.

The log2 ratio of the two slope coefficients along each block, including
both endpoints, is

\[
 (1,1,1,1,3,2,2,3,-1),\qquad
 (1,1,1,1,1,1,1,4,3,1,1,-1).
\]

Exchange negates these lists, and neither list contains zero. If j
paired letters have been read, with prefix clocks S_U(j),S_V(j), the
ratio exponent is 1+S_V(j)-S_U(j). The t-window starting at j in U
has clock R+1-S_U(j)+S_V(j), and the antipodal window has its
complement in 2R. Thus no rotation has a half-window of clock R.

Both output words contain differing exponents, so their concatenation
cannot describe a constant orbit. If the source word is primitive, its
actual period is 2t and the target's is at most t. This is a decrease
of the original period, without assuming the target maximum decreases.

For the infinite family put

\[
 \sigma_P=6561/8192<1,\quad \sigma_N=177147/131072>1,
 \quad\eta=\sigma_P/\sigma_N=16/27,
 \quad k_0=22567/8192,\quad\gamma=6561/16384.
\]

Let r>=3 be an odd prime. Choose the least b in 1,...,r-1 for which
Lambda=sigma_N^r eta^b<1, and set a=r-b. Such a b exists:
sigma_N sigma_P^2<1, and increasing r with just one N makes the
product still smaller. Minimality and the distinct prime bases give
eta<Lambda<1. Order the a N and b P blocks by choosing P when the
current prefix multiplier is at least 1 and N otherwise, using the
remaining kind when one is exhausted.

Every prefix multiplier lies in [eta,sigma_N]. While both kinds remain
this follows one step at a time; after exhaustion the product moves
monotonically to Lambda in the same interval. A cyclic segment product
is a ratio of prefix products, possibly times Lambda, and hence exceeds
eta^2/sigma_N. Every block's target affine constant is at least k_0.
Expanding the fixed-point equation at any target block boundary gives

\[
 z_i>\frac{r k_0\eta^2}{\sigma_N(1-\eta)}
 \qquad(d=1).
\]

Each source boundary exceeds z_i/4. The least multiplier of any prefix
of the four source blocks, including empty and full prefixes, is gamma;
all additive constants are nonnegative. It follows that

\[
 \min(UV)>\frac{r\gamma k_0\eta^2}{4\sigma_N(1-\eta)}
          =\frac{22567r}{128304}.
\]

Finally UV has b occurrences of exponent 5 and a+2b=r+b occurrences
of exponent 3. Their gcd is gcd(b,r)=1, so no repetition multiplicity
exceeds 1. The target has 3b+6a, 5b+4a and a occurrences of exponents
1,2,3; their gcd is gcd(a,b)=1. Both words are therefore primitive,
giving actual periods 2t and t. The lower bound tends to infinity.

This supplies large positive rational cycles and, at the common native
forcing, actual integer cycles. Forcing 1 would require D to divide
C(F); neither these identities nor the size bound proves that condition
or recognizes an arbitrary ordinary source.
