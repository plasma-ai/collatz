---
name: theory/models_computation/source_elimination/L5486_finite_clock_stages/_proof
desc: "Finite catalogues contract rank uniformly within a cap; integer rank and original-atom domination give the residual limit across caps."
tags: []
sources: []
created: 2026-10-26T23:20:00Z
updated: 2026-10-26T23:20:00Z
---

# theory/models_computation/source_elimination/L5486_finite_clock_stages/_proof

***

Author-recorded proof of
[[theory/models_computation/source_elimination/L5486_finite_clock_stages/_index|L5486]].
The only inherited inputs are the quotient identities and the moment
bound of L5250 and the elementary certificate equivalence of L5485.

## Quotient and literal cochains

For odd n>0 write n+1=2^k 3^s v with gcd(v,6)=1 and set
pi(n)=(k+s,v). For x=(j,v), put

    rho(x)=2^j v,       Q(x)=pi(oddpart(3^j v-1)),
    o=(1,1),           X={(j,v):j,v>=1, gcd(v,6)=1} minus {o}.

The fiber has least odd member rho(x)-1. Let L be Q pushforward on
ell1(X), killed at o, and set delta_o=0. These are the positive integer
fibers of [[theory/models_computation/source_elimination/L5250_finite_source_stages/_index|L5250]],
not a quotient of arbitrary formal words.

Map any positive integer z to pi(oddpart(z)). An even T step leaves
this state unchanged. At an odd step, if z+1 has at least two factors
of two the image stays in the same fiber; if it has exactly one, the
step completes the burst and advances Q once. Thus a literal T path
projects to a Q path using no more Q edges than T steps. Endpoints
are unchanged by this projection; after absorption, further edges can
be discarded.

For a literal merger T^t(n)=T^r(m), with n=rho(x)-1 and
p=pi(oddpart(m)), let u<=t and v<=r be the projected clocks to the
common quotient endpoint. Then

    delta_x-delta_p=(I-L)h_(x,p),
    h_(x,p)=sum_(i<u)L^i delta_x-sum_(i<v)L^i delta_p,
    ||h_(x,p)||_1 <=t+r.

This identity includes absorption p=o. If the common endpoint is already
absorbed, each path can be stopped on first reaching o. An unequal-time
merger is not replaced by a one-sided forward path.

## One finite cap

At cap K there are finitely many pairs w,u with lengths at most K.
Retain those with delta=d_w/d_u<1 and beta=(s_w-s_u)/d_u<=0, and
test both literal words at the actual source and companion. By positivity
and the affine relation, 0<m<n. Since rho(pi(oddpart(m)))<=m+1,

    rho(p)/rho(x) <= (delta n+1)/(n+1)
                  = delta+(1-delta)/rho(x)
                  <= (1+3 delta)/4 <1.

Here rho(x)>=4 for every nonabsorbing source. The finitely many pairs
have a common contraction factor eta_K<1; if none qualify, normalization
is the identity. Each accepted rule has cochain norm at most 2K.

Apply the first available rule in a fixed order until none is available
or the label is absorbed. This terminates. Starting at x, the number
of moves is at most a constant depending on K times 1+log rho(x).
The sum of local cochains has the same order of norm. Every intermediate
rank is no larger than the initial rank.

For positive b with finite

    M_2(b)=sum_x b(x)(1+log rho(x))^2,

the weighted sum of these cochains is absolutely summable. Denote it
by h_K(b) and the positive residual measure by N_K b. Original labels
keep their original mass at every nonabsorbing reassignment. Therefore

    b-N_K b=(I-L)h_K(b),
    ||h_K(b)||_1 <=D_K M_2(b),       M_2(N_K b)<=M_2(b).

These conclusions cover all source and valuation tails. They do not
follow from a finite source panel.

## Positive intercepts and finite exceptions

One may include any finite set of additional word pairs with delta<1
and beta>0. Their lengths need only have a finite cap-dependent maximum;
replace 2K in the local cost bound by the largest combined clock in the
enlarged list. Accept such a rule only when the actual
positive companion has strictly smaller canonical rank. Choose eta0
strictly between the largest slope in the finite list and 1. For each
pair,

    (m+1)/(n+1) <=eta0
    whenever (eta0-delta)n >= beta+1-eta0.

Above the largest of these finite explicit thresholds the same rank
contraction follows. Below it there are finitely many possible least
representatives n and accepted strict rank ratios. The maximum of those
ratios and eta0 is still less than one. This proves the same finite-cap
cost estimate, while retaining every small exceptional parameter and its
actual rank test. Unit-slope translations are not included by this
argument.

## Across caps

Set a(j,v)=2^(-j)v^(-2). L5250 proves M_2(a)<=66. Define b_0=a and
b_K=N_K b_(K-1). For every finite J the preceding estimates give

    a-b_J=(I-L)H_J,       H_J=sum_(1<=K<=J) h_K(b_(K-1)) in ell1.

There need not be a common contraction factor across all K. In
particular, the logarithmic bound on the total number of moves in
L5250's fixed-factor normalization is not inherited here. Instead, each
original label y undergoes at most rho(y)-2 strict rank decreases,
including any final absorption when counted with rho(o)=2. It therefore
eventually stabilizes or is absorbed. This is a per-label finite bound;
no moment sum_x a(x)rho(x) is claimed or needed.

Let z_J(y) be the state carrying original label y after cap J, with the
absorbed state represented by the zero vector. Then delta_(z_J(y))
converges in ell1 and has norm at most one. Summability of a and
dominated convergence, or equivalently truncation to finitely many
original labels followed by a mass-tail bound, show that

    b_J=sum_y a(y)delta_(z_J(y)) -> b_infinity in ell1.

An original terminates if and only if every state to which a literal
merger reassigns it terminates. Suppose such a terminating original
stabilizes at a nonabsorbing z. Its least representative n=rho(z)-1
reaches 1. L5485 supplies a binary carry-dominant certificate from n
to 1, with some finite pair of clocks. At every sufficiently large cap
this certificate is present, so normalization cannot leave z fixed.
This contradicts stabilization. Conversely a nonterminating original
cannot be absorbed by a literal merger. Consequently

    ||b_infinity||_1 = sum_(y whose Q orbit does not reach o) a(y).

The same argument applies with the extra positive-intercept rules,
because they preserve literal coalescence and strictly decrease rank,
while all the binary certificates remain present.

## Signed flux and the conditional consumer

Since H_J is absolutely summable and L is killed only at o,

    ||a||_1-||b_J||_1 = sum_(Qx=o) H_J(x).

This is signed net terminal flux. Reassignment to a smaller source does
not itself destroy mass. Put w_N(g)=sum_(0<=i<N)L^i g. For fixed J,

    w_N(a)=w_N(b_J)+H_J-L^N H_J,
    ||w_N(a)||_1/N <= ||b_J||_1+2||H_J||_1/N.

If ||b_J||_1 tends to zero, first let N tend to infinity with J fixed,
then let J tend to infinity. The mean occupation vanishes. Any one
nonterminating original y would contribute exactly N a(y)>0 to the
positive occupation sum, a contradiction. Extinction and full
termination are therefore equivalent; the argument has not supplied
extinction.

For a nonabsorbing full component B, its indicator satisfies
L*1_B=1_B, so every finite correction preserves its original positive
mass. This accounts for the native nontrivial cycles of 3x-1 and 5x+1
when the literal construction is considered for those maps. The special
quotient, binary certificate loop, inverse guard and affine constants used
here belong to 3x+1 and are not imported into the controls. No density
on binary guards replaces the original atomic mass anywhere in the proof.
