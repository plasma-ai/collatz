---
name: theory/g1_tower/L3361_sparse_source_value_countermodels/_proof
desc: "Sparse positive series can keep two rational dyadic values and almost every pure-power prefix while violating the exact word condition."
tags: []
sources: []
created: 2026-10-27T15:56:59Z
updated: 2026-10-27T15:56:59Z
---

# theory/g1_tower/L3361_sparse_source_value_countermodels/_proof

The proposed analytic implication is false: positivity, bounded real source
price, long zero strings and nonrationality do not prevent an integral
dyadic bank. The following explicit recursions prove this, including a
second construction retaining the additional value at one.

## One prescribed dyadic value

Fix Y=4, a=3 or 5, m_j=j^2 and g_j=2j+1. Starting with c_0=Y, set

    f_(m_j)=(-c_j) mod 2^g_j, 0<=f_(m_j)<2^g_j,
    c_(j+1)=a^g_j(c_j+f_(m_j))/2^g_j,

with all other coefficients zero. Each c_j is a positive integer and

    Y+sum_(i<m_j) f_i(2/a)^i = 2^m_j*c_j/a^m_j.

The next coefficient raises the valuation to at least m_(j+1). Hence
f(2/a)=-Y in Z_2. In the real norm,

    sum_j f_(m_j)(2/a)^m_j
      <= sum_j 2^(2j+1)(2/a)^(j^2) < infinity.

There are arbitrarily long zero strings and infinitely many nonzero terms:
an eventually zero sequence would leave a strictly positive rational also
equal to zero in Q_2. A rational generating series has an eventual finite
linear recurrence; a sufficiently long zero string would force an all-zero
tail. Thus this f is not a rational generating series.

For a=3 its beginning is f_0=0,f_1=2,f_4=5,f_9=13. Its failure of the
word condition is immediate: 1+f_0+f_1=3 is not a power of two. In
particular f_1=2 is not the first Mersenne deposit 2^e-1 after f_0=0.
No full word-source precision or whole real word envelope is claimed.

Consequence: positivity, real convergence, zero strings and nonrationality
of a series do not prove nonintegrality of its dyadic value. A repair must
use the exact binary allocation of a word source. No external irrationality
theorem is used as a premise.


## Two prescribed dyadic values

For a positive word source, H_m=2^J_m satisfies

    1+sum_(i=0..m)f_i=H_m,
    f(q)=(1-q)G(q)-1, G(q)=sum_(m>=0)H_m q^m.        (1)

If even steps recur, f(1)=-1 in Z_2. At q=2/a the actual-bank condition
is G(2/a)=-a*x_0. The signed version is x_0=-eta*G(2/a)/a. Two rational
dyadic evaluations and pure-power coefficients of G are therefore natural
extra inputs. The next test shows that the evaluations, even supplemented
by pure powers at almost every ordinal, are insufficient.

Take Y=4 and m_j=j^2 for j>=1. Only f_(m_j),f_(m_j+1) may be nonzero.
Let F be the preceding coefficient sum and let
C=a^m_j(Y+S_(m_j-1))/2^m_j. Put

    g=2j+1, L=j-1, M=g+j=3j+1, J=3j+2, T=2^J-1-F,
    y=a(C+T)/(a-2) mod 2^M, 0<=y<2^M,
    x=T-y, f_(m_j)=x, f_(m_j+1)=y.                 (2)

Inductively C is an integer divisible by 2^L. Initially L=0 and
C=aY/2 is integral. For j>=2, F=2^(3j-1)-1, so
T=7*2^(3j-1)>2^M-1; the first T is 31. Both coefficients are
nonnegative. Also 2^L divides T. The odd number a-2 is invertible
modulo 2^M for a=3 and 5, so (2) gives

    C+x+(2/a)y=0 modulo 2^M,
    2^L divides x and y.

The new bank error has valuation at least m_(j+1)+j. Its next scaled
carry is therefore integral and divisible by 2^j, proving the induction
including the next coefficient reserve. The ordinary coefficient sum
after the block is exactly 2^J-1. Since the individual coefficient
valuations are at least j-1 and tend to infinity, the series at one
converges, not merely its block-end subsequence. Consequently

    f(2/a)=-4 in Z_2, f(1)=-1 in Z_2.

Both coefficients are at most 2^(3j+2), so the real sum converges. Every
block has positive total and the zero gaps grow, proving nonrationality of
the generating series by the same recurrence argument.

The prefix sum H_m is a power of two from each block's end until the next
block's start. It can fail only at m_j, a set with counting function
O(sqrt(m)). It does fail: the first a=3 pair is (x,y)=(16,15), giving
H_1=17 and H_2=32. This split reverses the first binary deposits instead
of making the required consecutive low-bit block. These sparse failures
are retained, not discarded as errors of negligible density.

Consequence: adding f(1), or exact word prefix sums at selected cuts of
density one, does not repair the analytic proof. The needed condition is
H_m=2^J_m at EVERY ordinal, with nondecreasing J_m. It is ordered word
arithmetic, not a radius or rank statement. By (1), adjoining G merely
as a rationally related series creates no independent evaluation direction.
Its pure-power coefficient restriction is additional information, and no
all-order estimate exploiting it is proved here.

The growing coefficient reserve is essential to this construction. Prescribing
only block-end sums tending to -1 is not a proof of a dyadic series value at
one: convergence also requires the individual summands to tend to zero.



## Verification standing

Author-recorded. The infinite deductions use the written argument; finite checks do not prove the remaining H1 supplier. No external unexamined result is used as a premise.
